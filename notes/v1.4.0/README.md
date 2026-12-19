# From a recoil to a year of irradiation

[English film guide](../../README.md) · [Guía en español](../../README.es.md) · [Analysis archive](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.4.0/W7X-methods.zip)

The film follows three different clocks. LAMMPS resolves ballistic collisions in femtoseconds and recovery over picoseconds. MMonCa follows selected residual defects over nanoseconds. A separate cluster dynamics calculation estimates how a continuously supplied population evolves over 365 days. The four cascades alone cannot establish a service lifetime.

## 08:24–12:46 and 15:35–16:13 · Atomic trajectories

The five-minute excerpt joins these two intervals of the main film, retaining the original chapter numbers on screen. Each impulse starts from the preceding configuration. The peak and final counts are **whole-cell totals** at the recorded instants.

| Impulse | Full states | Peak pairs | Final pairs | Elapsed time after impulse |
|---:|---:|---:|---:|---:|
| [1](../../data/ovito/cascade-1.csv) | 156 | 31 | 3 | 10.3921 ps |
| [2](../../data/ovito/cascade-2.csv) | 62 | 23 | 5 | 11.0324 ps |
| [3](../../data/ovito/cascade-3.csv) | 62 | 34 | 10 | 10.2663 ps |
| [4](../../data/ovito/cascade-4.csv) | 62 | 37 | 10 | 11.0732 ps |

The LAMMPS rerun used the [original inputs](../../research/lammps) and four MPI ranks. Each final dump was identical to the corresponding archived dump after decompression. The [trajectory comparison](control-lammps-ovito.json) covers all compacted positions, energies, times and site arrays. [OVITO's Wigner–Seitz method](https://www.ovito.org/manual/reference/pipelines/modifiers/wigner_seitz_analysis.html) assigned each of the 43,904 atoms to its nearest ideal site in the periodic BCC reference. For an occupancy of zero the site contributes one vacancy. An occupancy of *n* greater than one contributes *n* − 1 self-interstitial atoms. The markers identify sites. Occupancy alone cannot identify which individual atom is interstitial.

The [Blender project](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.4.0/W-Cascade.blend) uses a cutaway of the first cascade. The text block `LAMMPS.csv` lists the integration step, time in ps and kinetic energy in eV for atom 32,957. The 741 sampled instants are unevenly spaced in physical time. The [scene audit](control-blender.json) checked their coordinates and animation times after reopening the project. In the film, the compositor projects the 3D coordinates and shades the atomic spheres with material passes rendered in Blender Cycles. The 2D views isolate site crossings for comparison.

## 27:11–33:57 · Dose, temperature and defect populations

- **OpenMC** scores the [matched NRT and arc-dpa response](../ARC_DPA.md) on the same neutron histories. The imposed D–T energy current is 1 MW/m² for 31,536,000 s. The W layer is divided into [20 equal 0.25 mm slices](../../data/annual/profile.csv). The equivalent pair source in each slice is the atomic density times its arc-dpa rate. The athermal correction enters once.
- **FEniCSx** solves steady conduction on a solid half-section with a 300 K water boundary. The reference mean in W is 349.5 K. **MOOSE** checks the through-thickness gradient in one dimension using the rear temperature from FEniCSx. The shared boundary condition limits the independence of this comparison.
- **MMonCa** starts from the one- and four-impulse residual populations. Across [64 matched seeds per state](../../data/annual/mm_summary.csv), 1.83 ± 0.13 and 5.72 ± 0.25 pairs remain on average at the nominal 10 ns checkpoint. Errors are standard errors of the mean. The scene at 31:18 follows one shorter trajectory with 1,201 recorded states and a final time of 192.432 ps.
- **Xolotl** supplies the tungsten reaction network. The annual calculation evolves each layer independently, including aggregation, dissociation, recombination, sinks and an assumed loss term for overlap with later cascades. The [network-size checks](../../data/annual/sensitivity.csv) test truncation. The reference source follows a [published power-law distribution](https://doi.org/10.1088/1741-4326/add027) used at higher temperatures. Transferring that distribution to 349.5 K is a modelling assumption.

The reference [annual balance](control-fisico.json) retains about **0.29% of the modelled pair production**. At day 365 the density of vacancies corresponds to **0.120% of lattice sites**. The denominators differ. Neither percentage is interchangeable with the accumulated arc-dpa.

## 33:57–38:25.5 · Obstacles, volume change and supports

The dispersed barrier hardening estimate uses number density $C_j$, equivalent diameter $d_j$ and barrier strength $\alpha_j$ for each class of obstacles.

$$
\Delta\sigma = M\mu b \sqrt{\sum_j \alpha_j^2 C_j d_j}, \qquad \Delta H \simeq 3.2\,\Delta\sigma
$$

Here $M=3.06$, $\mu=161$ GPa and $b=0.2741$ nm. The reference cutoff is 1 nm. The geometry of the pinning and indentation sequences is illustrative. The calculation does not resolve moving dislocations or transient plastic flow beneath an indenter. The [1W25 measurement](https://www.osti.gov/servlets/purl/1327659#page=8) is a comparison at a different irradiation spectrum and temperature. For this specimen the calculated contribution of the loops alone is 0.635 GPa and the measured total increment is 0.61 GPa.

For free volume change, the model sums the number density of **all** clusters times their relaxation volumes. The equivalent linear eigenstrain is $(1+\Delta V/V)^{1/3}-1$. The [CalculiX model](../../data/annual/calculix.csv) applies that strain at fixed temperature to a quarter of the tile, then reflects the results for display. The length change spans both ends of the 100 mm tile. The colour bar gives the displacement magnitude at each node. The animated reveal and the 400× magnification show a static solution.

| Scenario and daily series | Mean temperature | Hardness increase at 1 nm | Free swelling |
|---|---:|---:|---:|
| [Reference source](../../data/annual/daily.csv) | 349.5 K | 4.35 GPa | 0.1037% |
| [Size limited by the recoil spectrum](../../data/annual/daily_pka.csv) | 349.5 K | 3.57 GPa | 0.0774% |
| [Alternative monomer fractions](../../data/annual/daily_split.csv) | 349.5 K | 3.08 GPa | 0.0565% |
| [Reference source with 100 kW/m² extra surface heat](../../data/annual/daily_heat.csv) | 420.8 K | 4.13 GPa | 0.0950% |

In the [365-day table](../../data/annual/day-365.csv), `H_GPa`, `H_cut15_GPa` and `H_cut2_GPa` are hardness increments for minimum diameters of 1, 1.5 and 2 nm. `flow_MPa` is the predicted increment in flow stress. `swelling_pct` is the free relative change in volume expressed as a percentage. The four rows describe separate assumptions. They do not define a statistical confidence interval. The model omits gas retention, transmutation products, precipitates and the actual preload of the mounted tile.

## Viewing and verification

Download the [three bilingual MP4s and checksums](https://github.com/eealanoca/w7x-neutron-damage/releases/tag/v1.4.0). The Spanish-language offline viewer in `W7X-methods.zip` is at `w7x-mechanics/annual/visual/output/Guia.html`. Place the MP4s next to it to use the scene index. The charts work independently of video playback. The archive also supplies solver inputs, histories, rendering code and the Blender project. For the original transport and MD inputs use the [v1.4.0 source tree](https://github.com/eealanoca/w7x-neutron-damage/tree/v1.4.0). Solver installations, nuclear libraries, the previous editing environment, voice weights and third-party fonts are external dependencies.

| Edition | Frames | Markers | Spanish captions | English captions |
|---|---:|---:|---:|---:|
| [Full film](control-completo.json) | 138,330 | 57 | 580 | 499 |
| [Cascades](control-cascadas.json) | 18,000 | 8 | 73 | 65 |
| [Kinetics and mechanics](control-tungsteno.json) | 29,070 | 15 | 129 | 117 |

The [edit comparison](control-montaje.json) checks frame timing, chapter boundaries, captions and sampled luminance at 12-pixel intervals. The two excerpts matched the corresponding full-film samples. The [voice check](control-voz.json) measures signal levels and edit points. Listening quality and scientific validity cannot be inferred from a checksum. The visual inspection used representative frames.

Run `python research/check_v14.py` to check the tables and transcripts, or append a directory containing the three videos for stream and embedded caption checks. The [release manifest](SHA256SUMS) covers the MP4s, six external subtitle files, Blender project and numerical archive. The animated previews use [these cut points](../../film/release_previews.py).
