"""Check chapter cuts and stream equality between the full and excerpt editions."""
from pathlib import Path
import subprocess as sp
import sys, json
from master import srt
from chapters import cards,timing
import numpy as np
from scan import scan

def assert_sound(path):
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(path),'-map','0:a','-f','null','-'],check=True)

def check(path,indices,langs):
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-of','json',str(path)]))
    select=lambda kind:[s for s in meta['streams'] if s['codec_type']==kind]
    v,=select('video')
    duration=sum(timing[i]['duration'] for i in indices)
    assert v['avg_frame_rate']==v['r_frame_rate']=='60/1'
    assert (v['width'],v['height']) in ([(1920,1080),(1280,720)] if len(langs)==2 and duration==343 else [(1920,1080)])
    assert int(v['nb_frames'])==duration*60
    assert len(meta['chapters'])==len(indices)
    starts={};p=0
    for chapter,i in zip(meta['chapters'],indices):
        assert chapter['tags']['title']==cards[i][0]
        assert float(chapter['start_time'])==p
        starts[i]=p
        p+=timing[i]['duration']
        assert float(chapter['end_time'])==p
    assert select('audio')[0]['disposition']['default']==1
    for key in ('audio','subtitle'):
        assert [a['tags']['language'] for a in select(key)]==langs
    for j,a in enumerate(select('audio')):
        assert abs(float(a['duration'])-duration)<.001
        fn=Path('voice/cues.json' if langs[j]=='eng' else 'voice/es-cues.json')
        cues=[]
        for lo,hi,msg,k,_ in json.load(fn.open()):
            if k in starts:
                shift=starts[k]-timing[k]['start']
                cues.append((lo+shift,hi+shift,msg))
        raw=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(path),'-map',f'0:s:{j}','-f','srt','-']).decode()
        assert raw.split()==srt(cues).split(),(path,langs[j])
    assert_sound(path)
    digest=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(path),'-map','0:v:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
    return dict(file=path.name,seconds=p,chapters=len(indices),frames=p*60,video=digest,tracks=langs,width=v['width'],height=v['height'])

if __name__=='__main__':
    pub=Path(sys.argv[1])
    local=Path(sys.argv[2]) if len(sys.argv)>2 else None
    records=[]
    for short,indices in [(True,[0,7,8,11,15,16,17,18,24]),(False,list(range(44)))]:
        movie=pub/('Cascade-60fps.mp4' if short else 'W7X-60fps.mp4')
        if short and not movie.is_file() and (pub/'W7X-dose.mp4').is_file():
            continue
        result=check(movie,indices,['eng']);records.append(result)
        if local:
            twin=local/('W7X-cascade-ES-EN.mp4' if short else 'W7X-60fps-ES-EN.mp4')
            other=check(twin,indices,['spa','eng'])
            if result['width']==other['width']:
                assert other['video']==result['video']
            else:
                from fractions import Fraction
                import av
                with av.open(str(twin)) as f:
                    stream=f.streams.video[0]
                    stream.cctx.thread_type='AUTO'
                    stream.cctx.thread_count=3
                    prev=None
                    for i,frame in enumerate(f.decode(stream)):
                        assert frame.pts*frame.time_base==Fraction(i,60) and not frame.is_corrupt
                        plane=frame.planes[0]
                        Y=np.frombuffer(plane,dtype='uint8',count=plane.line_size*720).reshape((720,-1))[:,:1280]
                        assert Y.max()>98 or min(abs(i-60*t) for t in np.cumsum([0]+[timing[k]['duration'] for k in indices]))<21
                        prev=frame
                    assert i+1==other['frames']
            records.append(other)
        if short and len(sys.argv)>3:
            src=Path(sys.argv[3])
            d=scan(movie,result['frames'],src.parent/'excerpt.npz')
            cursor=0
            for k in indices:
                saved=np.load(src/f'{k:02}.npz')['pixels']
                np.testing.assert_array_equal(saved[1:],d[cursor+1:cursor+len(saved)])
                np.testing.assert_array_equal(saved[0,::5],d[cursor,::5])
                cursor+=len(saved)
            assert cursor==len(d)
    if (pub/'W7X-dose.mp4').is_file():
        excerpt=check(pub/'W7X-dose.mp4',[43],['eng'])
        records.append(excerpt)
        if local:
            twin=check(local/'W7X-dose-ES-EN.mp4',[43],['spa','eng'])
            assert twin['video']==excerpt['video']
            records.append(twin)
        if len(sys.argv)>3:
            original=Path(sys.argv[3])
            pixels=scan(pub/'W7X-dose.mp4',excerpt['frames'],original.parent/'dose.npz')
            np.testing.assert_array_equal(np.load(original/'43.npz')['pixels'],pixels)
    print(json.dumps(records,indent=2))
