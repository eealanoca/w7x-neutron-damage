from layout import *
import layout as P
d=read('data/transport.json');w=d['WDT']
tags=['W','Flexible graphite','CuCrZr','Steel','Water']
col=[iron,'#947c66',cu,'#b4b4b2',blue]
detail={
26:[(r'$E_n=14.1\ \mathrm{MeV}=2.259\ \mathrm{pJ}','Energy per incident neutron at the prescribed 1 MW/m² wall loading.'),(r'$J=P_A/E_n','Incident neutron current density of 4.427 × 10¹³ neutrons per cm² per second.'),(r'$F=J\,t=1.396\times10^{21}\ \mathrm{cm}^{-2}','Incident neutrons per unit area over 365 days of continuous exposure.')],
27:[(r'$\bar T_d=\frac{1}{N_s}\sum_{h,\ell}w_{h\ell} L_{h\ell}\,\Sigma_d(E_{h\ell})','Segment length L and statistical weight w determine each contribution.'),(r'$\Sigma_d(E)=\sum_i n_i\,\sigma_{d,i}(E)','MT 444 accounts for energy diverted into electronic excitation.'),('5,296.73 ± 3.55 eV','Damage energy in W per source particle. Mean and standard error from 60 batches.')],
28:[(r'$n=\rho N_A/M','Natural W at 19.3 g/cm³. Atomic density of 6.3221 × 10²² cm⁻³.'),(r'$D_{\rm NRT}=\frac{0.8\,\bar{T}_d}{2 E_d}\,\frac{F}{n\,d}','Thickness d = 0.5 cm. A 90 eV threshold is used for the linear NRT conversion.'),('1.03960 ± 0.00070 dpa','Displacements per atom over 365 days. This count includes repeated displacements.')],
29:[('0.65895 ± 0.00026 dpa','Normal incidence on 5 mm of W at 14.1 MeV.'),(r'$p(\mu)=2\mu,\quad \mu=\cos\theta','Distribution of crossing angles for isotropic intensity over the inward hemisphere.'),(r'$D_{\rm ang}/D_{\rm normal}=1.578','Finite geometry allows side escape, scattering and return from the heat sink.')],
30:[('1.283 → 0.858 dpa','Mean dose in the first and last 0.25 mm intervals.'),('24 × 20 cells','Section of 50 × 5 mm integrated along 100 mm parallel to the tube.'),(r'$\bar D=\sum_i N_iD_i/\sum_i N_i','The mean over all 480 cells recovers the dose in the entire tile.')],
31:[('4, 5 and 6 mm of W','Nominal thickness of 5 mm. Each case uses 1.2 million source histories.'),('4.374 → 6.167 keV','Damage energy per incident neutron for a thickness change from 4 to 6 mm.'),('1.073 → 1.009 dpa','The number of tungsten atoms in the denominator increases by 50%.')],
32:[('Vertical baffle · Module 2','A row with four central tungsten tiles flanked by two graphite tiles.'),('11 mm heat sink','1 mm flexible graphite layer and a 12 mm outer diameter steel tube.'),('50 × 100 mm footprint','The width, tube fit and contact under W are local modelling assumptions.')],
33:[(r'$\bar H_i=E_{{\rm dep},i}/N_s','Local heating assigns secondary photon energy to the production site.'),(r"$q_i''=J\bar H_i,\quad q_{V,i}=q_i'' A/V_i",'A denotes the frontal area. Volumes are calculated in three dimensions.'),('91.065 kW/m²','Five material contributions, each normalized to the same frontal area.')],
34:[('Pure tungsten · 5 mm','Nuclear heating from the hypothetical D–T source only.'),('37.53 kW/m²','Average volumetric power density in W of 7.51 MW/m³.'),('5.72 protons and 1.93 α particles','Production per million W atoms over 365 days. The retained gas inventory depends on transport and trapping.')],
35:[('CuCrZr · 11 mm','Nominal mass fractions of 99.1% Cu, 0.8% Cr and 0.1% Zr.'),('22.383 keV per neutron','Damage energy in the heat sink. Local heating of 43.70 kW/m².'),(r'$\bar T_d=\sum_k \bar T_{d,k}','Alloy dpa estimates require a choice of species-dependent thresholds.')],
36:[('Stainless steel tube','Inner diameter of 10 mm with a 1 mm wall. Water fills the central channel.'),(r'$R_{\rm el}/R_{\rm total}=0.9139','Elastic fraction of interactions in water with free-nucleus scattering.'),('Steel and water','Heating contributions of 3.18 and 5.04 kW/m² per unit frontal area.')],
37:[('Fine-grain graphite · 8 mm','Conventional reference. The published thickness range is 6 to 10 mm.'),('91.065 and 79.127 kW/m²','Section heating with tungsten and graphite, respectively.'),('Configuration comparison','The tile thickness and atomic density change along with its composition.')],
38:[(r'$ ^2{\rm H}+{}^2{\rm H}\to{}^3{\rm He}+n','Neutron branch of D–D fusion with a nominal neutron energy of 2.45 MeV.'),('5.297 and 2.755 keV','Damage energy per neutron in the same tile for D–T and D–D sources.'),(r'$F_{\rm DT}=F_{\rm DD},\quad P_A=J E_n','The two sources deliver the same number of neutrons per area in the same time. Their energy fluxes differ.')],
39:[(r'$f_g=\Phi_g/\sum_h\Phi_h','Fraction of scalar flux in group g. The two highest groups span 13.068 to 20 MeV.'),('W · 77.5% and 90.0%','Fractions of scalar flux and damage energy, respectively.'),('CuCrZr · 71.5% and 89.6%','Fractions depend on the local spectrum and material response functions.')],
40:[(r'$s_{\bar D}=\sqrt{\frac{\sum_b(D_b-\bar D)^2}{B(B-1)}}','60 batches of 20,000 histories. Standard error of 0.000696 dpa.'),(r'$z=\frac{D_1-D_2}{\sqrt{s_1^2+s_2^2}}=-1.13','Independent seed with the same nuclear data library.'),('Interface from 1 mm to 10 µm','Dose changes from 1.03960 to 1.04346 dpa in this sensitivity test.')],
43:[('31 → 3 Frenkel pairs','LAMMPS · Peak and residual counts of vacancy–SIA pairs in this cascade.'),('3.54 pairs and 1.040 dpa','Mean arc-dpa prediction for one recoil (70 eV threshold) and NRT dose for the tile (90 eV threshold).'),('Baffle lifetime','A failure criterion and representative irradiation tests are needed.')]}
@cache(16)
@cache(16)
def paths(case,j):
    tracks=[]
    for r in d[case]["tracks"][17*j:17*j+34]:
        if len(r)<2:continue
        p=np.asarray(r)
        q=p[:,[0,1]]*17+[1371,350]
        lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
        if lengths[-1]<1:continue
        lengths/=lengths[-1]
        points=[(lengths[i],q[i]) for i in range(1,len(p)-1) if abs(p[i,2]-p[i-1,2])>1e-6]
        tracks.append((q,lengths,points))
    return tracks
def tile(u,j,case='WDT',focus=-1,gap=0,show=True):
    x0=946;cx=1371;scale=17;top=350;h=5
    def yy(z):return top+z*scale+gap*((z>=h)+(z>=h+1))
    for l,(a,b) in enumerate([(0,h),(h,h+1),(h+1,h+12)]):
        y=top+scale*a+gap*l
        rect(x0,y,x0+850,y+(b-a)*scale,col[l])
        if focus==l:rect(x0,y,x0+850,y+6,ivory)
        if b-a>1:tx(x0+30,y+27,tags[l],27,'m',ink)
    y=yy(h+12)
    dot(cx,y,102,col[3],ink,2);dot(cx,y,85,'#315268',ink,2)
    tx(cx,y+1,'H₂O',26,'m',white,'c')
    if not show:
        leader(1639,top+scale*h+gap+8,1710,301,'Contact',ivory,'r')
        leader(cx+92,y+32,1570,831,'Steel',silver)
    if show:
        for n,(pp,dist,rr) in enumerate(paths(case,j)):
            v=(u*1.54+n*.617)%1
            pos=lambda t:np.array([np.interp(t,dist,a) for a in pp.T])
            a=pos(max(0,v-.18));b=pos(v)
            seg=[a]+list(pp[(dist>v-.18)&(dist<v)])+[b]
            ln(seg,'#f7dec0' if n%4==0 else '#bdd1dd',3 if n%4==0 else 2)
            # OpenMC writes boundary crossings too. Only flag interior energy changes.
            for at,vertex in rr:
                dv=(v-at)/.11
                if 0<dv<1:
                    dot(*vertex,6+dv*13,None,ivory,2)
                    dot(*vertex,4,ink,white)
            dot(*b,(6 if n%4==0 else 4)*min(1.,v*34,(1-v)*34),white,ink,1)
    tx(cx,898,'Flexible graphite · CuCrZr · Stainless steel · Water',27,'m',text,'c',877)
def accumulated(k,j,u):
    x=(j+u)/3
    y=d['fluence']/1e21 if k==26 else w['dpa']
    f=drawline(1000,408,732,332,[0,365],[0,1.5],[0,90,180,270,365],[0,.5,1,1.5],'Exposure time  /  days','Incident crossings  /  10²¹ cm⁻²' if k==26 else 'NRT dose in W  /  dpa',None,['0','0.5','1','1.5'])
    ln([f(0,0),f(365,y)],sep,3)
    ln([f(0,0),f(x*365,x*y)],cu,6);dot(*f(365*x,y*x),10,ivory)
    tx(998,287,fmt(x*365,0)+' days    ·     '+fmt(y*x,4)+(' × 10²¹ cm⁻²' if k==26 else ' dpa'),34,'m')
def summary(j,u):
    if j==0:
        from lattice import simu
        import particles as G
        G.begin(0,551);simu(17,2,u,155*u)
    elif j==1:tile(u,j)
    else:
        from device import emission
        P.im.paste(emission(u,1358,578,1230).crop((790,250,1920,945)),(790,250))
def results(k,j,u):
    foot='OpenMC · 1.2 million histories per case. Prescribed exposure independent of W7-X operation.'
    if k in (26,28):accumulated(k,j,u)
    elif k in (27,29,34,35,36):
        case='Wnormal' if k==29 and j==0 else 'WDT'
        tile(u,j,case,{34:0,35:2,36:4}.get(k,-1))
        tx(945,291,('Normal incidence' if case=='Wnormal' else 'Cosine-weighted incidence')+'    ·    14.1 MeV',32,'m')
        foot='OpenMC · Projected primary tracks. Rings mark energy changes at stored vertices. Playback time is rescaled.'
    elif k==30:
        if j==0:
            pr=w['profile'];f=drawline(987,403,768,324,[0,5],[.7,1.4],[0,1,2,3,4,5],[.8,1.,1.2,1.4],'Depth  /  mm','Mean dose per interval  /  dpa',None,['0.8','1','1.2','1.4'])
            x=np.arange(20)*.25+.125;path(f,x,pr)
            z=u*4.75+.125
            ln([f(z,.7),f(z,1.4)],silver,2)
            dot(*f(z,np.interp(z,x,pr)),10,white,cu)
            idx=min(19,int(z/.25))
            tx(989,886,'Bin '+str(idx+1)+'     ·     '+fmt(pr[idx],3)+' dpa',30,'u',silver)
        else:
            m=np.array(w['mesh']);x=int(u*23.999)
            for a in range(20):
                for b in range(24):
                    v=sat((m[a,b]-.59)/.82);C=tuple(int(y) for y in interp(v,np.array([42,65,80]),np.array([240,163,100])))
                    X=968+34*b;Y=368+22*a;rect(X,Y,X+32,Y+20,C)
            X=968+34*x
            P.d.rectangle([X,368,X+33,808],outline=silver,width=1)
            cursor=968+816*u
            ln([(cursor,351),(cursor,820)],ivory,2)
            dot(cursor,350,6,ivory)
            dot(cursor,820,6,ivory)
            tx(966,299,'Column '+str(x+1)+'     ·     '+fmt(m[:,x].mean(),3)+' dpa on average',32,'m')
            tx(966,852,'Front face at top   ·    '+fmt(m.min(),2)+' to '+fmt(m.max(),2)+' dpa',27,'m',silver)
    elif k==31:
        X=[4,5,6];y=[d[n]['dpa'] for n in ['W4','WDT','W6']]
        f=drawline(1014,406,731,326,[3.7,6.3],[1.,1.09],X,[1,1.03,1.06,1.09],'W thickness  /  mm','Reference dose  /  dpa',None,['1.00','1.03','1.06','1.09'])
        for i,(a,b) in enumerate(zip(X,y)):
            xx,yy=f(a,b);ln([(xx,732),(xx,yy)],sep,2);dot(xx,yy,10,cu,white);tx(xx,yy-35,fmt(b,4),26,'u',white,'c')
        ln([f(a,b) for a,b in zip(X,y)],iron,3)
        xx=4+2*u;dot(*f(xx,np.interp(xx,X,y)),9,ivory)
        foot='Lines between the three OpenMC calculations guide the eye. Incident loading and frontal area are held fixed.'
    elif k==32:
        if j==0:
            from device import mount
            from instrument import panel
            P.im.paste(mount(panel(32,0,u)[0]).crop((804,232,1920,936)),(804,232))
            tx(1330,860,'Graphite     ·     4 tungsten tiles     ·     Graphite',30,'m',white,'c')
        else:tile(u,j,show=False,gap=47*(u if j==1 else 1-u))
        foot='Mendelevitch et al., Fusion Engineering and Design (2013). The contact below W is a local approximation.'
    elif k==33:
        tx(940,313,'Power per unit frontal area  /  kW/m²',33,'m')
        fac=(j+u)/3
        for n,(l,v) in enumerate(zip(tags,w['H'])):
            rowbar(940,413+n*89,845,l,fmt(fac*v,2),fac*v/44,col[n])
        tx(943,879,fmt(fac,3)+' MW/m² incident',28,'u',silver);tx(1774,879,'Total  '+fmt(fac*sum(w['H']),3)+' kW/m²',32,'m',white,'r')
    elif k in (37,38):
        b=d['Cdt' if k==37 else 'WDD']
        args=[(sum(w['H']),'W · 5 mm'),(sum(b['H']),'Graphite · 8 mm')] if k==37 else [(w['dpa'],'14.1 MeV'),(b['dpa'],'2.45 MeV')]
        tx(952,310,'Section heating  /  kW/m²' if k==37 else 'NRT dose in W  /  dpa',34,'m')
        for i,(v,l) in enumerate(args):
            tx(955,437+i*198,l,30,'m',text);tx(1775,437+i*198,fmt(v,3),35,'u',white,'r')
            q=(j+u)/3
            end=955+818*q*v/args[0][0]
            rect(955,496+i*198,end,543+i*198,[cu,blue][i])
            ln([(end,488+i*198),(end,551+i*198)],ivory,3)
        tx(950,790,'Scale cursor     '+fmt(args[0][0]*q,3)+(' kW/m²' if k==37 else ' dpa'),26,'u',silver)
        tx(950,846,'Incident neutron current density of 4.427 × 10¹³ cm⁻² s⁻¹' if k==37 else 'Incident crossings over 365 days    /    1.396 × 10²¹ cm⁻²',29,'m',text)
        foot='Equal incident neutron current density. Heating includes local deposition of secondary photon energy.' if k==37 else 'Equal numbers of incident neutrons per area over 365 days. The wall loading changes with neutron energy.'
    elif k==39:
        tx(1786,306,'Scale   '+fmt(100*(j+u)/3,2)+' %',24,'u',silver,'r')
        legend(951,320,'Scalar flux',iron);legend(1264,320,'Damage energy',cu)
        for i,n in enumerate(tags):
            y=410+i*98;tx(946,y+12,n,28,'m',limit=177)
            for l,key in enumerate(['flux','damage']):
                a=w[key][i];v=sum(a[-2:])/sum(a)
                rect(1150,y+22*l,1150+497*v*((j+u)/3),y+22*l+14,[iron,cu][l])
                tx(1794,y+23*l+5,fmt(v*100,2)+' %',22,'u',white,'r')
    elif k==40:
        f=drawline(1090,390,660,324,[1.038,1.045],[0,3],[1.038,1.040,1.042,1.044],[],'NRT dose in W  /  dpa','Mean and standard error',['1.038','1.040','1.042','1.044'])
        for i,key in enumerate(['WDT','control','Wmin'][:j+1]):
            v=d[key]['dpa'];e=d[key]['sigma']
            x,y=f(v,2.55-i);ln([f(v-e,2.55-i),f(v+e,2.55-i)],iron,5);dot(x,y,10,cu,white)
            for a in (v-e,v+e):
                xp,yp=f(a,2.55-i);ln([(xp,yp-11),(xp,yp+11)],silver,3)
            if i==j:
                v0=v+(2*u-1)*e
                xp,yp=f(v0,2.55-i)
                ln([(xp,yp-26),(xp,714)],ivory,3);dot(xp,yp,7,white)
                tx(1091,866,'Cursor within ±1 σ      '+fmt(v0,6)+' dpa',28,'u',silver,limit=690)
            tx(1064,y,['Reference','Replicate','10 µm'][i],26,'m',text,'r')
    elif k==43:
        summary(j,u);foot='Local section based on BM1v. Both the D–T source and the exposure are hypothetical.'
    side(j,detail[k],92,725)
    footer(k,foot)
