# Verification record

The [chapter guide](SOURCES.md) provides source context. The checks below test numerical consistency, reproducibility with the recorded setup, and encoded output. They do not establish an experimental D–T exposure at W7-X or a component lifetime prediction.

## Results

| Check | Result |
|---|---|
| Geometric reference | 27.776 m³ enclosed by the prescribed boundary. Distance to the vessel at the selected radial cut is 479.2 mm. |
| Vacuum field | 6,720 current elements, 2.49189884 T at the start point. Eightfold subdivision changes the field magnitude by 0.2184 mT. All 6,055 tabulated samples reproduced to output precision. |
| OpenMC | All eight runs completed without a lost-particle warning. The 60-batch means and uncertainties agree with the corresponding CSV and JSON tables. Each spatial tally contains 480 bins. |
| Independent sample | The two reference NRT dose estimates differ by 1.134 combined Monte Carlo standard errors. |
| Primary Geant4 ensemble | All three regenerated event, track and ion tables agree byte for byte with the uncompressed 200,000-history records. |
| Geant4 replay | Restoring the incident random state reproduced the collision coordinates, recoil energy and directions. The selected state also agrees byte for byte with the regenerated state. |
| Auxiliary Geant4 histories | Four batches of 50,000 histories recovered the 3,279 candidate records and all three chosen impulses. |
| LAMMPS | The four reruns reproduced the full position and kinetic energy dumps, after translating the energy column label. The compact arrays contain 156, 62, 62 and 62 states respectively. |
| Defect count | An independent Wigner–Seitz calculation on each final dump and the control gives 3, 5, 10, 10 and 0 vacancy–excess pairs, respectively. The first maximum is 31 at 0.184934 ps. |
| Recombination | Atom 33,014 changes site between 0.292971 and 0.296314 ps. Local occupancy changes from (2, 0) to (1, 1). |
| Encoded video | 105,660 frames, exactly 60 per second, 1,761 seconds, 44 chapters, 132 timed sections and 355 selectable English caption blocks. The six-chapter excerpt contains 13,800 frames. |

## Repeating the checks

The scripts use the repository root as the working directory. See [methods](METHODS.md) for dependencies. To validate archived files and the downloaded movie, use the following commands.

~~~sh
python research/geometry.py
python research/analyze.py
python research/benchmarks.py
python research/verify.py
python research/overlap.py
python film/inspect_movie.py W7X-60fps.mp4
sha256sum -c notes/CHECKSUMS.sha256
~~~

The hash check expects all four downloads in the current directory. For exact comparisons after running the solvers, use the following commands. The Geant4 directory must contain the four auxiliary batches. The second command expects a full set of LAMMPS trajectory dumps in the build and work directories.

~~~sh
python research/overlap.py builds/geant4
python research/trajectory.py .
~~~

Raw coordinates are authoritative for site assignment. The display subset stores coordinates to 0.002 Å and kinetic energies at reduced precision. The occupancy count is computed before that reduction. Athermal recombination estimates are ensemble quantities. A specific replay can illustrate individual transfers but cannot measure the uncertainty of a population mean.
