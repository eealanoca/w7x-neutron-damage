"""Rebuild compact film arrays from LAMMPS dumps or verify every archived array."""
from pathlib import Path
import argparse
import numpy as np

N=28
a=3.1652
L=a*N
index=np.indices((N,N,N,2)).reshape(4,-1).T
sites=(index[:,:3]-N//2+.5*index[:,3:])*a

def nearest(x):
    u=x/a
    corners=np.rint(u)
    body=np.floor(u)+.5
    use_body=np.sum((u-body)**2,axis=1)<np.sum((u-corners)**2,axis=1)
    i,j,k=((np.where(use_body[:,None],body-.5,corners).astype(int)+N//2)%N).T
    return ((i*N+j)*N+k)*2+use_body

def frames(path):
    with path.open() as f:
        while line:=f.readline():
            assert line.strip()=='ITEM: TIME'
            t=float(f.readline())
            assert f.readline().strip()=='ITEM: TIMESTEP'
            step=int(f.readline())
            assert f.readline().strip()=='ITEM: NUMBER OF ATOMS'
            n=int(f.readline())
            assert f.readline().startswith('ITEM: BOX BOUNDS')
            for _ in range(3):
                f.readline()
            assert f.readline().startswith('ITEM: ATOMS id x y z c_')
            rows=np.loadtxt(f,max_rows=n)
            yield t,step,rows[:,0].astype(int),rows[:,1:4],rows[:,4]

def compact(path):
    times,steps,positions,energy=[],[],[],[]
    empty,extra=[],[]
    for t,step,ids,x,ke in frames(path):
        assert np.array_equal(ids,np.arange(1,len(sites)+1))
        idx=nearest(x)
        counts=np.bincount(idx,minlength=len(sites))
        vacancies=np.flatnonzero(counts==0)
        interstitials=np.repeat(np.flatnonzero(counts>1),counts[counts>1]-1)
        assert len(vacancies)==len(interstitials)
        if not times:
            x0=x
            idx0=idx
            pka=ke.argmax()+1
            active=np.linalg.norm(x,axis=1)<30
        active|=(idx!=idx0)|(ke.astype('f4')>1)
        dx=x-x0
        positions.append((x0+(dx-L*np.rint(dx/L))).astype('f4'))
        energy.append(ke.astype('f4'))
        empty.append(sites[vacancies])
        extra.append(sites[interstitials])
        times.append(t)
        steps.append(step)
    ws=np.array(list(map(len,empty)))
    vac=np.zeros((len(ws),ws.max(),3))
    inter=np.zeros_like(vac)
    for i,n in enumerate(ws):
        vac[i,:n]=empty[i]
        inter[i,:n]=extra[i]
    xyz=np.rint(np.array(positions)[:,active]*500).astype('i2')
    return dict(t=times,step=steps,xyz=xyz,factor=500,id=ids[active],pka=pka,ws=ws,
                vac=vac,inter=inter,energy=np.array(energy)[:,active].astype('f2'))

def transfer(path):
    # Sites chosen from the primary run, in angstroms.
    pair=np.array([[.5,1.5,1.5],[1.,2.,1.]])*a
    first,second=nearest(pair)
    times,xyz,occ,track=[],[],[],[]
    for time,step,ids,x,_ in frames(path):
        if not times:
            target=int(np.flatnonzero(ids==33014)[0])
        assert ids[target]==33014
        idx=nearest(x)
        track.append(idx[target])
        occ.append(np.bincount(idx,minlength=len(sites))[[first,second]])
        times.append(time)
        xyz.append(x)
    occ=np.array(occ)
    track=np.array(track)
    j=np.flatnonzero((track[:-1]==first)&(track[1:]==second)
                     &np.all(occ[:-1]==[2,0],axis=1)&np.all(occ[1:]==[1,1],axis=1))
    assert len(j)==1
    return dict(xyz=np.array(xyz,dtype='f4'),t=times,id=ids,co=occ,sites=pair,target=target,j=j)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path,help='LAMMPS run root with build/ and work/')
    parser.add_argument('cases',nargs='*',default=['1','2','3','4','zoom'])
    parser.add_argument('--write',type=Path,help='save in an output directory instead of comparing')
    args=parser.parse_args()
    np.testing.assert_array_equal(nearest(sites),np.arange(len(sites)))
    for k in args.cases:
        assert k in ['1','2','3','4','zoom']
        stem='zoom' if k=='zoom' else 'md'+k
        path='work/zoom.dump' if k=='zoom' else 'build/trajectory.dump' if k=='1' else f'work/c{k}.dump'
        values=(transfer if k=='zoom' else compact)(args.directory/path)
        if args.write:
            args.write.mkdir(exist_ok=True,parents=True)
            np.savez_compressed(args.write/(stem+'.npz'),**values)
        else:
            with np.load('data/'+stem+'.npz') as old:
                assert set(values)==set(old.files)
                for name,value in values.items():
                    np.testing.assert_array_equal(old[name],value,err_msg=stem+'/'+name)
        print(stem,len(values['t']),'records',flush=True)
