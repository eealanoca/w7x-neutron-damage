"""Recompute the Fourier boundary and vacuum field tracks from coil coordinates."""
import subprocess as sp
from pathlib import Path
import numpy as np, json
def read(p):return json.loads(Path(p).read_text())
d=read('data/geometry/w7x.json')
def tor(r,a,z):
    return np.stack(np.broadcast_arrays(r*np.cos(a),r*np.sin(a),z),axis=-1)
def fourier(phi,theta):
    r=sum(v['value']*np.cos(v['m']*theta-5*v['n']*phi) for v in d['rbc'])
    z=sum(v['value']*np.sin(v['m']*theta-5*v['n']*phi) for v in d['zbs'])
    return tor(r,phi,z)
def axis(phi):
    r=sum(v*np.cos(5*n*phi) for n,v in enumerate(d['raxis_c']))
    z=sum(v*np.sin(5*n*phi) for n,v in enumerate(d['zaxis_s']))
    return tor(r,phi,z)
def winding():
    points=[];out=[]
    for l in Path('data/geometry/coils.w7x').read_text().split('mirror NIL')[1].splitlines():
        f=l.split()
        if len(f)<4: continue
        points.append(list(map(float,f[:3])))
        if len(f)>4:
            x=np.array(points);assert np.linalg.norm(x[0]-x[-1])<1.e-5
            out.append((int(f[4]),x))
            points=[]
    assert len(out)==70
    return out
if __name__=='__main__':
    out=Path('builds/geometry')
    out.mkdir(parents=True,exist_ok=True)
    stored=np.load('data/surfaces.npz')
    phi=np.arange(360)*np.pi/180
    p=fourier(phi[:,None],np.arange(128)[None,:]*np.pi/64)
    np.testing.assert_allclose(stored['plasma'],p,atol=1e-12)
    np.testing.assert_allclose(stored['axis'],axis(phi),atol=1e-12)
    y=np.roll(p,1,0)
    z=np.roll(p,1,1)
    q=np.roll(z,1,0)
    volume=abs(np.sum((np.cross(y,q)+np.cross(q,z))*p)/6)
    radius=axis(0.)[0]
    gap=stored['vessel'][0,0,0]-radius
    print('Boundary volume (m^3)',volume,'flight scale (m)',gap)
    segments=[]
    refined=np.zeros(3)
    source=np.array([radius,0.,0.])
    for group,c in winding():
        turns=108 if group<6 else 36
        # Midpoints and current elements in SI, with mu0/(4 pi) approximated by 1e-7.
        dl=np.diff(c,axis=0)*1e-7*d['extcur'][group-1]*turns
        for f in (np.arange(8)+.5)/8:
            r=source-(c[:-1]+f*np.diff(c,axis=0))
            refined+=np.sum(np.cross(dl/8,r)/np.linalg.norm(r,axis=1)[:,None]**3,axis=0)
        segments.extend(np.c_[(c[:-1]+c[1:])/2,dl])
    assert len(segments)==6720
    np.savetxt(out/'segments.dat',np.asarray(segments))
    sp.run(['g++','-std=c++17','-O3','research/field.cpp','-o',out/'field'],check=True)
    with (out/'segments.dat').open() as f,(out/'field.csv').open('w') as g:
        sp.run([out/'field'],stdin=f,stdout=g,check=True)
    actual=np.loadtxt(out/'field.csv',delimiter=',',skiprows=1)
    reference=np.loadtxt('data/field.csv',delimiter=',',skiprows=1)
    difference=abs(np.linalg.norm(refined)-actual[0,5])*1000
    print('Centreline field (T)',actual[0,5],'quadrature change (mT)',difference)
    np.testing.assert_allclose(difference,.218,atol=.0005)
    print('Field samples',len(actual),'maximum absolute differences',np.max(abs(actual-reference),axis=0))
    np.testing.assert_allclose(actual,reference,rtol=1e-6,atol=1e-6)
