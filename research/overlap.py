"""Verify that four recoil records, target atoms and imposed velocities agree."""
from pathlib import Path
import pandas as pd
import numpy as np
import sys

impulses=pd.read_csv('data/impulses.csv')
replay=pd.read_csv('data/geant4/replay_w.csv').iloc[0]
library=pd.read_csv('data/geant4/overlap.csv.gz')
assert len(impulses)==4
if len(sys.argv)==2:
    base=Path(sys.argv[1])
    assert (base/'batch1_incident.state').read_bytes()==Path('data/geant4/incident.state').read_bytes()
    raw=pd.concat([pd.read_csv(base/f'batch{i}_w.csv') for i in range(4)],ignore_index=True)
    sub=raw[(raw['first']==1)&(raw.process==111)&(raw.origin=='ion')&(raw.z_mm>.5)&(raw.z_mm<1.5)]
    pd.testing.assert_frame_equal(sub.reset_index(drop=True),library)
points=[[-6.,3.,3.],[6.,-6.,-3.],[0.,6.,6.]]
seen=[]
for i,r in impulses.iterrows():
    if i==0:
        primary=replay
        script='kick.in'
    else:
        eligible=library[~library.id.isin(seen)]
        target=[1500.,2500.,2000.][i-1]
        primary=eligible.loc[(eligible.T_eV-target).abs().idxmin()]
        previous=np.loadtxt(f'data/end{i}.dump.gz',skiprows=9)
        atom=previous[np.argmin(np.linalg.norm(previous[:,1:]-points[i-1],axis=1)),0]
        assert atom==r.pka_atom_id
        script=f'hit{i+1}.in'
    assert primary.id==r.event_id and primary.A==r.A and primary.Z==74
    seen.append(primary.id)
    for field in ['T_eV','ux','uy','uz']:
        np.testing.assert_allclose(r[field],primary[field],rtol=1e-8)
    epsilon=r.T_eV/(86.931*74**(7/3))
    g=3.4008*epsilon**(1/6)+.40244*epsilon**.75+epsilon
    td=r.T_eV/(1+.1337*74**(2/3)*g/np.sqrt(183.84))
    np.testing.assert_allclose(td,r.Td_eV,rtol=1e-10)
    speed=np.sqrt(2*td*1.602176634e-19/(183.84*1.6605390666e-27))/100
    lines=(Path('research/lammps')/script).read_text().splitlines()
    v=next(line for line in lines if line.startswith('velocity ')).split()[3:6]
    np.testing.assert_allclose(np.array(v,float),speed*np.array([r.ux,r.uy,r.uz]),rtol=1e-8)
    with np.load(f'data/md{i+1}.npz') as m:
        assert m['pka']==r.pka_atom_id
    print('Impulse',i+1,'Geant4 event',int(primary.id),'atom',int(r.pka_atom_id),'damage energy (eV)',td)
box=np.cumsum(impulses.Td_eV)/(225*43904)
np.testing.assert_allclose(box,pd.read_csv('data/relaxation.csv').box_dpa.iloc[1:],rtol=1e-8)
