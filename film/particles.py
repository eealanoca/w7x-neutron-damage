import moderngl as gl,numpy as np
from PIL import Image
from pathlib import Path
from math import sin,cos,pi,radians
W,H=1060,650
ctx=gl.create_standalone_context(backend='egl')
print(ctx.info['GL_RENDERER'],flush=True)
fbo=ctx.framebuffer([ctx.texture((W,H),4)],ctx.depth_renderbuffer((W,H)));fbo.use()
ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
def txt(f):return Path('film/'+f).read_text()
bgp=ctx.program(vertex_shader='''#version 330
out vec2 p;
void main(){vec2 u=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*u-1.,0.,1.);p=u;}''',fragment_shader='''#version 330
in vec2 p;
uniform vec2 loc;
out vec4 outc;
void main(){
 vec2 q=(p-loc)*vec2(1.7,1.);
 float e=exp(-dot(q,q)*4.7);
 float r=length(p-vec2(.43,.68));
 vec3 c=vec3(.052,.055,.059)+vec3(.052,.043,.034)*e+vec3(.012,.013,.014)*(1.-r);
 float h=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00583))));
 outc=vec4(c+(h-.5)*.008,1.);
}''')
bg=ctx.vertex_array(bgp,[])
sv='''#version 330
in vec4 pos;
in vec4 col;
out vec2 st;
out vec4 mat;
out float depth;
uniform vec2 res;
void main(){
vec2 s=vec2((gl_VertexID==1||gl_VertexID==3)?1.:-1.,gl_VertexID>=2?1.:-1.);
vec2 q=pos.xy+pos.w*s;
gl_Position=vec4(vec2(2.,-2.)*(q/res-.5),-pos.z/1800.,1.);
st=s*vec2(1,-1);
mat=col;
depth=pos.w/3600.;
}'''
mat=ctx.program(vertex_shader=sv,fragment_shader=txt('atoms.glsl'));mat['res']=(W,H)
buf=ctx.buffer(reserve=65536*32,dynamic=True)
balls=ctx.vertex_array(mat,[(buf,'4f 4f /i','pos','col')])
def spheres(loc,radius,colors,glow=0):
    a=np.empty((len(loc),8),np.float32)
    a[:,:3]=loc;a[:,3]=radius;a[:,4:7]=colors;a[:,7]=glow
    a=a[(a[:,3]>.48)&(np.abs(a[:,2])<1750)]
    if len(a):
        buf.write(a.tobytes());balls.render(mode=gl.TRIANGLE_STRIP,vertices=4,instances=len(a))
def norm(x):return np.asarray(x)/np.linalg.norm(x)
def begin(t,x=1000):
    fbo.use()
    ctx.disable(gl.DEPTH_TEST | gl.BLEND);fbo.clear(0,0,0,1,depth=1)
    bgp['loc']=(x/W,.50);bg.render(vertices=3)
    ctx.enable(gl.DEPTH_TEST | gl.BLEND)
def pic():return Image.frombytes('RGB',(W,H),fbo.read(components=3,alignment=1),'raw','RGB',0,-1)
def camera(az=-70,el=34,focus=(0,0,0),scale=70,center=(995,483),dist=38,up=(0,0,1)):
    if np.isscalar(az):
        a=radians(az);e=radians(el);z=np.array([cos(a)*cos(e),sin(a)*cos(e),sin(e)])
    else:z=norm(az)
    x=norm(np.cross(up,z));y=np.cross(z,x)
    m=np.array([x,y,z])
    def proj(points):
        v=(np.asarray(points)-focus)@m.T
        v[...,:2]=v[...,:2]*scale*[1.,-1.]/np.maximum(.04,1.-v[...,2:3]/dist)+center
        v[...,2]*=scale
        return v
    return proj