"""Check v1.4.0 tables, transcripts and optional local release downloads.

No solver is needed. With a downloads directory, FFmpeg and FFprobe are required.
"""
import argparse
import csv
import hashlib
import json
import math
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT / 'notes/v1.4.0'
VOICE = ROOT / 'voice/v1.4.0'
YEAR = ROOT / 'data/annual'
FILMS = {'completo': (138330, 57), 'cascadas': (18000, 8), 'tungsteno': (29070, 15)}


def read_json(stem):
    return json.loads((NOTE / (stem + '.json')).read_text(encoding='utf-8'))


def table(file):
    with file.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def close(x, y):
    if not math.isclose(float(x), float(y), abs_tol=2e-9, rel_tol=1e-8):
        raise ValueError((x, y))


def check_tables():
    runs = read_json('control-lammps-ovito')['runs']
    assert len(runs) == 4
    previous = 0
    for i, run in enumerate(runs, 1):
        states = table(ROOT / f'data/ovito/cascade-{i}.csv')
        assert len(states) == run['states']
        assert int(states[0]['vacancies']) == previous
        for j, record in enumerate(states):
            assert int(record['frame']) == j and int(record['impulse']) == i
            assert record['vacancies'] == record['SIA']
            if j:
                assert float(record['time_ps']) > float(states[j-1]['time_ps'])
        assert max(int(row['vacancies']) for row in states) == run['peak_pairs']
        previous = int(states[-1]['vacancies'])
        assert previous == run['final_pairs']
        close(states[-1]['time_ps'], run['t_ps'])
    print('Four sequential cascades and', sum(row['states'] for row in runs), 'OVITO states')

    annual = {r['scenario']: r for r in table(YEAR / 'day-365.csv')}
    for name, suffix in [('layer',''), ('pka','_pka'), ('split','_split'), ('heat','_heat')]:
        history = table(YEAR / f'daily{suffix}.csv')
        assert [float(r['day']) for r in history] == list(range(366))
        for col, value in annual[name].items():
            if col != 'scenario':
                close(history[-1][col], value)
        for r in history:
            close(r['swelling_pct'], float(r['I_vol_pct']) + float(r['V_vol_pct']))
            assert float(r['H_GPa']) >= float(r['H_cut15_GPa']) >= float(r['H_cut2_GPa'])
    profile = table(YEAR / 'profile.csv')
    assert len(profile) == 20
    for j, layer in enumerate(profile):
        close(layer['start_mm'], j / 4)
        close(layer['end_mm'], (j + 1) / 4)
    for col in ('arc_dpa', 'nrt_dpa', 'swelling_pct', 'H_GPa', 'flow_MPa'):
        close(sum(float(row[col]) for row in profile)/len(profile), annual['layer'][col])
    arc = next(r for r in table(ROOT / 'data/arc/comparison.csv') if r['case'] == 'WDT')
    for col in ('arc_dpa','nrt_dpa'):
        close(annual['layer'][col], arc[col])
    supports = {r['case']: r for r in table(YEAR / 'calculix.csv')}
    close(supports['year_held']['dL_um'], 0)
    close(supports['year_free']['sy_MPa'], 0)
    assert round(float(supports['year_free']['dL_um']), 2) == 34.56
    assert round(float(supports['year_held']['sy_MPa']), 2) == -195.73
    print('Four 366-point histories, layer averages, OpenMC responses and support cases')


def captions(text):
    lines = []
    for row in re.split(r'\n\s*\n', text.strip().replace('\r', '')):
        _, times, words = row.split('\n', 2)
        stamps = [((int(h)*60+int(m))*60+int(s))*1000 + int(ms)
                  for h,m,s,ms in re.findall(r'(\d+):(\d+):(\d+),(\d+)', times)]
        assert len(stamps) == 2 and stamps[0] < stamps[1]
        if lines:
            assert lines[-1][1] <= stamps[0]
        lines.append((*stamps, ' '.join(words.split())))
    return lines


def check_film(name, directory):
    report = read_json('control-' + name)
    frames, chapters = FILMS[name]
    assert report['video_frames'] == frames and report['chapters'] == chapters
    expected = []
    for lang in ['es','en']:
        file = VOICE / Path(report['file']).with_suffix('.' + lang + '.srt')
        rows = captions(file.read_text(encoding='utf-8'))
        assert len(rows) == report['tracks'][lang]['subtitles']
        assert rows[-1][1] <= round(frames * 1000 / 60)
        if name == 'completo':
            text = (VOICE / f'transcript-{lang}.md').read_text(encoding='utf-8')
            parts = text.split('\n## ')[1:]
            assert len(parts) == chapters
            words = ' '.join(p.split('\n', 1)[1].strip() for p in parts)
            assert ' '.join(words.split()) == ' '.join(x[2] for x in rows)
        expected.append(rows)
    if directory:
        file = directory / report['file']
        with file.open('rb') as fp:
            h = hashlib.sha256()
            for block in iter(lambda: fp.read(1024*1024), b''):
                h.update(block)
            assert h.hexdigest() == report['sha256']
        probe = json.loads(subprocess.check_output([
            'ffprobe', '-v', 'error', '-show_streams', '-show_chapters', '-of', 'json', str(file)]))
        video = next(st for st in probe['streams'] if st['codec_type'] == 'video')
        assert (video['width'],video['height'],video['avg_frame_rate']) == (1920,1080,'60/1')
        assert int(video['nb_frames']) == frames
        markers = probe['chapters']
        assert len(markers) == chapters
        close(markers[0]['start_time'], 0)
        close(markers[-1]['end_time'], frames/60)
        for a,b in zip(markers, markers[1:]):
            close(a['end_time'], b['start_time'])
        for typ in ('audio', 'subtitle'):
            streams = [st for st in probe['streams'] if st['codec_type'] == typ]
            assert [st['tags']['language'] for st in streams] == ['spa','eng']
            if typ == 'audio':
                for st in streams:
                    close(st['duration'], frames/60)
        for j, rows in enumerate(expected):
            extracted = subprocess.check_output([
                'ffmpeg','-nostdin','-v','error','-xerror','-i',str(file),
                '-map', f'0:s:{j}', '-f','srt','-'], encoding='utf-8')
            assert captions(extracted) == rows
    print(name, frames, 'frames,', chapters, 'markers, ES and EN captions verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('downloads', type=Path, nargs='?')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run with assertions enabled.')
    check_tables()
    for film in FILMS:
        check_film(film, args.downloads)
