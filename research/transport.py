"""Fixed-source transport through two baffle configurations. Lengths in cm."""
from pathlib import Path
import os,openmc as mc,numpy as np,json
base=Path('builds/openmc').resolve()
def material(n,rho,c):
 m=mc.Material(name=n);m.set_density('g/cm3',rho)
 for x,v in c.items():m.add_element(x,v,percent_type='wo')
 return m
def calc(tag,E,front='W',ang=True,scale=.5,foil=.1):
 mc.reset_auto_ids()
 path=base/tag;path.mkdir(exist_ok=True,parents=True)
 os.chdir(path)
 w=material('W',19.3,{'W':1}) if front=='W' else material('Graphite',1.8,{'C':1})
 g=material('Contact',1.,{'C':1})
 cu=material('CuCrZr',8.9,{'Cu':.991,'Cr':.008,'Zr':.001})
 ss=material('Steel',8.,{'Fe':.64,'Cr':.18,'Ni':.14,'Mo':.03,'Mn':.01})
 water=material('Water',1.,{'H':2.01588/18.01528,'O':15.9994/18.01528})
 # Local 50 by 100 mm footprint, 12 mm tube recessed 6 mm into CuCrZr.
 z0=scale+foil+1.1
 b=+mc.XPlane(x0=-2.5,boundary_type='vacuum') & -mc.XPlane(x0=2.5,boundary_type='vacuum') & +mc.YPlane(y0=-5,boundary_type='vacuum') & -mc.YPlane(y0=5,boundary_type='vacuum')
 z=[mc.ZPlane(z0=u,boundary_type='vacuum' if i in [0,4] else 'transmission') for i,u in enumerate([0,scale,scale+foil,z0,z0+.601])]
 o=mc.YCylinder(x0=0,z0=z0,r=.6);i=mc.YCylinder(x0=0,z0=z0,r=.5)
 m=[w,g,cu,ss,water,None]
 reg=[+z[0]&-z[1],+z[1]&-z[2],+z[2]&-z[3]&+o,+z[2]&-z[4]&-o&+i,+z[2]&-z[4]&-i,+z[3]&-z[4]&+o]
 cl=[mc.Cell(fill=v,region=b & reg[l]) for l,v in enumerate(m)]
 model=mc.Model();model.geometry=mc.Geometry(cl)
 S=model.settings;S.run_mode='fixed source';S.batches=60;S.particles=20000
 S.seed=712501+sum(ord(c) for c in tag)*7
 a=mc.stats.PolarAzimuthal(mu=mc.stats.PowerLaw(0,1,1),reference_uvw=(0,0,1)) if ang else mc.stats.Monodirectional((0,0,1))
 S.source=mc.IndependentSource(space=mc.stats.CartesianIndependent(mc.stats.Uniform(-2.5,2.5),mc.stats.Uniform(-5,5),mc.stats.Discrete([1e-8],[1.])),angle=a,energy=mc.stats.Discrete([E*1e6],[1.]))
 S.track=[(1,1,v) for v in range(1,91)]
 c=mc.CellFilter(cl[:5]);t=mc.Tally(name='responses');t.filters=[c]
 t.scores=['flux','total','elastic','damage-energy','heating-local','H1-production','He4-production']
 e=mc.Tally(name='groups');e.filters=[c,mc.EnergyFilter(np.r_[0,np.geomspace(1.,2e7,80)])];e.scores=['flux','damage-energy']
 mesh=mc.RegularMesh();mesh.lower_left=(-2.5,-5,0);mesh.upper_right=(2.5,5,scale);mesh.dimension=(24,1,20)
 p=mc.Tally(name='mesh');p.filters=[mc.MeshFilter(mesh)];p.scores=['damage-energy']
 model.tallies=mc.Tallies([t,e,p]);model.export_to_xml()
 mc.run(threads=4)
 vol=[50*scale,50*foil,55-1.8*np.pi,10*np.pi*.11,10*np.pi*.25]
 out=dict(tag=tag,energy_MeV=E,thickness_cm=scale,contact_cm=foil,angular=ang,V=vol,n=[sum(x.get_nuclide_atom_densities().values())*1e24 for x in m[:-1]])
 with mc.StatePoint('statepoint.60.h5') as f:
  for name in ['responses','groups','mesh']:
   t=f.get_tally(name=name)
   t.get_pandas_dataframe().to_csv(name+'.csv',index=False)
   for score in t.scores:
    for v in ['mean','std_dev']:
     out[name+'_'+score+'_'+v]=t.get_values(scores=[score],value=v).ravel().tolist()
 Path('summary.json').write_text(json.dumps(out))
 print(tag,out['responses_damage-energy_mean'],flush=True)
import sys
for args in [('WDT',14.1),('WDD',2.45),('Wnormal',14.1,'W',False),('Cdt',14.1,'C',True,.8),('W4',14.1,'W',True,.4),('W6',14.1,'W',True,.6),('control',14.1),('Wmin',14.1,'W',True,.5,.001)]:
 if len(sys.argv)==1 or args[0] in sys.argv[1:]:calc(*args)
