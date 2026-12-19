"""Generate high-cadence LAMMPS inputs. Keep all original run boundaries."""
from pathlib import Path
import sys
dest=Path(sys.argv[1])
for p in ('work','data','results','build'):
    (dest/p).mkdir(parents=True,exist_ok=True)
root=Path(__file__).resolve().parent
(dest/'build/kick.in').write_bytes((root/'kick.in').read_bytes())
for number,name in enumerate(('cascade','hit2','hit3','hit4'),1):
    script=(root/(name+'.in')).read_text()
    # A fixed group selected before each impulse. Full-cell site counts are
    # calculated independently, at the original acquisition cadence.
    intro=script[:script.index('dump trajectory')]
    runs=([700,2500,3500] if number==1 else [1800,5000])
    every=([2,10,25] if number==1 else [5,25])
    out=intro+f'''region vicinity sphere 2 5 4 20 units box
group local_atoms region vicinity
dump focus local_atoms custom {every[0]} work/atoms{number}.dump id x y z c_energy
dump_modify focus time yes sort id format float %.8g
'''
    if number==1:
        out+='''region closeup sphere 2 5 4 13 units box
group zoom_atoms region closeup
dump replay zoom_atoms custom 1 work/transfer.dump id x y z
dump_modify replay time yes sort id format float %.10g
'''
    for i,run in enumerate(runs):
        if i:out+=f'dump_modify focus every {every[i]}\n'
        if i==2 and number==1:out+='undump replay\n'
        out+=f'run {run}\n'
    out+=script[script.index('write_restart',script.index('dump trajectory')):]
    (dest/f'case{number}.in').write_text(out)
