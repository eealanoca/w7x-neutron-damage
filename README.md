# Neutron displacement damage in tungsten

![A rotating Wendelstein 7-X assembly opens to show the cryostat, ports, 50 non-planar coils, 20 planar coils and plasma vessel.](notes/animations/assembly.gif)

**What remains in tungsten ten picoseconds after a neutron collision?** In one simulated cascade the count peaks at **31 Frenkel pairs**. At 10.392 ps, three vacancies and three self-interstitial atoms remain.

The model uses the [BM1v vertical baffle geometry](https://doi.org/10.1088/1741-4326/acaf0e) from Wendelstein 7-X. The 14.1 MeV deuterium–tritium source is hypothetical. [W7-X operates without tritium fuel](https://www.ipp.mpg.de/16931/einfuehrung).

## Watch the film

| 1080p · 60 fps | Spanish and English | English |
|---|---|---|
| **Full film** · 32 min 44 s | [Download bilingual MP4](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/W7X-60fps-ES-EN.mp4) | [Download English MP4](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/W7X-60fps.mp4) |
| **NRT and arc-dpa** · 4 min 11 s | [Download bilingual chapter](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/W7X-dose-ES-EN.mp4) | [Download English chapter](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/W7X-dose.mp4) |
| **Fusion and cascade** · 5 min 43 s | [Download bilingual excerpt](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.2.0/W7X-cascade-ES-EN.mp4) | [Download English excerpt](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.2.0/Cascade-60fps.mp4) |

The bilingual files start in Spanish. Use the player's **Audio** and **Subtitles** menus to select either language independently. The figures and labels are in English. Both narrations use synthetic male voices.

[Spanish subtitles](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/es.srt) · [English subtitles](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/en.srt) · [Spanish transcript](voice/narration-es.txt) · [English transcript](voice/narration.txt) · [Still frames](notes/preview.jpg) · [All release files](https://github.com/eealanoca/w7x-neutron-damage/releases/tag/v1.3.0)

## From fusion to a displacement cascade

Times refer to the full film. The loops use different time scales to show the collision and subsequent changes in the crystal.

| 01 · Deuterium–tritium fusion | 02 · Elastic scattering in tungsten |
|:---|:---|
| ![Deuterium and tritium nuclei fuse into helium-4 and a neutron.](notes/animations/fusion.gif) | ![The neutron deflects by 9.16 degrees and transfers momentum to a tungsten-183 nucleus.](notes/animations/scattering.gif) |
| **04:16 · Reaction schematic**<br>The neutron carries about 14.1 MeV. The helium-4 nucleus carries about 3.5 MeV. | **06:58 · Geant4**<br>In [event 67,335](data/geant4/replay_w.csv), the neutron transfers 1,997.5 eV to a ¹⁸³W nucleus. |

| 03 · Ballistic energy transfer | 04 · Defect production and recovery |
|:---|:---|
| ![The primary knock-on atom transfers kinetic energy to neighbouring tungsten atoms, shown in amber.](notes/animations/cascade.gif) | ![Vacant sites and cells with self-interstitials appear and then disappear as the cascade cools.](notes/animations/recovery.gif) |
| **09:39 · LAMMPS**<br>After accounting for electronic energy loss, a [1,682.2 eV impulse](notes/METHODS.md) initiates a cascade in tungsten at 300 K. | **10:52 · Wigner–Seitz analysis**<br>Circles mark vacancies. Diamonds mark cells containing self-interstitial atoms (SIAs). A ×2 label counts two SIAs in one cell. |

At **10:13** and **11:30** the film shows individual transfers in synchronised 3D and planar views. Atom 32,957 leaves a vacancy in the first example. In another part of the cascade, atom 33,014 fills a vacancy. The [event records](data/dense/events.json) identify both sites and their occupants. The [illustrated terminology guide](notes/TERMINOLOGY.md) explains how the counts are obtained.

## From a single recoil to a tile-averaged dose

| Quantity | Result | Basis |
|---|---:|---|
| Residual Frenkel pairs | 3 | [One LAMMPS trajectory](data/md1.npz) at 10.392 ps |
| Expected Frenkel pair count | 3.54 | [Athermal recombination correction](notes/METHODS.md) for the selected recoil |
| Linear NRT estimate | 1.0396 dpa | [OpenMC damage energy](data/openmc/WDT/responses.csv), MT 444 at 90 eV |
| NRT-dpa | **2.627918 ± 0.001697** | [JEFF-3.3 DPA](notes/ARC_DPA.md), MT 901 |
| arc-dpa | **0.415722 ± 0.000271** | [Same histories and evaluation](data/arc/comparison.csv), MT 900 |

**Chapter 44 starts at 28:33** and compares the last two rows for 5 mm of natural tungsten at 1 MW/m² for 365 days. The athermal recombination correction reduces the predicted displacement dose by **84.18%**. At a common threshold of 70 eV the linear MT 444 estimate rises to 1.3366 dpa. The remaining difference between NRT estimates comes from the choice of damage response.

The annual comparison appears at **30:32**, the depth profile at **30:56** and the independent runs at **31:40**. A [third run with 2.4 million histories](data/arc/validation.json) gives 2.627724 ± 0.001122 NRT-dpa and 0.415731 ± 0.000180 arc-dpa. All error bars represent one Monte Carlo standard error. [Download the OpenMC records and verification scripts](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/OpenMC-W-arc-dpa.zip).

OpenMC supplies the vacuum flight and the exposure calculation. The scattering event comes from an independent Geant4 history. Its recoil direction and estimated damage energy set the initial condition for the molecular dynamics. Displacements per atom measure accumulated exposure. The number of defects remaining after one cascade depends on recombination and the observation time.

<details>
<summary><strong>Chapter index and simulation records</strong></summary>

| Time | Subject | Evidence |
|---|---|---|
| 00:36 | Vessel, superconducting coils, plasma boundary and baffle | [Geometry](data/geometry) |
| 04:16 | D–T energy partition and neutron flight | [OpenMC vacuum segment](data/free-flight.h5) |
| 05:33 | First collision in 5 mm of natural tungsten | [Geant4 histories](data/geant4) |
| 06:58 | Scattering on ¹⁸³W and primary knock-on atom | [Event 67,335](data/geant4/replay_w.csv) |
| 09:39 | Ballistic energy transfer | [LAMMPS trajectory subset](data/md1.npz) |
| 10:13 | Creation of a vacancy and a self-interstitial | [First transfer](data/dense/events.json) |
| 10:52 | Peak disorder and defect survival | [Full final cell](data/end1.dump.gz) |
| 11:30 | Transfer of atom 33,014 between Wigner–Seitz cells | [Local replay](data/zoom.npz) |
| 12:46 | NRT and athermal recombination correction | [Recoil spectrum](data/recoils.csv) |
| 15:35 | Four overlapping displacement cascades | [Relaxed volumes](data/relaxation.csv) |
| 18:19 | Linear MT 444 dose in the tungsten tile | [OpenMC statepoints](data/openmc) |
| 21:00 | Heat sink, interface, steel tube and coolant | [Scores by material](data/openmc/WDT/responses.csv) |
| 28:33 | Matched NRT and arc-dpa, depth and uncertainty | [Dose calculation](notes/ARC_DPA.md) · [20 layers](data/arc/WDT-depth.csv) |

Particle sizes, flight times and camera distances use different display scales. Plasma light is illustrative. The cryostat, ports and baffle cross-section are approximations.

</details>

## Research materials

[Calculation methods](notes/METHODS.md) · [Literature by chapter](notes/SOURCES.md) · [Validation](notes/VALIDATION.md) · [Blender scenes and bilingual audio](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/W7X-render-assets.zip) · [Geometry licences](notes/licenses)

<details>
<summary><strong>Reproduce the numerical checks and animations</strong></summary>

Use Python 3.12 at the repository root. The geometry check also needs g++ with C++17 support. The archived data can be checked independently of the simulators. The first script regenerates the derived transport and recoil tables from the supplied records.

~~~sh
python -m pip install numpy pandas h5py
python research/events.py
python research/analyze.py
python research/benchmarks.py
python research/verify.py
python research/arc_reduce.py
python research/arc_check.py
python research/overlap.py
python research/geometry.py
~~~

To regenerate the five animations from the recorded trajectories and meshes, install FFmpeg, Gifsicle and the Python dependencies. The renderer requires an OpenGL 3.3 context through EGL.

~~~sh
python -m pip install -r requirements.txt
python film/previews.py --optimize
~~~

The [edition checks](notes/editions.json) compare the encoded video streams. The [pixel audit](notes/pixel-check.json) covers all 117,840 frames. To check the downloaded files, use the [bilingual checksums](notes/Bilingual.sha256) or the [complete release checksums](notes/CHECKSUMS.sha256).

</details>
