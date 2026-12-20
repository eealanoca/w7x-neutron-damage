# Neutron damage in tungsten

**[Español](README.es.md)** · [Full film][full] · **[Interactive stress–strain curves][viewer]** · [Data][tensile] · [v1.6.0][release]

![The Wendelstein 7-X assembly opens to reveal the plasma vessel, ports and magnetic coils.](notes/animations/assembly.gif)

In one tungsten cascade, the number of Frenkel pairs peaks at **31**. Just **3** remain at 10.392 ps. What can those three pairs tell us about the mechanical response of an entire tile after a year of irradiation?

The film follows a primary knock-on atom and counts surviving defects. A separate neutron transport calculation supplies the depth-dependent source for one year of defect kinetics. The final chapter compares tensile tests on irradiated tungsten, then returns to the modelled tile to examine hardening, swelling and heat transfer to water.

The [BM1v vertical baffle on Wendelstein 7-X][baffle] provides the geometric reference. The **14.1 MeV D–T exposure is hypothetical**. [W7-X operates without tritium fuel][ipp]. All annual results below refer to the modelled tungsten tile.

## Tensile tests on irradiated tungsten

**[Open the interactive viewer][viewer]** · [Use it offline][offline] · [Watch the comparison in 1 min 41 s][curves]

[![Tungsten tested at 300 °C. The moving stress–strain curve is compared with the fixed grey unirradiated reference. The inset shows the first 1% of strain.](notes/animations/stress-strain-en.gif)][viewer]

Select a test series and press **Play** to follow the curve from zero load to the last recorded point. Pause at any exposure, jump to a specimen or export the displayed coordinates as CSV. The inset magnifies the first 1% of strain. The grey curve holds the unirradiated specimen fixed.

At a test temperature of **300 °C**, the reference reached **299 MPa** with **50.9%** reported elongation. Specimen 1W08 fractured at **683 MPa** with no measurable plastic elongation. The [ORNL experiments][ornl] used different single crystals irradiated in the HFIR fission reactor. The blue segment restores the elastic slope removed in the original report.

**How to read the clock.** Days match the fast neutron fluence above 100 keV to the [OpenMC calculation](data/tensile/fast.json). The dashed curve at day 365 interpolates across a gap between tests at 68.00 and 368.74 equivalent days. Irradiation temperatures and neutron spectra differ. These tests cannot predict when the W7-X tile would fracture.

[Specimens and test conditions](data/tensile/tests.csv) · [Stress–strain points](data/tensile/paths.csv) · [Daily comparison](data/tensile/daily.csv) · [Reconstruction method](notes/v1.6.0/Methods.md)

## Watch in Spanish or English

| Film · 1080p at 60 fps | Duration | Subtitles |
|---|---:|---|
| [From fusion to the mechanical response of tungsten][full] | 47:51 | [ES](voice/v1.6.0/W7X-completo-v1.6-ES-EN.es.srt) · [EN](voice/v1.6.0/W7X-completo-v1.6-ES-EN.en.srt) |
| [Tensile testing, fast fluence and hardening][tension] | 04:28.5 | [ES](voice/v1.6.0/W7X-traccion-v1.6-ES-EN.es.srt) · [EN](voice/v1.6.0/W7X-traccion-v1.6-ES-EN.en.srt) |
| [Stress–strain curves at 500 °C and 300 °C][curves] | 01:41 | [ES](voice/v1.6.0/W7X-evolucion-v1.6-ES-EN.es.srt) · [EN](voice/v1.6.0/W7X-evolucion-v1.6-ES-EN.en.srt) |

Each MP4 contains both narrations and both subtitle tracks. Spanish plays by default. Select **Audio → English** in a player with track selection, then choose subtitles independently. Both voices are synthetic. Figure labels are in English.

[English transcript](voice/v1.6.0/transcript-en.md) · [Spanish transcript](voice/v1.6.0/transcript-es.md) · [Frame gallery](notes/v1.6.0/overview.jpg) · [Editable Blender cascade][blend]

The tensile chapter starts at **37:31**. The two earlier standalone clips remain available in v1.4.0 · [Displacement cascades][md] · [Hardening and swelling][mech]

## From fusion to a first collision

All timestamps refer to the full film. The GIFs compress time for viewing. Where a simulation clock is present, it gives the physical time.

| 04:16 · D–T fusion | 06:58 · Elastic scattering on tungsten |
|:---|:---|
| ![Deuterium and tritium nuclei fuse into helium-4 and a neutron.](notes/animations/fusion.gif) | ![Neutron deflection and the recoil of a tungsten-183 nucleus.](notes/animations/scattering.gif) |
| The neutron carries about 14.1 MeV. The helium-4 nucleus carries about 3.5 MeV. | In [Geant4 history 67,335](data/geant4/replay_w.csv), the neutron transfers 1,997.5 eV to a ¹⁸³W nucleus. |

The OpenMC vacuum flight and the Geant4 collision come from independent histories. The recoil direction and [estimated damage energy](notes/METHODS.md) set the initial conditions for molecular dynamics.

## Which defects survive the cascade?

| 09:39 · Ballistic transfer | 10:52 · Recovery of the lattice |
|:---|:---|
| ![A ring follows tungsten atom 32,957 as it transfers kinetic energy to neighbouring atoms.](notes/animations/cascade.gif) | ![Vacancy and interstitial markers appear and disappear during the cascade.](notes/animations/recovery.gif) |
| **LAMMPS** starts atom 32,957 with 1,682.2 eV in tungsten at 300 K. The ring tracks that atom. Amber highlights energetic neighbours. | **OVITO** assigns atoms to reference sites. Circles mark vacancies. Diamonds mark sites with self-interstitial atoms (SIAs). A ×2 mark counts two SIAs at the same site. |

At **10:13** and **11:30**, synchronised 3D and planar views show [two local transfers](data/dense/events.json). One creates a vacancy. In the other, atom 33,014 fills a vacant site. The [four overlapping cascades](data/ovito) at **15:35** use the same periodic cell. We checked site occupancies in **342 complete states of 43,904 atoms**. The Blender close-up follows 261 atoms through 741 more finely spaced samples.

## From displacement dose to hardening

At **27:11**, the film compares two responses scored on the same OpenMC neutron tracks in 5 mm of natural tungsten. The incident neutron energy current is 1 MW/m² for 365 days.

| Quantity | Result | Interpretation |
|---|---:|---|
| Linear damage-energy conversion | 1.0396 dpa | [MT 444](data/openmc/WDT/responses.csv), 90 eV threshold |
| NRT-dpa | **2.627918 ± 0.001697** | [JEFF-3.3 DPA, MT 901](notes/ARC_DPA.md) |
| arc-dpa | **0.415722 ± 0.000271** | [Same histories, MT 900](data/arc/comparison.csv) with athermal recombination |

The quoted errors describe Monte Carlo sampling. The arc-dpa response is 84.18% lower than the matched NRT response. It estimates primary damage after prompt recombination. The year-end inventory also depends on migration, clustering and losses during irradiation.

## How the defect population changes the tile

| 33:57 · Dislocation pinning | 34:28.5 · Vickers indentation |
|:---|:---|
| ![A dislocation bows between obstacles as the spacing decreases.](notes/animations/pinning.gif) | ![A Vickers indenter leaves different residual impressions in the two specimens.](notes/animations/vickers.gif) |
| The diagram illustrates the obstacle spacing used in the dispersed barrier hardening model. | The animation illustrates the [1W25 measurements][hu] in fission-irradiated tungsten. Hardness rose from **3.69 to 4.30 GPa**. At equal force, the harder specimen retains a smaller impression. |

| 42:35 · Mechanical mesh and nodal displacement | 44:25.5 · Heat transfer across the interfaces |
|:---|:---|
| ![The hexahedral mesh becomes transparent and gives way to the nodal displacement field in micrometres.](notes/animations/mesh.gif) | ![Triangular elements at the tungsten, graphite and CuCrZr interface give way to the temperature field.](notes/animations/thermal.gif) |
| **CalculiX** resolves 2,560 hexahedra in a quarter tile. Colour shows unscaled displacement in µm. The animation reveals a static solution with displacements magnified up to 400×. | **FEniCSx** resolves the solid half-section with 683,758 triangles. The mesh gives way to the steady temperature field under an added surface load of 100 kW/m². |

In the [reference calculation](data/annual/day-365.csv) at 349.5 K, the predicted hardness increase is **4.35 GPa** for a 1 nm minimum obstacle diameter. Raising that cutoff to 2 nm reduces the estimate to **1.71 GPa**. The swelling calculation retains all cluster sizes.

The model gives **0.1037% free volumetric swelling**. A free 100 mm tile lengthens by **34.56 µm**. With both in-plane directions restrained at fixed temperature, the [mean in-plane stress](data/annual/calculix.csv) is **−195.73 MPa**. These ideal support conditions and the assumed primary cluster distribution limit the interpretation. The calculation does not determine component lifetime.

### Heat transfer to the coolant

At **44:58**, an extra 500 W reaches the tile surface. In the first minute the model transfers **17.72 kJ** to the water and stores **12.28 kJ** in the solids. The following sections resolve wall heat flux and the rise in coolant enthalpy along the 100 mm channel. [Thermomechanical inputs and calculations][thermo]

## Data and verification

[Tensile methods](notes/v1.6.0/Methods.md) · [Tensile data, OpenMC runs and code][tensile] · [SHA-256 hashes](notes/v1.6.0/SHA256SUMS) · [Video checks](notes/v1.6.0/control-completo.json)

The [earlier calculations](notes/v1.4.0/README.md), [numerical archive][methods], [transport methods](notes/METHODS.md), [references](notes/SOURCES.md) and [geometry licences](notes/licenses) document the underlying simulations.

<details>
<summary>Check the interactive viewer and release files</summary>

The viewer runs in a browser without installing any software. To verify all four series and both languages from the repository, use Node.js. The Python check uses FFprobe and FFmpeg to compare the downloaded v1.6.0 files with the release manifest, subtitle cues and chapter timings.

~~~sh
node research/check_tensile_viewer.js
python3 research/check_v16.py /path/to/downloads
~~~

</details>

[viewer]: https://eealanoca.github.io/w7x-neutron-damage/?lang=en
[release]: https://github.com/eealanoca/w7x-neutron-damage/releases/tag/v1.6.0
[full]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.6.0/W7X-completo-v1.6-ES-EN.mp4
[tension]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.6.0/W7X-traccion-v1.6-ES-EN.mp4
[curves]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.6.0/W7X-evolucion-v1.6-ES-EN.mp4
[offline]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.6.0/Curvas.html
[tensile]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.6.0/W7X-tensile-data.zip
[thermo]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.6.0/W7X-thermomechanics-v1.5.zip
[ornl]: https://fmp.ornl.gov/semiannual-progress-reports/fusion-materials-semiannual-progress-report-61.pdf#page=122
[md]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.4.0/W7X-cascadas-ES-EN.mp4
[mech]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.4.0/W7X-tungsteno-ES-EN.mp4
[blend]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.4.0/W-Cascade.blend
[methods]: https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.4.0/W7X-methods.zip
[hu]: https://www.osti.gov/servlets/purl/1327659#page=8
[baffle]: https://doi.org/10.1088/1741-4326/acaf0e
[ipp]: https://www.ipp.mpg.de/16931/einfuehrung
