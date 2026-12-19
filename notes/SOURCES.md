# Chapter guide and literature

The publications support the geometry, physical models and experimental comparison. Counts and estimates for this particular exposure come from the archived calculations. Each time refers to the start of a chapter.

## 00:00 · Neutron displacement damage in tungsten

What can a single neutron do to a tungsten tile? The geometry here is based on a vertical baffle installed in Wendelstein 7-X.

In this cascade, the vacancy count peaks at 31. Ten picoseconds later, just three vacancies and three self-interstitials remain.

The tungsten tiles are real. The deuterium–tritium source is a hypothetical exposure for this calculation. Wendelstein 7-X does not use tritium as fuel.

[IPP · Wendelstein 7-X fuels and dimensions](https://www.ipp.mpg.de/16931/einfuehrung) · [Nuclear Materials and Energy · Tungsten components in OP2.1](https://doi.org/10.1016/j.nme.2023.101514)

## 00:36 · Cryostat, plasma vessel and diagnostic ports

At the Max Planck Institute for Plasma Physics in Greifswald, the stellarator has a major radius of about five and a half metres.

The superconducting coils lie between the outer cryostat shell and the plasma vessel. An insulating vacuum limits heat transfer by gas conduction.

The machine has 254 ports for access, heating and diagnostics. The reconstruction follows the coil centre lines, but the layout of the ports is approximate.

[IPP · Wendelstein 7-X fuels and dimensions](https://www.ipp.mpg.de/16931/einfuehrung) · [IPP · Magnet system, ports and cryostat](https://www.ipp.mpg.de/3766317/W7X_en_2023.pdf#page=2)

## 01:10 · Fivefold periodicity of the superconducting coil system

Magnetic forces on the coils produce mechanical loads that the central support structure must carry.

The system repeats every 72 degrees. Each sector contains ten nonplanar coils and four planar coils.

The 70 coils form seven families. In the vacuum field calculation, all five nonplanar families carry current. Both planar families are switched off.

[IPP · Magnet system, ports and cryostat](https://www.ipp.mpg.de/3766317/W7X_en_2023.pdf#page=2) · [VMEC++ · W7-X coil centre lines](https://github.com/proximafusion/vmecpp_large_cpp_tests/blob/394a09a6b264057ad08e28c22fa84517e4a96d8d/test_data/coils.w7x)

## 01:39 · Vacuum field from discrete current filaments

The Biot–Savart law gives the vacuum field. The cross product fixes the direction of the field from each current element.

We divide each of the 70 coil paths into 96 straight segments. At the reference point, the field magnitude is 2.492 tesla.

Integrating each segment in eight subintervals changes the answer by 0.218 millitesla. This tests the quadrature while keeping the same filament geometry.

[VMEC++ · W7-X coil centre lines](https://github.com/proximafusion/vmecpp_large_cpp_tests/blob/394a09a6b264057ad08e28c22fa84517e4a96d8d/test_data/coils.w7x)

## 02:16 · Fourier representation of the plasma boundary

Watch the cross-section change as the toroidal angle increases. The factor of five in the Fourier phase imposes the fivefold periodicity of the boundary.

The prescribed Fourier surface encloses 27.78 cubic metres. Visible light is concentrated near the edge in this rendering. Brightness here is not a measure of plasma temperature.

Following the unit vector along the vacuum field gives the field lines. Their paths come from the calculation. The apparent motion of the luminous filaments is illustrative.

[VMEC++ · W7-X boundary Fourier coefficients](https://github.com/proximafusion/vmecpp/blob/f5dbf764fb3627cfaea72747a06a77fcc32e7938/examples/data/w7x.json) · [Nuclear Fusion · Filaments and visible emission in W7-X](https://doi.org/10.1088/1741-4326/ad365e)

## 02:56 · Divertor targets and vertical baffle materials

In this campaign, the island divertor had carbon fibre composite targets. The heat shields used graphite and the wall panels were made of stainless steel.

The baffle helps restrict neutral gas flow near the divertor. For the first actively cooled campaign, forty tiles of pure tungsten or tungsten heavy alloy were installed at selected baffle locations.

Module two was fitted with pure tungsten because of the potential heat load from neutral beam injection. This row shows four central metal tiles and graphite at both ends.

[Nuclear Materials and Energy · Tungsten components in OP2.1](https://doi.org/10.1016/j.nme.2023.101514) · [Gao et al. · BM1v geometry and pure tungsten in module 2](https://doi.org/10.1088/1741-4326/acaf0e) · [IPP science report · Tile distribution, figure 7](https://pure.mpg.de/rest/items/item_3480715_2/component/file_3480716/content?download=true#page=70) · [Fusion Science and Technology · Plasma-facing components](https://doi.org/10.1080/15361055.2017.1396860)

## 03:36 · Radial flight scale and local transport geometry

In a symmetry plane, the flight starts about 5.986 metres from the vertical axis. The plasma and vessel contours come from separate geometrical descriptions.

The radial gap from the source to the bare vessel measures 479.2 millimetres. We use that gap as a flight scale. It does not specify the actual position of the baffle.

At the entrance plane, we switch to the local coordinates of a flat tile. The transport model resolves tungsten, a graphite interface, a copper alloy heat sink and a water-cooled steel tube.

[VMEC++ · W7-X boundary Fourier coefficients](https://github.com/proximafusion/vmecpp/blob/f5dbf764fb3627cfaea72747a06a77fcc32e7938/examples/data/w7x.json) · [Mendelevitch et al. · Baffles and heat shields](https://pure.mpg.de/rest/items/item_2145372_1/component/file_2145371/content)

## 04:16 · Energy partition in deuterium–tritium fusion

A deuterium nucleus fuses with a tritium nucleus. The products are a helium-four nucleus and a neutron. The reaction releases about 17.6 MeV.

In the centre-of-mass frame, the two products have equal and opposite momenta. At fixed momentum, classical kinetic energy varies inversely with mass.

With negligible initial kinetic energy, the alpha particle receives roughly 3.5 MeV. For transport, we use the conventional neutron source energy of 14.1 MeV.

[ITER · Energy partition in D–T fusion](https://www.iter.org/sites/default/files/education/1_1_Lecture_Heidbrink_1.pdf#page=2)

## 04:54 · Time of flight of a 14.1 MeV neutron

The neutron has no electric charge. In this model it flies straight across the magnetic field. The radial markers are one centimetre apart.

OpenMC records a vacuum path of 479.2 millimetres. At the relativistic speed of a 14.1 MeV neutron, that flight takes 9.33 nanoseconds.

A separate Geant4 history starts at the tungsten surface at normal incidence. About 19.25 picoseconds later, an elastic collision launches the tungsten recoil.

[ITER · Energy partition in D–T fusion](https://www.iter.org/sites/default/files/education/1_1_Lecture_Heidbrink_1.pdf#page=2) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html) · [Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 05:33 · First-collision probability in 5 mm of tungsten

In Geant4, two hundred thousand neutrons entered a five millimetre tungsten plate at normal incidence. There were 30,374 first interactions, or 15.19 percent of the incident histories.

For a homogeneous plate, the probability of crossing without a collision decreases exponentially with thickness. The total macroscopic cross section sets the attenuation rate.

Inverting the measured survival probability gives 0.329 per centimetre. Among the first interactions, 16,097 were elastic collisions with an identified recoil ion.

[Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 06:12 · Elastic recoil spectrum in natural tungsten

For a head-on elastic collision, the mass ratio sets the maximum fraction of energy transferred. A mass ratio of 184 gives a classical upper bound of about 303 keV.

The median kinetic energy of the identified elastic recoils is only 4.23 keV. The distribution has a long tail extending to several hundred kiloelectronvolts.

To examine the atomic response, we replayed a separate event chosen near two keV. The replay used the saved random generator state and the five millimetre plate geometry.

[Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 06:58 · Energy and direction of the ¹⁸³W recoil

In event 67,335, the neutron strikes a tungsten 183 nucleus. The impact is 989 micrometres below the surface, just inside the first millimetre of metal.

The neutron turns by 9.16 degrees. The tungsten recoil takes up 1,997.5 eV and leaves at 85.4 degrees to the inward normal. Its transverse momentum balances that of the scattered neutron.

The primary knock-on atom now sets neighbouring atoms in motion. This close-up follows the LAMMPS trajectory after the electronic energy loss is subtracted.

[Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 07:42 · Lindhard–Robinson partition for tungsten self-recoils

The recoil excites electrons as well as other nuclei. The Robinson approximation to the Lindhard partition estimates the energy available to drive atomic motion.

The reduced energy accounts for screening of the nuclear interaction. Here both the projectile and the target atoms are tungsten.

We subtract about 315 eV for electronic excitation. The remaining 1,682 eV give the primary atom an initial speed of about 42 kilometres per second. The molecular dynamics run applies no further electronic stopping force.

[Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 08:24 · Body-centred cubic tungsten at 300 K

A conventional tungsten cell has one atom at its centre and eight corner atoms. Each corner contributes one eighth, giving two atoms per cell.

Repeating 28 cells along each axis gives 43,904 atoms in a periodic cube. Each edge measures about 8.86 nanometres.

After equilibration at 300 kelvin, the central atom receives the recoil velocity. We retain the Geant4 direction and use the mean atomic mass of natural tungsten.

[Mason, Nguyen-Manh and Becquart · Interatomic potential for tungsten](https://doi.org/10.1088/1361-648X/aa9776) · [LAMMPS · Adaptive time stepping](https://docs.lammps.org/fix_dt_reset.html)

## 09:01 · Embedded-atom potential and time integration

In the embedded-atom model, the energy of placing an atom depends on the local electron density contributed by its neighbours. A second term describes pair interactions.

The force is the negative gradient of potential energy. LAMMPS adjusts the time step to limit the estimated displacement to 2.5 picometres per step.

A Langevin thermostat acts on an outer group of atoms. Atoms in the core exchange energy with their surroundings through interatomic forces, without direct thermostat forces.

[Mason, Nguyen-Manh and Becquart · Interatomic potential for tungsten](https://doi.org/10.1088/1361-648X/aa9776) · [LAMMPS · Adaptive time stepping](https://docs.lammps.org/fix_dt_reset.html)

## 09:39 · Ballistic energy transfer in the cascade

The ring follows the primary atom through the first few femtoseconds. Changes in direction accompany energy transfer to neighbouring atoms.

Some secondary recoils can displace further atoms. The disturbance spreads through the crystal even as the primary atom loses energy.

In a replacement sequence, an atom moves into a site vacated by its neighbour. The identity of the occupant can change while the site remains occupied.

[Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf) · [Sand et al. · High-energy cascades in tungsten](https://www.sciencedirect.com/science/article/pii/S002231151400364X)

## 10:13 · Wigner–Seitz analysis of lattice occupancy

The Wigner–Seitz construction assigns a region to each reference site. Between neighbouring sites the boundary is the plane of equal distance.

Each atom goes to the nearest site, including periodic images. An empty cell marks a vacancy. Two atoms in one cell contribute one excess atom.

The crystal contains as many atoms as reference sites. The excess count therefore equals the vacancy count. These counts give the number of Frenkel pairs without matching individual partners.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html)

## 10:52 · Frenkel pair population during cascade recovery

Circles locate vacancies and diamonds locate excess occupancy. The camera shows a subset of the lattice, while the graph counts Frenkel pairs across all 43,904 sites.

The recorded maximum is 31 pairs at about 185 femtoseconds. During intense local motion, an atom may cross a cell boundary repeatedly.

During recovery the count falls to three in just over ten picoseconds. The net loss of 28 pairs combines defect creation and annihilation throughout the cascade.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 11:30 · Vacancy and self-interstitial recombination

To resolve one recombination, we saved positions every four integration steps in a replay. Initially the left cell contains two atoms and the right cell is empty.

Atom 33,014 crosses the dividing plane. Each site then has exactly one occupant.

The vacancy and excess occupancy disappear between records separated by 3.343 femtoseconds. This brackets the event in time. The atom filling the vacancy is different from the primary recoil.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html)

## 12:07 · Residual point defects after 10.392 ps

At 10.392 picoseconds, three Frenkel pairs remain. The final count is 9.7 percent of this trajectory's recorded maximum.

A thermal control at the same temperature ends with zero pairs. Estimating cascade variability would require more recoil directions and independent thermal configurations.

At longer times, defects may migrate, cluster or reach sinks such as dislocations and grain boundaries. The residual population provides initial conditions for those processes.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html) · [Mason, Nguyen-Manh and Becquart · Interatomic potential for tungsten](https://doi.org/10.1088/1361-648X/aa9776)

## 12:46 · Norgett–Robinson–Torrens displacement function

The Norgett–Robinson–Torrens model relates damage energy to a displacement count. For a given crystal direction, a threshold describes the energy needed to leave a stable defect.

The model replaces this angular dependence with an effective threshold. Below it, the count is zero. The count is one until the linear branch begins.

For comparison with the tungsten fit of Nordlund and colleagues, we use a 70 eV threshold. The linear branch starts at 175 eV. Dividing this recoil's damage energy by that value gives 9.61 displacements.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 13:32 · Athermal recombination efficiency in tungsten

During early cascade cooling, recombination reduces the defect population. The athermal recombination correction accounts for how this reduction varies with damage energy.

On the linear branch we multiply the NRT count by an efficiency. In tungsten the exponent is minus 0.56 and the high-energy limit is 0.12.

For this recoil the corrected prediction is 3.54 pairs on average. One molecular dynamics trajectory ends with three. A single realization cannot validate an ensemble average.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5)

## 14:12 · Event-wise averaging of the arc-dpa response

For each of the 16,097 elastic recoils, we first calculate its damage energy. We then evaluate both displacement functions at the same 70 eV threshold.

The mean per selected collision is 93.50 displacements with NRT and 15.93 with the athermal correction. Applying the correction to the mean damage energy gives 17.70 instead.

Reversing these operations overestimates the corrected mean by 11.1 percent. This result applies specifically to first elastic collisions at normal incidence.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5) · [Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 14:55 · Contribution of recoils above 100 keV

The three cumulative curves use the same recoil energies. Their weights are event count, NRT displacements and recombination-corrected displacements.

Recoil energies above one hundred keV account for just 6.52 percent of events, yet these events supply 48.06 percent of the NRT displacements.

After the athermal correction their contribution falls to 40.14 percent. The high-energy tail still has a substantial influence on the sample mean.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5) · [Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 15:35 · Spatial overlap of four displacement cascades

We next restart from the previous cascade and apply another impulse in the same neighbourhood. These four impulses deliberately force overlap within a single periodic cell.

The first cascade leaves three pairs. The second leaves five and the third leaves ten. The fourth peaks at 37 and returns to ten.

Equal final counts can conceal both creation and annihilation of defects. The picosecond intervals were chosen for this overlap study and do not describe a reactor dose rate.

[Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf) · [OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html)

## 16:13 · Volume relaxation at zero external pressure

We minimize the energy of each configuration at zero applied pressure. The reference is an undamaged crystal relaxed with the same procedure.

After the fourth impulse, the relative volume increase is 229.5 parts per million. The third and fourth states have different volumes despite equal pair counts.

Macroscopic swelling also depends on cavity nucleation and growth. Predicting it would require a temperature history, gas retention and a model of defect evolution during exposure.

[Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf) · [Mason, Nguyen-Manh and Becquart · Interatomic potential for tungsten](https://doi.org/10.1088/1361-648X/aa9776)

## 16:53 · Incident neutron current at 1 MW/m²

To compare configurations we prescribe one megawatt of incident neutron power per square metre. This engineering reference does not describe an operating condition of Wendelstein 7-X.

Dividing incident power density by energy per neutron gives a crossing current of 4.43 times ten to the thirteenth per square centimetre per second.

Over 365 full-power days, this gives 1.396 times ten to the twenty-first incident neutrons per square centimetre. We hold the source and material composition fixed.

[ITER · Energy partition in D–T fusion](https://www.iter.org/sites/default/files/education/1_1_Lecture_Heidbrink_1.pdf#page=2) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 17:37 · Damage energy from the MT 444 response

For each track segment, OpenMC multiplies its length by the macroscopic damage energy response and the statistical weight of the neutron.

The processed response, identified by MT 444, already accounts for electronic losses. Applying the Lindhard partition again would subtract those losses twice.

The reference calculation follows 1.2 million neutron histories with a distribution of incidence angles. The mean damage energy in tungsten is 5,297 eV per source neutron, including histories with no collision in the tile.

[OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 18:19 · NRT dose averaged over the tungsten tile

Mass density times the Avogadro constant divided by molar mass gives atomic number density. Multiplying by thickness gives the number of atoms per unit area.

For the engineering conversion of integrated damage energy to NRT dose, the tungsten threshold is 90 eV. The separate athermal recombination fit for individual recoils uses 70 eV.

Over the reference year the mean dose in five millimetres of tungsten is 1.040 displacements per atom. Repeated displacements can involve the same atom more than once.

[IAEA meeting · Critique of the threshold convention, slide 6](https://www-nds.iaea.org/CRPdpa/RCM1_Presentations/Sublet_Beyond-dpa-IAEA.pdf#page=6) · [IPP · Example of the 90 eV convention](https://pure.mpg.de/rest/items/item_3012092_5/component/file_3012458/content?download=true#page=143) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 19:04 · Angular dependence of the displacement dose

At normal incidence the mean dose falls to 0.659 displacements per atom at the same current across the entrance plane.

For isotropic intensity over the inward hemisphere, crossing probability includes the projection onto the surface normal. The density of the polar cosine is twice that cosine.

In a laterally infinite collisionless slab, the mean path would be twice its thickness. The dose ratio in the finite model is 1.58, with side leakage, scattering and backscatter from other materials.

[OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 19:43 · Depth profile and transverse variation of NRT dose

Twenty depth intervals are each a quarter of a millimetre thick. The mean dose falls from 1.28 in the front interval to 0.86 in the last.

Each interval spans 24 columns. The projection integrates ten centimetres along the tube. Neutrons near the edges can escape through the sides.

The damage energies of the 480 cells sum to the integral tally. Each cell contains the same number of atoms, so their arithmetic mean dose recovers the dose of the whole tile.

[OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 20:22 · Sensitivity to tungsten thickness

Five millimetres is an approximate thickness for the metal tiles. We also ran four and six millimetre cases to measure sensitivity to that choice.

Damage energy rises from 4.37 to 6.17 keV per neutron. The tile now contains fifty percent more atoms.

Mean dose therefore decreases from 1.073 to 1.009 displacements per atom. Selecting a service thickness also requires thermal stress and erosion analyses.

[IPP science report · Tile distribution, figure 7](https://pure.mpg.de/rest/items/item_3480715_2/component/file_3480716/content?download=true#page=70) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 21:00 · Cross-section of the BM1v baffle model

Four metal tiles occupy the centre of the row, flanked by graphite. The transport domain covers a local section with just one of the tungsten tiles.

The section contains tungsten, a flexible graphite interface, a copper chromium zirconium heat sink and a steel tube filled with water. The outer tube diameter is twelve millimetres.

The graphite baffle design provides the cooling reference. The one millimetre interface under tungsten, the section width and the tube fit are assumptions in this reconstruction.

[IPP science report · Tile distribution, figure 7](https://pure.mpg.de/rest/items/item_3480715_2/component/file_3480716/content?download=true#page=70) · [Mendelevitch et al. · Baffles and heat shields](https://pure.mpg.de/rest/items/item_2145372_1/component/file_2145371/content) · [Fatigue assessment · Steel cooling tube dimensions](https://pure.mpg.de/rest/items/item_3017499/component/file_3017575/content#page=2)

## 21:41 · Nuclear heating in the baffle cross-section

The local heating response estimates energy deposition in each material. It assigns the energy of secondary photons to their production site.

Deposited energy per neutron times incident current gives power per frontal area. To obtain volumetric power density, multiply by that area and divide by the actual material volume.

At full reference loading the contributions sum to 91.1 kilowatts per square metre of frontal area. Both the geometry and the local photon approximation affect this result.

[OpenMC · Energy deposition and local photon heating](https://docs.openmc.org/en/stable/methods/energy_deposition.html) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 22:19 · Proton and alpha production in the tungsten tile

The baffle also receives radiation and particles from the plasma. This calculation isolates nuclear heating from the hypothetical deuterium–tritium neutron source.

Across the five millimetres of tungsten the heating is 37.53 kilowatts per square metre, equivalent to an average of 7.51 megawatts per cubic metre.

For every million tungsten atoms, the calculation gives 5.72 protons and 1.93 alpha particles produced in a year. Transport and trapping determine what fraction is retained.

[Nuclear Materials and Energy · Tungsten components in OP2.1](https://doi.org/10.1016/j.nme.2023.101514) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 23:00 · Damage energy in the CuCrZr heat sink

The eleven millimetre heat sink uses a copper chromium zirconium alloy. Copper conducts heat to the cooling tube. Chromium and zirconium contribute to precipitation hardening.

The calculated damage energy in the heat sink is 22.38 keV per incident neutron. Local heating contributes 43.70 kilowatts per square metre of frontal area.

The three elements have different displacement responses. Converting the alloy's damage energy into a dose requires an explicit convention for species-dependent thresholds.

[UKAEA · Material properties of CuCrZr](https://scientific-publications.ukaea.uk/wp-content/uploads/Development-of-the-material-property-handbook-and-database-of-CuCrZr.pdf) · [Mendelevitch et al. · Baffles and heat shields](https://pure.mpg.de/rest/items/item_2145372_1/component/file_2145371/content)

## 23:41 · Elastic scattering in the cooling channel

The stainless steel tube has a one millimetre wall and a ten millimetre bore. The water channel runs along its axis.

In the water model, elastic scattering accounts for 91.39 percent of interactions. The similar masses of the proton and neutron favour efficient energy transfer.

Heating contributes 3.18 kilowatts per square metre in steel and 5.04 in water. Both use the assembly's frontal area. The outlet temperature also depends on flow rate and inlet conditions.

[Fatigue assessment · Steel cooling tube dimensions](https://pure.mpg.de/rest/items/item_3017499/component/file_3017575/content#page=2) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 24:23 · Graphite and tungsten baffle configurations

The conventional baffle uses fine-grain graphite. In the comparison model, eight millimetres of graphite replace the tungsten, within the published six to ten millimetre range.

The interface, heat sink and tube remain in the model. At equal incident fluence, the heating of the full section falls from 91.1 to 79.1 kilowatts per square metre.

The tile thickness and atomic density both change. This comparison therefore concerns two configurations. A separate calculation at fixed geometry would help isolate the effect of composition.

[Mendelevitch et al. · Baffles and heat shields](https://pure.mpg.de/rest/items/item_2145372_1/component/file_2145371/content) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 25:06 · Dependence on neutron source energy

One branch of deuterium–deuterium fusion produces a helium-three nucleus and a neutron of about 2.45 MeV. This gives a second monoenergetic source for the same geometry.

At fixed incident fluence, mean damage energy in tungsten falls from 5.30 to 2.76 keV per neutron. The dose falls from 1.040 to 0.541 displacements per atom.

With equal numbers of incident neutrons, the incident power differs. Estimating an actual experimental exposure would require discharge neutron yields and the spatial source distribution.

[ITER · D–D and D–T neutron energies](https://www.iter.org/sites/default/files/education/2_1_salewski2023iis_EPdiagnostics.pdf#page=14) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 25:49 · Flux and damage above 13.07 MeV

We divide the spectrum into eighty energy groups. The two highest groups span 13.07 to 20 MeV and include the 14.1 MeV source.

In tungsten these groups supply 77.5 percent of the scalar flux and 90 percent of the damage energy. In the heat sink the fractions are 71.5 and 89.6 percent.

The damage response depends on energy. Calculating displacements requires weighting the local neutron spectrum by the response function of the material at that position.

[OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 26:32 · Sampling error and interface sensitivity

Each run uses sixty batches of twenty thousand histories. In tungsten, the standard error is about seven ten-thousandths of a displacement per atom.

An independent random seed changes the mean by 1.13 combined standard errors. That comparison tests Monte Carlo repeatability with the same nuclear data.

Reducing the assumed graphite contact from one millimetre to ten micrometres changes the dose from 1.040 to 1.043 displacements per atom. This is a separate test of sensitivity to geometry.

[Mendelevitch et al. · Baffles and heat shields](https://pure.mpg.de/rest/items/item_2145372_1/component/file_2145371/content) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 27:11 · Irradiation hardening by dispersed barriers

Defect clusters can impede dislocation glide. In the dispersed barrier model, the yield stress increment scales with the square root of obstacle density times mean diameter.

Quadrupling the number density alone doubles the predicted increment. The proportionality factor includes the Taylor factor, barrier strength, shear modulus and Burgers vector magnitude.

A hardening prediction needs the density and size distribution of obstacles after irradiation. Displacement dose alone leaves both quantities undetermined.

[Hu et al. · Neutron irradiation hardening in tungsten](https://www.sciencedirect.com/science/article/pii/S0022311516303543) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 27:53 · Vickers hardness of neutron-irradiated tungsten

Hu and colleagues measured hardness in a tungsten specimen irradiated in a fission reactor at 90 degrees Celsius to 0.03 displacements per atom.

Vickers hardness was 3.69 gigapascals in the reference specimen and 4.30 in the irradiated sample. At fixed indentation load, the diagonal becomes shorter as hardness increases.

The measured increase was 16.5 percent. Applying that result to a fusion component would require evidence that the irradiation spectrum, temperature and microstructural conditions are comparable.

[Hu et al. · Neutron irradiation hardening in tungsten](https://www.sciencedirect.com/science/article/pii/S0022311516303543) · [Hu et al. · HFIR specimen 1W25, table 1](https://www.osti.gov/servlets/purl/1327659#page=8)

## 28:33 · Residual defects and integrated displacement dose

In this tungsten cascade the occupancy count peaks at 31 Frenkel pairs. After 10.392 picoseconds three remain. The change in neighbouring site occupancies identifies a specific recombination.

At the same damage energy the athermal correction predicts 3.54 pairs on average. The transport calculation answers a different question. It gives a reference NRT dose of 1.040 displacements per atom in the whole tile.

A component lifetime estimate needs a link between dose, evolving microstructure and a critical material property. That link must be tested under irradiation conditions representative of service.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5) · [IAEA meeting · Critique of the threshold convention, slide 6](https://www-nds.iaea.org/CRPdpa/RCM1_Presentations/Sublet_Beyond-dpa-IAEA.pdf#page=6) · [IPP · Example of the 90 eV convention](https://pure.mpg.de/rest/items/item_3012092_5/component/file_3012458/content?download=true#page=143) · [Hu et al. · Neutron irradiation hardening in tungsten](https://www.sciencedirect.com/science/article/pii/S0022311516303543)
