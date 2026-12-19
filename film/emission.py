import ctypes as c,numpy as np,subprocess,math,sys
from PIL import Image,ImageFilter
from pathlib import Path
from scipy.ndimage import zoom
out=Path('assets/emission');out.mkdir(exist_ok=True)
subprocess.run(['g++','-Ofast','-march=native','-shared','-fPIC','film/emission.cpp','-o','builds/emission.so'],check=True)
lib=c.CDLL('builds/emission.so');f=lib.acum
f.argtypes=[c.c_void_p]*2+[c.c_int]*4+[c.c_float]*4;f.restype=None
A=np.load('data/surfaces.npz');b=A['plasma'];u=A['axis'][:,None,:]

a=np.concatenate([u+np.zeros_like(b),b-u],axis=-1)
P=zoom(a,(3,1.5,1),grid_mode=True,order=3,mode='grid-wrap').astype('f4')
W,H=1440,810
lut=np.maximum(0,np.arange(12000)/500.)
r=np.empty((H,W,2),dtype='f4')
def image(t,yaw,tilt,mag,file):
 r.fill(0);f(r.ctypes.data,P.ctypes.data,*P.shape[:2],W,H,t,yaw,tilt,mag)
 def spread(x):
  a=Image.fromarray(np.clip(x*19,0,255).astype('uint8'))
  b=a.resize((W//4,H//4),Image.Resampling.BILINEAR)
  return np.asarray(a.filter(ImageFilter.GaussianBlur(1.98)))*.044+np.asarray(b.filter(ImageFilter.GaussianBlur(2.35)).resize((W,H)))*.020+np.asarray(b.filter(ImageFilter.GaussianBlur(9.6)).resize((W,H)))*.008
 l,h=map(spread,[r[:,:,0],r[:,:,1]])
 im=np.dstack([l*.95+h*.33,l*.37+h*.94,l*.56+h*1.28])
 a=(1.-np.exp(-im*.56))**.75
 Image.fromarray(np.minimum(255,a*252+np.array([6.,6.,8.])).astype('uint8')).save(file,quality=95,subsampling=0)
if __name__=='__main__':
 for i in range(*map(int,sys.argv[1:])):
    t=i/144;ang=2*np.pi*t
    image(t,math.atan2(-23,16)+.22*np.sin(ang),.463+.042*np.sin(ang),1.49+.028*(1-np.cos(ang)),out/f'{i:03}.jpg')
    if i%20==0:print(i,flush=True)
