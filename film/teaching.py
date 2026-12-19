"""Two synchronous views of saved LAMMPS coordinates and nearest-site counts."""
import layout as P
from layout import *
import particles as G
from lattice import blend,stone,gold
from itertools import product
from scipy.spatial import HalfspaceIntersection

normals=np.vstack([np.eye(3),-np.eye(3),list(product([-.5,.5],repeat=3))])*3.1652
vertices=HalfspaceIntersection(np.c_[normals,-.5*np.sum(normals**2,axis=1)],np.zeros(3)).intersections
edges=np.array([(i,h)for i in range(len(vertices)) for h in range(i) if np.linalg.norm(vertices[i]-vertices[h])<1.14])

@cache(2)
def setup(birth):
    z=dict(np.load('data/dense/'+('birth' if birth else 'return')+'.npz'))
    atom=int(z['pka' if birth else 'target'])
    partner=np.flatnonzero(z['id']==(33013 if birth else 33798))[0]
    z['pair']=z['xyz'][:,[atom,partner]]
    a,b=z['sites']
    x=G.norm(b-a)
    y=z['pair'][34 if birth else 250,0]-(a+b)/2
    y=G.norm(y-x*np.dot(x,y))
    return z,x,y,atom,partner

def local3d(z,x,y,atom,partner,h,f):
    c=z['sites'].mean(0)
    eye=G.norm(np.cross(x,y)+.53*x*sin(4*f-1.8)+.34*y)
    pr=G.camera(eye,0,c,142,(530,316),26,y)
    cloud=blend(z['xyz'],h);pts=pr(cloud)
    radius=np.linalg.norm(cloud-c,axis=1)
    a=np.clip((6.3-radius)/2.5,0,1)*np.clip((295-pts[:,2])/230,0,1)
    a[[atom,partner]]=0
    G.spheres(pts,35*a,stone*.54)
    for p,col in [(atom,gold),(partner,stone)]:
        G.spheres(pts[[p]],46,col,.19)
    P.im.paste(G.pic().resize((660,405),Image.Resampling.BILINEAR),(90,486))
    for s in z['sites']:
        projected=pr(s+vertices)
        pos=projected[:,:2]*[660/1060,405/650]+[90,486]
        for i,t in edges:
            if projected[i,2]+projected[t,2] > 18:
                ln([pos[i],pos[t]],'#848386',1.25)
    tx(92,910,'3D     /     Wigner–Seitz cells',24,'m',silver)

def planar(k,j,u):
    birth=k==16
    z,x,y,atom,partner=setup(birth)
    steps=[0,20,47,72] if birth else [128,225,277,352]
    h=interp(u,steps[j],steps[j+1]);i=round(h)
    t=z['t'][i]*1000
    f=(j+u)/3
    local3d(z,x,y,atom,partner,h,f)
    if birth:
        items=[(r'$s(i)=\arg\min_j|\mathbf{r}_i-\mathbf{R}_j|','Each atom is assigned to its nearest lattice site in three dimensions.'),
               (r'$N_V=\sum_s\mathbf{1}_{n_s=0}','The primary atom leaves A. Its neighbour still occupies B when the recoil enters.'),
               (r'$N_{\mathrm{SIA}}=\sum_s\max(n_s-1,0)','Two W atoms in one cell contribute one self-interstitial atom (SIA).')]
    else:
        items=[('One SIA in cell A','Two W atoms share cell A. The adjacent cell B is vacant.'),
               ('Vacancy–SIA recombination','Atom 33,014 moves from A to B. Each cell then contains one W atom.'),
               ('Timing of the crossing','Four-step output brackets the event in 3.343 fs. Saving each step narrows it to 0.836 fs.')]
    info(92,308,*items[j],44,665)
    mid=np.array([1324.,610.]);scale=116 if birth else 138
    center=z['sites'].mean(axis=0)
    basis=scale*np.array([x,-y]).T
    def pr(q):return (q-center)@basis+mid
    tx(826,292,'2D    /    LAMMPS     ·     '+('first displacement' if birth else 'local recombination'),29,'m',white)
    tx(1825,292,fmt(t,3)+' fs',29,'u',white,'r')
    ln([(820,333),(1829,333)],sep)
    A,B=z['co'][i]
    for n,(left,right,num) in enumerate([(821,1322,A),(1326,1829,B)]):
        base=color=['#201c18','#151618','#151f1e'][num]
        accent=[ivory,silver,sage][num]
        rect(left,344,right,764,base)
        tx((left+right)*.5,387,('A' if n==0 else 'B')+'     /     '+['vacancy (V)','one atom','two atoms  ·  one SIA'][num],30,'m',accent,'c')
        a,b=pr(z['sites'][n])
        dot(a,b,46,None,accent,2)
        ln([(a-12,b),(a+12,b)],accent,2);ln([(a,b-12),(a,b+12)],accent,2)
        if num==0:dot(a,b,54,None,accent,2)
    for row in range(348,754,18):ln([(1324,row),(1324,row+8)],white,2)
    paths=pr(z['pair'][steps[0]:i+1])
    for n,c in [(0,ivory),(1,silver)]:
        if len(paths)>1:ln(paths[:,n],c,4)
        a,b=pr(blend(z['pair'],h)[n])
        dot(a,b,23,c,ink,3)
        dot(a,b,9,ink)
        if n==0:dot(a,b,32,None,ivory,2)
    dot(846,808,10,ivory)
    tx(872,808,'W  '+format(int(z['id'][atom]),','),26,'m')
    dot(1085,808,10,silver);tx(1111,808,'W  '+format(int(z['id'][partner]),','),26,'m')
    tx(1818,808,'Self-interstitial atom (SIA)     '+str(sum(max(int(n)-1,0) for n in (A,B))),26,'m',sage,'r')
    ln([(820,853),(1829,853)],sep)
    tx(825,900,'Boundary crossing',26,'m',silver)
    tx(1824,900,('3.942 – 4.063 fs' if birth else '294.635 – 295.472 fs'),29,'u',white,'r')
    footer(k,'The dashed line marks the perpendicular bisector. The SIA count covers these two cells. Site assignment uses 3D distances.')
