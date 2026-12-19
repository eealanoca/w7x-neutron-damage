"""Verify the paired arc-dpa and NRT tallies or reduce new OpenMC statepoints.

The portable records retain sums and sums of squares over the 60 batches.
They are independent of the local nuclear data path and the OpenMC Python API.
"""

import argparse
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
from xml.etree import ElementTree as ET

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CASES = ("WDT", "control")
F = 1e6 * (365 * 86400) / (14.1e6 * 1.602176634e-19) / 1e4
H = 0.5  # W thickness, cm
SCALE = F * 1.0e-24 / H  # one incident source normalized to one year
TAGS = {
    11: "arc",
    12: "nrt",
    13: "sum",
    21: "arc_depth",
    22: "nrt_depth",
    23: "sum_depth",
    31: "spectrum",
}
TABLE_SHA = "e89b1cc6cfb34daa01c785d854237805ce8e9d3edfb6900434433295542871be"


def read_endf():
    """Independent fixed-width reader for the two linear-linear TAB1 functions."""
    raw = gzip.decompress((DATA / "arc/74_W0.dxs.gz").read_bytes())
    assert hashlib.sha256(raw).hexdigest() == TABLE_SHA
    lines = raw.decode("ascii").splitlines()
    arrays = []
    for mt in (900, 901):
        seq = [r[:66] for r in lines if r[66:75] == f"7400 3{mt}"]
        assert int(seq[1][44:55]) == 1 and int(seq[1][55:]) == 123045
        assert int(seq[2][:11]) == 123045 and int(seq[2][11:22]) == 2
        text = "".join(seq[3:])
        values = np.fromiter(
            (
                float(re.sub(r"(?<=\d)([+-])", r"E\1", text[i : i + 11]))
                for i in range(0, len(text), 11)
            ),
            dtype=float,
        )
        x, y = values.reshape(123045, 2).T
        assert np.all(np.diff(x) > 0) and np.min(y) >= 0
        if not arrays:
            arrays.append(x)
        np.testing.assert_array_equal(arrays[0], x)
        arrays.append(y)
    return arrays


def source_mt444(folder):
    """Check local 294 K microscopic damage-energy responses at the source line."""
    index = Path(os.environ["OPENMC_CROSS_SECTIONS"]).resolve()
    tree = ET.parse(index)
    base = index.parent / tree.findtext("directory", ".")
    files = {
        k.get("materials"): base / k.get("path")
        for k in tree.findall("library")
        if k.get("type") == "neutron"
    }
    with h5py.File(folder / "summary.h5") as summary:
        w = summary["materials/material 1"]
        names = w["nuclides"][()].astype(str)
        density = w["nuclide_densities"][()]
        np.testing.assert_allclose(
            summary["geometry/cells/cell 1/temperature"][0], 293.6, rtol=1.0e-10
        )
    assert list(names) == ["W180", "W182", "W183", "W184", "W186"]
    cross = []
    for name in names:
        with h5py.File(files[name]) as lib:
            grid = lib[name + "/energy/294K"][()]
            xs = lib[name + "/reactions/reaction_444/294K/xs"]
            grid = grid[int(xs.attrs["threshold_idx"]) :]
            assert grid.shape == xs.shape
            cross.append(np.interp(14.1e6, grid, xs[()]))
    return np.array([density / density.sum(), cross])


def extract(folder, table):
    energy, arc, nrt = table
    out = {}
    with h5py.File(folder / "statepoint.60.h5") as state:
        assert state["run_mode"][()] == b"fixed source"
        for key in ("seed", "n_particles", "n_realizations"):
            out[key] = state[key][()]
        out["version"] = state.attrs["openmc_version"]
        t = state["tallies"]
        assert t["filters/filter 4/bins"][()].tolist() == [1]
        for i, response in enumerate((arc, nrt, arc + nrt), 6):
            f = t[f"filters/filter {i}"]
            np.testing.assert_array_equal(f["energy"][()], energy)
            np.testing.assert_array_equal(f["y"][()], response)
        for i in (1, 2, 3):
            out[f"baseline{i}"] = t[f"tally {i}/results"][()]
        for i, name in TAGS.items():
            a = t[f"tally {i}"]
            assert a["estimator"][()] == b"tracklength" and a["score_bins"][()].tolist() == [
                b"flux"
            ]
            assert a["n_realizations"][()] == out["n_realizations"]
            filters = [4, 9] if i == 31 else ([4] if i < 20 else [4, 5]) + [6 + (i % 10 - 1)]
            assert a["filters"][()].tolist() == filters
            out[name] = a["results"][()].reshape(-1, 2)
        out["edges"] = t["filters/filter 9/bins"][()]
    out["source_mt444"] = source_mt444(folder)
    return out


def mean_var(moments, n):
    """Return the sample mean and estimated variance of the mean."""
    m = moments[..., 0] / n
    return m, np.maximum(0, moments[..., 1] / n - m * m) / (n - 1)


def ratios(arc, nrt, total, n):
    a, va = mean_var(arc, n)
    b, vb = mean_var(nrt, n)
    s, vs = mean_var(total, n)
    np.testing.assert_allclose(a + b, s, rtol=1.0e-12)
    cov = (vs - va - vb) / 2
    assert np.all(np.abs(cov) <= np.sqrt(va * vb) * (1 + 1.0e-7))
    ratio = a / b
    variance = (va + ratio**2 * vb - 2 * ratio * cov) / b**2
    assert np.min(variance) >= 0
    return a, np.sqrt(va), b, np.sqrt(vb), ratio, np.sqrt(variance)


def summarize(case, rec, table):
    n = int(rec["n_realizations"])
    base = DATA / "openmc" / case
    settings = ET.parse(base / "settings.xml")
    assert n == 60 and rec["n_particles"] == 20000
    assert int(rec["seed"]) == int(settings.findtext("seed"))
    assert settings.find("source/angle/mu").get("parameters") == "0 1 1"
    assert float(settings.findtext("source/energy/parameters").split()[0]) == 14.1e6
    meta = json.loads((base / "summary.json").read_text())
    assert meta["V"][0] == 25 and meta["thickness_cm"] == H
    with h5py.File(base / "statepoint.60.h5") as old:
        for i in (1, 2, 3):
            np.testing.assert_allclose(
                rec[f"baseline{i}"],
                old[f"tallies/tally {i}/results"][()],
                rtol=1.0e-11,
                atol=1.0e-25,
            )
    a, sa, b, sb, r, sr = [float(q[0]) for q in ratios(rec["arc"], rec["nrt"], rec["sum"], n)]
    dx = ratios(rec["arc_depth"], rec["nrt_depth"], rec["sum_depth"], n)
    for y, z in ((dx[0], a), (dx[2], b)):
        np.testing.assert_allclose(y.sum(), z, rtol=1e-12)
    base_mean, base_var = mean_var(rec["baseline1"].reshape(-1, 2), n)
    assert len(base_mean) == 35
    linear = F * 0.4 / (H * meta["n"][0])
    dose90 = base_mean[3] * linear / 90
    np.testing.assert_allclose(dose90, json.load(open(DATA / "transport.json"))[case]["dpa"])
    edges = rec["edges"]
    centers = (edges[:-1] + edges[1:]) * 0.5
    spectrum, _ = mean_var(rec["spectrum"], n)
    np.testing.assert_allclose(spectrum.sum(), base_mean[0], rtol=1e-12)
    assert centers[-2] == 14.1e6 and spectrum[-1] == spectrum[0] == 0
    source_fraction = []
    errors = []
    for cross, point in zip(table[1:], (a, b)):
        group = spectrum * np.interp(centers, table[0], cross, left=0.0, right=0.0)
        source_fraction.append(group[-2] / point)
        errors.append(group.sum() / point - 1)
        assert abs(errors[-1]) < 2.0e-5
    depth = np.column_stack(
        (np.arange(20) * 0.25, np.arange(1, 21) * 0.25, *(v * SCALE * 20 for v in dx[:4]), *dx[4:])
    )
    at_line = [np.interp(14.1e6, table[0], f) for f in table[1:]]
    return (
        dict(
            case=case,
            seed=int(rec["seed"]),
            histories=int(rec["n_particles"] * n),
            crossings_per_cm2=F,
            mean_track_cm=float(base_mean[0]),
            scalar_fluence_cm2=base_mean[0] * F / H,
            arc_barn_cm=a,
            nrt_barn_cm=b,
            arc_dpa=a * SCALE,
            arc_se=sa * SCALE,
            nrt_dpa=b * SCALE,
            nrt_se=sb * SCALE,
            arc_to_nrt=r,
            ratio_se=sr,
            reduction_percent=100 * (1 - r),
            mt444_eV=base_mean[3],
            linear90_dpa=dose90,
            linear90_se=np.sqrt(base_var[3]) * linear / 90,
            linear70_dpa=base_mean[3] * linear / 70,
            mt444_eV_barn_at_source=float(rec["source_mt444"][0] @ rec["source_mt444"][1]),
            arc_barn_at_source=at_line[0],
            nrt_barn_at_source=at_line[1],
            arc_source_fraction=source_fraction[0],
            nrt_source_fraction=source_fraction[1],
            arc_midpoint_relative_error=errors[0],
            nrt_midpoint_relative_error=errors[1],
        ),
        depth,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--states", type=Path, help="Read fresh statepoints, one subfolder per case"
    )
    parser.add_argument("--out", type=Path, default=ROOT / "builds/arc/results")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    table = read_endf()
    results = []
    for case in CASES:
        if args.states:
            rec = extract(args.states / case, table)
            np.savez_compressed(args.out / (case + ".npz"), **rec)
        else:
            rec = dict(np.load(DATA / "arc" / (case + ".npz"), allow_pickle=False))
        summary, depth = summarize(case, rec, table)
        results.append(summary)
        np.savetxt(
            args.out / (case + "-depth.csv"),
            depth,
            delimiter=",",
            fmt="%.12g",
            comments="",
            header="start_mm,end_mm,arc_dpa,arc_se,nrt_dpa,nrt_se,arc_to_nrt,ratio_se",
        )
        # Separately binned flux spectrum for an offline midpoint quadrature.
        edges = rec["edges"]
        centers = (edges[:-1] + edges[1:]) / 2
        track = mean_var(rec["spectrum"], int(rec["n_realizations"]))[0]
        midpoint = [np.interp(centers, table[0], s, left=0.0, right=0.0) for s in table[1:]]
        np.savetxt(
            args.out / (case + "-spectrum.csv.gz"),
            np.column_stack(
                [
                    edges[:-1],
                    edges[1:],
                    track,
                    track * F / H,
                    *midpoint,
                    *(track * s * SCALE for s in midpoint),
                ]
            ),
            fmt="%.14g",
            delimiter=",",
            comments="",
            header="low_eV,high_eV,track_cm_per_source,fluence_per_cm2,arc_mid_barn,nrt_mid_barn,arc_mid_dpa,nrt_mid_dpa",
        )
        print(case, summary["arc_dpa"], summary["arc_se"], summary["nrt_dpa"], summary["nrt_se"])
    assert results[0]["seed"] != results[1]["seed"]
    for k in ("arc", "nrt"):
        z = abs(results[0][k + "_dpa"] - results[1][k + "_dpa"]) / np.hypot(
            *[a[k + "_se"] for a in results]
        )
        print("Independent-seed difference", k, z, "combined standard errors")
    with (args.out / "comparison.csv").open("w", newline="") as f:
        rows = csv.DictWriter(f, fieldnames=results[0].keys(), lineterminator="\n")
        rows.writeheader()
        rows.writerows(results)


if __name__ == "__main__":
    main()
