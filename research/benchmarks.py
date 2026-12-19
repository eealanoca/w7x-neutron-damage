"""Cross-check reported quantities and material responses against the raw records."""
from pathlib import Path
import json, h5py, numpy as np, pandas as pd, sys

def close(x,y,rtol=1e-8,atol=1e-11):
    np.testing.assert_allclose(x,y,rtol=rtol,atol=atol)

film=json.loads(Path('data/transport.json').read_text())
energy=14.1e6*1.602176634e-19
current=1e6/energy/1e4
fluence=current*86400*365
close(fluence,film['fluence'])
for case in sorted(Path('data/openmc').iterdir()):
    meta=json.loads((case/'summary.json').read_text())
    record=film[case.name]
    with h5py.File(case/'statepoint.60.h5') as f:
        for idx,name in enumerate(('responses','groups','mesh'),1):
            group=f['tallies/tally '+str(idx)]
            batches=group['n_realizations'][()]
            assert batches==60
            sums,squares=group['results'][()].reshape(-1,2).T
            means=sums/batches
            sigmas=np.sqrt(np.maximum(0,squares/batches-means**2)/(batches-1))
            table=pd.read_csv(case/(name+'.csv'),skiprows=[1] if name=='mesh' else None,float_precision='round_trip')
            close(means,table['mean'])
            close(sigmas,table['std. dev.'],rtol=1e-6)
            for k in table.score.unique():
                selected=table.score==k
                close(means[selected],meta[f'{name}_{k}_mean'])
                close(sigmas[selected],meta[f'{name}_{k}_std_dev'],rtol=1e-6)
            if idx==1:
                score=table.pivot(index='cell',columns='score',values='mean')
            if idx==2:
                edge=table['energy low [eV]'].unique()[-2]
                close(edge,13.07e6,rtol=.0005)
    layer_area=50.
    areal_atoms=np.array(meta['n'])*np.array(meta['V'])/layer_area
    close(record['elastic'],score['(n,elastic)']/score['total'])
    close(record['T'],score['damage-energy'])
    close(record['H'],score['heating-local']*current*1.602176634e-19*10)
    for key,response in zip(('G','He'),('(n,Xp)','(n,Xa)')):
        close(record[key],score[response]*fluence*1e6/areal_atoms)
    if case.name!='Cdt':
        close(record['dpa'],fluence/areal_atoms[0]*score.at[1,'damage-energy']/225)
        close(record['sigma'],fluence/areal_atoms[0]*record['err'][0]/225)
        close(record['mesh'],means.reshape(20,24)*480*fluence/areal_atoms[0]/225)
    print(case.name,'integral, group and 480 spatial scores verified')
w=film['WDT']
close(w['elastic'][-1],.9139,rtol=.0001)
close(w['H'][0]/5,7.51,rtol=.001)
c=film['control']
z=abs(w['dpa']-c['dpa'])/np.hypot(w['sigma'],c['sigma'])
close(z,1.13,rtol=.005)
close(np.array(w['profile'])[[0,-1]],[1.283,.858],rtol=.001)
nmass=939.56542052
v=299792458*np.sqrt(1-(1+14.1/nmass)**-2)
ray=np.array(json.loads(Path('data/flight.json').read_text()))
close(ray[209,1]*1e6/v,ray[209,3],rtol=1e-5)
close(ray[-1,2]*1e9/v,ray[-1,4],rtol=1e-5)
close(14.1*4*184/185**2*1000,303,rtol=.002)
print('Flight in ns, local flight in ps',ray[209,3],ray[-1,4])
print('Current per cm2 s',current,'fluence per cm2',fluence,'comparison z',z)
if len(sys.argv)>1:
    root=Path(sys.argv[1])
    data=pd.read_csv('data/relaxation.csv')
    for i in range(5):
        line=next(x for x in (root/f'relax{i}.log').read_text().splitlines() if x.startswith('V_FINAL '))
        volume,pressure,potential,fmax=map(float,line.split()[1:])
        if i==0:
            ref=potential
        row=data.iloc[i]
        close([volume,pressure,potential-ref,fmax],[row.volume_A3,row.pressure_bar,row.delta_E_eV,row.fmax])
    print('All zero-pressure minimizations agree.')
