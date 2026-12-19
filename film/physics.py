import layout as P
from layout import *
R=Path('data')
D=np.genfromtxt('data/recoils.csv',delimiter=',',skip_header=1)
hot=np.loadtxt(R/'relaxation.csv',delimiter=',',skiprows=1)
order=np.argsort(D[:,2])
weights=(np.ones(len(D)),D[:,4],D[:,5])
curves=[100*np.cumsum(w[order])/w.sum() for w in weights]
log_energy=np.log10(D[order,2])
histogram=np.histogram(np.log10(D[:,2]),np.linspace(-1,6,57))
def scatter(k,j,u):
    p=ss(u)
    if k in [9,10,12] and j==1:u=1-u
    if k==9:
        side(j,[(r'$\hat p=30\,374/200\,000=0.15187$'.rstrip('$'),'Fraction of simulated histories with a first collision in W at normal incidence.'),(r'$P(X\leq d)=1-e^{-\Sigma_t d}','The total macroscopic cross section governs attenuation of the uncollided beam.'),(r'$\Sigma_t=-\ln(1-\hat p)/d','Effective total cross section, 0.32944 cm⁻¹, fitted to 5 mm of W.')])
        f=drawline(988,390,778,337,[0,5],[0,16],[0,1,2,3,4,5],[0,4,8,12,16],'Depth in tungsten  /  mm','First collision within depth d  /  %')
        x=np.linspace(0,5,150);y=100*(1-(1-.15187)**(x/5));path(f,x,y,u if j==0 else 1)
        X,Y=f(u*5,100*(1-(1-.15187)**u));ln([(X,Y),(X,727)],silver);dot(X,Y,7,white)
        tx(988,890,'d = '+fmt(5*u)+' mm      P = '+fmt(100*(1-(1-.15187)**u),3)+' %',31,'u')
        if j==2:tx(1740,604,'16,097 identified elastic recoils',31,'m',white,'r')
        footer(k,'Geant4 · FTFP_BERT_HP. The curve uses the simulated uncollided fraction at 5 mm.')
    if k==10:
        f=drawline(173,371,840,376,[-1,6],[0,1400],list(range(-1,7)),[0,350,700,1050,1400],'Recoil energy  /  eV  ·  logarithmic axis','Counts per equal logarithmic bin',['0.1','1','10','10²','10³','10⁴','10⁵','10⁶'])
        y,b=histogram
        for i,num in enumerate(y):
            x,v=f(b[i],num*(p if j==0 else 1));xx,yy=f(b[i+1],0)
            if num:rect(x,v,xx-2,yy,cu if b[i]>4.95 else iron)
        q=-1+u*7;loc=f(q,0)
        ln([loc,f(q,1400)],silver);tx(173,282,fmt(10**q,1)+' eV',26,'u',silver,limit=380)
        if j>0:
            x,_=f(np.log10(4234.2717),0);ln([(x,383),(x,747)],ivory,3)
            tx(x-15,416,'Median',28,'r',white,'r')
        side(j,[(r'$T_{\max}=E_n\,\frac{4A}{(1+A)^2}','A is the target-to-neutron mass ratio. For A ≈ 184 the classical limit is about 303 keV.'),('4.234 keV','Median recoil energy. The observed tail extends to about 311 keV.'),('1.998 keV','A separate history selected near 2 keV inside the plate.')],1137,685)
        footer(k,'The bound uses a single approximate mass and classical kinematics. Geant4 samples the isotopes of natural tungsten.')
    if k==11:
        from collision import animate
        return animate(j,u)
    if k==12:
        side(j,[(r'$T_d=\frac{T_R}{1+k g(\epsilon)}','Recoil energy is partitioned into electronic losses and damage energy.'),(r'$g=3.4008\epsilon^{1/6}+0.40244\epsilon^{3/4}+\epsilon','For tungsten, Z = 74 and M = 183.84 u. The reduced energy ε includes nuclear screening.'),(r'$v_0=\sqrt{2T_d/m_{\mathrm{W}}}=42.02\ \mathrm{km/s}','Initial condition for molecular dynamics.')],92,793)
        if j==1:
            eq(92,786,r'\epsilon=\frac{T_R/\mathrm{eV}}{86.931\, Z^{7/3}},\qquad k=\frac{0.1337\,Z^{2/3}}{\sqrt{M/\mathrm{u}}}',48,763)
        tx(1010,346,'Recoil energy budget',42,'s')
        tx(1010,482,'1,997.51 eV',62,'m')
        rect(1010,574,1784,626,iron);rect(1010,574,1010+774*1682.1645/1997.5148,626,cu)
        q=1010+774*u;ln([(q,562),(q,640)],white,3);tx(1778,486,fmt(u*1997.5148,1)+' eV',30,'u',text,'r')
        legend(1010,704,'Damage energy      1,682.16 eV',cu,31)
        legend(1010,793,'Electronic loss          315.35 eV',iron,31)
        footer(k,'Atomic number 74 and mean mass 183.84 u. The electronic loss is subtracted once, before starting LAMMPS.')
def model(k,j,u):
    p=ss(u)
    if k in [20,21,23,25] and j==1:u=1-u
    if k in [20,21]:
        if k==20:
            side(j,[(r'$E_d=70\ \mathrm{eV},\quad T_*=2E_d/0.8','Threshold and onset of the linear branch for the tungsten fit.'),(r'$N=0,\quad 1,\quad T_d/T_*','Below threshold, between threshold and T*, and above T*, respectively.'),(r'$N=1\,682.16/175=9.61','NRT prediction for the selected recoil in event 67,335.')])
        else:
            side(j,[(r'$N_{\rm arc}=N\,\xi(N)','The arc-dpa model corrects the NRT displacement count for athermal recombination.'),(r'$\xi(N)=(1-c)N^b+c','b = −0.56 and c = 0.12 on the linear branch. The lower NRT branches remain unchanged.'),(r'$9.612\times0.368\simeq3.54','Mean prediction per recoil. Three residual pairs in one MD trajectory.')])
        hi=500 if k==20 and j<=1 else 2100
        f=drawline(979,380,778,374,[0,hi],[0,3 if hi==500 else 13],[0,70,175,300,500] if hi==500 else [0,500,1000,1500,2000],[0,1,2,3] if hi==500 else [0,3,6,9,12],'Damage energy  /  eV','Displacements per recoil')
        x=np.r_[0,69.999,70.,np.linspace(175,hi,251)]
        n=np.where(x<70,0,np.maximum(1,x/175))
        path(f,x,n,1,iron,5)
        legend(1026,277,'NRT',iron)
        if k==21:
            y=n*(.88*np.maximum(1,n)**(-.56)+.12);path(f,x,y,1,cu,6)
            legend(1212,277,'arc-dpa',cu)
        q=hi*u
        def nr(d):return 0 if d<70 else max(1,d/175)
        xx,yy=f(q,nr(q));ln([(xx,yy),(xx,754)],silver);dot(xx,yy,8,white)
        if k==21:dot(*f(q,nr(q)*(.88*max(1,nr(q))**(-.56)+.12)),9,ivory)
        tx(1745,277,fmt(q,0)+' eV',29,'u',white,'r')
        if j==2:
            for a,c in [(9.612,iron)]+([(3.535409,cu)] if k==21 else []):
                X,Y=f(1682.16,a);dot(X,Y,10,c,white);tx(X-15,Y-35,fmt(a,2),30,'m',white,'r')
        footer(k,'The single-recoil calculations use a 70 eV displacement threshold. The integrated NRT dose uses 90 eV.')
    elif k==22:
        side(j,[(r'$\langle N\rangle=\frac{1}{M}\sum_i N(T_{d,i})','Each of the 16,097 recoils has its own damage energy.'),('93.50    and    15.93','NRT and arc-dpa sample means. Standard errors of 1.45 and 0.20, respectively.'),(r'$\langle N_{\rm arc}(T_d)\rangle\ne N_{\rm arc}(\langle T_d\rangle)','Applying arc to the mean energy overestimates the event-wise mean by 11.1%.')])
        tx(973,342,'Mean per first elastic collision',39,'s')
        n=1+round((len(D)-1)*u)
        m=D[:n,3].mean()/175
        valores=[D[:n,4].mean(),D[:n,5].mean(),m*(.88*m**(-.56)+.12)]
        for i,(label,r,c) in enumerate(zip(('NRT','Event-wise arc-dpa','arc-dpa at mean energy'),valores[:j+1],(iron,cu,cream))):
            tx(973,445+i*141,label,31,'m');tx(1742,445+i*141,fmt(r,2),32,'u',white,'r')
            rect(973,478+i*141,973+768*r/200,506+i*141,c)
        tx(974,855,'Events included     '+fmt(n,0)+' / 16 097',28,'u',silver)
        ln([(974,899),(1741,899)],sep,4);ln([(974,899),(974+767*u,899)],ivory,6)
        dot(974+767*u,899,8,white)
        footer(k,'Normal incidence. Each selected first collision is elastic. The animated bars show running means over the indicated sample.')
    elif k==23:

        f=drawline(189,380,819,399,[-1,6],[0,100],list(range(-1,7)),[0,25,50,75,100],'Recoil energy  /  eV  ·  log scale','Cumulative contribution  /  %',['0.1','1','10','10²','10³','10⁴','10⁵','10⁶'])
        for l,(w,n,c) in enumerate([(np.ones(len(D)),'Events',cream),(D[:,4],'NRT',iron),(D[:,5],'arc-dpa',cu)][:j+1]):
            xx=log_energy;yy=curves[l]
            cut=-1+7*u
            idx=np.searchsorted(xx,cut,'right')
            npts=idx if j==l else len(xx)
            if npts>=2:
                rnd=np.r_[np.arange(0,min(npts,48)),np.arange(48,npts,18),np.arange(max(npts-32,48),npts),npts-1]
                rnd=np.unique(rnd)
                path(f,xx[rnd],yy[rnd],1,c,5)
            if j==l:
                rt=yy[idx-1] if idx else 0
                ln([f(cut,0),f(cut,100)],'#c0b9ab',2)
                dot(*f(cut,rt),9,white,ink)
                tx(996,290,fmt(rt,2)+' %',26,'u',white,'r')
            legend(208+l*230,289,n,c)
        ln([f(5,0),f(5,100)],silver)
        side(j,[(r'$T_R > 100\ \mathrm{keV}','Subtract the fraction below the cut from one to find the fraction above it.'),('6.52% of events','These recoils account for 48.06% of the NRT displacements in the sample.'),('40.14% of the arc-dpa total','Recombination reduces the relative weight of the high-energy tail.')],1110,675)
        footer(k,'The fixed line marks 100 keV. Each recoil carries unit weight in the event distribution.')
    elif k==25:
        side(j,[(r'$\delta_V=(V_i-V_0)/V_0','Zero-pressure relaxation. The undamaged reference volume is 696,107.93 Å³.'),('+229.5 ppm','Relaxed volume of 696,267.69 Å³ after the fourth impact.'),('Ten pairs after hits 3 and 4','Equal residual pair counts can accompany different relaxed volumes.')])
        f=drawline(960,394,776,356,[0,4],[0,250],[0,1,2,3,4],[0,50,100,150,200,250],'Cumulative impacts','Relative volume change  /  ppm')
        for i,value in enumerate(hot[1:,4],1):
            x,y=f(i,value*(u if j==0 else 1));rect(x-53,y,x+53,750,cu);tx(x,y-34,fmt(value,1),27,'u',white,'c')
        xx,yy=f(4*u,np.interp(4*u,np.arange(5),hot[:,4]));ln([(xx,yy),(xx,752)],silver,3);dot(xx,yy,11,ivory,white,2)
        ln([f(v,a) for v,a in enumerate(hot[:,4])],ivory,2)
        footer(k,'Relaxed periodic cell. Predicting swelling in service requires long-term defect and cavity kinetics.')
def panels(k,j,u):
    start();top(k)
    if k<=12:return scatter(k,j,u)
    if k<=25:return model(k,j,u)
    if k in [41,42]:return end(k,j,u)
    from results import results
    return results(k,j,u)
def end(k,j,u):
    if k==41:
        side(j,[(r'$\Delta\sigma_y=M\alpha\mu b\sqrt{N d}','Taylor factor M, barrier strength α, shear modulus μ and Burgers vector magnitude b.'),(r'$N\longrightarrow 4N\quad\Rightarrow\quad\Delta\sigma_y\longrightarrow2\Delta\sigma_y','Volumetric obstacle density N varies at a fixed mean diameter d.'),('Microstructural input','The obstacle population cannot be inferred from one cascade.')],92,724)
        tx(958,361,'Dislocation pinning',42,'s')
        count=3 if j==0 else 5
        for i in range(count):
            x=986+i*732/(count-1)
            dot(x,563,25,cu,ivory,2)
            if i==count-1:continue
            a=np.linspace(0,1,120)
            ln([(x+732/(count-1)*z,563+((119+36*sin(2*pi*u))/(count/3))*sin(z*pi)) for z in a],white,5)
        tx(1352,822,'Bowing between obstacles',29,'m',silver,'c')
        footer(k,'Dispersed barrier hardening. The drawing illustrates pinning. The equation models the yield stress increment.')
    if k==42:
        if j==1:u=1-u
        side(j,[('Tungsten specimen 1W25','Independent fission irradiation at 90 °C to 0.03 dpa.'),(r'$H_V\propto F/d_{\rm diag}^2','At constant load the diagonal ratio is the square root of 3.69 / 4.30, or 0.926.'),(r'$\Delta H/H_0=0.61/3.69=16.5\,\%','Measured relative hardness increase in this specimen. No extrapolation to the fusion wall.')],92,706)
        for i,(x,r) in enumerate([(1116,177),(1578,177*.92636)][:min(2,j+1)]):
            y=542;v=[(x-r,y),(x,y-r),(x+r,y),(x,y+r),(x-r,y)]
            for l,c in enumerate(['#36383a','#6d6e6e','#45484a','#a2a4a4']):P.d.polygon([(x,y),v[l],v[l+1]],fill=c)
            ln([(x-r,y),(x+r,y)],ivory,3)
            xx=x-r+2*r*u
            ln([(xx,366),(xx,719)],ivory,3);dot(xx,y,11,white)
            ln([(x-r,726),(xx,726)],ivory,4)
            tx(x,320,['Before irradiation','After irradiation'][i],29,'m',text,'c')
            tx(x,781,['3.69 GPa','4.30 GPa'][i],40,'m',white,'c')
            tx(x,838,['Reference','Irradiated'][i],29,'r',silver,'c')
        footer(k,'Hu et al., Table 1, specimen 1W25. Relative indentation sizes inferred from the reported hardness.')
