"""Fold the evaluated JEFF-3.3 tungsten displacement cross sections in OpenMC.

Run at the repository root. Only the estimators change from the archived model.
See notes/ARC_DPA.md for the data provenance, licence and normalization.
"""

import argparse
import gzip
import hashlib
import io
import os
from pathlib import Path
import shutil
import subprocess
from lxml import etree as ET

import numpy as np
import openmc as mc

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLE = DATA / "arc/74_W0.dxs.gz"
W_HASH = "e89b1cc6cfb34daa01c785d854237805ce8e9d3edfb6900434433295542871be"
CASES = ("WDT", "control")


def read_responses():
    raw = gzip.decompress(TABLE.read_bytes())
    assert hashlib.sha256(raw).hexdigest() == W_HASH
    stream = io.StringIO(raw.decode("ascii"))
    tables = {}
    for line in stream:
        if line[66:75] not in ("7400 3900", "7400 3901") or line[75:].strip() != "1":
            continue
        mt = int(line[72:75])
        _, tab = mc.data.endf.get_tab1_record(stream)
        assert tab.breakpoints.tolist() == [123045] and tab.interpolation.tolist() == [2]
        assert np.all(np.diff(tab.x) > 0) and np.all(tab.y >= 0)
        tables[mt] = tab
    np.testing.assert_array_equal(tables[900].x, tables[901].x)
    return tables[900].x, tables[900].y, tables[901].y


def check_transport_library():
    index = Path(os.environ["OPENMC_CROSS_SECTIONS"]).resolve()
    tree = ET.parse(index)
    folder = index.parent / tree.findtext("directory", ".")
    files = {
        Path(k.get("path")).name: folder / k.get("path")
        for k in tree.findall("library")
        if k.get("type") == "neutron"
    }
    for line in (ROOT / "notes/neutron-data.sha256").read_text().splitlines():
        digest, name = line.split()
        with files[name].open("rb") as stream:
            assert hashlib.file_digest(stream, "sha256").hexdigest() == digest, name


def inputs(case, folder, responses):
    mc.reset_auto_ids()
    base = DATA / "openmc" / case
    folder.mkdir(parents=True, exist_ok=True)
    for stem in ("geometry", "materials", "settings"):
        shutil.copyfile(base / (stem + ".xml"), folder / (stem + ".xml"))
    original = ET.parse(base / "tallies.xml")
    tree = original.getroot()
    assert tree.find("./filter[@id='1']/bins").text.split()[0] == "1"
    cell = mc.CellFilter([1], filter_id=4)
    mesh = mc.RegularMesh(mesh_id=2)
    mesh.lower_left = (-2.5, -5.0, 0.0)
    mesh.upper_right = (2.5, 5.0, 0.5)
    mesh.dimension = (1, 1, 20)
    depth = mc.MeshFilter(mesh, filter_id=5)
    tree.append(mesh.to_xml_element())
    energy, arc, nrt = responses
    # The response is already in barns per target atom. Fold with flux, not MT 444.
    filters = [cell, depth]
    for i, values in enumerate((arc, nrt, arc + nrt)):
        filters.append(mc.EnergyFunctionFilter(energy, values, filter_id=6 + i))
    # Resolve the source line and use the independent flux histogram as a check.
    edges = np.r_[
        0.0,
        1e-5,
        1.0,
        10.0,
        100.0,
        1000.0,
        np.arange(2e3, 14.1e6, 2e3),
        14100000.0 - 0.5,
        14100000.0 + 0.5,
        20e6,
    ]
    filters.append(mc.EnergyFilter(edges, filter_id=9))
    for f in filters:
        tree.append(f.to_xml_element())

    def tally(key, name, ids):
        node = ET.SubElement(tree, "tally", id=str(key), name=name)
        ET.SubElement(node, "filters").text = " ".join(map(str, ids))
        ET.SubElement(node, "scores").text = "flux"
        ET.SubElement(node, "estimator").text = "tracklength"

    for j, name in enumerate(("arc", "nrt", "sum")):
        # The third response supplies the covariance of paired batch means.
        tally(11 + j, "W " + name, [4, 6 + j])
        tally(21 + j, "depth " + name, [4, 5, 6 + j])
    tally(31, "W flux spectrum", [4, 9])
    ET.indent(tree)
    original.write(folder / "tallies.xml", encoding="utf-8", xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="*")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--out", type=Path, default=ROOT / "builds/arc")
    parser.add_argument(
        "--validation",
        action="store_true",
        help="Third seed with twice as many histories per batch",
    )
    parser.add_argument("--inputs-only", action="store_true")
    args = parser.parse_args()
    check_transport_library()
    data = read_responses()
    if args.validation:
        from arc_check import PARTICLES, SEED

        if args.cases or args.out.resolve() == (ROOT / "builds/arc").resolve():
            parser.error("Validation requires a separate --out and no positional case")
    for case in ["WDT"] if args.validation else args.cases or CASES:
        if case not in CASES:
            parser.error("Expected WDT or control")
        folder = (args.out / case).resolve()
        inputs(case, folder, data)
        if args.validation:
            path = folder / "settings.xml"
            xml = ET.parse(path)
            xml.find("seed").text = str(SEED)
            xml.find("particles").text = str(PARTICLES)
            xml.write(path, encoding="utf-8", xml_declaration=True)
        if not args.inputs_only:
            with (folder / "openmc.log").open("w") as log:
                subprocess.run(
                    ["openmc", "-s", str(args.threads)],
                    cwd=folder,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    check=True,
                )
            print(case, "complete", flush=True)


if __name__ == "__main__":
    main()
