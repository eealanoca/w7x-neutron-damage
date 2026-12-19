"""Optical context for the Fourier surface. Brightness has arbitrary units."""
import numpy as np
from math import atan2,pi
import moderngl as gl
from PIL import Image
import particles as G
from instrument import world,W,H
ctx=G.ctx
buffer=ctx.texture((W,H),4,dtype='f2')
buffer.repeat_x=buffer.repeat_y=False
accum=ctx.framebuffer([buffer])
display=ctx.simple_framebuffer((W,H))
surface=ctx.program(vertex_shader='''#version 330
in vec3 pos,nor,core;
in vec2 parameter;
uniform vec3 ex,ey,ez,origin;
uniform float dist,zoom;
out vec2 a;
out vec3 n,e;
out float layer;
void main(){
    float r=1.-.038*float(gl_InstanceID);
    vec3 p=mix(core,pos,r)-origin;
    n=nor;
    e=dist*ez-p;
    a=parameter;
    layer=float(gl_InstanceID);
    gl_Position=vec4(dot(p,ex)*zoom,dot(p,ey)*zoom*1.625,0.,dot(ez,e));
}''',fragment_shader='''#version 330
in vec2 a;
in vec3 n,e;
in float layer;
uniform float time;
out vec4 f;
void main(){
    float cosi=abs(dot(normalize(n),normalize(e)));
    float s=a.y+.24*sin(5.*a.x)+.14*sin(a.y*3.-5.*a.x);
    float w=5.*a.x-5.*s+time*2.4+.27*layer;
    float v=.5+.5*sin(w*2.+.6*sin(3.*w+time*.5));
    float d=.5+.5*cos(4.*w-2.*s+time*2.+1.6*cos(s*8.));
    float lines=.15+.48*v*v+.53*pow(d,8.);
    float falloff=exp(-layer*.365);
    vec3 c=mix(vec3(.218,.36,.43),vec3(.89,.423,.223),.5+.5*sin(2.*s-5.*a.x+time*.27));
    c=c*(.55+lines)+vec3(.11,.082,.058);
    f=vec4(c*falloff*.106/(.205+cosi),1.);
}''')
data=np.load('data/surfaces.npz')
q=data['plasma'];a=data['axis']
i,j=q.shape[:2]
def diff(axis):return np.roll(q,1,axis=axis)-np.roll(q,-1,axis=axis)
n=np.cross(diff(0),diff(1))
n/=np.linalg.norm(n,axis=2,keepdims=True)
u,v=np.mgrid[:i+1,:j+1]
p=np.concatenate([q,n,np.repeat(a[:,None],j,axis=1)],axis=2)
verts=np.dstack([p[u%i,v%j],u*(2*pi/i),v*(2*pi/j)]).astype('f4')
base=(u*(j+1)+v)[:-1,:-1]
tri=(base[...,None]+np.array([0,1,j+1,j+1,1,j+2])).astype('i4')
faces=ctx.vertex_array(surface,[(ctx.buffer(verts.tobytes()),'3f 3f 3f 2f','pos','nor','core','parameter')],ctx.buffer(tri.tobytes()))
post=ctx.program(vertex_shader='''#version 330
out vec2 uv;
void main(){
  uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);
}''',fragment_shader='''#version 330
in vec2 uv;
uniform sampler2D tex;
out vec4 c;
void main(){
 vec3 s=texture(tex,uv).rgb*.75;
 for (int l=1;l<=4;l++){
   float d=float(l*l)/1248.;
   vec2 dx=vec2(d,0.),dy=vec2(0.,1.625*d);
   s+=.044*(texture(tex,uv+dx).rgb+texture(tex,uv-dx).rgb+texture(tex,uv+dy).rgb+texture(tex,uv-dy).rgb);
 }
 vec3 b=vec3(.063,.067,.075);
 c=vec4(b+(1.-b)*(1.-exp(-s*1.25)),1.);
}''')
quad=ctx.vertex_array(post,[])
def plasma(u,fixed=False):
    accum.use();accum.clear()
    ctx.enable_only(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE
    a=atan2(-23,16);e=atan2(14.3,np.hypot(16,23));z=np.linalg.norm([16,23,14.3])
    t=1 if fixed else u
    world(surface,a+.74*(t-1),e+.23*(t-1),z,2*1680/W+.98*(1-t),(0,0,-.3))
    surface['time'].value=u*4.2
    faces.render(instances=6)
    ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
    ctx.disable(gl.BLEND)
    display.use();buffer.use(0);quad.render(vertices=3)
    return Image.frombytes('RGB',(W,H),display.read(components=3,alignment=1),'raw','RGB',0,-1)
