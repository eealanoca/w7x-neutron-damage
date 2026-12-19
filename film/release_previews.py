"""Extract the README loops from the final v1.4.0 films at the given source clocks."""
import argparse
import concurrent.futures as futures
import shutil
import subprocess
import tempfile
from pathlib import Path

# The 60 fps source is sampled in presentation order. The time and colour scales
# inside a crop are rendered by the film itself. No frame synthesis or reversal.
CLIPS = {
    # filename: chapter, seconds in chapter, stride, frames
    'cascade': ('cascadas', 77, 12, 92),
    'recovery': ('cascadas', 152, 15, 124),
    'pinning': ('tungsteno', 217, 15, 116),
    'vickers': ('tungsteno', 248.5, 14, 119),
    'mesh': ('tungsteno', 382.6, 6, 120),
    'thermal': ('tungsteno', 426.3, 6, 120),
}

def extract(job):
    name, folder, output = job
    film, start, stride, count = CLIPS[name]
    source = folder / f'W7X-{film}-ES-EN.mp4'
    rect = '1080:648:778:252' if film == 'cascadas' else '1120:672:72:240'
    vf = (f"[0:v]select='not(mod(n,{stride}))',setpts=N/(20*TB),"
          f"crop={rect},scale=470:282:flags=lanczos,split[a][b];"
          "[a]palettegen=max_colors=224:stats_mode=full[p];"
          "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
    dest = output / f'{name}.gif'
    with tempfile.TemporaryDirectory() as t:
        temp = Path(t) / 'render.gif'
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-threads', '3',
                        '-ss', str(start), '-t', str(stride*count/60), '-i', str(source),
                        '-filter_complex_threads', '1', '-filter_complex', vf, '-an', '-sn',
                        '-r','20','-frames:v',str(count),'-loop','0', str(temp)],check=True)
        if shutil.which('gifsicle'):
            subprocess.run(['gifsicle','-O2','--lossy=32',str(temp),'-o',str(dest)],check=True)
        else:
            shutil.copyfile(temp, dest)
    print(name, dest.stat().st_size, flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path,help='Directory with both bilingual chapter MP4s')
    parser.add_argument('--out',type=Path,default=Path('notes/animations'))
    parser.add_argument('--jobs',type=int,default=2)
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    with futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(extract,[(name,args.folder,args.out) for name in CLIPS]))
