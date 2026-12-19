"""Independently check the three tungsten runs and the published tables."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from arc_reduce import DATA, extract, read_endf, ratios

ROOT = DATA / "arc"
SEED, PARTICLES = 953711, 40000


def check(rec, table):
    # Rebuild the normalization from the incident area and cell volume.
    batches = int(rec["n_realizations"])
    assert batches == 60
    neutrons = 1e6 * 50e-4 * 31536000 / (14.1 * 1.602176634e-13)
    scale = neutrons * 1e-24 / 25
    edges = rec["edges"]
    spectrum = rec["spectrum"][:, 0] / batches
    np.testing.assert_allclose(spectrum.sum(), rec["baseline1"].reshape(-1, 2)[0, 0] / batches)
    values = dict(seed=int(rec["seed"]), histories=int(rec["n_particles"]) * batches)
    for model, response in zip(("arc", "nrt"), table[1:]):
        total, squares = rec[model][0]
        dose = total * scale / batches
        se = scale * np.sqrt((squares - total**2 / batches) / (batches * (batches - 1)))
        profile = rec[model + "_depth"][:, 0] * scale * 20 / batches
        assert profile.shape == (20,)
        np.testing.assert_allclose(profile.mean(), dose, rtol=1e-12)
        sigma = np.interp(edges[:-1] + np.diff(edges) / 2, table[0], response, left=0, right=0)
        midpoint = spectrum @ sigma * scale
        error = (midpoint / dose - 1) * 1e6
        assert abs(error) < 20
        values.update(
            {
                model + "_dpa": float(dose),
                model + "_se": float(se),
                model + "_midpoint_ppm": float(error),
            }
        )
    paired = ratios(rec["arc"], rec["nrt"], rec["sum"], batches)
    np.testing.assert_allclose(paired[4][0], values["arc_dpa"] / values["nrt_dpa"], rtol=1e-12)
    values["arc_to_nrt"] = float(paired[4][0])
    values["ratio_se"] = float(paired[5][0])
    return values


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--state", type=Path, help="Fresh third run folder with statepoint and summary")
    p.add_argument("--save", type=Path, help="Write validation.npz and validation.json here")
    args = p.parse_args()
    table = read_endf()
    runs = []
    with (ROOT / "comparison.csv").open() as file:
        for row in csv.DictReader(file):
            with np.load(ROOT / (row["case"] + ".npz")) as rec:
                runs.append(check(rec, table))
            for key, value in runs[-1].items():
                if key in row:
                    np.testing.assert_allclose(value, float(row[key]), rtol=1e-8)
    rec = extract(args.state, table) if args.state else dict(np.load(ROOT / "validation.npz"))
    assert rec["seed"] == SEED and rec["n_particles"] == PARTICLES
    result = check(rec, table)
    assert len({r["seed"] for r in runs + [result]}) == 3
    for model in ("arc", "nrt"):
        d, s = model + "_dpa", model + "_se"
        z = (result[d] - runs[0][d]) / np.hypot(result[s], runs[0][s])
        result[model + "_z_vs_WDT"] = float(z)
        assert abs(z) < 4
    print(json.dumps(result, indent=2))
    if args.save:
        args.save.mkdir(exist_ok=True, parents=True)
        np.savez_compressed(args.save / "validation.npz", **rec)
        (args.save / "validation.json").write_text(json.dumps(result, indent=2) + "\n")
    elif not args.state:
        saved = json.loads((ROOT / "validation.json").read_text())
        for key, value in result.items():
            np.testing.assert_allclose(value, saved[key], rtol=1e-8, atol=1e-8)


if __name__ == "__main__":
    main()
