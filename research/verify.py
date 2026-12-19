"""Independent numerical checks on the archived data. Run at the repository root."""
from pathlib import Path
import math, json, h5py
import pandas as pd
import numpy as np

def read(path):
    return json.loads(Path(path).read_text())

def close(a, b, tol=1e-8):
    np.testing.assert_allclose(a, b, rtol=tol, atol=1e-11)

def nearest(x):
    """Map atoms to the closer of the two periodic simple cubic sublattices."""
    u = x/3.1652
    c = np.rint(u)
    b = np.floor(u)+.5
    body = np.sum((u-b)**2, axis=1) < np.sum((u-c)**2, axis=1)
    i,j,k = ((np.where(body[:,None], b-.5, c).astype(int)+14)%28).T
    return ((i*28+j)*28+k)*2+body

M = read('data/transport.json')
F = 365*86400*1e6/(1e4*14.1e6*1.602176634e-19)
close(F, M['fluence'])
W = M['WDT']
close(W['dpa'], W['T'][0]*.4*F/(.5*19.3/183.84*6.02214076e23*90),1e-4)
close(W['dpa'],1.039605,1e-6)
close(sum(W['H']),91.065,1e-5)
for case in Path('data/openmc').iterdir():
    item = M[case.name]
    assert len(item['tracks'])==90
    if 'mesh' in item:
        assert np.shape(item['mesh'])==(20,24)
        close(np.mean(item['mesh']),item['dpa'])
    close(np.sum(item['damage'],axis=1),item['T'])
with h5py.File('data/free-flight.h5') as f:
    seg = f['vacuum'][:]
tr = np.array(read('data/flight.json'))
assert len(tr)==276 and np.all(np.diff(tr[:,1:3],axis=0)>=0)
close(seg[1]['time']*1.e9,tr[209,3])
close(-seg[0]['r']['z']*10,tr[209,1])
event = read('data/collision.json')
x = pd.read_csv('data/geant4/replay_w.csv').iloc[0]
assert x.id==event['event']==67335 and x.A==event['target_A']==183
close(x.T_eV,event['recoil_eV'])
close([x.ux,x.uy,x.uz],event['recoil_direction'])
close([x.x_mm,x.y_mm,x.z_mm],event['vertex_mm'])
close(x.z_mm,tr[-1,2])
ray = pd.read_csv('data/geant4/replay_tracks.csv').iloc[1]
close([ray.x1,ray.y1,ray.z1],event['exit_mm'])
close(x.outgoing_MeV,event['neutron_out_MeV'])
d = np.subtract(event['exit_mm'],event['vertex_mm'])
angles = np.degrees([math.atan2(np.linalg.norm(d[:2]),d[2]),math.acos(x.uz)])
close(angles,[9.16,85.4],3e-4)
e = pd.read_csv('data/geant4/events.csv.gz')
assert len(e)==200000 and sum(e.first_layer==0)==30374
r = pd.read_csv('data/recoils.csv')
assert len(r)==16097
T = np.r_[r['T'],x.T_eV]
ep = T/(86.931*74**(7/3))
td = T/(1+.1337*74**(2/3)/np.sqrt(183.84)*(3.4008*ep**(1/6)+.40244*ep**.75+ep))
N = td/175
N[td<175]=1
N[td<70]=0
arc = N*.12+.88*N**.44
close(r.N,N[:-1])
close(r.arc,arc[:-1])
close(r.Td,td[:-1])
close([r.N.mean(),r.arc.mean()],[93.5026973,15.9347157])
v = np.array(Path('research/lammps/kick.in').read_text().split()[3:6],float)
close(v/np.linalg.norm(v),event['recoil_direction'])
close(.5*183.84*1.6605390666e-27*np.sum((v*100)**2)/1.602176634e-19,td[-1],1e-6)
print('NRT dpa',W['dpa'],W['sigma'],'angles',angles,'damage energy (eV)',td[-1])
for i,(peak,final) in enumerate([(0,0),(31,3),(23,5),(34,10),(37,10)]):
    positions = np.loadtxt(f'data/end{i}.dump.gz' if i else 'data/thermal.dump.gz',skiprows=9)[:,1:4]
    assert positions.shape==(43904,3)
    occupancy = np.bincount(nearest(positions),minlength=43904)
    assert np.count_nonzero(occupancy==0)==np.maximum(0,occupancy-1).sum()==final
    if i:
        m = np.load(f'data/md{i}.npz')
        assert m['ws'][-1]==final and m['ws'].max()==peak
        # Reference sites are repeated once per SIA. One diamond can stand for two.
        multiple = 0
        for n, vac, inter in zip(m['ws'], m['vac'], m['inter']):
            empty = nearest(vac[:n])
            sites, counts = np.unique(nearest(inter[:n]), return_counts=True)
            assert len(np.unique(empty)) == counts.sum() == n
            assert not np.intersect1d(empty, sites).size
            assert np.all(counts <= 2)
            multiple += int(np.any(counts > 1))
        assert multiple == [15, 1, 0, 0][i - 1]
        # Check the final marker positions against the independent full-cell dump.
        np.testing.assert_array_equal(np.sort(empty), np.flatnonzero(occupancy == 0))
        np.testing.assert_array_equal(sites, np.flatnonzero(occupancy > 1))
        np.testing.assert_array_equal(counts, occupancy[sites] - 1)
        if i == 1:
            sample = 65  # 11:04 in the full film
            close(m['t'][sample], 0.05446362417846384)
            n = m['ws'][sample]
            _, counts = np.unique(nearest(m['inter'][sample, :n]), return_counts=True)
            assert n == 9 and sorted(counts) == [1] * 7 + [2]
    print('thermal control' if not i else f'cascade {i}',final,'residual pairs')
z = np.load('data/zoom.npz')
site = nearest(z['sites'])
j = int(z['j'][0])
assert z['id'][int(z['target'])]==33014
for k,pair in [(j,[2,0]),(j+1,[1,1])]:
    ix = nearest(z['xyz'][k])
    close(np.bincount(ix,minlength=43904)[site],pair)
    assert ix[int(z['target'])]==site[k-j]
a = pd.read_csv('data/relaxation.csv')
close(a.deltaV_ppm,(a.volume_A3/a.volume_A3[0]-1)*1e6)
timeline = read('film/timeline.json')
duration = sum(p['duration'] for p in timeline)
assert len(timeline)==44 and all(t['start']==sum(v['duration'] for v in timeline[:i]) and
    t['cuts'][0]==0 and t['cuts'][-1]==t['duration'] for i,t in enumerate(timeline))
cues = read('voice/cues.json')
assert all(0<=b<e<=duration for b,e,*_ in cues)
assert all(a[1]<=b[0] for a,b in zip(cues,cues[1:]))
assert ' '.join(s[2] for s in cues)==' '.join(Path('voice/narration.txt').read_text().split())
# Each visual section has a spoken explanation wholly inside its time window.
sections = {(k, j): [] for k, chapter in enumerate(timeline)
            for j in range(len(chapter['cuts']) - 1)}
for start, end, sentence, k, j in cues:
    t = timeline[k]
    left, right = t['cuts'][j:j+2]
    assert t['start'] + left <= start < end <= t['start'] + right
    sections[k, j].append(sentence)
script = [row for row in Path('voice/narration.txt').read_text().splitlines() if row]
assert [' '.join(sentences) for sentences in sections.values()] == script
guide = Path('notes/SOURCES.md').read_text()
assert all(row in guide for row in script)
spanish = read('voice/es-cues.json')
assert all(a[1] <= b[0] for a,b in zip(spanish,spanish[1:]))
spanish_sections = {pair: [] for pair in sections}
for start, end, sentence, k, j in spanish:
    t = timeline[k]
    left, right = t['cuts'][j:j+2]
    assert t['start'] + left <= start < end <= t['start'] + right
    spanish_sections[k, j].append(sentence)
script_es = [row for row in Path('voice/narration-es.txt').read_text().splitlines() if row]
assert [' '.join(sentences) for sentences in spanish_sections.values()] == script_es
print('All numerical checks passed. English and Spanish cues',len(cues),len(spanish))
