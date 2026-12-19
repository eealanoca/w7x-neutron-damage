"""Per-exposure rendering of the coils, vessel, plasma and Blender baffle."""
from pathlib import Path
from functools import lru_cache
from math import pi,cos,sin
import numpy as np
import moderngl as gl
from PIL import Image
import particles as G

ctx=G.ctx
W,H=1248,768
black=(16/255,17/255,19/255,1.)
resolve=ctx.simple_framebuffer((W,H),components=4)
ms=ctx.framebuffer([ctx.renderbuffer((W,H),samples=4)],ctx.depth_renderbuffer((W,H),samples=4))
def unit(x):return x/np.linalg.norm(x)
def clamp(t):return min(1,max(0,t))
def ease(t):t=clamp(t);return t*t*(3-2*t)
def world(prog,yaw,tilt,distance,scale,centre=(0,0,0)):
    z=np.array([cos(yaw)*cos(tilt),sin(yaw)*cos(tilt),sin(tilt)])
    x=unit(np.cross([0.,0.,1.],z));y=np.cross(z,x)
    for n,v in zip(['ex','ey','ez','origin'],[x,y,z,centre]):prog[n].value=tuple(v)
    prog['dist'].value=distance;prog['zoom'].value=scale
    def project(point):
        p=np.array(point)-centre
        fac=.5*W*scale/(distance-p@z)
        return np.array([W*.5+fac*(p@x),H*.5-fac*(p@y)])
    return project
vert='''#version 330
in vec3 pos,nor,clr;
uniform vec3 ex,ey,ez,origin,move;
uniform float zoom,dist;
out vec3 n,c,v;
void main(){
 vec3 a=pos+move-origin;
 float z=dist-dot(a,ez);
 gl_Position=vec4(dot(ex,a)*zoom,dot(ey,a)*zoom*1.625,(z-dist)*1.26,z);
 n=nor;v=ez*dist-a;c=clr;
}'''
frag='''#version 330
in vec3 c,n,v;
out vec4 col;
uniform float clipx,group;
void main(){
 if(gl_FragCoord.x<clipx)discard;
 vec3 E=normalize(v),N=normalize(n);
 if(dot(E,N)<0.)N=-N;
 vec3 R=reflect(-E,N);
 float zen=pow(max(N.z*.5+.5,0.),1.4);
 vec3 mat=vec3(.75)*pow(c,vec3(.84))+.055;
 if(group==2.)mat=vec3(.83,.51,.295);
 if(group==3.)mat=vec3(.47,.68,.615);
 if(group==1.)mat=vec3(.51,.545,.59);
 if(group==6.)mat=c;
 if(group==7.)mat=vec3(.65,.381,.202);
 float d=.12+.29*zen+.18*max(0.,dot(N,normalize(vec3(-.3,-.7,.82))));
 float bars=.96*pow(max(0.,1.-abs(R.z-.74)*2.9),3.)+.38*pow(max(0.,1.-abs(R.z+.36)*3.8),1.4);
 float streak=.65*pow(max(0.,1.-abs(R.x+.13)*3.8),1.8)+.62*pow(max(0.,1.-abs(R.y-.32)*3.9),2.);
 float fres=pow(1.-max(dot(E,N),0.),3.);
 float ao=.72+.28*zen;
 vec3 clr=mat*(d+bars+.8*streak)+vec3(.48,.64,.89)*.28*fres;
 float rim=pow(max(0.,dot(R,normalize(vec3(-.34,.7,.74)))),38.);
 clr=clr*ao+rim*.67;
 if(group==6.)clr=mat*(.71+.38*zen+bars*.67+.75*streak)+vec3(.14)*fres;
 float cut=clipx>0.?max(0.,1.-(gl_FragCoord.x-clipx)*.33):0.;
 col=vec4(mix(pow(1.-exp(-clr*1.48),vec3(.89)),vec3(.93,.74,.51),.87*cut),1.);
}'''
program=ctx.program(vertex_shader=vert,fragment_shader=frag)
@lru_cache(2)
def meshes(baffle):
    arrays=np.load('data/geometry/'+('baffle' if baffle else 'meshes')+'.npz')
    groups={'3D':2,'planar':3,'vessel':1,'support':4,'cryo':4,'shell':5,'ports':5,'target':7,'baffle':7}
    pool=[]
    for key in arrays.files:
        if baffle:
            x=arrays[key];group=6;offset=np.array([0.,0.,int(key)]);indices=None
        else:
            name=key.rstrip('0123456789')
            if name not in groups:continue
            x=arrays[key];group=groups[name]
            offset=x[:,:3].mean(0);offset[2]=0;offset=unit(offset)
            indices=ctx.buffer(arrays['F'+key].astype('i4').tobytes())
        buf=ctx.buffer(x.astype('f4').tobytes())
        pool.append((group,offset,ctx.vertex_array(program,[(buf,'3f 3f 3f','pos','nor','clr')],index_buffer=indices)))
    return pool
def image():
    ctx.copy_framebuffer(resolve,ms)
    return Image.frombytes('RGB',(W,H),resolve.read(components=3,alignment=1),'raw','RGB',0,-1)
def render(yaw,tilt,zoom=2.43,groups=(1,2,3,4,5),cut=0,spread=0,centre=(0,0,0),baffle=False):
    ms.use();ctx.enable_only(gl.DEPTH_TEST)
    ms.clear(*black,depth=1)
    project=world(program,yaw,tilt,420 if baffle else 27,zoom,centre)
    for g,offset,vao in meshes(baffle):
        if g not in groups:continue
        clip=0
        if g==1 and 7 in groups:clip=.98*ease((cut-.05)/.93)
        if g==5:clip=ease(cut/.41)
        if g==4:clip=ease((cut-.32)/.36)
        if g in [2,3]:clip=ease((cut-.72)/.28)
        if clip>=1:continue
        program['clipx'].value=clip*W
        program['group'].value=float(g)
        program['move'].value=tuple(offset*spread if g in [2,3,6] else (0.,0.,0.))
        vao.render()
    return image(),project
def view(k,j,u):
    if k==0:
        return render(-1.24+.69*u,.38+.18*u,2.48,cut=.89*ease((u-.1)/.83),spread=.46*sin(pi*u))[0]
    if k==1:
        if j==0:return render(-1.38+.53*u,.328+.125*u,2.35+.10*u)[0]
        if j==1:return render(-.85+.47*u,.453+.135*u,2.45,cut=.43*ease(u))[0]
        return render(-1.07+.28*u,.25+.16*u,5.3+.93*u,centre=(3.95,-5.86,.15))[0]
    if k==2:
        if j==0:return render(-.64+.63*u,.54+.17*u,2.32,cut=.41+.28*ease(u),spread=.61*ease(u))[0]
        if j==1:return render(-pi*.5,1.570796,1.91,groups=(2,3,4))[0]
        return render(-.82+.62*u,.38+.28*u,2.44,groups=(2,3),spread=.57*(1-ease(u)))[0]
    if k==3 and j==0:return render(-1.05+.28*u,.39-.12*u,5.1+.58*u,groups=(1,2,3,4),centre=(3.95,-5.86,.15))[0]
    if k==3 and j==1:return render(-1.19+.33*u,.405+.11*u,2.54,groups=(2,3))[0]
    if k==5 and j==0:return render(-.98+.52*u,.31+.34*u,2.77,groups=(1,7),cut=u)[0]
    raise ValueError((k,j))
def panel(k,j,u):
    if k==5:
        t=(j-1+u)/2
        ang=-1.08-.60*t
        pitch=.6-.27*t
        spread=.16*ease((t-.65)/.35)
        scale=2.22+.12*t
    elif k==6:
        ang=-1.69+.44*u;pitch=.345-.15*u
        spread=.16+.84*ease(u)
        scale=2.14+.04*u
    else:
        ang=-1.16-.49*u;pitch=.54-.37*u
        spread=sin(pi*u)**2
        scale=2.26+.16*u
    a,pr=render(ang,pitch,scale,groups=(6,),spread=spread,centre=(0,0,8+10*spread),baffle=True)
    return a,pr,spread
