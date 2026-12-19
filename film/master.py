"""Mux 44 fixed-cadence segments. Run from repository root after rendering."""
from pathlib import Path
from chapters import cards,timing
import subprocess as sp,json,re,sys,os,textwrap
target=Path(os.environ.get('DEST','release'));target.mkdir(exist_ok=True,parents=True)
tmp=Path('builds')
languages=['es','en'] if '--spanish-first' in sys.argv else (['en','es'] if '--dual' in sys.argv else ['en'])
def stamp(t):
    s,m=divmod(round(t*1000),1000)
    h,v=divmod(s,3600)
    return f'{h:02}:{v//60:02}:{v%60:02},{m:03}'
def srt(cues):
    lines=[]
    for a,b,t,*rest in cues:
        # Keep a scientific quantity and its unit on one line.
        t=re.sub(r'(\d) (MeV|keV|eV|K)\b',r'\1 \2',t)
        row=textwrap.wrap(t,43,break_long_words=False,break_on_hyphens=False)
        groups=['\n'.join(row[i:i+2]) for i in range(0,len(row),2)]
        weight=[max(24,len(g)) for g in groups]
        start=a
        for z,(u,w) in enumerate(zip(groups,weight)):
            end=start+(b-a)*w/sum(weight)
            lines.append(f'{len(lines)+1}\n{stamp(start)} --> {stamp(end)}\n{u}\n\n')
            start=end
    return ''.join(lines)
def audio_and_subtitles():
    for lang in languages:
        cuefile=tmp/(lang+'-cues.json')
        if not cuefile.exists():
            cuefile=Path('voice')/('cues.json' if lang=='en' else 'es-cues.json')
        cues=json.load(open(cuefile))
        (target/(lang+'.srt')).write_text(srt(cues))
        wav=Path('cache')/(lang+'.wav')
        aac=tmp/(lang+'.m4a')
        if not aac.exists() or wav.stat().st_mtime>aac.stat().st_mtime:
            sp.run(['ffmpeg','-v','error','-y','-i',str(wav),'-af','highpass=f=65,aresample=48000','-c:a','aac','-b:a','160k',str(aac)],check=True)
def assemble():
    meta=[';FFMETADATA1','title=Neutron displacement damage in tungsten','comment=Hypothetical D-T exposure of a local W7-X baffle model']
    tracks=[]
    for i,(entry,(title,sub)) in enumerate(zip(timing,cards)):
        f=Path(os.getenv('SEGMENTS','builds'))/f'{i:02}.mp4'
        v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
        assert int(v['nb_frames'])==60*entry['duration'] and v['avg_frame_rate']=='60/1',(i,v['nb_frames'])
        tracks.append(f"file '{f.resolve()}'\n")
        meta+=['[CHAPTER]','TIMEBASE=1/1000','START='+str(entry['start']*1000),'END='+str((entry['start']+entry['duration'])*1000),'title='+title]
    (tmp/'chapters.meta').write_text('\n'.join(meta)+'\n')
    (tmp/'files.txt').write_text(''.join(tracks))
    args=['ffmpeg','-y','-v','warning','-f','concat','-safe','0','-i','builds/files.txt','-f','ffmetadata','-i','builds/chapters.meta']
    maps=['-map','0:v:0','-map_chapters','1','-map_metadata','1']
    for i,lang in enumerate(languages):
        code='eng' if lang=='en' else 'spa'
        args+=['-i',str(tmp/(lang+'.m4a')),'-i',str(target/(lang+'.srt'))]
        maps+=['-map',f'{i*2+2}:a','-map',f'{i*2+3}:s',f'-metadata:s:a:{i}','language='+code,f'-metadata:s:s:{i}','language='+code,f'-disposition:s:{i}','0',f'-disposition:a:{i}','default' if i==0 else '0']
    output=target/('W7X-60fps-ES-EN.mp4' if languages[0]=='es' else ('W7X-60fps-EN-ES.mp4' if len(languages)>1 else 'W7X-60fps.mp4'))
    sp.run(args+maps+['-c:v','copy','-c:a','copy','-c:s','mov_text','-movflags','+faststart',str(output)],check=True)
if __name__=='__main__':
    audio_and_subtitles()
    if '--audio-only' not in sys.argv:assemble()
