"""Extract selected chapters, cutting losslessly on their video keyframes."""
from pathlib import Path
from chapters import cards,timing
from master import srt
import os, json, subprocess as sp, sys, tempfile

dose="--dose" in sys.argv
selection=[43] if dose else [0,7,8,11,15,16,17,18,24]
languages=['es','en'] if '--dual' in sys.argv else ['en']
source=Path(sys.argv[1])
assert source.is_file()
dest=Path(os.getenv('DEST','release'))
dest.mkdir(exist_ok=True)
title=cards[43][0] if dose else 'Neutron scattering and displacement cascades in tungsten'
name = 'W7X-dose' if dose else 'W7X-cascade'
out=dest/(name+('-ES-EN' if len(languages)>1 else '')+'.mp4')
with tempfile.TemporaryDirectory() as tmp:
    td=Path(tmp)
    ff=['ffmpeg','-y','-v','error']
    meta=[';FFMETADATA1','title='+title]
    files=[]
    cues={l:[] for l in languages}
    offset=0
    for i in selection:
        entry=timing[i]
        start=entry['start']
        dt=entry['duration']
        filename=f'{i}.mp4'
        sp.run(ff+['-ss',str(start),'-i',str(source),'-map','0:v:0','-map_chapters','-1','-map_metadata','-1','-frames:v',str(60*dt),'-c:v','copy',str(td/filename)],check=True)
        files.append(f"file '{filename}'")
        meta+=['[CHAPTER]','TIMEBASE=1/1000',f'START={offset*1000}',f'END={(offset+dt)*1000}','title='+cards[i][0]]
        for l in languages:
            p=Path('voice/cues.json') if l=='en' else Path('voice/es-cues.json')
            for a,b,text,k,j in json.loads(p.read_text()):
                if k==i:
                    assert start<=a<b<=start+dt
                    cues[l].append((a-start+offset,b-start+offset,text))
        offset+=dt
    (td/'files').write_text('\n'.join(files)+'\n')
    (td/'meta').write_text('\n'.join(meta)+'\n')
    args=ff+['-f','concat','-safe','0','-i',str(td/'files'),'-f','ffmetadata','-i',str(td/'meta'),'-i',str(source)]
    maps=['-map','0:v','-map_metadata','1','-map_chapters','1']
    filters=[]
    for index,lang in enumerate(languages):
        code='eng' if lang=='en' else 'spa'
        stream=int(lang!=('es' if '--spanish-first' in sys.argv else 'en'))
        sub=td/(lang+'.srt')
        sub.write_text(srt(cues[lang]))
        args+=['-i',str(sub)]
        handles=[]
        for i in selection:
            a=timing[i]['start']
            b=a+timing[i]['duration']
            h=f'[{lang}{i}]'
            filters.append(f'[2:a:{stream}]atrim=start={a}:end={b},asetpts=PTS-STARTPTS'+h)
            handles.append(h)
        filters.append(''.join(handles)+f'concat=n={len(handles)}:v=0:a=1[{lang}]')
        maps+=['-map',f'[{lang}]','-map',f'{index+3}:s',f'-metadata:s:a:{index}','language='+code,f'-metadata:s:s:{index}','language='+code,f'-disposition:s:{index}','0',f'-disposition:a:{index}','default' if index==0 else '0']
    sp.run(args+['-filter_complex',';'.join(filters)]+maps+['-c:v','copy','-c:a','aac','-b:a','160k','-c:s','mov_text','-movflags','+faststart',str(out)],check=True)
    probe=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_chapters','-show_streams',str(out)]))
    assert len(probe['chapters'])==len(selection)
    assert int(probe['streams'][0]['nb_frames'])==60*offset
    for s in probe['streams']:
        if s['codec_type'] in ['audio','video']:
            assert abs(float(s['duration'])-offset)<.001
    print(out,offset,'s')
