"""One closed, independently decodable 60 Hz track per chapter."""
from layout import *
import layout as canvas
import av
from pixels import convert
folder=Path(os.getenv('SEGMENTS','builds'))
folder.mkdir(parents=True,exist_ok=True)
def draw(k,j,u):
    if k==43:
        from dosimetry import dose
        dose(j,u)
    elif k<=8:
        from device import machine,flight
        (machine if k<7 else flight)(k,j,u)
    elif k in [13,14,15,16,17,18,19,24]:
        from lattice import crystal
        crystal(k,j,u)
    else:
        from physics import panels
        panels(k,j,u)
    return canvas.im
def encode(k):
    t0=time.time()
    path=folder.joinpath(f'{k:02}.mp4')
    dest=path.with_suffix('.partial.mp4')
    out=av.open(str(dest),'w')
    stream=out.add_stream('libx264',rate=F)
    stream.cctx.width=W;stream.cctx.height=H;stream.cctx.pix_fmt='yuv420p'
    stream.cctx.options={'crf':os.getenv('QUALITY','18.5'),'preset':'veryfast','threads':os.getenv('VIDEO_THREADS','3'),'x264-params':'keyint=120:min-keyint=30:scenecut=32:rc-lookahead=12:aq-mode=2:aq-strength=0.7'}
    def send(m,i):
        if m.mode!='RGB':m=m.convert('RGB')
        a=convert(m)
        a.pts=i
        for pkt in stream.encode(a):out.mux(pkt)
    Q=[round(x*F) for x in timing[k]['cuts']]
    prev=Image.new('RGB',(W,H),ink)
    black=prev
    for j,(a,b) in enumerate(zip(Q,Q[1:])):
        n=b-a
        cut=20 if not j or k not in (7,8,15,17,18,24) else 0
        for q in range(n):
            u=q/(n-1)
            now=draw(k,j,u)
            if q<cut:now=Image.blend(prev,now,ss((q+1)/cut))
            if k!=7 and j==len(Q)-2 and n-q<20:now=Image.blend(black,now,ss((n-1-q)/19))
            send(now,q+a)
            if os.getenv('BENCH') and q==119:
                print('120 frames',time.time()-t0,flush=True);out.close();return
        prev=now.copy()
        print(k,j,round(time.time()-t0,2),flush=True)
    for pkt in stream.encode(None):out.mux(pkt)
    out.close()
    dest.replace(path)
    print('finished',k,Q[-1],round(time.time()-t0,2),path.stat().st_size//1024,flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[2:]):
        if sys.argv[1]=='test':
            for j in range(len(timing[i]["cuts"])-1):draw(i,j,.76).resize((800,450)).save(f'builds/test{i:02}{j}.jpg')
        elif not folder.joinpath(f'{i:02}.mp4').exists():encode(i)
