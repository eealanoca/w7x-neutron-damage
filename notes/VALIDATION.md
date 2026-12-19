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
| LAMMPS | The four reruns reproduced the full position and kinetic energy dumps, after translating the energy column label. The full-cell series contain 156, 62, 62 and 62 states. The new local series contain 741, 561, 561 and 561 states. All four final dumps from the denser runs matched the archived dumps byte for byte. |
| Defect count | An independent Wigner–Seitz calculation on each final dump and the control gives 3, 5, 10, 10 and 0 vacancy–SIA pairs, respectively. The first maximum is 31 at 0.184934 ps. |
| SIA markers | Across 342 saved states, 15 states in the first cascade and one in the second contain a cell with two SIAs. The final markers for all four cascades agree site by site with the full coordinate dumps. The [example at 11:04](TERMINOLOGY.md) has eight multiply occupied sites with nine SIAs. |
| First displacement | Atom 32,957 changes reference site between 3.942083 and 4.062741 fs. The occupancies change from (1, 1) to (0, 2). This measures instantaneous disorder. |
| Recombination | The earlier four-step replay placed the crossing between 0.292971 and 0.296314 ps. Recording every step resolves it to the interval from 294.635440 to 295.471728 fs. Atom 33,014 changes sites and (2, 0) becomes (1, 1). These intervals bound the crossing time. |
| Encoded video | 105,660 frames, exactly 60 per second, 1,761 seconds, 44 chapters, 132 timed sections and 361 selectable English caption blocks. The nine-chapter excerpt contains 20,580 frames. |

## Audio, captions and bilingual editions

The [edition comparison](editions.json) records the hashes of the encoded video streams. The full films have the same video stream in both editions, as do the two excerpts. The bilingual MP4s have Spanish audio selected by default and English as the second track. Both language tracks have selectable subtitles. The full film contains 434 Spanish and 361 English caption blocks. Each track extracted from the MP4 agrees with the corresponding subtitle file after whitespace normalization.

To verify both bilingual films and the two full-length subtitle files, download them with **Bilingual.sha256** from the [release](https://github.com/eealanoca/w7x-neutron-damage/releases/tag/v1.2.0) and run `sha256sum -c Bilingual.sha256` in that directory. The [English download list](CHECKSUMS.sha256) covers the original English releases and the render archive.

## Inspection of the edited sequence

The [pixel audit](pixel-check.json) covers all 105,660 decoded images (3,110,400 luma and chroma samples per image). The presentation timestamps advance by exactly 1/60 s. Across the 44 individual chapters, three final fades have one identical consecutive image each. There are no longer identical runs. The separate luma-only check identifies eleven unchanged transitions at the end of fades. In eight of those transitions the chroma planes still change. No blank frames were found outside the reserved fade regions. Two transitions exceed the threshold of 500,000 luma changes above five code values. Both are cuts, one from the momentum diagram to the fusion products and one from the Geant4 scattering plane to the LAMMPS trajectory.

The 281 timed sentences cover all 132 sections. The verification script checks that every sentence fits its section and that the narration matches the chapter guide. Decoding the subtitle track reproduces the 361 English captions.

A visual review covered representative frames from all 132 sections and the interval around each highlighted cell crossing. The aperture, time and distance scales change across chapters. The count at a given saved state is a discrete observation, even where the particle animation is continuous.

## Repeating the checks

The scripts use the repository root as the working directory. See [methods](METHODS.md) for dependencies. To validate archived files and the downloaded movie, use the following commands.

~~~sh
python research/events.py
python research/geometry.py
python research/analyze.py
python research/benchmarks.py
python research/verify.py
python research/overlap.py
python film/inspect_movie.py W7X-60fps.mp4
mkdir -p builds
g++ -O3 -march=native -fopenmp-simd -shared -fPIC film/checkpixels.cpp -o builds/checkpixels.so
python film/scan.py W7X-60fps.mp4 builds/frames.npz
python film/editions.py .
sha256sum -c notes/CHECKSUMS.sha256
~~~

The hash check expects all four downloads in the current directory. For exact comparisons after running the solvers, use the following commands. The Geant4 directory must contain the four auxiliary batches. The second command expects a full set of LAMMPS trajectory dumps in the build and work directories.

~~~sh
python research/overlap.py builds/geant4
python research/trajectory.py .
~~~

Raw coordinates are authoritative for site assignment. The display arrays store coordinates at intervals of 0.002 Å for the background and 0.001 Å near the impact, with reduced precision for energy. The two close-ups retain floating-point coordinates. The occupancy count is computed before that reduction. Athermal recombination estimates are ensemble quantities. A specific replay can illustrate individual transfers but cannot measure the uncertainty of a population mean.
