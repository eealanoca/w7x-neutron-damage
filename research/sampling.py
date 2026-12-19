"""Check new integration-step samples against the original full-box W trajectory."""
import sys
from pathlib import Path
import numpy as np
from trajectory import nearest,frames,sites

root=Path(sys.argv[1])/'work'
dest=Path('data/dense');dest.mkdir(exist_ok=True)

def validate(n):
    full=np.load(f'data/md{n}.npz')
    ts=[];steps=[];positions=[];energies=[]
    for t,step,ids,x,e in frames(root/f'atoms{n}.dump'):
        ts.append(t);steps.append(step)
        positions.append(x)
        energies.append(e)
    assert step==(6700 if n==1 else 6800)
    x=np.array(positions);ke=np.array(energies)
    I=np.searchsorted(steps,full['step'])
    np.testing.assert_array_equal(np.array(steps)[I],full['step'])
    np.testing.assert_allclose(np.array(ts)[I],full['t'],rtol=1e-9)
    mi,ai,bi=np.intersect1d(ids,full['id'],return_indices=True)
    residual=np.max(abs(x[I][:,ai]-full['xyz'][:,bi]/500))
    assert residual<.0011,residual
    print(n,'samples',len(ts),'atoms',len(ids),'maximum coordinate discrepancy',residual,flush=True)
    np.savez_compressed(dest/f'focus{n}.npz',step=steps,t=ts,id=ids,xyz=np.rint(x*1000).astype('i2'),energy=ke.astype('f2'))
    if n==1:
        pka=int(full['pka']);p=np.flatnonzero(ids==pka)[0]
        initial=nearest(x[0]);site0=initial[p]
        for f,pos in enumerate(x):
            idx=nearest(pos)
            if idx[p]!=site0:
                site1=idx[p]
                partner=ids[initial==site1]
                print('First departure',pka,f,ts[f],sites[site0],sites[site1],partner,flush=True)
                print('Initial occupancies',[(k,np.bincount(nearest(x[k]),minlength=len(sites))[[site0,site1]].tolist()) for k in range(f-3,f+32,3)])
                break
        actual=np.array([nearest(z)[p] for z in x[:200]])
        print('Site changes',np.flatnonzero(np.diff(actual))+1)
        np.savez_compressed(dest/'birth.npz',id=ids,xyz=x[:170].astype('f4'),sites=sites[[site0,site1]],pka=p,t=ts[:170],
                           co=np.array([np.bincount(nearest(frame),minlength=len(sites))[[site0,site1]] for frame in x[:170]]))
def closeup():
    z=np.load('data/zoom.npz')
    sitesAB=nearest(z['sites']);target=int(z['target'])
    time=[];xyz=[];co=[]
    with open(root/'transfer.dump') as f:
        while f.readline():
            t=float(f.readline());f.readline();step=int(f.readline());f.readline();count=int(f.readline())
            for _ in range(5):f.readline()
            q=np.loadtxt(f,max_rows=count)
            assert q[target,0]==33014
            if 1100<=step<=1600:
                idx=nearest(q[:,1:])
                time.append(t);xyz.append(q[:,1:]);co.append(np.bincount(idx,minlength=len(sites))[sitesAB])
                if step%4==0:np.testing.assert_allclose(q[:,1:],z['xyz'][step//4],atol=2e-6)
    co=np.array(co)
    changing=np.flatnonzero((co[:-1]==[2,0]).all(1)&(co[1:]==[1,1]).all(1))
    print('Local occupancy transition',[(j+1100,time[j],time[j+1]) for j in changing])
    assert len(time)==501 and len(changing)==1
    np.savez_compressed(dest/'return.npz',t=time,xyz=np.array(xyz,'f4'),co=co,sites=z['sites'],id=z['id'],target=target,j=changing)
if __name__=='__main__':
    for s in sys.argv[2:]:
        if s=='zoom':closeup()
        else:validate(int(s))
