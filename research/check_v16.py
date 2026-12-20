"""Verify the stress–strain data, multilingual chapter timings and optional v1.6.0 downloads."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from check_v14 import ROOT, captions, close, table

NOTE = ROOT / "notes/v1.6.0"
VOICE = ROOT / "voice/v1.6.0"
DATA = ROOT / "data/tensile"
FILMS = {"completo": (172260, 70), "traccion": (16110, 6), "evolucion": (6060, 2)}


def verify_data():
    tests = table(DATA / "tests.csv")
    fast = json.loads((DATA / "fast.json").read_text())
    assert len(tests) == 15 and len({row["id"] for row in tests}) == 14
    assert sum(run["histories"] for run in fast["runs"]) == 3600000
    vertices = table(DATA / "paths.csv")
    for test in tests:
        close(float(test["day"]) * fast["fast_m2_day"] / 1e25, test["fast_1e25"])
        xy = [(float(pt["engineering_strain_pct"]), float(pt["engineering_stress_MPa"]))
              for pt in vertices if (pt["group"], pt["id"]) == (test["group"], test["id"])]
        assert xy[0] == (0, 0)
        assert all(a[0] < b[0] for a, b in zip(xy, xy[1:]))
        close(max(y for _, y in xy), test["UTS_MPa"])
        close(xy[-1][0] - xy[1][0], test["TE_pct"])
        close(xy[1][1] / (10 * xy[1][0]), test["E_GPa"])
    series = table(DATA / "daily.csv")
    assert {t["series"] for t in series} == {"A500", "A300", "B300", "C90"}
    at365 = [r for r in series if float(r["day"]) == 365]
    assert len(at365) == 1 and at365[0]["source"] == "interpolation"
    assert (at365[0]["left"], at365[0]["right"]) == ("1W49", "1W08")
    print("Verified all 15 traces and the fast fluence conversion.")


def check_downloads(folder):
    manifest = (NOTE / "SHA256SUMS").read_bytes()
    assert manifest == (folder / "SHA256SUMS").read_bytes()
    for line in manifest.decode().splitlines():
        digest, name = line.split()
        h = hashlib.sha256()
        with (folder / name).open("rb") as fp:
            for block in iter(lambda: fp.read(1024 * 1024), b""):
                h.update(block)
        assert digest == h.hexdigest(), name
    assert (folder / "Curvas.html").read_bytes() == (ROOT / "docs/index.html").read_bytes()


def timestamp(s):
    h, m, sec = s.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(sec)


def check_film(name, folder):
    report = json.loads((NOTE / f"control-{name}.json").read_text())
    frames, count = FILMS[name]
    assert report["frames"] == frames and len(report["chapters"]) == count
    cues = []
    for lang in ("es", "en"):
        text = (VOICE / Path(report["file"]).with_suffix(f".{lang}.srt")).read_text()
        rows = captions(text)
        assert len(rows) == report["tracks"][lang]["caption_count"]
        assert rows[-1][1] <= frames * 1000 / 60
        if name == "completo":
            script = (VOICE / f"transcript-{lang}.md").read_text()
            lines = re.split(r"^## .*? · .*?$", script, flags=re.M)[1:]
            assert len(lines) == count
            assert " ".join(" ".join(lines).split()) == " ".join(x[2] for x in rows)
        cues.append(rows)
    if folder:
        path = folder / report["file"]
        meta = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-show_streams", "-show_chapters", "-of", "json", path]))
        video = meta["streams"][0]
        assert (video["width"], video["height"], video["avg_frame_rate"]) == (1920, 1080, "60/1")
        assert int(video["nb_frames"]) == frames
        markers = meta["chapters"]
        assert len(markers) == count
        for a, b in zip(markers, report["chapters"]):
            close(a["start_time"], timestamp(b["begin"]))
            assert a["tags"]["title"] == b["title"]
        close(markers[-1]["end_time"], frames / 60)
        for typ in ("audio", "subtitle"):
            streams = [s for s in meta["streams"] if s["codec_type"] == typ]
            assert [s["tags"]["language"] for s in streams] == ["spa", "eng"]
            if typ == "audio":
                for st in streams:
                    close(st["duration"], frames / 60)
        for i, rows in enumerate(cues):
            srt = subprocess.check_output([
                "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", path,
                "-map", f"0:s:{i}", "-f", "srt", "-"], encoding="utf-8")
            assert captions(srt) == rows
    print(name, frames, "frames,", count, "chapters, ES and EN")
    return [c["luma_samples_sha256"] for c in report["chapters"]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("downloads", type=Path, nargs="?")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with assertions enabled.")
    verify_data()
    if args.downloads:
        check_downloads(args.downloads)
    full, chapter, curves = [check_film(n, args.downloads) for n in FILMS]
    assert full[55:61] == chapter and chapter[2:4] == curves
