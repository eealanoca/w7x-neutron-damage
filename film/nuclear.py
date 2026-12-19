"""Schematic nucleons and a moving flight camera. The kinematics and MD are separate."""
from layout import *
import layout as P
import particles as G
import moderngl as gl
from pixels import dissolve
from itertools import product
ctx=G.ctx
vertex='''#version 330
out vec2 uv;
void main(){
 vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 uv=p;gl_Position=vec4(2.*p-1.,0.,1.);
}'''
# Optical guide, independent of particle size, reaction rate or temperature.
program=ctx.program(vertex_shader=vertex,fragment_shader='''#version 330
in vec2 uv;
out vec4 outc;
uniform float t,flash,edge,wall;
uniform vec2 light;
void main(){
 vec2 p=(uv-.5)*vec2(1.63077,1.);
 vec3 b=vec3(.063,.067,.075),c=b;
 float x=p.x+.28*t, h=p.y-.13*sin(2.2*x)+.055*sin(5.*p.x+t);
 float u=abs(h-.03);
 vec3 warm=vec3(.72,.372,.208), cold=vec3(.265,.52,.638);
 float a=0.,l=0.;
 for(int i=0;i<8;i++){
  float fi=float(i);
  float w=h+.3*sin(2.42*x+t*.45+fi*.84)+.04*cos(8.*x-fi+t);
  float e=abs(w+.019*sin(11.*x+fi*7.+t));
  a+=.004/(e+.023);
  l+=.00022/(e+.002);
 }
 vec3 mist=(a*.52+l)*mix(cold,warm,.53+.43*sin(x*4.-1.));
 c+=mist*(1.-edge*.91);
 float d=length((uv-light)*vec2(1.63077,1.));
 c+=vec3(.09,.078,.052)*exp(-6.*d);
 c+=flash*(vec3(.84,.695,.45)*exp(-4.5*length(p))+vec3(.95,.92,.8)*exp(-abs(p.y)*94.-abs(p.x)*3.));
 if(p.x>wall){
   vec2 w=vec2(p.x-wall,p.y);
   float line=abs(fract(w.y*4.+w.x*.33)-.5);
   float steel=.22+.053*cos(18.*w.x)+.127*exp(-10.*w.x)+.08*sin(10.*w.y);
   c=vec3(.85,.873,.894)*steel*(.3+.7*smoothstep(.002,.023,line));
 }
 float v=1.-smoothstep(.26,.505,abs(p.y));
 v*=1.-smoothstep(.64,.814,abs(p.x));
 float g=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00583))));
 outc=vec4(mix(b,c,v)+.007*(g-.5),1.);
}''')
field=ctx.vertex_array(program,[])
def glow(t,light=(530,325),flash=0,edge=0,wall=2):
    G.begin(0,530)
    ctx.disable(gl.DEPTH_TEST|gl.BLEND)
    for a,v in dict(t=t,light=(light[0]/1060,1-light[1]/650),flash=flash,edge=edge,wall=wall).items():
        program[a].value=v
    field.render(vertices=3)
    ctx.enable(gl.DEPTH_TEST | gl.BLEND)

def rotation(y,z):
    return np.array([[cos(y),0,sin(y)],[0,1,0],[-sin(y),0,cos(y)]])@np.array([[cos(z),-sin(z),0],[sin(z),cos(z),0],[0,0,1]])
proton=[.97,.525,.284]
neutron=[.785,.853,.889]
def nuclei(u):
    # Relative distances are scaled. Equal incoming momenta, negligible initial KE.
    pre=min(1.,u/.415);post=max(0.,(u-.415)/.585)
    R=rotation(.21*sin(u*pi*2),.135)
    axis=R[:,0]
    step=ss((u-.362)/.081)
    a=5.32*(1-pre)+.65
    left=np.array([[0,-.46,0],[0,.46,0]])@rotation(.8*u,2.9*u-.4).T-.60*a*axis
    right=np.array([[0,.528,0],[.458,-.264,0],[-.458,-.264,0]])@rotation(1.1-2.7*u,-2.4*u).T+.40*a*axis
    tetra=np.array([[-1,-1,1],[1,1,1],[1,-1,-1],[-1,1,-1]])*.315
    out=np.vstack([tetra@rotation(.85+post*2.56,post*1.34).T-(.245+.625*post)*axis,(.98+2.50*post)*axis])
    xyz=interp(step,np.vstack([left,right]),out)
    def project(points):
        v=points*114
        v[:,:2]*=np.array([1,-1])/(1.-points[:,2:]/13.)
        v[:,:2]+=[530,325]
        return v
    q=project(xyz); flash=math.exp(-((u-.41)/.039)**2)
    glow(.9*u,q[-1],flash,0)
    G.spheres(q,(51-12*post)/(1-xyz[:,2]/13),[proton,neutron,proton,neutron,neutron],[.08+flash]*4+[.12+flash+.24*step])
    return G.pic(),q

def reaction(u,offset,annotate=True):
    pic,q=nuclei(u)
    P.im.paste(pic,tuple(offset))
    x,y=offset
    if u<.375:
        for ix,txt,c in [(0,'²H    Deuterium',ivory),(1,'³H    Tritium',ivory)]:
            p=q[:2] if ix==0 else q[2:]
            a,b=p[:,:2].mean(0)+offset
            xx=x+[245,811][ix]
            ln([(xx,y+142),(a,b-99)],c,2)
            tx(xx,y+105,txt,30,'m',white,'c')
    elif u>.452:
        for pts,X,txt,c in [(q[:4],257,'⁴He    ·    3.5 MeV',ivory),(q[4:],805,'n    ·    14.1 MeV',white)]:
            px,py=pts[:,:2].mean(0)
            ln([(x+X,y+136),(x+px,y+py-(100 if len(pts)>1 else 60))],c,2)
            tx(x+X,y+96,txt,30,'m',white,'c')
    if annotate:
        for xx,l,c in [(353,'Proton',cu),(566,'Neutron',silver)]:
            dot(x+xx,y+501,10,c);tx(x+xx+24,y+501,l,25,'m',text)
def fusion(j,u):
    start();top(7)
    if j==0:
        reaction(u,(430,216))
        tx(87,184,titles[7],59,'m',white,limit=1728)
        eq(960,842,r'{}^2\mathrm{H}+{}^3\mathrm{H}\longrightarrow{}^4\mathrm{He}+n+17.6\ \mathrm{MeV}',57,1420,'c')
    elif j==1:
        y=491
        for sign,label,c in [(-1,'α',ivory),(1,'n',white)]:
            end=960+sign*(92+446*u)
            ln([(960,y),(end,y)],c,6)
            ln([(end-sign*25,y-15),(end,y),(end-sign*25,y+15)],c,5)
            dot(end+sign*65,y,38 if sign<0 else 21,c)
            tx(end+sign*65,y-86,label,42,'m',c,'c')
        dot(960,y,9,white,ink)
        tx(960,321,'Equal and opposite momenta',36,'m',text,'c')
        eq(960,668,r'\mathbf{p}_{\alpha}=-\mathbf{p}_n,\qquad E_k=\frac{p^2}{2m}',53,1425,'c')
        eq(960,824,r'Q=(m_D+m_T-m_\alpha-m_n)c^2',56,1250,'c')
    else:
        reaction(.455+.545*u,(430,216),False)
        tx(87,184,titles[7],59,'m',white,limit=1728)
        left=398;right=1522;mid=left+(right-left)*3.5/17.6
        ln([(left,683),(right,683)],sep,15)
        ln([(mid-3,683),(interp(ss(u*1.56),mid-3,left),683)],cu,15)
        ln([(mid+3,683),(interp(ss(u*1.56),mid+3,right),683)],white,15)
        tx(left-22,683,'α    19.9 %',30,'m',ivory,'r');tx(right+22,683,'n    80.1 %',30,'m')
        eq(960,829,r'E_n\simeq Q\,\frac{m_{\alpha}}{m_{\alpha}+m_n}\simeq14.1\ \mathrm{MeV}',53,1372,'c')
    footer(7,('Schematic nuclear reaction. Nucleon positions, particle sizes and time scales are illustrative.','Arrows represent momentum. Kinetic energies use the nonrelativistic two-body approximation.','Negligible incident kinetic energy. Percentages use the rounded product energies.')[j])

@cache(1)
def surround():
    # BCC context rotated into the scattering plane. Space between symbols is schematic.
    from lattice import M
    from collision import event
    n=np.array([0.,0.,1.]);b=np.array(event['recoil_direction']);b=G.norm(b-n*(n@b))
    q=M[0]['xyz'][0]@np.stack([n,b,np.cross(n,b)],axis=1)
    return q[(np.linalg.norm(q,axis=1)<20)&(np.linalg.norm(q,axis=1)>2.2)]

def impact(t,origin,opening=False):
    from collision import theta,phi
    from lattice import stone,gold
    outgoing=max(0.,(t-.64)/.36)
    pr=G.camera([-.42+.48*t,0.,1],0,[0,0,0],47,(530,334),49,(0,1,0))
    target=np.array([cos(phi),sin(phi),0])*outgoing*4.76
    n=([cos(theta)*9.15*outgoing,-sin(theta)*9.15*outgoing,0] if outgoing else [10.22*(t/.64-1),0,0])
    w,v,c=pr([target,n,[0,0,0]])
    glow(t,v,math.exp(-((t-.64)/.038)**2)*.95,.94)
    q=pr(surround())
    cut=np.minimum(np.clip((80-q[:,2])/230,0,1),np.clip((q[:,2]+654)/425,0,1))
    fac=np.clip((np.abs(q[:,1]-334)-32)/113,0,1)*cut
    G.spheres(q,(17+8*cut)*fac,stone*(.37+.48*cut[:,None]))
    G.spheres([w,v],[44,15],[gold if outgoing else stone,neutron],[.11,.62])
    P.im.paste(G.pic(),tuple(origin))
    C,N,T=[pt[:2]+origin for pt in [c,v,w]]
    ln([np.array([origin[0]+40,C[1]]),C if outgoing else N],silver,2)
    if outgoing:
        ln([C,N],white,3);ln([C,T],ivory,3);dot(*C,6,white)
    dot(*N,22,None,white,2);dot(*T,50,None,ivory,2)
    if opening:
        rect(origin[0]+88,origin[1]+522,origin[0]+979,origin[1]+598,ink)
        tx(origin[0]+533,origin[1]+563,'n   +   ¹⁸³W      ·      Elastic scattering      /      Geant4',31,'m',white,'c')
    else:
        rect(origin[0]+295,origin[1]+521,origin[0]+765,origin[1]+597,ink)
        tx(origin[0]+530,origin[1]+558,'¹⁸³W    /    Geant4 event 67,335',27,'m',white,'c')

def flight_view(s):
    # Moving local scale on the OpenMC vacuum path.
    f=s/479.20000016
    x=289+305*ss(f*.98);y=306+34*sin(4.5*f)
    px=9.2+2.8*sin(3.14*f)
    surface=x+(479.20000016-s)*px
    glow(3.4*f,(x,y),0,ss((f-.3)/.52),(surface-530)/650)
    G.spheres([[x,y,0]],32-9*ss(.9*f),neutron,.55)
    ox,oy=765,211
    P.im.paste(G.pic(),(ox,oy))
    x+=ox;y+=oy
    ln([(max(788,x-s*px),y),(x,y)],ivory,3)
    dot(x,y,46-9*ss(.9*f),None,white,2)
    tx(x,y-92,'n',34,'m',white,'c')
    m=oy+482
    ln([(805,m),(1780,m)],iron,2)
    for k in range(48):
        x1=x+(k*10.-s)*px
        if 807<=x1<=1779:
            ln([(x1,m),(x1,m+(20 if k%5 else 34))],white,2)
            if not k%5:tx(x1,m+68,str(k)+' cm',22,'u',text,'c')
    ln([(x,m-24),(x,m+10)],ivory,4)
    if surface<915:
        xx=surface+ox;ln([(xx,oy+125),(xx,oy+450)],white,3)
        tx(xx+21,oy+162,'W',35,'m')
    elif f>.80:
        tx(1790,oy+125,'Tungsten   →',27,'m',text,'r')

def intro(j,u):
    from device import mount
    if j==0:
        start()
        if u<=.535:reaction(u/.535,(841,194))
        else:impact((u-.535)/.465,np.array([841,194]),True)
        tx(1371,881,'Schematic D–T source   /   Selected collision in tungsten',25,'m',silver,'c')
    if j==1:
        from lattice import simu
        start();G.begin(0,551)
        simu(17,0,u,interp(ss(u),0,155))
        tx(1330,187,'LAMMPS     /     Tungsten at 300 K',30,'m',text,'c')
    if j==2:
        from instrument import view
        start(mount(view(0,2,u),1325,542,3))
    tx(90,112,'Radiation damage in fusion materials',29,'m',silver)
    tx(87,306,'Neutron displacement',68,'m',white,limit=714)
    tx(87,397,'damage in tungsten',68,'m',white,limit=714)
    tx(87,488,'at 14.1 MeV',68,'m',white,limit=714)
    ln([(92,594),(711,594)],sep)
    textblock(92,667,('Vertical baffle BM1v~Wendelstein 7-X · Campaign OP2.1','Frenkel pairs in W at 300 K~31 at peak disorder~3 after 10.392 ps','Hypothetical D–T source~Reference exposure calculation')[j],35,657,text)
    tx(92,975,'OpenMC     ·     Geant4     ·     LAMMPS',26,'m',silver)
