"""Render individual English sentences with Piper and align them to the animation timeline."""
from pathlib import Path
import io,json,sys,re,hashlib,subprocess as sp,wave
from scipy.io import wavfile
from scipy.signal import resample_poly
import numpy as np
import onnxruntime as ort
from piper_tts import PiperVoice,SynthesisConfig
root=Path('cache');root.mkdir(exist_ok=True)
rate=24000
words='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
def number(v):
    if v<20:return words[v]
    if v<100:
        t='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()[v//10]
        return t+(' '+words[v%10] if v%10 else '')
    for k,label in [(1000000,'million'),(1000,'thousand'),(100,'hundred')]:
        if v>=k:return number(v//k)+' '+label+(' '+number(v%k) if v%k else '')
def spoken(s):
    for key,reading in [('JEFF','Jeff'),('SIA','ess eye eigh'),('PKA','pee kay eigh'),('arc-dpa','ark dee pee eigh'),('dpa','dee pee eigh')]:
        s=re.sub(r'\b'+re.escape(key)+r'\b',reading,s)
    for a,b in [('Wendelstein 7-X','Vendelshtine seven X'),('Greifswald','Grifes valt'),('Biot–Savart','Bee oh Sah var'),('Geant4','Gee ant four'),('OpenMC','Open em see'),('LAMMPS','lamps'),('NRT','en ar tee'),('Wigner–Seitz','Vigner Sites'),('MT 444','em tee four forty four'),('MeV','mega electron volts'),('keV','kilo electron volts'),(' eV',' electron volts'),('Hu and','Who and'),('tungsten 183','tungsten one eighty three')]:s=s.replace(a,b)
    s=re.sub(r'(?<=\d),(?=\d{3}\b)','',s)
    def read(m):
        v,_,p=m[0].partition('.')
        return number(int(v))+(' point '+' '.join(words[int(d)] for d in p) if p else '')
    return re.sub(r'\d+(?:\.\d+)?',read,s)
def load_voice(model):
    opt=ort.SessionOptions();opt.intra_op_num_threads=2;opt.inter_op_num_threads=1
    old=ort.InferenceSession
    def new(*a,**kw):
        kw['sess_options']=opt
        return old(*a,**kw)
    ort.InferenceSession=new
    try:return PiperVoice.load(str(model))
    finally:ort.InferenceSession=old
def phrase(v,text,directory,length):
    fn=directory/(hashlib.sha256((text+str(length)).encode()).hexdigest()+'.wav')
    if not fn.exists():
        with wave.open(str(fn),'wb') as w:
            v.synthesize_wav(text,w,SynthesisConfig(length_scale=length,noise_scale=.41,noise_w_scale=.29))
    sr,x=wavfile.read(fn);x=x.astype('f4')/32768
    ids=np.flatnonzero(abs(x)>.005);x=x[max(0,ids[0]-1000):ids[-1]+1500]
    x=resample_poly(x,160,147)
    x*=.146/np.sqrt(np.mean(x*x))
    return (.84*np.tanh(x/.95)).astype('f4')
def tempo(x,f):
    if abs(f-1)<.02:return x
    cmd=['ffmpeg','-v','error','-nostdin','-f','f32le','-ar',str(rate),'-ac','1','-i','-','-af',f'atempo={f:.7f}','-f','f32le','-']
    return np.frombuffer(sp.run(cmd,input=x.tobytes(),stdout=sp.PIPE,check=True).stdout,dtype='f4')
def align(parts,script,timeline,lang):
    cues=[];stats=[];T=timeline[-1]['start']+timeline[-1]['duration']
    master=np.zeros(round(T*rate),dtype='int16')
    for i,c in enumerate(timeline):
        for j,(a,b) in enumerate(zip(c['cuts'],c['cuts'][1:])):
            data=parts[i,j];z=script[i,j];dur=b-a
            total=sum(map(len,data))/rate
            gap=.38 if total<dur-1 else .23
            budget=dur-.88-gap*(len(data)-1)-(.8 if i==len(timeline)-1 and j==len(c['cuts'])-2 else 0)
            speed=max(.92,total/budget)
            audio=[tempo(x,speed) for x in data]
            slack=dur-sum(map(len,audio))/rate
            if slack<.5:raise ValueError((i,j,total,budget,speed,slack))
            gap=min(.88,slack/(len(audio)+.7))
            offset=min(1.18,(slack-gap*(len(audio)-1))*.38)
            start=c['start']+a+offset
            for x,txt in zip(audio,z):
                k=round(start*rate);master[k:k+len(x)]=(x*32760).astype('int16')
                cues.append([round(start,4),round(start+len(x)/rate,4),txt,i,j])
                start+=len(x)/rate+gap
            stats.append([i,j,round(speed,3),round(slack,2),round(c['start']+b-start+gap,2)])
    wavfile.write(root/(lang+'.wav'),rate,master)
    Path('builds/'+lang+'-timing.json').write_text(json.dumps(stats))
    Path('builds/'+lang+'-cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=1))
if __name__=='__main__':
    timeline=json.load(open('film/timeline.json'))
    blocks=Path('voice/narration.txt').read_text().strip().split('\n\n')
    assert len(blocks)==len(timeline)==44
    v=load_voice(root/'joe.onnx')
    store=root/'sentences';store.mkdir(exist_ok=True)
    parts={};script={}
    for i,b in enumerate(blocks):
        assert len(b.splitlines())==len(timeline[i]['cuts'])-1
        for j,s in enumerate(b.splitlines()):
            z=re.split(r'(?<=[.!?]) +',s)
            script[i,j]=z
            parts[i,j]=[phrase(v,spoken(t),store,1.11) for t in z]
        print(i,flush=True)
    align(parts,script,timeline,'en')
