import layout as P
from layout import *
import particles as G
from itertools import product
from scipy.spatial import HalfspaceIntersection
R=Path('data')
energies=read(R/"recoil_energies.json")
M=[dict(np.load(R/f'md{i}.npz')) for i in range(1,5)]
for m in M:m['xyz']=m['xyz'].astype('f4')/500

stone=np.array([.62,.639,.65]);gold=np.array([1.,.606,.283]);rust_red=np.array([.78,.395,.214]);temp=np.array([.67,.74,.75])
a=3.1652
XT,YT=790,254
def blend(T,x):
    i=int(x);return (i+1-x)*T[i]+(x-i)*T[min(i+1,len(T)-1)]
@cache(4)
def dense(phase):
    d=dict(np.load(R/f'dense/focus{phase+1}.npz'))
    m=M[phase]
    _,cols,sel=np.intersect1d(m['id'],d['id'],return_indices=True)
    assert m['pka'] in d['id']
    for key in ['energy','xyz']:
        d[key]=np.ascontiguousarray(d[key][:,sel],dtype=np.float32)
    d['xyz']*=.001
    d['columns']=cols
    d['offsets']=np.arange(len(d['t']))
    return d

def positions(phase,idx):
    m=M[phase];d=dense(phase)
    h=np.interp(blend(m['step'],idx),d['step'],d['offsets'])
    q=blend(m['xyz'],idx)
    e=blend(m['energy'],idx).astype('f4')
    q[d['columns']]=blend(d['xyz'],h)
    e[d['columns']]=blend(d['energy'],h)
    return q,e

@cache(4)
def follow(phase):
    from scipy.ndimage import gaussian_filter1d
    m=M[phase]
    return gaussian_filter1d(m['xyz'][:,np.argmax(m['id']==m['pka'])],2.6,axis=0,mode='nearest')
def point(q):return q[:2]+[XT,YT]
def finish():P.im.paste(G.pic(),(XT,YT))
def dots(p,r,c,e=0):G.spheres(p,r,c,e)
def cam(az,el,focus,scale,dist=190,up=(0,0,1)):return G.camera(az,el,focus,scale,(530,320),dist,up)
def simu(k,j,u,idx,phase=0):
    m=M[phase];i=int(round(idx));q,en=positions(phase,idx);pos=m['id']==m['pka'];atom=np.argmax(pos)
    pka=q[atom]
    if k==15:
        ds=(j+u)/3
        ctr=interp(ss((ds-.18)/.72),blend(follow(phase),idx),np.array([3.,6.,2.]))
        scale=59-43*ss(ds*1.1)
        proj=cam(-33+ds*38,21-12*ds,ctr,scale,145)
    else:
        ds=(j+u)/3
        proj=cam(-58+ds*66,18+sin(ds*6)*9,[3.5,6,0],9.1,182)
        scale=9.1
    r=proj(q)
    active=(en>1)
    dist=np.linalg.norm(q-pka,axis=1)
    zscale=np.clip((r[:,2]/scale+25)/45,0,1)
    mask=np.ones(len(q),bool)
    ed=np.clip(np.log10(1+en)*.84,0,1)
    base=(.25+.39*zscale[:,None])*stone
    if k!=15:base*=.85
    rad=scale*(.145+.17*zscale+.39*ed)
    color=base*(1-ed[:,None])+ed[:,None]*gold
    color[atom]=gold;rad[atom]=scale*.81
    if k==15:
        fade=np.maximum.reduce([np.clip((5.-r[:,2]/scale)/3.,0,1),np.clip((dist-14)/4.,0,1),ed])
        rad*=fade;rad[atom]=scale*.81
        r[atom,2]+=800
    dots(r[mask],rad[mask],color[mask],ed[mask]*.36)
    finish()
    rect(813,267,1822,324,'#151617');rect(820,819,1823,895,'#151617')
    if k!=15:
        # These are projections of reference sites, not coordinates of specific atoms.
        # One site with n atoms contributes max(n - 1, 0) SIAs.
        multiple=[]
        for row,c,method in [('vac',ivory,0),('inter',sage,1)]:
            sites,counts=np.unique(m[row][i,:int(m['ws'][i])],axis=0,return_counts=True)
            for pt,count in zip(proj(sites),counts):
                x,y=point(pt)
                if XT+12<x<1838 and 336<y<807:
                    if method:
                        diamond(x,y,9,c)
                        if count>1:multiple.append((x,y,count))
                    else:dot(x,y,8,ink,c,3)
        for x,y,count in multiple:
            label_x=x+(38 if x<1770 else -38)
            rect(label_x-20,y-16,label_x+20,y+16,ink)
            tx(label_x,y,'×'+str(count),22,'m',white,'c')
        dot(852,298,8,ink,ivory,3);tx(875,297,'Vacancy (V)',25,'m')
        diamond(1098,298,9,sage);tx(1122,297,'Self-interstitial atom (SIA)',25,'m',limit=430)
    else:
        x,y=point(r[atom]);dot(x,y,scale*.96,None,ivory,2)
        tx(833,294,'PKA    /    ID 32 957',25,'m')
    tx(1814,297,fmt(float(m['t'][i]),5)+' ps',28,'u',white,'r')
    if k!=15:tx(1814,857,('1 Frenkel pair' if int(m['ws'][i])==1 else str(int(m['ws'][i]))+' Frenkel pairs'),33,'m',white,'r')
    else:tx(1814,855,fmt(float(m['energy'][i,atom]),2)+' eV',30,'u',white,'r')
    ln([(842,847),(842+scale*10,847)],white,3);tx(841,873,'1 nm',21,'m')
def crystal(k,j,u):
    start();top(k)
    f=(j+u)/3
    G.begin(0,551)
    if k in (16,18):
        from teaching import planar
        planar(k,j,u)
        return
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
        idx=(155*ss((j+u)/3)) if k==14 else interp(ss(u),[80,155,155][j],155)
        if k==14:simu(15,j,u,idx)
        else:simu(19,j,u,idx)
        if k==14:
            side(j,[(r'$U=\sum_i F(\rho_i)+\frac{1}{2}\sum_{i\ne j}\phi(r_{ij})','F denotes the embedding energy. The pair interaction is represented by φ.'),(r'$m_i\ddot{\mathbf{r}}_i=-\nabla_i U','Adaptive time step up to 2 fs. Estimated displacement capped at 2.5 pm per step.'),('Langevin thermostat','A thermostatted outer shell surrounds the freely evolving core.')],92,645)
        else:
            side(j,[(r'$3/31\simeq 0.097','Residual Frenkel pair count divided by the recorded peak in this cascade.'),('Thermal control at 300 K','Zero pairs at the end of a separate run without the recoil impulse.'),('Migration and clustering','Longer time scales and a kinetic model are needed to predict defect retention.')],92,644)
    if k==15:
        simu(k,j,u,interp(u,[0,31,74][j],[31,74,100][j]))
        side(j,[('Primary knock-on atom','The camera follows atom 32,957, initialized with 1,682 eV of kinetic energy.'),('Secondary recoils','Warm colours identify the primary recoil and energetic neighbours.'),('Replacement sequences','Travel distance alone cannot determine whether a vacancy was created.')],92,639)
    if k==17:
        idx=interp(ss(u),[0,65,80][j],[65,80,155][j]);simu(k,j,u,idx)
        tx(92,335,['Frenkel pairs','Peak at 0.18493 ps','Recovery to 10.392 ps'][j],48,'s',limit=620)
        f1=drawline(159,511,539,233,[0,3],[0,36],[0,1,2,3],[0,10,20,30],'Time  /  ps  ·  logarithmic scale','Pairs in the entire cell',['0.01','0.1','1','10'])
        md=M[0];i=round(idx)
        path(f1,np.maximum(np.log10(np.maximum(md['t'],.01)*100),0),md['ws'],(i+1)/len(md['t']),cu)
    if k==24:
        a1=[0,1,3,4];t=interp(u,a1[j],a1[j+1]);l=min(int(t),3)
        idx=(len(M[l]['t'])-1)*min(1,(t-l)*1.04)
        simu(k,j,u,idx,l)
        tx(92,327,'Cascade '+str(l+1)+' of 4',49,'m')
        for h,txt in enumerate(['Recoil / keV','Peak','Residual']):tx([93,396,602][h],456,txt,28,'m',silver)
        for i,m in enumerate(M):
            color=white if l==i else muted
            for h,txt in enumerate([fmt(energies[i]/1000,3),str(int(m['ws'].max())),str(m['ws'][-1])]):
                tx([93,396,602][h],538+i*87,txt,36,'u',color)
            if i==l:ln([(93,577+i*87),(688,577+i*87)],cu,3)
    footer(k,{13:'Ideal unit cell with neighbours from the thermally equilibrated tungsten crystal.',14:'MNB embedded-atom potential. Amber indicates kinetic energy. The ring tracks the primary recoil.',15:'LAMMPS positions interpolated for display. Scale at the focal plane. Time and energy refer to the nearest saved state.',16:'Adjacent Wigner–Seitz cells in a BCC lattice. Labels give the occupancy of each site.',17:'Diamonds mark reference cells. A ×2 label means two SIAs in one cell. The first 10 fs share the left edge of the graph.',18:'Circles show projected site locations. Occupancies are determined in three dimensions.',19:'LAMMPS · The animation shows the irradiated cell. The thermal control is a separate calculation.',24:'Peak and residual values count Frenkel pairs. Each impulse acts on the preceding configuration. The clock resets at impact.'}[k])
def transfer(t,exact=None):

    G.begin(0,530)
    m=M[0];h=20*t if exact is None else exact;ix=round(h)
    xyz,en=positions(0,h)
    j=np.where(m['id']==m['pka'])[0][0]
    scale=54-6*ss(t)
    pr=cam(-20+2*t,17-t,[1.,2.25,.2],scale,183)
    r=pr(xyz)
    e=np.clip(np.log10(1+en)*.84,0,1)
    active=np.ones(len(r),bool)
    col=stone[None,:]*(.23+.44*np.clip((r[:,2,None]/scale+17)/20,0,1))*(1-e[:,None])+e[:,None]*gold
    col[j]=gold;rad=scale*(.29+.50*e)*np.maximum(np.clip((2.8-r[:,2]/scale)/2.8,0,1),e);rad[j]=.72*scale;r[j,2]+=750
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
