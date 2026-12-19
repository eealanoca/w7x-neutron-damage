import layout as P
from layout import *
data=np.array(read('data/flight.json'))
profiles=np.load('data/surfaces.npz')
lines=np.loadtxt('data/field.csv',skiprows=1,delimiter=',')
from pixels import dissolve
@cache(5)
def prepared(n,i,w,x,y,mask):
    v=Image.open('assets/%s/%03d.jpg'%(n,i)).convert('RGB')
    h=round(w*v.height/v.width)
    a=Image.new('RGB',(W,H),ink)
    a.paste(v.resize((w,h),Image.Resampling.BILINEAR),(x-w//2,y-h//2))
    return Image.composite(a,Image.new('RGB',(W,H),ink),grade(W,H,mask))
def assembly(n,t,w=1200,x=1321,y=559,mask=1):
    q=sat(t)*(79 if n=='baffle' else 144 if n=='emission' else 143)
    i=int(q)
    def get(l):
        return prepared(n,3*l+1 if n=='baffle' else l%144,w,x,y,mask)
    return dissolve(get(i),get(int(np.ceil(q))),q-i)
def emission(u,x=1305,y=554,w=1378):
    return assembly('emission',u,w,x,y,1)
@cache(3)
def flight_frame(i):
    return frame(i)
def trace_field(u):
    cam=np.array([16.,-23.,14.]);dest=np.array([0,0,-.3])
    z=(cam-dest)/np.linalg.norm(cam-dest);x=np.cross([0,0,1],z);x/=np.linalg.norm(x);y=np.cross(z,x)
    for i in range(5):
        a=lines[lines[:,0]==i,2:5]-cam
        f=1680/(-a@z)
        pts=np.c_[1304+f*(a@x),558-f*(a@y)]
        last=min(len(pts)-1,int(.1*len(pts)+u*.9*len(pts)))
        ln(pts[:last+1],['#c39875','#819aa5','#a7827b','#e8ca92','#b3beb5'][i],2)
        ln(pts[max(0,last-19):last+1].tolist(),[ivory,cream,white,cu,silver][i],5);dot(*pts[last],9,white,ink)
        if not i:
            ray=lines[lines[:,0]==0][last]
            tx(1315,870,'s = '+fmt(ray[1],2)+' m      |B| = '+fmt(ray[5],4)+' T',31,'u',silver,'c')
def section(j,u):
    R=[5.98639,6.2202995,6.46559]
    center=np.array([1301,551]);scale=260
    def pt(q):return center+np.array([(q-5.72)*scale,0])
    ln([(852,551),(1782,551)],sep)
    for c,r,l in [(iron,'vessel',5),(cu,'plasma',6)]:
        b=profiles[r][0];pts=[(1301+(x-5.72)*scale,551-z*scale) for x,y,z in b]
        ln(pts+[pts[0]],c,l)
    for i,r in enumerate(R):
        x,y=pt(r)
        if i<=j+1:
            dot(x,y,8,[white,cu,iron][i],ink)
            tag=['Source','Plasma','Vessel'][i]
            leader(x,y,[x-122,x+9,x+67][i],[y+162,y-180,y+166][i],tag,[white,cu,iron][i],'r' if i==0 else 'l')
    if not j:
        q=profiles['plasma'][0];ind=u*(len(q)-1);ix=min(len(q)-2,int(ind));h=interp(ind-ix,q[ix],q[ix+1]);dot(1301+(h[0]-5.72)*scale,551-h[2]*scale,10,white,cu,3)
    if j>=1:
        X,Y=pt(R[0]);x,y=pt(R[2])
        ln([(X,Y),(x,y)],ivory,4);dot(x,y,8,white);dot(interp(u,X,x),Y,10,white,cu,3)
        tx(857,864,'Free flight',29,'m',silver)
        tx(1767,868,fmt(479.2*u,2)+' mm',34,'u',white,'r')
        ln([(858,911),(1765,911)],sep,4)
        for v in np.linspace(858,1765,11):ln([(v,901),(v,921)],silver,2)
        xx=interp(u,858,1765)
        ln([(858,911),(xx,911)],ivory,7);dot(xx,911,12,white,cu,3)
def layershot(keys,u,z=1.1,x=1314,y=524,m=1):
    a=sat(u)*(len(keys)-1);i=min(int(a),len(keys)-2)
    im0=photo(keys[i],z,x,y,m)
    return dissolve(im0,photo(keys[i+1],z,x,y,m),ss(a-i))
def machine(k,j,u):
    if k==0:
        if j==0:start(assembly('orbit',u*.83,1190,1369,528,3))
        if j==1:
            from lattice import simu
            import particles as G
            start();G.begin(0,551);simu(17,1,u,u*155)
            q=P.im.crop((795,325,1841,817))
            start();P.im.paste(q,(869,289))
        if j==2:start(dissolve(assembly('orbit',.76+.24*u,1200,1360,530,3),emission(u,1340,525,1290),ss(u*2.25)) if u<.445 else emission(u,1340,525,1290))
        tx(90,112,'Radiation damage in fusion materials',29,'m',silver)
        tx(87,306,'Neutron displacement',68,'m',white,limit=807)
        tx(87,397,'damage in tungsten',68,'m',white,limit=794)
        tx(87,488,'at 14.1 MeV',68,'m',white,limit=815)
        ln([(92,594),(711,594)],sep)
        textblock(92,667,('Vertical baffle BM1v~Wendelstein 7-X · Campaign OP2.1','Frenkel pairs in W at 300 K~31 at peak disorder~3 after 10.392 ps','Hypothetical D–T source~Reference exposure calculation')[j],35,657,text)
        tx(92,975,'OpenMC     ·     Geant4     ·     LAMMPS',26,'m',silver)
        return
    if k==6 and j<=1:
        start();top(k,'Reference geometry    /    φ = 0')
        section(j,u)
        info(93,352,'R₀ = 5.98639 m','Starting point on the reference axis.')
        info(93,564,'R₁ = 6.46559 m','Bare vessel contour before adding tiles.')
        if j:info(93,774,'$L=R_1-R_0=479.20\\ \\mathrm{mm}','Radial scale used for the planar model.')
        footer(k,'Meridional section. The distance sets the flight scale, independently of the actual BM1v location.')
        return
    scenes={
    1:[('total','Greifswald, Germany','Experimental stellarator operated by the Max Planck Institute for Plasma Physics.'),('cutaway','Insulating vacuum','The outer steel shell separates cold components from the laboratory.'),('port','254 access ports','Access for heating, diagnostics and connections to external systems.')],
    2:[('open','Central support ring','The ring carries electromagnetic loads transmitted by the magnets.'),('overhead','Toroidal field period of 72°','Each sector contains ten nonplanar and four planar coils.'),('magnets','NbTi coils','The model energizes all 50 nonplanar coils and leaves the 20 planar coils off.')],
    3:[('cable','Biot–Savart law','Current per turn I, turn count N and separation vector r.'),('magnets','2.49190 T','Vacuum field at R = 5.98639 m in the symmetry plane.'),('field','2.49168 T','Refined quadrature along the same straight segments.')],
    4:[('section','Fivefold symmetry','Poloidal angle θ and toroidal angle φ. The section evolves over a field period.'),('plasma','27.776 m³','Volume enclosed by the prescribed Fourier surface.'),('field','Five vacuum field lines','Fourth-order Runge–Kutta integration with a 6 cm arc-length step.')],
    5:[('bare','Ten divertor units','Carbon fibre composite targets, graphite heat shields and stainless steel wall panels.'),('bm1','Vertical baffle BM1v','Forty tungsten or heavy-alloy tiles across the baffles. One row is shown.'),('bm136','Module 2 · Pure W','Four central tiles about 5 mm thick, with a graphite tile at each end.')],
    6:[None,None,('bm183','50 × 100 mm footprint','One metal tile, a heat sink and part of a cooling channel. Assumed lateral dimensions.')]}
    n,a,b=scenes[k][j]
    z=.78 if n in ('cable','section','port') else 1.10 if n not in ('plate','edge','bare','field','plasma','vessel') else 1.29 if n!='plate' else .81
    if (k,j)==(1,0):bg=assembly('orbit',.19*u,1276)
    elif (k,j)==(1,1):bg=assembly('orbit',.19+.16*u,1276)
    elif (k,j)==(2,0):bg=assembly('orbit',.35+.18*u,1210)
    elif (k,j)==(2,2):bg=assembly('orbit',.53+.23*u,1240)
    elif (k,j)==(4,0):bg=Image.new('RGB',(W,H),ink)
    elif (k,j)==(4,1):bg=emission(u)
    elif (k,j)==(4,2):bg=dissolve(Image.new('RGB',(W,H),ink),emission(0,1304,558,1125),.58)
    elif (k,j)==(3,2):bg=Image.new('RGB',(W,H),ink)
    elif (k,j)==(5,0):bg=layershot(['vessel','bare'],ss(u),1.19)
    elif k==5 and j==1:bg=assembly('baffle',u*.18,1086,1300,571)
    elif k==5 and j==2:bg=assembly('baffle',.18+.082*u,1086,1300,571)
    elif k==6:bg=assembly('baffle',.262+.42*u,1120,1312,555)
    else:
        t=1.0 if k==2 else .96+.058*u
        bg=photo(n,z,1314,524,1).copy()
        if k!=2:
            b0=bg.crop((710,194,1900,958))
            v=round((1-t)*410)
            bg.paste(b0.resize((1190-v*2,764-v*2),Image.Resampling.BILINEAR),(710+v,194+v))
    start(bg)
    top(k)
    info(92,349,a,b,48,617)
    if k==1:
        if j==0:info(92,678,'R ≈ 5.5 m','Major radius of the stellarator.',43,583)
        if j==1:tx(94,767,'Progressive cryostat cutaway',30,'t',silver)
        if j==2:tx(93,769,'Approximate port layout',30,'t',silver)
    if k==2:
        if j==0:tx(93,731,'Illustrative exploded view',30,'t',silver)
        if j==1:
            for t in [-pi/2,-pi/10]:
                ln([(1314,524),(1314+391*cos(t),524+391*sin(t))],ivory,3)
            P.d.arc((1134,344,1494,704),start=-90,end=-90+72*u,fill=ivory,width=4)
            t=-pi/2+u*2*pi/5
            ln([(1314,524),(1314+383*cos(t),524+383*sin(t))],white,4)
            dot(1314+383*cos(t),524+383*sin(t),10,ivory,ink)
            tx(1314,573,fmt(72*u,1)+'°',30,'u',ink,'c')
            eq(95,687,r'5(10+4)=70',56,591)
        if j==2:
            legend(93,650,'Nonplanar   /   108 turns',cu);legend(93,721,'Planar   /   36 turns',sage)
    if k==3:
        if j==1:
            ln([(1661,615),(1717,788),(1762,788)],white,2);dot(1661,615,10,ivory,ink);tx(1760,840,'R = 5.98639 m',28,'m',white,'r')
        eq(93,660,[r'\mathbf{B}=\frac{\mu_0}{4\pi}\sum_k N_k I_k\frac{\Delta\mathbf{l}_k\times\mathbf{r}_k}{|\mathbf{r}_k|^3}',r'70\times96=6\,720',r'|\Delta B|=0.218\ \mathrm{mT}'][j],54,595)
        tx(94,791,['Filament approximation','Straight segments in 70 coils','8 subintervals per segment'][j],29,'t',silver)
    if (k,j) in [(3,2),(4,2)]:trace_field(u)
    if k==4:
        if j==0:
            for idx in range(0,73,9):
                if idx>round(u*72):continue
                q=profiles['plasma'][idx];v=np.c_[1328+np.hypot(q[:,0],q[:,1])*286-1573,542-q[:,2]*296]
                ln(v.tolist()+[v[0]],sep,2)
            ix=min(71,int(u*72));q=interp(u*72-ix,profiles['plasma'][ix],profiles['plasma'][ix+1]);v=np.c_[1328+(np.hypot(q[:,0],q[:,1])-5.5)*286,542-q[:,2]*296]
            ln(v.tolist()+[v[0]],ivory,5);tx(1328,881,'φ = '+fmt(round(u*72),0)+'°',34,'u',white,'c')
            eq(92,636,r'R=\sum_{m,n}R_{mn}\cos(m\theta-5n\varphi)',48,594)
            eq(92,766,r'Z=\sum_{m,n}Z_{mn}\sin(m\theta-5n\varphi)',48,594)
        if j==1:tx(95,713,'360 × 128 vertices',37,'m')
        if j==2:eq(93,697,r'\frac{d\mathbf{x}}{ds}=\frac{\mathbf{B}}{|\mathbf{B}|}',63,553)
    if k==5:
        if j==0:leader(1260,784,1465,853,'CFC target',cu)
        if j>0:
            leader(1254,536,1326,340,'Pure W',iron)
            leader(1701,558,1700,786,'Graphite',cream,'r')
            legend(93,677,'Tungsten · Module 2',silver)
            legend(93,747,'Graphite · End tiles',iron)
        footer(k,'OP2.1 · IPP, Wendelstein 7-X Science, Fig. 7. Nuclear Materials and Energy 37 (2023), 101514.')
        return
    if k==6:
        legend(92,619,'W · Plasma-facing surface',iron)
        legend(92,689,'CuCrZr · Heat sink',cu)
        legend(92,759,'Steel · Cooling tube',silver)
        legend(92,829,'Water · Coolant',blue)
    footer(k,['','The reconstruction uses approximate geometry for the shell and external services.','Colours distinguish the coil families. The disassembly order is illustrative.','Vacuum field for the chosen coil currents. The model omits plasma currents.','Illustrative edge emission on the Fourier geometry. Optical reference · Nuclear Fusion (2024), ad365e.','Reference target and baffle geometry. Colour identifies the plasma-facing materials.','Flight scale from the vessel contour. Transport through the tile uses local coordinates.'][k])
def flight(k,j,u):
    if k==8 and j==2:
        if u>.68:
            from collision import animate
            from lattice import transfer
            if u>.85:
                transfer((u-.85)/.15)
                return
            start();top(8, 'Geant4 · Replayed elastic collision',True);tx(90,180,'Elastic scattering on ¹⁸³W',53,'m')
            animate(1,(u-.68)/.17)
            return
        u=u/.68
    a,b=([(1,39),(40,48),(48,58)] if k==7 else [(58,117),(117,210),(210,276)])[j]
    q=interp(u,a,b);i=round(q);h=int(q);g=min(h+1,276)
    start(dissolve(flight_frame(h),flight_frame(g),q-h))
    f,s,z,t,p,x,y,r=interp(q-h,data[h-1],data[g-1])
    top(k,'' if i<=210 else 'Geant4 · History 67,335 at normal incidence',True)
    tx(90,180,titles[k] if i<=210 else 'Elastic neutron scattering in ¹⁸³W',53,'m',limit=1475)
    if k==7:
        if j==0:
            eq(960,790,r'{}^2\mathrm{H}+{}^3\mathrm{H}\longrightarrow{}^4\mathrm{He}+n+17.6\ \mathrm{MeV}',58,1370,'c')
            tx(960,879,'Deuterium nucleus in grey      /      Tritium nucleus in copper',30,'m',text,'c')
        elif j==1:
            tx(960,276,'Product momenta in the centre-of-mass frame',29,'m',text,'c')
            for m,c,tag in [(-1,ivory,'α'),(1,white,'n')]:
                x1=960+m*(39+382*u)
                ln([(960,343),(x1,343)],c,5)
                ln([(x1-m*20,331),(x1,343),(x1-m*20,355)],c,5)
                tx(x1+39*m,340,tag,36,'m',c,'c')
            dot(960,343,7,white,ink)
            eq(960,803,r'\mathbf{p}_{\alpha}=-\mathbf{p}_n,\qquad Q=(m_D+m_T-m_\alpha-m_n)c^2',53,1390,'c')
        else:
            eq(960,827,r'E_n\simeq Q\,\frac{m_{\alpha}}{m_{\alpha}+m_n}=14.1\ \mathrm{MeV}',51,1390,'c')
            x0=426;x1=1494;h=round(x0+(x1-x0)*3.5/17.6)
            ln([(x0,287),(x1,287)],sep,15)
            ln([(h-4,287),(interp(u,h-4,x0),287)],cu,15)
            ln([(h+4,287),(interp(u,h+4,x1),287)],white,15)
            tx(x0-24,287,'α   19.9 %',30,'m',ivory,'r')
            tx(x1+24,287,'n   80.1 %',30,'m')
            if i>=50:
                leader(W*x-6,H*y,1250,391,'n     14.1 MeV',white)
                tx(347,400,'α   ←   3.5 MeV',38,'m')
        footer(k,'Hypothetical D–T source. Centre-of-mass frame. Particle sizes enlarged. Filaments provide visual context.')
    else:
        tx(90,318,fmt(s,2)+' mm' if j<2 else fmt(z,5)+' mm',57,'u')
        tx(93,388,fmt(t,3)+' ns in flight' if j<2 else fmt(p,3)+' ps after entry',32,'m',text)
        if j<2:
            if j==0:eq(94,803,r'\mathbf{F}_{L}=q\mathbf{v}\times\mathbf{B}=0',51,799)
            else:eq(94,809,r'v=c\sqrt{1-\left(1+\frac{E_n}{m_nc^2}\right)^{-2}}=5.136\times10^7\ \mathrm{m/s}',46,1000)
        else:
            rect(74,772,675,842,ink);tx(93,806,'¹⁸³W     /     z = 0.988794 mm',37,'m')
        ln([(94,904),(1817,904)],'#555555',3);end=94+1723*(s/479.20000016 if j<2 else z/.988794)
        ln([(94,904),(end,904)],ivory,5);dot(end,904,6,white)
        footer(k,'Radial scale    /    1 cm marks. Playback speed changes along the path.' if j<2 else 'Independent history at the entrance plane. Enlarged particles in cutaway view. Elapsed time derived from z / v.')
