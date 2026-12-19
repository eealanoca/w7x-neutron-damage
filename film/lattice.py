import layout as P
from layout import *
import particles as G
from itertools import product
from scipy.spatial import HalfspaceIntersection
R=Path('data')
energies=read(R/"recoil_energies.json")
M=[dict(np.load(R/f'md{i}.npz')) for i in range(1,5)]
for m in M:m['xyz']=m['xyz'].astype('f4')/500
z=dict(np.load(R/'zoom.npz'));actor=int(z['target']);jump=int(z['j'][0])
stone=np.array([.62,.639,.65]);gold=np.array([1.,.606,.283]);rust_red=np.array([.78,.395,.214]);temp=np.array([.67,.74,.75])
a=3.1652
nn=np.vstack([np.eye(3),-np.eye(3),list(product([-.5,.5],repeat=3))])*a
vertices=HalfspaceIntersection(np.c_[nn,-.5*(nn*nn).sum(axis=1)],np.zeros(3)).intersections
edges=[(i,l)for i in range(len(vertices)) for l in range(i) if np.linalg.norm(vertices[i]-vertices[l])<1.14]
XT,YT=790,254
def blend(T,x):
    i=int(x);return (i+1-x)*T[i]+(x-i)*T[min(i+1,len(T)-1)]
def point(q):return q[:2]+[XT,YT]
def finish():P.im.paste(G.pic(),(XT,YT))
def dots(p,r,c,e=0):G.spheres(p,r,c,e)
def cam(az,el,focus,scale,dist=190,up=(0,0,1)):return G.camera(az,el,focus,scale,(530,320),dist,up)
def simu(k,j,u,idx,phase=0):
    m=M[phase];i=int(round(idx));v=m['xyz'];q=blend(v,idx);pos=m['id']==m['pka'];atom=np.argmax(pos)
    pka=q[atom]
    if k==15:
        ds=(j+u)/3
        ctr=interp(ss((ds-.18)/.72),pka,np.array([3.,6.,2.]))
        scale=59-43*ss(ds*1.1)
        proj=cam(-33+ds*38,21-12*ds,ctr,scale,145)
    else:
        ds=(j+u)/3
        proj=cam(-58+ds*66,18+sin(ds*6)*9,[3.5,6,0],9.1,182)
        scale=9.1
    r=proj(q)
    en=blend(m['energy'],idx).astype('f4')
    active=(en>1)
    dist=np.linalg.norm(q-pka,axis=1)
    zscale=np.clip((r[:,2]/scale+25)/45,0,1)
    mask=((r[:,2]<3.3*scale)|(dist>16)|(active)) if k==15 else np.ones(len(q),bool)
    ed=np.clip(np.log10(1+en)*.84,0,1)
    base=(.25+.39*zscale[:,None])*stone
    if k!=15:base*=.85
    rad=scale*(.145+.17*zscale+.39*ed)
    color=base*(1-ed[:,None])+ed[:,None]*gold
    color[atom]=gold;rad[atom]=scale*.81
    if k==15:r[atom,2]+=800;mask[atom]=True
    dots(r[mask],rad[mask],color[mask],ed[mask]*.36)
    finish()
    rect(813,267,1822,324,'#151617');rect(820,819,1823,895,'#151617')
    if k!=15:
        for row,c,method in [('vac',ivory,0),('inter',sage,1)]:
            for pt in proj(m[row][i,:int(m['ws'][i])]):
                x,y=point(pt)
                if XT+5<x<1845 and YT+8<y<893:
                    if method:diamond(x,y,9,c)
                    else:dot(x,y,8,ink,c,3)
        dot(889,298,8,ink,ivory,3);tx(912,297,'Vacancy',25,'m')
        diamond(1121,298,9,sage);tx(1146,297,'Excess occupancy',25,'m')
    else:
        x,y=point(r[atom]);dot(x,y,scale*.96,None,ivory,2)
        tx(833,294,'PKA    /    ID 32 957',25,'m')
    tx(1814,297,fmt(float(m['t'][i]),5)+' ps',28,'u',white,'r')
    if k!=15:tx(1814,857,('1 pair' if int(m['ws'][i])==1 else str(int(m['ws'][i]))+' pairs'),33,'m',white,'r')
    else:tx(1814,855,fmt(float(m['energy'][i,atom]),2)+' eV',30,'u',white,'r')
    ln([(842,847),(842+scale*10,847)],white,3);tx(841,873,'1 nm',21,'m')
def crystal(k,j,u):
    start();top(k)
    f=(j+u)/3
    G.begin(0,551)
    if k==13:
        q=np.array(list(product([-.5,.5],repeat=3))+[(0,0,0)])*a
        proj=cam(-39+29*f,20+8*sin(f*5),[0,0,0],99-34*ss(f),41)
        r=proj(q)
        if j:
            pts=M[0]['xyz'][0]-.5*a
            pts=pts[(np.linalg.norm(pts,axis=1)<9)&(np.min(np.linalg.norm(pts[:,None]-q,axis=2),axis=1)>.7)]
            pp=proj(pts);pp=pp[pp[:,2]<185];dots(pp,15*ss(j-1+u),stone*.56)
        r[:,2]+=411
        dots(r,37,np.vstack([np.tile(stone,(8,1)),gold]),.1);finish()
        for i in range(8):
            for l in range(i):
                if np.count_nonzero(q[i]-q[l])!=1:continue
                A,B=point(r[i]),point(r[l]);delta=G.norm(A-B)*37
                if np.linalg.norm(A-B)>74:ln([A-delta,B+delta],silver)
        side(j,[(r'$8\times\frac{1}{8}+1=2','Atoms per conventional cell. Lattice parameter a = 0.31652 nm.'),(r'$N=2\,(28)^3=43\,904','Periodic cube with side length 28a = 8.863 nm.'),('Initial recoil velocity','Geant4 direction and the mean atomic mass of natural tungsten, 183.84 u.')],92,636)
    if k in (14,19):
        idx=(155*ss((j+u)/3)) if k==14 else interp(ss(u),[80,155,100][j],[155,155,155][j])
        if k==14:simu(15,j,u,idx)
        else:simu(19,j,u,idx)
        if k==14:
            side(j,[(r'$U=\sum_i F(\rho_i)+\frac{1}{2}\sum_{i\ne j}\phi(r_{ij})','F denotes the embedding energy. The pair interaction is represented by φ.'),(r'$m_i\ddot{\mathbf{r}}_i=-\nabla_i U','Adaptive time step up to 2 fs. Estimated displacement capped at 2.5 pm per step.'),('Langevin thermostat','A thermostatted outer shell surrounds the freely evolving core.')],92,645)
        else:
            side(j,[(r'$3/31\simeq 0.097','Residual count divided by the peak occupancy defect count in this cascade.'),('Thermal control at 300 K','Zero pairs at the end of a separate run without the recoil impulse.'),('Migration and clustering','Longer time scales and a kinetic model are needed to predict defect retention.')],92,644)
    if k==15:
        simu(k,j,u,interp(u,[0,31,74][j],[31,74,100][j]))
        side(j,[('Primary knock-on atom','The camera follows atom 32,957, initialized with 1,682 eV of kinetic energy.'),('Secondary recoils','Warm colours identify the primary recoil and energetic neighbours.'),('Replacement sequences','Travel distance alone cannot determine whether a vacancy was created.')],92,639)
    if k==16:
        a1=nn[-1];A=-a1/2;B=a1/2
        t=ss((f-.3)*3)
        eye=G.norm([.75,-.69,.10*sin(f*pi)])
        pr=cam(eye,0,[0,0,0],113,60,np.cross(eye,a1))
        xx=pr(np.array([A-.49*G.norm(a1)*t,interp(t,B,A+.49*G.norm(a1))]))
        dots(xx,[38,39],[stone,gold],.16);finish()
        for i,v in enumerate([A,B]):
            ps=pr(vertices+v)
            for a0,b0 in edges:
                c=silver if ps[a0,2]+ps[b0,2]>0 else sep
                ln([point(ps[a0]),point(ps[b0])],c,3 if c==silver else 2)
            tx(1320+(i-.5)*313,819,('A    ','B    ')[i]+str(([2,0] if t>np.linalg.norm(a1)/2/(np.linalg.norm(a1)-.49) else [1,1])[i]),34,'m',white,'c')
        side(j,[(r'$s(i)=\arg\min_j|\mathbf{r}_i-\mathbf{R}_j|','Each reference site R has a region consisting of all points closest to that site.'),(r'$N_V=\sum_s\mathbf{1}_{n_s=0}','An empty cell contributes one vacancy. The integer n is the site occupancy.'),(r'$N_I=\sum_s\max(n_s-1,0)','Equal numbers of atoms and sites imply equal vacancy and excess counts.')],92,638)
    if k==17:
        idx=interp(ss(u),[0,65,80][j],[65,80,155][j]);simu(k,j,u,idx)
        tx(92,335,['Frenkel pairs','Peak at 0.18493 ps','Recovery to 10.392 ps'][j],48,'s',limit=620)
        f1=drawline(159,511,539,233,[0,3],[0,36],[0,1,2,3],[0,10,20,30],'Time  /  ps  ·  logarithmic scale','Pairs in the entire cell',['0.01','0.1','1','10'])
        md=M[0];i=round(idx)
        path(f1,np.maximum(np.log10(np.maximum(md['t'],.01)*100),0),md['ws'],(i+1)/len(md['t']),cu)
    if k==18:
        idx=interp(u,[307,332,342][j],[332,342,366][j]);i=round(idx)
        q=blend(z['xyz'],idx);A,B=z['sites'];mid=(A+B)/2
        eye=G.norm([-.345,-.45,-.795]);pr=cam(eye,0,mid,130,41,np.cross(eye,B-A))
        xyz=pr(q);r=np.linalg.norm(q-mid,axis=1)
        take=(r<7.6)&(xyz[:,2]<111);take[actor]=True
        t=np.clip(1-r/7,0,1);c=stone*(.32+.5*t[:,None]);rad=26+34*t;rad[actor]=48;c[actor]=gold;xyz[actor,2]+=566
        dots(xyz[take],rad[take],c[take],.07);finish()
        dot(*point(xyz[actor]),52,None,ivory,2)
        for h,pt in enumerate(pr(z['sites'])):
            x,y=point(pt);num=z['co'][i,h];dot(x,y,147,None,white if num==1 else (sage,ivory)[h],3)
            tx(x,365,'AB'[h]+'    '+str(int(num)),33,'m',white,'c')
        tx(1340,843,fmt(z['t'][i],6)+' ps',33,'u',white,'c')
        side(j,[('Neighbouring site occupancy','Coordinates recorded every four integration steps during the replay.'),('A   (2)            B   (0)' if i<=jump else 'A   (1)            B   (1)','The highlighted atom switches sites between 0.292971 and 0.296314 ps.'),('Δt = 3.343 fs','One vacancy and one excess atom disappear from the occupancy count.')],92,638)
    if k==24:
        a1=[0,1,3,4];t=interp(u,a1[j],a1[j+1]);l=min(int(t),3)
        idx=(len(M[l]['t'])-1)*min(1,(t-l)*1.04)
        simu(k,j,u,idx,l)
        tx(92,327,'Cascade '+str(l+1)+' of 4',49,'m')
        for h,txt in enumerate(['PKA / keV','Peak','Residual']):tx([93,396,602][h],456,txt,28,'m',silver)
        for i,m in enumerate(M):
            color=white if l==i else muted
            for h,txt in enumerate([fmt(energies[i]/1000,3),str(int(m['ws'].max())),str(m['ws'][-1])]):
                tx([93,396,602][h],538+i*87,txt,36,'u',color)
            if i==l:ln([(93,577+i*87),(688,577+i*87)],cu,3)
    footer(k,{13:'Ideal unit cell with neighbours from the thermally equilibrated tungsten crystal.',14:'MNB embedded-atom potential. Amber indicates kinetic energy. The ring tracks the primary recoil.',15:'LAMMPS positions interpolated for display. Scale at the focal plane. Time and energy refer to the nearest saved state.',16:'Adjacent Wigner–Seitz cells in a BCC lattice. Labels give the occupancy of each site.',17:'Projected defect markers. Playback speed varies. The first 10 fs share the left edge of the graph.',18:'Circles show projected site locations. Occupancies are determined in three dimensions.',19:'LAMMPS · The animation shows the irradiated cell. The thermal control is a separate calculation.',24:'Forced overlap. Each impulse starts from the previous configuration. Time is reset at each impact.'}[k])
def transfer(t,exact=None):

    G.begin(0,530)
    m=M[0];h=ss((t-.14)/.86)*74 if exact is None else exact;ix=round(h)
    xyz=blend(m['xyz'],h)
    j=np.where(m['id']==m['pka'])[0][0]
    scale=73-52*ss(t)
    pr=cam(-20+17*t,17-7*t,xyz[j],scale,183)
    r=pr(xyz)
    en=blend(m['energy'],h).astype('f4')
    e=np.clip(np.log10(1+en)*.84,0,1)
    active=(r[:,2]<scale*1.2)|(e>.28);active[j]=True
    col=stone[None,:]*(.23+.44*np.clip((r[:,2,None]/scale+17)/20,0,1))*(1-e[:,None])+e[:,None]*gold
    col[j]=gold;rad=scale*(.29+.50*e);rad[j]=.72*scale;r[j,2]+=750
    dots(r[active],rad[active],col[active],e[active]*.25)
    a=G.pic().resize((1920,1178),Image.Resampling.BILINEAR).crop((0,40,1920,1120))
    start(Image.composite(a,Image.new('RGB',(W,H),ink),shade))
    top(8,'LAMMPS · Tungsten atom 32,957 at 300 K',True)
    tx(90,180,'Ballistic phase of the displacement cascade',53,'m')
    rect(67,273,511,424,ink)
    tx(93,318,fmt(1000*m['t'][ix],2)+' fs',49,'u')
    tx(93,390,('1 pair' if int(m['ws'][ix])==1 else str(int(m['ws'][ix]))+' pairs')+' · Frenkel defects',30,'m')
    footer(8,'Atomic scale. The primary atom receives the damage energy and recoil direction. The trajectory follows atom 32,957.')
    return P.im
