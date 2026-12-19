# Reading the tungsten cascade

At **10:13** the paired views follow the first displacement. At **11:30** they follow recombination at two other sites. The corresponding times in the short film are **03:11** and **04:28**. The [two event records](../data/dense/events.json) identify the atoms in each cell at both ends of the sampling interval.

## Symbols in the atomistic views

The reference crystal has 43,904 body-centred cubic tungsten sites and the same number of tungsten atoms. Each atom is assigned in three dimensions to the nearest reference site with periodic boundary conditions. The planar view is a projection of this assignment.

| Atoms assigned to one Wigner–Seitz cell | Symbol in the cascade view | Defect contribution |
|---:|---|---|
| 0 | Circle | One vacancy (V) |
| 1 | No defect marker | Zero |
| 2 | Diamond | One self-interstitial atom (SIA) |
| 3 | Diamond with ×2 | Two SIAs |

![Wigner–Seitz markers at 0.05446 ps. One diamond is labelled ×2.](SIA.jpg)

**Example at 11:04** (04:02 in the excerpt). At 0.05446 ps, nine sites are vacant. Seven cells contain two atoms each and one cell contains three. The eight diamonds therefore indicate $7+2=9$ SIAs, giving nine Frenkel pairs. [Sample 65 of the first trajectory](../data/md1.npz) contains the underlying counts and reference positions. [The verification script](../research/verify.py) checks this example.

“Self” means the displaced atom belongs to the host species, in this case tungsten. A diamond marks the reference site of a multiply occupied cell. The assignment alone cannot identify which of two occupants is the extra atom, determine its precise position or establish a particular interstitial configuration. The [OVITO Wigner–Seitz description](https://www.ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html) explains the counting convention. The [analysis code](../research/trajectory.py) implements it directly on LAMMPS coordinates.

One **Frenkel pair** consists of a vacancy and a self-interstitial. For cell populations $n_i$, the counts satisfy

$$N_\mathrm{SIA}-N_\mathrm{V}=\sum_i(n_i-1)=N_\mathrm{atoms}-N_\mathrm{sites}.$$

The right-hand side vanishes for this closed periodic crystal. Three vacancies and three SIAs amount to three pairs. This count does not assign each vacancy a unique partner. At the cascade peak, rapid crossings of cell boundaries make the count a measure of instantaneous disorder. The three pairs remaining at 10.392 ps describe one saved configuration. Longer observation would be needed to assess their stability. See [Setyawan et al. on displacement cascades in tungsten](https://arxiv.org/abs/1404.6490).

## Two resolved events

| Transfer | Atom ID | Cell populations before and after | Bracketing times in fs |
|---|---:|---|---|
| Creation of a vacancy and an SIA | 32,957 | (1, 1) → (0, 2) | 3.942083–4.062741 |
| Local recombination | 33,014 | (2, 0) → (1, 1) | 294.635440–295.471728 |

The second event removes one local vacancy and one local SIA. Atoms elsewhere in the crystal can cross cell boundaries during the same interval. The whole-crystal count can therefore change independently of the two-cell display.

## Quantities reported at different scales

| Quantity | Meaning in the calculation |
|---|---|
| Primary knock-on atom (PKA) | The tungsten atom set in motion by the neutron. The selected Geant4 recoil energy is 1,997.5 eV. |
| Damage energy | Energy available for atomic motion after the estimate of electronic losses. The selected impulse in LAMMPS uses 1,682.2 eV. |
| NRT displacement count | The Norgett–Robinson–Torrens model predicts displacements from damage energy and a specified threshold. |
| arc-dpa | Athermal recombination-corrected displacements per atom. For one recoil the model first gives an expected count, 3.54 pairs here. A dose requires normalization to the number of target atoms and the exposure. |
| Linear NRT estimate from MT 444 | The model gives 1.039605 displacements per atom (dpa) averaged over the tungsten tile for the reference year. A single atom may be displaced more than once. This dose cannot be read as a fraction of atoms left defective. |
| Paired NRT and arc doses | [JEFF-3.3 DPA for natural tungsten](ARC_DPA.md) gives 2.627918 NRT-dpa and 0.415722 arc-dpa over the reference year. The ratio uses the two responses from the same evaluation. |
| Incident neutron current density | Incoming neutrons crossing a unit of frontal area per unit time. Integration over time gives the crossing count per area, stored in the historical data field `fluence`. The inward current includes the normal cosine factor. Scalar flux integrates over direction without that factor. |

The recoil comparison uses a 70 eV threshold for the [Nordlund et al. tungsten fit](https://doi.org/10.1038/s41467-018-03415-5). The linear tile estimate uses a 90 eV engineering convention and the [OpenMC damage-energy tally](https://docs.openmc.org/en/stable/usersguide/tallies.html). An independent calculation with [displacement cross sections](ARC_DPA.md) uses the same transport histories. The [methods](METHODS.md) describe how the three calculations are normalized. Wendelstein 7-X supplies the geometric reference. The D–T source and continuous exposure are hypothetical.
