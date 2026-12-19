# Annual displacement dose in the 5 mm tungsten baffle tile

**OpenMC 0.16.0 · Natural tungsten · 14.1 MeV · 1 MW/m² for 365 days**

This calculation uses the geometry and continuous-energy transport data of the film's WDT model. The incident source is hypothetical. The result applies to the specified tile, with finite lateral leakage, and cannot be interpreted as a measured dose at Wendelstein 7-X. The new response functions come from the **JEFF-3.3 DPA** sublibrary. The original transport library remains unchanged.

## Results

| Independent run | arc-dpa | NRT-dpa | arc / NRT |
|---|---:|---:|---:|
| WDT, seed 714174 | 0.415722 ± 0.000271 | 2.627918 ± 0.001697 | 0.158194 ± 0.000010 |
| Control, seed 717884 | 0.416105 ± 0.000233 | 2.629941 ± 0.001447 | 0.158218 ± 0.000010 |
| Repeat, seed 953711 | 0.415731 ± 0.000180 | 2.627724 ± 0.001122 | 0.158210 ± 0.000008 |

The reference and control each use 60 batches of 20,000 source particles. The third run uses 60 batches of 40,000. All three seeds are distinct. The control differs from WDT by 1.07 and 0.91 combined Monte Carlo standard errors for arc and NRT. For the [new repeat](../data/arc/validation.json) those differences are +0.028 and −0.095, respectively. The film retains WDT as the reference throughout.

Quoted uncertainties are one standard error of the mean. They exclude the nuclear data, damage model, material and exposure uncertainties. The ratio uses the covariance of the paired responses, reconstructed from the variance of their sum.

The correction gives **84.18% fewer predicted displacements** on this matched basis. A displacement dose measures production over an exposure. It does not give a fraction of atoms remaining defective, a vacancy density or a component lifetime.

Let $A$ and $B$ be the paired arc and NRT estimates, with $R=A/B$. Using the OpenMC tally for $A+B$, the covariance of the means is $s_{AB}=(s_{A+B}^2-s_A^2-s_B^2)/2$. To first order,

$$s_R^2 \simeq (s_A^2 + R^2s_B^2 - 2R s_{AB}) / B^2.$$

The estimated correlation is 0.9954 in WDT. Independent runs use a different comparison, $z=(D_i-D_1)/\sqrt{s_i^2+s_1^2}$.

## Calculation

The incoming angular current has density $p(\mu)=2\mu$ on $0<\mu<1$. The transverse area is 50 cm² and the tungsten volume is 25 cm³. At the specified incident energy current, the crossing count per area is

$$F=\frac{(10^6\ \mathrm{W/m^2})(365\times86400\ \mathrm{s})}{10^4(14.1\times10^6\ \mathrm{eV})(1.602176634\times10^{-19}\ \mathrm{J/eV})}=1.39597326\times10^{21}\ \mathrm{cm^{-2}}.$$

An [OpenMC energy-function filter](https://docs.openmc.org/en/stable/pythonapi/generated/openmc.EnergyFunctionFilter.html) multiplies a track-length flux score in the tungsten cell by a microscopic displacement cross section. For response $m$ the volume-averaged dose is

$$D_m=10^{-24}\frac{F}{h}\,\frac{1}{N_s}\sum_{p=1}^{N_s}\sum_{j\in W(p)} w_j\ell_j\,\sigma_{d,m}(E_j).$$

Here $h=0.5$ cm, $N_s$ counts source histories, $\ell_j$ is a track segment in cm and $w_j$ its statistical weight. The score includes all neutron tracks in the cell, including secondaries. The factor $10^{-24}$ converts barns to cm². The cross sections already integrate damage production over recoil distributions. No new event-by-event recoil spectrum is inferred from MT 444. There is no extra division by atom density or displacement threshold. The two WDT track-length means are 148.900414 and 941.249279 barn cm per source neutron.

The WDT scalar fluence averaged inside the tungsten is $2.80375\times10^{21}$ cm⁻². It differs from the incoming crossing count because directions, path lengths, scattering and secondary production affect the tracks inside the material.

## Reconciling the two NRT estimates

| Response or approximation | Threshold | WDT dose |
|---|---:|---:|
| Linear conversion of integrated damage energy, MT 444, chapter 29 | 90 eV | 1.039605 dpa |
| Same linear conversion with only the threshold changed | 70 eV | 1.336635 dpa |
| JEFF-3.3 DPA, MF 3 MT 901, NRT | 70 eV | 2.627918 dpa |
| JEFF-3.3 DPA, MF 3 MT 900, arc | Matched W evaluation | 0.415722 dpa |

The threshold change alone scales the first entry by 90/70. The difference at fixed threshold comes from using different energy-dependent damage responses. For example, at 14.1 MeV the transport files give an abundance-weighted MT 444 value of 96,901.98 eV barn. The linear conversion at 70 eV yields 553.73 barns. The evaluated NRT and arc responses are 1,134.14 and 175.45 barns. The exact physical origin of the library difference would require a reaction-by-reaction evaluation. It is outside the sampling error and cannot be attributed to recombination. The matched comparison uses only the last two rows.

## Checks and outputs

- All 38 continuous-energy neutron file hashes matched the original record. For the two original seeds, the three existing tally sums and sums of squares agree with the old statepoints to relative differences below $2\times10^{-15}$ in these runs.
- Both response tables have 123,045 energy nodes. Two readers, one using OpenMC and one parsing fixed-width ENDF records, agree with the statepoint filters. Interpolation is linear in both energy and cross section.
- A separate unweighted flux tally resolves the source line within a 1 eV window and uses 2 keV bins through most of the continuum. A midpoint integration over all 7,057 bins differs from the pointwise result by less than one part per million for both models in all three runs. The same histories enter this numerical check.
- The mean of the 20 equal-volume depth slabs reproduces the full-tile result. At the front and back quarter-millimetre slabs the reference arc doses are 0.515986 and 0.342151 dpa.
- The [comparison](../data/arc/comparison.csv), [depth profile](../data/arc/WDT-depth.csv) and [spectrum](../data/arc/WDT-spectrum.csv.gz) use the full exposure. The spectrum file contains the independent midpoint quadrature. Use the direct track-length results for final values.

The 1 eV window centred at 14.1 MeV contributes 82.066% of the WDT arc dose and 83.922% of its NRT dose. The energy window can also contain scattered neutrons. Membership alone does not establish collision history.

## Reproduction

The portable NPZ files contain the raw batch sums and sums of squares, energy boundaries, original scores, seed and version. To verify all three runs without a transport installation, run from the project root with Python 3.12, NumPy and h5py.

~~~sh
python research/arc_reduce.py
python research/arc_check.py
~~~

To repeat all three transport calculations, use OpenMC 0.16.0 and set OPENMC_CROSS_SECTIONS to the XML index for the [original transport data](neutron-data.sha256).

~~~sh
python research/arc_transport.py --threads 4
python research/arc_reduce.py --states builds/arc
python research/arc_transport.py --validation --out builds/repeat --threads 4
python research/arc_check.py --state builds/repeat/WDT --save builds/repeat/results
~~~

Reference and control tables go to builds/arc/results. The third run goes to builds/repeat/results. The reduction checks the original transport tallies, cell and source parameters, independent quadrature, covariance and depth integrals. Last digits may vary with floating-point reduction order.

## Response data and licence

Joint Evaluated Fission and Fusion Project (2017), [JEFF-3.3 Evaluated Data — DPA data](https://doi.org/10.82555/328e3-swx19), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The tungsten file credits A. Yu. Konobeyev, U. Fischer and S. P. Simakov (KIT). The file ENDF_format/74_W0.dxs was extracted from JEFF33-dpa.zip and gzip-compressed without changing the evaluation. The archive SHA-256 is b336af3dc04c763199b9971d70dda24ac1f4d8a8b333220ee43f7067fb7ae2b8. The uncompressed tungsten file SHA-256 is e89b1cc6cfb34daa01c785d854237805ce8e9d3edfb6900434433295542871be. See [Plompen et al., European Physical Journal A 56, 181 (2020)](https://doi.org/10.1140/epja/s10050-020-00141-9) for the displacement evaluation and identifiers.
