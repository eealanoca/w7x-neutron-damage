"""Check OpenMC tallies against raw batch sums and derive the film data."""
from pathlib import Path
import pandas as pd,json,numpy as np,h5py
F=365*86400*1e6/(1e4*14.1e6*1.602176634e-19)
r=Path('data/openmc')
def absorb(tag):
 p=r/tag
 j=json.load(open(p/'summary.json'))
 S=np.array(j['V'])/50
 T=np.array(j['responses_damage-energy_mean'])
 err=np.array(j['responses_damage-energy_std_dev'])
 conv=.4*F/(S*np.array(j['n']))
 D=conv[0]*T[0]/90;de=conv[0]*err[0]/90
 M=np.array(j['mesh_damage-energy_mean']).reshape(20,24)*480*conv[0]/90
 V=np.array(j['V'])
 H=np.array(j['responses_heating-local_mean'])/1e3/14.1
 G=np.array(j['responses_(n,Xp)_mean'])*1e6*conv/.4
 He=np.array(j['responses_(n,Xa)_mean'])*1e6*conv/.4
 share=np.array(j['responses_(n,elastic)_mean'])/np.array(j['responses_total_mean'])
 with h5py.File(p/'statepoint.60.h5') as f:
  assert f['n_batches'][()]*f['n_particles'][()]==1200000
  for k,q in enumerate(['responses','groups','mesh'],1):
   t=f['tallies/tally '+str(k)];n=t['n_realizations'][()];b,c=t['results'][()].reshape(-1,2).T
   x=pd.read_csv(p/(q+'.csv'),skiprows=1 if k==3 else 0,float_precision='round_trip')
   np.testing.assert_allclose(x.iloc[:,-2].to_numpy(float),b/n,atol=1e-11)
   np.testing.assert_allclose(x.iloc[:,-1].to_numpy(float),np.sqrt(np.maximum(0,c/n-(b/n)**2)/(n-1)),atol=1e-11,rtol=1e-6)
 np.testing.assert_allclose(M.mean(),D,rtol=1e-8)
 flux=np.array(j['groups_flux_mean']).reshape(5,-1);dam=np.array(j['groups_damage-energy_mean']).reshape(5,-1)
 np.testing.assert_allclose(dam.sum(1),T,rtol=1e-8)
 traj=[]
 with h5py.File(p/'tracks.h5') as f:
  for t in f.values():
   i=t.attrs['offsets'][1];z=t[:i]
   traj.append([[float(q['r']['x'])*10,float(q['r']['z'])*10,float(q['E'])/1e6] for q in z])
 out=dict(T=T,err=err,elastic=share,H=H,G=G,He=He,flux=flux,damage=dam,tracks=traj)
 if tag!='Cdt':out.update(dpa=D,sigma=de,profile=M.mean(1),mesh=M)
 print(tag,round(D,6) if tag!='Cdt' else 'C',round(de,6),round(T[0],2),round(H.sum(),3),round(G[0],3),round(He[0],3))
 if tag=='WDT':print('dep',M.mean(1)[[0,-1]],'\nT',T,'\nH',H,'\nR',share,'\nFr',flux[:,-2:].sum(1)/flux.sum(1),dam[:,-2:].sum(1)/T)
 return out
x={p.name:absorb(p.name) for p in sorted(r.iterdir()) if p.is_dir()}
a=x['WDT'];b=x['control'];print('z',(a['dpa']-b['dpa'])/np.hypot(a['sigma'],b['sigma']), 'F',F)
w=pd.read_csv('data/geant4/w.csv.gz',float_precision='round_trip')
e=pd.read_csv('data/geant4/events.csv.gz');w=w[(w.track==1)&(w['first']==1)&(w.process==111)&(w.origin=='ion')]
assert len(w)==16097 and len(e)==200000
T=w.T_eV.to_numpy();ep=T/(86.931*74**(7/3))
t=T/(1+.1337*74**(2/3)/np.sqrt(183.84)*(3.4008*ep**(1/6)+.40244*ep**.75+ep))
N=np.where(t<70,0,np.maximum(1,t/175));B=N*(.88*np.maximum(1,N)**(-.56)+.12)
Q=np.mean(t)/175
a100=(T>1e5)
p=(e.first_layer==0).mean()
data=[len(T),np.median(T),N.mean(),B.mean(),N.std(ddof=1)/np.sqrt(len(N)),B.std(ddof=1)/np.sqrt(len(B)),a100.mean(),N[a100].sum()/N.sum(),B[a100].sum()/B.sum(),Q*(.88*Q**(-.56)+.12),p,-np.log(1-p)/.5]
print('G4',data, 'bias',data[9]/B.mean()-1,'maxbin',np.histogram(np.log10(T),np.linspace(-1,6,57))[0].max())
pd.DataFrame(dict(id=w.id,A=w.A,T=T,Td=t,N=N,arc=B)).to_csv(Path('data/recoils.csv'),index=False)
x.update(summary=data,fluence=F)
Path('data/transport.json').write_text(json.dumps(x,default=lambda q:q.tolist()))
