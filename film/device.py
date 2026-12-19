import layout as P
from layout import *
data=np.array(read('data/flight.json'))
profiles=np.load('data/surfaces.npz')
lines=np.loadtxt('data/field.csv',skiprows=1,delimiter=',')
from pixels import dissolve
def emission(u,x=1305,y=554,w=1378):
    from plasma import plasma
    return mount(plasma(u,w==1125),x,y)
def trace_field(u):
    cam=np.array([16.,-23.,14.]);dest=np.array([0,0,-.3])
    z=(cam-dest)/np.linalg.norm(cam-dest);x=np.cross([0,0,1],z);x/=np.linalg.norm(x);y=np.cross(z,x)
    for i in range(5):
        a=lines[lines[:,0]==i,2:5]-cam
        f=1680/(-a@z)
        pts=np.c_[1304+f*(a@x),558-f*(a@y)]
        v=(.1+.9*u)*(len(pts)-1)
        last=min(len(pts)-2,int(v))
        head=interp(v-last,pts[last],pts[last+1])
        pts=np.vstack([pts[:last+1],head])
        last+=1
        ln(pts[:last+1],['#c39875','#819aa5','#a7827b','#e8ca92','#b3beb5'][i],2)
        ln(pts[max(0,last-19):last+1].tolist(),[ivory,cream,white,cu,silver][i],5);dot(*pts[last],9,white,ink)
        if not i:
            seg=lines[lines[:,0]==0];ray=interp(v-(last-1),seg[last-1],seg[last])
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
@cache(8)
def falloff(x,y,w,h,mode):
    return grade(W,H,mode).crop((x,y,x+w,y+h))
def mount(image,mid=1316,y=557,mode=1):
    bg=Image.new('RGB',(W,H),ink)
    x=mid-image.width//2;y-=image.height//2
    bg.paste(image,(x,y),falloff(x,y,*image.size,mode))
    return bg
@cache(1)
def overhead():
    from instrument import view
    return view(2,1,0.)
def machine(k,j,u):
    if k==0:
        from nuclear import intro
        return intro(j,u)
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
    from instrument import view,panel
    if k==4 and j==0 or k==3 and j==2:bg=None
    elif (k,j)==(4,1):bg=emission(u)
    elif (k,j)==(4,2):bg=dissolve(Image.new('RGB',(W,H),ink),emission(u,1304,558,1125),.58)
    elif (k==5 and j>0) or k==6:
        image,project,spread=panel(k,j,u)
        bg=mount(image)
        def coord(x,y,z):return project([x,y,z])+[692,173]
    elif k==2 and j==1:bg=mount(overhead(),1314,524)
    else:bg=mount(view(k,j,u))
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
                ln([(1314,524),(1314+301*cos(t),524+301*sin(t))],ivory,3)
            theta=np.linspace(-pi/2,(-.5+.4*u)*pi,90)
            ln(np.c_[1314+180*np.cos(theta),524+180*np.sin(theta)],ivory,4)
            t=-pi/2+u*2*pi/5
            ln([(1314,524),(1314+297*cos(t),524+297*sin(t))],white,4)
            dot(1314+297*cos(t),524+297*sin(t),10,ivory,ink)
            tx(1314,573,fmt(72*u,1)+'°',30,'u',white,'c')
            eq(95,687,r'5(10+4)=70',56,591)
        if j==2:
            legend(93,650,'Nonplanar   /   108 turns',cu);legend(93,721,'Planar   /   36 turns',sage)
    if k==3:
        if j==1:
            a1=-1.19+.33*u;e1=.405+.11*u
            dist=27-5.98639*cos(a1)*cos(e1)
            x=1316-624*2.54*5.98639*sin(a1)/dist
            y=557+624*2.54*5.98639*sin(e1)*cos(a1)/dist
            leader(x,y,1582,833,'R = 5.98639 m',ivory,'r')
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
            ln(v.tolist()+[v[0]],ivory,5);tx(1328,881,'φ = '+fmt(u*72,2)+'°',34,'u',white,'c')
            eq(92,636,r'R=\sum_{m,n}R_{mn}\cos(m\theta-5n\varphi)',48,594)
            eq(92,766,r'Z=\sum_{m,n}Z_{mn}\sin(m\theta-5n\varphi)',48,594)
        if j==1:tx(95,713,'360 × 128 vertices',37,'m')
        if j==2:eq(93,697,r'\frac{d\mathbf{x}}{ds}=\frac{\mathbf{B}}{|\mathbf{B}|}',63,553)
    if k==5:
        if j==0:tx(1316,876,'Plasma vessel    /    divertor cutaway',27,'m',silver,'c')
        if j>0:
            leader(*coord(-25.5,0,17+spread*31),1326,340,'Pure W',iron)
            leader(*coord(127.5,0,20+spread*31),1700,822,'Graphite',cream,'r')
            legend(93,677,'Tungsten · Module 2',silver)
            legend(93,747,'Graphite · End tiles',iron)
        footer(k,'OP2.1 · IPP, Wendelstein 7-X Science, Fig. 7. Nuclear Materials and Energy 37 (2023), 101514.')
        return
    if k==6:
        leader(*coord(25.5,-15,17+spread*31),1414,320,'W',silver)
        leader(*coord(-25.5,-50,6),1016,823,'CuCrZr',cu,'r')
        leader(*coord(76.5,-50,-14*spread),1640,871,'Water',blue)
        legend(92,619,'W · Plasma-facing surface',iron)
        legend(92,689,'CuCrZr · Heat sink',cu)
        legend(92,759,'Steel · Cooling tube',silver)
        legend(92,829,'Water · Coolant',blue)
    footer(k,['','The reconstruction uses approximate geometry for the shell and external services.','Colours distinguish the coil families. The disassembly order is illustrative.','Vacuum field for the chosen coil currents. The model omits plasma currents.','Illustrative edge emission on the Fourier geometry. Optical reference · Nuclear Fusion (2024), ad365e.','Reference target and baffle geometry. Colour identifies the plasma-facing materials.','Flight scale from the vessel contour. Transport through the tile uses local coordinates.'][k])
def flight(k,j,u):
    from nuclear import fusion
    if k==7:return fusion(j,u)
    phase=u
    if j==2:
        if u>.855:
            from lattice import transfer
            transfer((u-.855)/.145)
            return
        u=min(u/.68,1.)
    a,b=[(1,117),(117,210),(210,276)][j]
    if not j:
        s=data[116,1]*u
        t=data[116,3]*u
        z=p=0
    else:
        q=interp(u,a,b);h=int(q);g=min(h+1,276)
        _,s,z,t,p,_,_,_=interp(q-h,data[h-1],data[g-1])
    start()
    from nuclear import flight_view,impact
    if j<2:flight_view(s)
    else:
        impact(.64*min(1,z/.988794)+.36*sat((phase-.68)/.175),np.array([765,211]))
        if phase>=.68:
            info(92,542,'1,997.5 eV','Kinetic energy transferred to the tungsten nucleus.',45,577)
    top(k,'' if j<2 else 'Geant4 · History 67,335 at normal incidence',True)
    tx(90,180,titles[k] if j<2 else 'Elastic neutron scattering in ¹⁸³W',53,'m',limit=1475)
    tx(90,318,fmt(s,2)+' mm' if j<2 else fmt(z,5)+' mm',57,'u')
    tx(93,388,fmt(t,3)+' ns in flight' if j<2 else fmt(p,3)+' ps after entry',32,'m',text)
    if j<2:
        if j==0:eq(94,803,r'\mathbf{F}_{L}=q\mathbf{v}\times\mathbf{B}=0',51,799)
        else:eq(94,809,r'v=c\sqrt{1-\left(1+\frac{E_n}{m_nc^2}\right)^{-2}}=5.136\times10^7\ \mathrm{m/s}',46,1000)
    else:
        rect(74,772,675,842,ink);tx(93,806,'¹⁸³W     /     z = 0.988794 mm',37,'m')
    ln([(94,904),(1817,904)],'#555555',3);end=94+1723*(s/479.20000016 if j<2 else z/.988794)
    ln([(94,904),(end,904)],ivory,5);dot(end,904,6,white)
    footer(k,'Radial scale    /    1 cm marks. The camera follows the neutron. Playback speed varies.' if j<2 else 'Independent history at the entrance plane. Enlarged particles in cutaway view. Clock stops at the collision. Outgoing paths are rescaled.')
