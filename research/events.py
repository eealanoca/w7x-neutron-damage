"""Recompute the two narrated changes in local site occupancy from the published arrays."""
import json
from pathlib import Path
import numpy as np
from trajectory import nearest,sites

def events():
    for i in range(1,5):
        d=np.load(f'data/dense/focus{i}.npz')
        m=np.load(f'data/md{i}.npz')
        off=np.searchsorted(d['step'],m['step'])
        np.testing.assert_array_equal(d['step'][off],m['step'])
        np.testing.assert_allclose(d['t'][off],m['t'],rtol=1e-9)
        _,col,local=np.intersect1d(m['id'],d['id'],return_indices=True)
        assert len(col)==len(d['id'])
        np.testing.assert_allclose(d['xyz'][off][:,local]/1000,m['xyz'][:,col]/500,rtol=0,atol=.00151)
        assert np.isfinite(d['energy']).all()
        assert np.ptp(d['t'])>10 and np.all(np.diff(d['t'])>0)
        assert int(m['pka']) in d['id']
    for name,atom,neighbour,before,after in [
        ('birth',32957,33013,(1,1),(0,2)),('return',33014,33798,(2,0),(1,1))]:
        z=dict(np.load('data/dense/'+name+'.npz'))
        j=int(z['pka' if name=='birth' else 'target'])
        assert z['id'][j]==atom
        ab=nearest(z['sites'])
        occ=[];track=[]
        for q in z['xyz']:
            idx=nearest(q)
            occ.append([(idx==key).sum() for key in ab])
            track.append(idx[j])
        np.testing.assert_array_equal(occ,z['co'])
        occ=np.array(occ);track=np.array(track)
        transitions,=np.where((track[:-1]==ab[0])&(track[1:]==ab[1])&
                               (occ[:-1]==before).all(1)&(occ[1:]==after).all(1))
        assert len(transitions)==1
        i=int(transitions[0]);rows=[]
        for step in (i,i+1):
            idx=nearest(z['xyz'][step])
            members=[z['id'][idx==s].tolist() for s in ab]
            assert set(sum(members,[]))=={atom,neighbour}
            rows.append(dict(sample=step,time_fs=float(z['t'][step]*1000),
                occupants=members,occupancy=occ[step].tolist(),atom_position_angstrom=z['xyz'][step,j].tolist()))
        yield dict(event=name,atom=atom,reference_sites_angstrom=z['sites'].tolist(),
                   records=rows,interval_fs=rows[1]['time_fs']-rows[0]['time_fs'])
if __name__=='__main__':
    print(json.dumps(list(events()),indent=2))
