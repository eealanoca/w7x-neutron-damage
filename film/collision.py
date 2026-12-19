"""Replay of Geant4 event 67335 in the plane of the two outgoing momenta."""
from layout import *
import layout as P
import particles as G
from lattice import simu,finish
event=read('data/collision.json')
vertex=np.array(event['vertex_mm'])
outgoing=np.array(event['exit_mm'])-vertex
theta=math.atan2(np.linalg.norm(outgoing[:2]),outgoing[2])
phi=math.acos(event['recoil_direction'][2])
beam=np.array([cos(theta),sin(theta)])
recoil=np.array([cos(phi),-sin(phi)])
centre=np.array([481.,340.])
silver_w=np.array([.43,.46,.49])
col=np.array([.98,.64,.35])
def animate(j,u):
    G.begin(0,550)
    if j==2:
        simu(15,0,u,u*83)
        side(2,[('Recoil direction in W','Normal component 0.0803. Most of the initial recoil momentum is parallel to the surface.'),('From Geant4 to LAMMPS','One recoil initializes a 300 K periodic crystal after energy partition.'),('Secondary displacements','The ring follows atom 32,957. Other energetic atoms turn amber.')],92,648)
        footer(11,'LAMMPS · The displayed positions interpolate saved states. Energy and time refer to the nearest record. The clock resets at the impulse.')
        return
    C=centre;pts=[];colours=[];rs=[]
    def sphere(p,r,c,z=0,w=0):
        pts.append([*p,z]);rs.append(r);colours.append([*c,w])
    # A cutaway to locate the collision. The lattice spacing is symbolic.
    for level in (0,1,2):
        for ix in range(-5,6):
            for iy in range(-3,4):
                a=np.array([ix+.51*(level%2),iy+.48*(level%2)])
                offset=np.array([sin((j+u)*2+level)*9,cos((j+u)*2+ix)*4])
                p=C+(112-8*level)*a+offset+np.array([9*level,3*level])
                if np.linalg.norm(p-C)<80 or p[0]<55 or p[0]>1012:continue
                if abs(p[1]-340)<85 and level<2:continue
                if np.linalg.norm(p-C)<260 and level==0:continue
                sphere(p,27-level*4,silver_w*(.88-level*.28),-90*level-75)
    progress=0 if j==0 else u
    n=C+np.array([-433*(1-u),0]) if j==0 else C+beam*progress*480
    atom=C+recoil*progress*233
    sphere(atom,43,col if j else [.83,.68,.52],200,.13)
    sphere(n,13,[.96,.98,1],380,.64)
    a=np.array(pts);c=np.array(colours)
    G.spheres(a,rs,c[:,:3],c[:,3]);finish()
    origin=np.array([790,254])
    A=C+origin
    target=n+origin;w=atom+origin
    ln([(837,A[1]),A if j else target],ivory,3)
    if j:
        for b,c1 in [(w,cu),(target,white)]:
            ln([A,b],c1,4)
        dot(*A,6,white)
        P.d.arc((A[0]-103,A[1]-103,A[0]+103,A[1]+103),start=-math.degrees(phi),end=0,fill=cu,width=3)
        for n0 in range(28):ln([A+[16*n0,0],A+[16*n0+7,0]],silver,2)
        tx(1402,478,'85.4°',32,'m',ivory)
        rect(1212,737,1788,797,"#111214")
        tx(1757,767,'n     14.0980 MeV     /     9.16°',31,'m',white,'r')
        rect(1349,297,1556,356,"#111214")
        tx(1361,329,'¹⁸³W recoil',33,'m',ivory)
        pulse=ss(1-u*7)
        if pulse:dot(*A,10+95*(1-pulse),None,ivory,max(1,round(6*pulse)))
    else:
        rect(824,437,1070,495,"#111214")
        tx(848,469,'n    14.1 MeV',32,'m')
        tx(1330,517,'¹⁸³W',38,'m',ivory)
        rect(818,766,1812,892,"#111214")
        tx(839,805,'z = '+fmt(u*vertex[2],6)+' mm',34,'u')
        tx(1780,805,fmt(u*19.251731,3)+' ps',34,'u',white,'r')
        ln([(841,862),(1779,862)],sep,3);ln([(841,862),(841+938*u,862)],white,5)
    dot(*target,19,None,white,2);dot(*w,49,None,ivory,2)
    side(j,[('First elastic collision','Impact at 0.988794 mm along the surface normal. The clock starts at entry.'),('1,997.51 eV recoil','The neutron and the tungsten recoil carry opposite transverse momenta.')],92,636)
    if j:eq(93,791,r'\mathbf{p}_n=\mathbf{p}_{n\prime}+\mathbf{p}_{\mathrm{W}}',47,629)
    footer(11,'Geant4 · Scattering plane of event 67,335. Angles from the recorded tracks. Path lengths, particle sizes and playback speeds rescaled independently.')
