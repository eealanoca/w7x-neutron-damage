"""Validate every presentation time, compare every YUV sample, audit all shots."""
from pathlib import Path
import numpy as np
import av, ctypes as C, sys, os, json, time, hashlib
from chapters import timing,cards
from fractions import Fraction

lib=C.CDLL('builds/checkpixels.so')
compare=lib.compare
compare.argtypes=[C.c_void_p]*2+[C.c_int]*4+[C.c_void_p]
compare.restype=None

def scan(filename,count,dest,stills=None):
    data=np.zeros((count,15),dtype='uint64')
    pixels=data.ctypes.data
    prev=None
    with av.open(str(filename)) as c:
        stream=c.streams.video[0]
        stream.cctx.thread_type='AUTO'
        stream.cctx.thread_count=4
        for f,frame in enumerate(c.decode(stream)):
            assert f<count and not frame.is_corrupt and frame.format.name=='yuv420p'
            assert frame.pts*frame.time_base==Fraction(f,60),(filename,f,frame.pts)
            assert (frame.width,frame.height)==(1920,1080)
            if prev is None:prev=frame
            for i,(p,q) in enumerate(zip(frame.planes,prev.planes)):
                compare(p.buffer_ptr,q.buffer_ptr,p.width,p.height,p.line_size,q.line_size,pixels+120*f+40*i)
            if stills and f in stills:
                frame.to_image().resize((640,360)).save(stills[f],quality=91)
            prev=frame
    assert f+1==count
    np.savez_compressed(dest,pixels=data,sha256=hashlib.file_digest(filename.open('rb'),'sha256').hexdigest())
    return data

def stats(d,k):
    # Luma changes above six code values are separated from quantization noise.
    cuts=[round(60*t) for t in timing[k]['cuts']]
    def longest(mask):
        x=np.flatnonzero(np.r_[False,mask,False][:-1]!=np.r_[False,mask,False][1:]).reshape(-1,2)
        return max([(int(b-a),int(a)) for a,b in x],default=(0,0))
    flat=d[:,4]==0
    blank=np.flatnonzero(flat[20:-20])
    equal=~d[:,[2,7,12]].any(1)
    equal[0]=False
    holds=longest(equal);quiet=longest(d[:,3]<10)
    big=np.flatnonzero(d[:,3]>500000)
    return dict(chapter=k+1,frames=len(d),longest_repeat=holds[0],repeat_at=holds[1],
        transitions_without_change=int(equal.sum()),longest_quiet=quiet[0],quiet_at=quiet[1],
        unexpected_blank_frames=(blank+20).tolist(),large_changes=big.tolist(),
        section_changes=[int(np.count_nonzero(~equal[a:b])) for a,b in zip(cuts,cuts[1:])])

if __name__=='__main__':
    if sys.argv[1]=='segments':
        root=Path(os.getenv('SEGMENTS','builds'))
        out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
        done=set()
        while len(done)<len(timing):
            for k,t in enumerate(timing):
                fn=root/f'{k:02}.mp4'
                if not fn.exists():continue
                result=out/f'{k:02}.npz'
                if k in done and fn.stat().st_mtime<result.stat().st_mtime:continue
                if not result.exists() or fn.stat().st_mtime>result.stat().st_mtime:
                    stills={round((a+.71*(b-a))*60):out/f'{k:02}{j}.jpg' for j,(a,b) in enumerate(zip(t['cuts'],t['cuts'][1:]))}
                    data=scan(fn,t['duration']*60,result,stills)
                else:data=np.load(result)['pixels']
                summary=stats(data,k)
                print(json.dumps(summary),flush=True)
                done.add(k)
            if len(done)<len(timing):time.sleep(4)
    else:
        output=Path(sys.argv[2])
        movie=Path(sys.argv[1])
        data=scan(movie,60*sum(t["duration"] for t in timing),output)
        result=[]
        for k,t in enumerate(timing):
            a=60*t['start']
            d=data[a:a+60*t['duration']]
            if len(sys.argv)>3:
                local=np.load(Path(sys.argv[3])/f'{k:02}.npz')['pixels']
                np.testing.assert_array_equal(d[1:],local[1:])
                np.testing.assert_array_equal(d[0,::5],local[0,::5])
            stat=stats(d,k)
            assert not stat['unexpected_blank_frames'] and min(stat['section_changes'])>0,stat
            result.append(stat)
        print(json.dumps(dict(frames=len(data),fps=60,samples_per_frame=3110400,
             channels='All Y, U and V samples of decoded 8-bit 4:2:0 video',
             sha256=str(np.load(output)['sha256']),chapter_checks=result),indent=2))
