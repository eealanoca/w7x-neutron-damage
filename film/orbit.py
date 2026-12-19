import numpy as np,moderngl as gl
from PIL import Image,ImageFilter
from pathlib import Path
import sys,math
ctx=gl.create_standalone_context(backend='egl')
W=1232;H=760
f=ctx.framebuffer([ctx.texture((W,H),4)],ctx.depth_renderbuffer((W,H)));f.use()
p=ctx.program(vertex_shader='''#version 330
in vec3 pos,nor,clr;
uniform vec3 ex,ey,ez,move;
uniform float zoom;
out vec3 n,c,v;
void main(){
 vec3 a=pos+move;
 float z=27.-dot(a,ez);
 gl_Position=vec4(dot(ex,a)*zoom,dot(ey,a)*zoom*1.621,(z-23.)*.8,z);
 n=nor;v=ez*27.-a;
 c=clr;
}
''',fragment_shader='''#version 330
in vec3 c,n,v;
out vec4 col;
uniform float clipx,group;
float soft(float x,float a,float b){return smoothstep(a,b,x);}
void main(){
 if(gl_FragCoord.x<clipx)discard;
 vec3 E=normalize(v);vec3 N=normalize(n);if(dot(E,N)<0.)N=-N;
 vec3 R=reflect(-E,N);
 float zen=pow(max(N.z*.5+.5,0.),1.4);
 vec3 mat=vec3(.75)*pow(c,vec3(.84))+.055;
 if(group==2)mat=vec3(.83,.51,.295);
 if(group==3)mat=vec3(.47,.68,.615);
 if(group==1)mat=vec3(.51,.545,.59);
 float d=.12+.29*zen+.18*max(0.,dot(N,normalize(vec3(-.3,-.7,.82))));
 float bars=.96*pow(max(0.,1.-abs(R.z-.74)*2.9),3.)+.38*pow(max(0.,1.-abs(R.z+.36)*3.8),1.4);
 float streak=.65*pow(max(0.,1.-abs(R.x+.13)*3.8),1.8)+.62*pow(max(0.,1.-abs(R.y-.32)*3.9),2.);
 float fres=pow(1.-max(dot(E,N),0.),3.);
 float ao=.72+.28*zen;
 vec3 clr=mat*(d+bars+.8*streak)+vec3(.48,.64,.89)*.28*fres;
 float rim=pow(max(0.,dot(R,normalize(vec3(-.34,.7,.74)))),38.);
 clr=clr*ao+rim*.67;
 col=vec4(pow(1.-exp(-clr*1.48),vec3(.89)),1.);
}''')
A=np.load('data/geometry/meshes.npz')
va=[]
for name in A.files:
 if name.startswith('F'):continue
 b=name.rstrip('0123456789')
 if b not in ['3D','planar','vessel','support','cryo','shell','ports']:continue
 group={'3D':2,'planar':3,'vessel':1,'support':4,'cryo':4,'shell':5,'ports':5}[b]
 x=A[name].astype('f4');center=x[:,:3].mean(0);center[2]=0;center/=max(.01,np.linalg.norm(center))
 va.append((group,tuple(center),ctx.vertex_array(p,[(ctx.buffer(x.tobytes()),'3f 3f 3f','pos','nor','clr')],index_buffer=ctx.buffer(A['F'+name].astype('i4').tobytes()))))
ctx.enable(gl.DEPTH_TEST)
folder=Path('assets/orbit');folder.mkdir(exist_ok=True)
for i in range(*map(int,sys.argv[1:])):
 t=i/143
 a=-.98+.88*t;e=.38+.28*np.sin(t*3.14159)
 z=np.array([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)])
 x=np.cross([0,0,1],z);x/=np.linalg.norm(x);y=np.cross(z,x)
 for key,q in zip(['ex','ey','ez'],[x,y,z]):p[key].value=tuple(q)
 p['zoom'].value=2.44+np.sin(t*3.1415)*.077
 f.clear(.063,.066,.074,1.,depth=1.)
 for g,cent,v in va:
    clipx=W*max(0,min(1,(t-.025)*2.8)) if g==5 else W*max(0,min(1,(t-.32)*3.0)) if g==4 else W*max(0,min(1,(t-.72)*3.7)) if g in (2,3) else -1
    if clipx>=W:continue
    p['clipx'].value=clipx;p['group'].value=g
    p['move'].value=tuple(np.array(cent)*(.65*np.sin(3.14159*min(1,max(0,(t-.35)/.45))) if g in (2,3) else 0))
    v.render()
 im=Image.frombytes('RGB',(W,H),f.read(components=3,alignment=1),'raw','RGB',0,-1)
 im.save(folder/f'{i:03}.jpg',quality=95,subsampling=0)
 if i%12==0:print(i,flush=True)
