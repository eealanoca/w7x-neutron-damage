# Neutron displacement damage in tungsten

**Wendelstein 7-X vertical baffle BM1v · 14.1 MeV neutron exposure · 29 min 21 s · 1080p60**

[Download the English film](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.2.0/W7X-60fps.mp4) · [Watch the 5 min 43 s fusion and cascade sequence](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.2.0/Cascade-60fps.mp4) · [English subtitles](voice/en.srt) · [Narration](voice/narration.txt) · [Scientific terminology](notes/TERMINOLOGY.md) · [Validation](notes/VALIDATION.md) · [Chapter references](notes/SOURCES.md) · [Render assets and Blender scenes](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.2.0/W7X-render-assets.zip)

![Deuterium and tritium fusion, elastic scattering, tungsten displacement cascade and local recombination](notes/preview.jpg)

The opening shows a schematic D–T reaction, an elastic collision in tungsten and a three-dimensional LAMMPS cascade. At **10:13** and **11:30**, the same atoms appear in synchronised 3D and 2D views. The two examples involve different atoms and lattice sites. The [local event records](data/dense/events.json) give the identities of all occupants before and after both transfers.

**Reading the cascade.** Circles identify vacant sites (V). Diamonds identify reference cells with self-interstitial atoms (SIAs). A diamond labelled ×2 represents two SIAs in a cell containing three tungsten atoms. Each Frenkel pair accounts for one vacancy and one SIA.

How many defects survive a collision? A 14.1 MeV neutron transfers 1,997.5 eV to a tungsten-183 nucleus in one Geant4 event. After an estimate of electronic losses, a LAMMPS run follows the resulting 1,682.2 eV impulse in a periodic tungsten crystal at 300 K. The count of unoccupied reference sites rises to 31 and falls to three by 10.392 ps.

**Wendelstein 7-X does not use tritium as fuel.** The [IPP experiment](https://www.ipp.mpg.de/16931/einfuehrung) supplies the geometric context. The D–T source and year of continuous exposure are hypothetical. The local model represents part of the [OP2.1 vertical baffle in module 2](https://doi.org/10.1088/1741-4326/acaf0e). Its results apply to this calculation only.

## Viewing guide

| Time | Subject | Evidence |
|---|---|---|
| 00:00 | Vessel, superconducting coils, plasma boundary and baffle | [Geometry](data/geometry) |
| 04:16 | D–T energy partition and neutron flight | [OpenMC vacuum segment](data/free-flight.h5) |
| 05:33 | First collision in 5 mm of natural tungsten | [Geant4 histories](data/geant4) |
| 06:58 | Scattering on ¹⁸³W and primary knock-on atom | [Event 67,335](data/geant4/replay_w.csv) |
| 09:39 | Ballistic energy transfer | [LAMMPS trajectory subset](data/md1.npz) |
| 10:52 | Peak disorder and defect survival | [Full final cell](data/end1.dump.gz) |
| 11:30 | Transfer of atom 33,014 between Wigner–Seitz cells | [Local replay](data/zoom.npz) |
| 12:46 | NRT and athermal recombination correction | [Recoil spectrum](data/recoils.csv) |
| 15:35 | Four overlapping displacement cascades | [Relaxed volumes](data/relaxation.csv) |
| 18:19 | NRT dose in the tungsten tile | [OpenMC statepoints](data/openmc) |
| 21:00 | Heat sink, interface, steel tube and coolant | [Scores by material](data/openmc/WDT/responses.csv) |

The cut from the vacuum flight to the scattering plane connects **independent transport histories**. The primary recoil energy and direction connect the selected Geant4 event to molecular dynamics. The OpenMC dose comes from a separate ensemble. Particle sizes, flight times and camera distances use different display scales. The plasma light is illustrative. The cryostat, ports and baffle cross-section are approximations.

## Reproduce the checks

Use Python 3.12 at the repository root. The geometry check also needs g++ with C++17 support. The archived data can be checked independently of the simulators. The first script regenerates the derived transport and recoil tables from the supplied records.

~~~sh
python -m pip install numpy pandas h5py
python research/events.py
python research/analyze.py
python research/benchmarks.py
python research/verify.py
python research/overlap.py
python research/geometry.py
~~~

The [video check](notes/video-check.json) records the timing, and the [pixel audit](notes/pixel-check.json) covers all 105,660 frames. See the [calculation and build notes](notes/METHODS.md) for the dose conversion, model assumptions, solver inputs, dependencies and video build. The [chapter guide](notes/SOURCES.md) links published work separately from simulation outputs. Geometry license notices are included in [notes/licenses](notes/licenses).
