# Single-crystal tungsten tensile curves • v1.6.0

Open the [interactive viewer](https://eealanoca.github.io/w7x-neutron-damage/?lang=en) or use Curvas.html offline. Play or scrub the linear day slider, select individual tests or export the displayed curve. Playback allocates similar time to each interval and pauses at tests. The colour and dash pattern distinguish a published trace, the restored elastic slope and a graphical interpolation. The grey reference stays fixed at the same tensile test temperature.

## Interpretation

The tests come from [Garrison et al., DOE/ER-0313/61, section 4.4, Table 1 and Figures 7, 8, 13, 17](https://fmp.ornl.gov/semiannual-progress-reports/fusion-materials-semiannual-progress-report-61.pdf#page=122). They are independent destructive tests on ⟨110⟩ single crystals, irradiated at HFIR in a fission spectrum. The 15 traces cover 14 specimens. The control 1W57 appears twice. Temperature and fluence both vary. The comparison cannot establish a time law for the hypothetical D–T tile, which has a modelled mean temperature near 76 °C. The actual [Wendelstein 7-X fuel system](https://www.ipp.mpg.de/16931/einfuehrung) differs from this hypothetical source.

| Series | Test °C | Irradiation °C | Last matched day |
|---|---|---|---|
| A300 | 300 | 370, 461, 360, 430 | 368.74 |
| A500 | 500 | 800, 690, 700 | 287.67 |
| B300 | 300 | 90 | 13.08 |
| C90 | 90 | 90 | 13.08 |

The report removed the elastic slope because crosshead displacement includes machine compliance. PDF vector paths were digitised after subtracting plot offsets. The upper stress at each repeated displacement was retained. Raw peak stress and elongation differed from Table 1 by at most 0.981 MPa and 0.105 percentage points before rescaling. Engineering stress is F/A₀. Engineering strain is ΔL/L₀. For a fixed test temperature, the same approximate elastic modulus is applied across doses. Adiabatic single-crystal stiffnesses come from [Lowrie and Gonas (1967)](https://doi.org/10.1063/1.1709158). With S = C⁻¹, 1/E₁₁₀ = (S₁₁ + S₁₂)/2 + S₄₄/4. The displayed trace adds a straight segment up to the first finite stress σ₀ with extension 100 σ₀/E in percent. The published elongation excludes this term. A cross marks the final available trace point. No post-fracture path was added.

Within each pair, strain and stress are blended on corresponding pre-peak and post-peak branch fractions, retaining the original vertices. Missing branches collapse to a single point. This is only a graphical interpolation. Day 365 lies inside the gap from 68.00 to 368.74 days. The numerical guide there is 680 MPa and 0.44% elongation. The subsequent test, 1W08, failed at 683 MPa with zero reported elongation. The displayed strain of 0.171% is entirely reconstructed. There is no extrapolation to 730 or 1,095 days.

## Fast fluence

Three independent OpenMC 0.16.0 runs used ENDF/B-VII.1 with 60 batches of 20,000 histories each. The hypothetical 14.1 MeV source supplies incident power of 5 kW over 50 × 100 mm with p(μ) = 2μ. The W volume is 25 cm³. The W cell track-length score above 100 keV yields a daily fluence Φ₁ = 86,400 (P/Eₙ) ⟨ℓ⟩/V in SI units. Independent batch errors give (7.648 ± 0.004) × 10²² m⁻² per day. This sampling error excludes uncertainty in the physical model. Time in days is Φ_HFIR / Φ₁. Equal fast fluence leaves material, spectra, dpa and transmutation different.

The tile model supplies a separate estimate of the increase in flow stress through dispersed barrier hardening, Δσ = √(Δσᵢ² + Δσᵥ²). The 1 nm cutoff gives 1,338 MPa at day 7 and 1,360 MPa at day 365. These increments cannot determine fracture stress or elongation.

## Files and reproduction

- data/tests.csv, source_coordinates.csv and paths.csv give test metadata, digitised coordinates and reconstructed stress–strain pairs.
- data/daily.csv includes exact test rows and interpolated integer days. The source field distinguishes them. The area in MJ/m³ integrates nominal stress against dimensionless strain. It does not measure fracture toughness.
- data/tile.csv is the earlier Xolotl-based calculation for the modelled tile. Each work/mc* directory includes the new OpenMC inputs, statepoint and text tally.
- Run python src/family.py and python src/explore.py from the extracted archive with NumPy. Run node src/test.js to check both languages, plots, playback and CSV values. The HTML is self-contained.
- For independent source verification, download the linked DOE report as refs/rep.pdf and run python src/audit.py with h5py, NumPy and Poppler. The original report is not bundled. To redigitise it with Poppler, run python src/curves.py first. The parser checks the PDF SHA-256 and uses the SVG formatting of the original extraction environment.
- The XML input sets can run independently with OpenMC 0.16 and compatible ENDF/B-VII.1 data. The fast.py driver uses the project library check and original WDT geometry. The film scripts depend on the local project render environment, original video, licensed fonts and speech models. The bundle includes the chapter scripts and numerical inputs, without those dependencies or the full movie.
