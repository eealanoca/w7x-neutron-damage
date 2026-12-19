"""Build the README animations from the film's geometry and recorded trajectories.

Run from the repository root with an EGL context and FFmpeg on PATH.
"""
import argparse
from math import cos, pi, sin
from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageDraw
import collision
import instrument
import lattice
import layout
import nuclear
import particles

DEST = Path('notes/animations')
FPS = 20
PANEL = (440, 264)
DOWNSAMPLE = Image.Resampling.LANCZOS


def assembly(t):
    """A periodic orbit with three nested cut planes. All parts stay in place."""
    phase = 2 * pi * t + 1.36
    opening = (1 - cos(phase)) / 2
    cut = .72 * instrument.ease((opening - .10) / .85)
    yaw = -1.07 + .285 * sin(phase)
    tilt = .36 + .20 * opening
    zoom = 2.35 + .26 * instrument.ease(cut / .45)
    device, _ = instrument.render(yaw, tilt, zoom, cut=cut)
    canvas = Image.new('RGB', (1800, 730), layout.ink)
    canvas.paste(device, (566, -55))
    draw = ImageDraw.Draw(canvas)

    def write(x, y, text, font, size, colour):
        f = layout.font(size, font)
        if f.getlength(text) > 615:
            f = layout.font(int(size * 615 / f.getlength(text)), font)
        draw.text((x, y), text, fill=colour, font=f, anchor='lm')

    write(76, 119, 'GREIFSWALD   /   GERMANY', 'u', 24, '#b8babe')
    write(70, 216, 'Wendelstein 7-X', 'h', 80, '#f5f3f0')
    write(76, 298, 'Five field periods   ·   70 coils', 'r', 39, '#c1c2c6')
    draw.line((76, 367, 568, 367), fill='#4b4c50', width=2)
    for row, (colour, name) in enumerate([
        ('#a2acb9', 'Cryostat and ports'),
        ('#d39668', '50 non-planar coils'),
        ('#88b4a4', '20 planar coils'),
        ('#d9dbe1', 'Plasma vessel'),
    ]):
        y = 426 + 65 * row
        draw.line((78, y, 115, y), fill=colour, width=6)
        write(143, y, name, 'm', 34, '#e3e2e0')
    return canvas.resize((900, 365), DOWNSAMPLE)


def reaction(t):
    layout.start()
    nuclear.reaction(t, (0, 0))
    return layout.im.crop((0, 7, 1060, 643)).resize(PANEL, DOWNSAMPLE)


def scattering(t):
    layout.start()
    before = t < .39
    collision.animate(0 if before else 1, t / .39 if before else (t - .39) / .61)
    return lattice_region()


def lattice_region():
    x, y = lattice.XT, lattice.YT + 7
    return layout.im.crop((x, y, x + 1060, y + 636)).resize(PANEL, DOWNSAMPLE)


def cascade(t):
    layout.start()
    particles.begin(0, 551)
    stage = min(int(t * 3), 2)
    u = 3 * t - stage
    bounds = (0, 31, 74, 100)
    idx = layout.interp(u, bounds[stage], bounds[stage+1])
    lattice.simu(15, stage, u, idx)
    return lattice_region()


def recovery(t):
    layout.start()
    particles.begin(0, 551)
    # Resolve the peak and the long recovery tail on different time scales.
    stage = min(int(t * 3), 2)
    u = 3 * t - stage
    bounds = (0, 65, 80, 155)
    idx = layout.interp(layout.ss(u), bounds[stage], bounds[stage+1])
    lattice.simu(17, stage, u, idx)
    return lattice_region()


# Hold the last saved state briefly. Time never runs backwards in the replays.
SCENES = {
    'assembly': (assembly, 136, 0, 144),
    'fusion': (reaction, 76, 12, 144),
    'scattering': (scattering, 72, 14, 112),
    'cascade': (cascade, 96, 10, 120),
    'recovery': (recovery, 108, 18, 128),
}


def write_gif(name, directory):
    render, count, hold, colours = SCENES[name]
    path = directory / (name + '.gif')
    first = render(0)
    palette = (f'[0:v]split[p][c];[p]palettegen=max_colors={colours}:'
               'stats_mode=full[pal];[c][pal]paletteuse=dither=bayer:'
               'bayer_scale=4:diff_mode=rectangle')
    command = [
        'ffmpeg', '-v', 'error', '-nostdin', '-y', '-filter_complex_threads', '1',
        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{first.width}x{first.height}',
        '-framerate', str(FPS), '-i', '-', '-filter_complex', palette,
        '-loop', '0', '-final_delay', str((1 + hold) * 100 // FPS), str(path),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as proc:
        with proc.stdin as pipe:
            pipe.write(first.tobytes())
            for i in range(1, count):
                pipe.write(render(i / (count if name == 'assembly' else count - 1)).tobytes())
    if proc.returncode:
        raise subprocess.CalledProcessError(proc.returncode, command)
    print(path, path.stat().st_size, 'bytes', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=DEST)
    parser.add_argument('--optimize', action='store_true', help='Compress with Gifsicle')
    parser.add_argument('scenes', nargs='*')
    args = parser.parse_args()
    if args.optimize and not shutil.which('gifsicle'):
        parser.error('Install Gifsicle for --optimize')
    for name in args.scenes:
        if name not in SCENES:
            parser.error(f'Unknown animation {name}')
    args.out.mkdir(exist_ok=True, parents=True)
    # v1.4.0 uses actual video crops for the molecular and mechanical loops.
    for scene in args.scenes or ('assembly', 'fusion', 'scattering'):
        write_gif(scene, args.out)
        if args.optimize:
            target = args.out / (scene + '.gif')
            subprocess.run(['gifsicle', '-O2', '--lossy=46', '-b', str(target)], check=True)
