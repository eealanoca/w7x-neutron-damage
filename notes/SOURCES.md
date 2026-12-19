# Chapter guide and literature

> For the current edition, see the [English transcript](../voice/v1.4.0/transcript-en.md), [Spanish transcript](../voice/v1.4.0/transcript-es.md) and [kinetics and mechanics references](v1.4.0/README.md). This source guide preserves the v1.3.0 narration. From 27:11 onward, its chapter order differs from the current film.

The publications support the geometry, physical models and experimental comparison. Counts and estimates for this particular exposure come from the archived calculations. Each time refers to the start of a chapter.

## 00:00 · Neutron displacement damage in tungsten

Fusion of deuterium and tritium releases a neutron. In the collision shown here, it sets a tungsten atom in motion.

The cascade peaks at 31 Frenkel pairs. The last frame contains three vacancies and three self-interstitial atoms.

The tile geometry is based on the vertical baffle in Wendelstein 7-X. The device operates without tritium fuel. The deuterium–tritium neutron source is hypothetical.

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

At the entrance plane we switch to a local model of the baffle. It includes tungsten, flexible graphite, a copper alloy heat sink and a water-cooled stainless steel tube.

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

The simulated uncollided fraction gives a macroscopic cross section of 0.329 per centimetre. Of the first collisions, 16,097 were elastic with an identified recoil ion.

[Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 06:12 · Elastic recoil spectrum in natural tungsten

The maximum energy transfer in an elastic collision occurs head-on. With a target-to-neutron mass ratio of 184, the classical estimate is about 303 keV.

The median recoil energy is 4.23 keV. Geant4 resolves individual tungsten isotopes. The observed tail reaches about 311 keV, beyond the approximate estimate for one mass ratio.

To examine the atomic response, we replayed a separate event chosen near two keV. The replay used the saved random generator state and the five millimetre plate geometry.

[Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 06:58 · Energy and direction of the ¹⁸³W recoil

In event 67,335, the neutron strikes a tungsten 183 nucleus. The impact is 989 micrometres below the surface, just inside the first millimetre of metal.

The neutron turns by 9.16 degrees. The tungsten recoil takes up 1,997.5 eV and leaves at 85.4 degrees to the inward normal. Its transverse momentum balances that of the scattered neutron.

The struck tungsten atom is the primary knock-on atom, or PKA. After accounting for electronic losses, LAMMPS follows the transfer of energy to neighbouring atoms.

[Geant4 · FTFP_BERT_HP and high-precision neutron data](https://geant4.web.cern.ch/documentation/pipelines/master/plg_html/PhysicsListGuide/reference_PL/FTFP_BERT.html)

## 07:42 · Lindhard–Robinson partition for tungsten self-recoils

The recoil excites electrons as well as other nuclei. The Robinson approximation to the Lindhard partition estimates the energy available to drive atomic motion.

The reduced energy accounts for screening of the nuclear interaction. Here both the projectile and the target atoms are tungsten.

Of the recoil energy, about 315 eV go into electronic excitation. The remaining 1,682 eV are the damage energy. We use this energy to set the initial recoil speed at 42 kilometres per second, with no additional electronic stopping force.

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

The ring follows the primary knock-on atom. The first changes in its trajectory accompany the transfer of kinetic energy to its neighbours.

Some secondary recoils acquire enough energy to displace other tungsten atoms. The cascade spreads as the primary recoil slows down.

In a replacement sequence, an atom moves into a site vacated by its neighbour. The identity of the occupant can change while the site remains occupied.

[Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf) · [Sand et al. · High-energy cascades in tungsten](https://www.sciencedirect.com/science/article/pii/S002231151400364X)

## 10:13 · Wigner–Seitz analysis of lattice occupancy

A Wigner–Seitz cell contains the points nearest to a particular lattice site. The dashed line shows the boundary between two such cells in projection.

About four femtoseconds after the impulse, the amber atom crosses into an occupied cell. The empty cell it leaves behind is a vacancy.

Two tungsten atoms now share a cell. We count one self-interstitial atom, abbreviated SIA. A vacancy and a self-interstitial together constitute a Frenkel pair.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html)

## 10:52 · Frenkel pair population during cascade recovery

Circles mark vacancies. Diamonds mark cells with self-interstitials. Three atoms in one cell contribute two self-interstitials. The graph covers the entire crystal.

The recorded peak is 31 Frenkel pairs at about 185 femtoseconds. During the ballistic phase, repeated crossings can change the count from one instant to the next.

As the cascade cools, the count falls to three pairs. The decrease of 28 is a net change. New defects can form while others recombine.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 11:30 · Vacancy and self-interstitial recombination

Elsewhere in this cascade, cell A contains two tungsten atoms and cell B is empty. The two cells account for one self-interstitial and one vacancy.

Atom 33,014 fills the vacancy. Both cells now have one occupant. This is local recombination.

Saving every fourth step bracketed the crossing within 3.343 femtoseconds. With every LAMMPS step recorded, the interval narrows to 0.836 femtoseconds.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html)

## 12:07 · Residual point defects after 10.392 ps

At 10.392 picoseconds the crystal contains three vacancies and three self-interstitial atoms. The residual Frenkel pair count is 9.7 percent of the recorded peak.

A thermal control at the same temperature ends with zero pairs. Estimating cascade variability would require more recoil directions and independent thermal configurations.

At longer times, defects may migrate, cluster or reach sinks such as dislocations and grain boundaries. The residual population provides initial conditions for those processes.

[OVITO · Wigner–Seitz defect analysis](https://ovito.org/docs/current/reference/pipelines/modifiers/wigner_seitz_analysis.html) · [Mason, Nguyen-Manh and Becquart · Interatomic potential for tungsten](https://doi.org/10.1088/1361-648X/aa9776)

## 12:46 · Norgett–Robinson–Torrens displacement function

The Norgett–Robinson–Torrens model, abbreviated NRT, predicts a displacement count from the damage energy. The threshold displacement energy in a crystal depends on the recoil direction.

The model replaces this angular dependence with an effective threshold. Below it, the count is zero. The count is one until the linear branch begins.

For comparison with the tungsten fit of Nordlund and colleagues, we use a 70 eV threshold. The linear branch starts at 175 eV. Dividing this recoil's damage energy by that value gives 9.61 displacements.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 13:32 · Athermal recombination correction in tungsten

As the cascade cools, vacancies and self-interstitials recombine. The arc-dpa model corrects the NRT prediction for this early athermal recombination.

On the linear branch we multiply the NRT count by an efficiency. In tungsten the exponent is minus 0.56 and the high-energy limit is 0.12.

For this recoil, the corrected model predicts a mean of 3.54 Frenkel pairs. The LAMMPS trajectory ends with three pairs. Testing that mean requires an ensemble of cascades.

[Nordlund et al. · Athermal recombination parameters for W, table 1](https://doi.org/10.1038/s41467-018-03415-5)

## 14:12 · Event-wise averaging of the arc-dpa response

For each of the 16,097 elastic recoils, we first calculate its damage energy. We then evaluate both displacement functions at the same 70 eV threshold.

The NRT mean is 93.50 displacements per selected recoil. The arc-dpa model gives 15.93. Evaluating the same model at the mean damage energy gives 17.70.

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

## 16:53 · Incident neutron current density at 1 MW/m²

To compare configurations we prescribe one megawatt of incident neutron power per square metre. This engineering reference does not describe an operating condition of Wendelstein 7-X.

Dividing the incident power per area by the neutron energy gives a current density of 4.43 times ten to the thirteenth neutrons per square centimetre per second.

Integrating that incoming current density over 365 days gives 1.396 times ten to the twenty-first neutron crossings per square centimetre. This counts entries through the front surface.

[ITER · Energy partition in D–T fusion](https://www.iter.org/sites/default/files/education/1_1_Lecture_Heidbrink_1.pdf#page=2) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 17:37 · Damage energy from the MT 444 response

For each track segment, OpenMC multiplies the path length by the neutron weight and the macroscopic damage energy cross section at that energy.

The processed response, identified by MT 444, already accounts for electronic losses. Applying the Lindhard partition again would subtract those losses twice.

The reference calculation follows 1.2 million neutron histories with a distribution of incidence angles. The mean damage energy in tungsten is 5,297 eV per source neutron, including histories with no collision in the tile.

[OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 18:19 · NRT displacement dose in the tungsten tile

Mass density times the Avogadro constant divided by molar mass gives atomic number density. Multiplying by thickness gives the number of atoms per unit area.

We convert the integrated damage energy to an NRT displacement dose using a 90 eV threshold. The earlier comparison of NRT and arc-dpa for individual recoils used 70 eV in both models.

The mean displacement dose in the tile is 1.040 displacements per atom, or dpa, over the reference year. An atom can be displaced repeatedly, and vacancies can recombine with self-interstitials.

[IAEA meeting · Critique of the threshold convention, slide 6](https://www-nds.iaea.org/CRPdpa/RCM1_Presentations/Sublet_Beyond-dpa-IAEA.pdf#page=6) · [IPP · Example of the 90 eV convention](https://pure.mpg.de/rest/items/item_3012092_5/component/file_3012458/content?download=true#page=143) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 19:04 · Angular dependence of the displacement dose

At the same incoming neutron current density, normal incidence gives a mean NRT dose of 0.659 displacements per atom.

For isotropic intensity over the inward hemisphere, crossing probability includes the projection onto the surface normal. The density of the polar cosine is twice that cosine.

In a laterally infinite collisionless slab, the mean path would be twice its thickness. The dose ratio in the finite model is 1.58, with side leakage, scattering and backscatter from other materials.

[OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 19:43 · Depth profile and transverse variation of NRT dose

Each of the twenty depth intervals is a quarter of a millimetre thick. The mean NRT dose falls from 1.28 to 0.86 displacements per atom across the tile.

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

The energy deposited per neutron times the incident neutron current density gives power per frontal area. Multiplying by that area and dividing by material volume gives volumetric heating.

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

The cooling assembly and interface are unchanged. At the same incident neutron current density, the heating per frontal area decreases from 91.1 to 79.1 kilowatts per square metre.

The tile thickness and atomic density both change. This comparison therefore concerns two configurations. A separate calculation at fixed geometry would help isolate the effect of composition.

[Mendelevitch et al. · Baffles and heat shields](https://pure.mpg.de/rest/items/item_2145372_1/component/file_2145371/content) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 25:06 · Dependence on neutron source energy

One branch of deuterium–deuterium fusion produces a helium-three nucleus and a neutron of about 2.45 MeV. This gives a second monoenergetic source for the same geometry.

For equal numbers of incident neutrons, damage energy in tungsten falls from 5.30 to 2.76 keV per neutron. The NRT dose falls from 1.040 to 0.541 dpa.

The exposure time and incident neutron current density are the same. The lower neutron energy reduces the incident power. An experimental estimate would require measured neutron yields and a spatial source model.

[ITER · D–D and D–T neutron energies](https://www.iter.org/sites/default/files/education/2_1_salewski2023iis_EPdiagnostics.pdf#page=14) · [OpenMC · Flux, damage energy and heating scores](https://docs.openmc.org/en/stable/usersguide/tallies.html)

## 25:49 · Scalar flux and damage energy above 13.07 MeV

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

Defect clusters impede dislocation glide. In the dispersed barrier hardening model, the yield stress increment scales with the square root of the product of obstacle number density and mean diameter.

Quadrupling the number density alone doubles the predicted increment. The proportionality factor includes the Taylor factor, barrier strength, shear modulus and Burgers vector magnitude.

A hardening prediction needs the density and size distribution of obstacles after irradiation. Displacement dose alone leaves both quantities undetermined.

[Hu et al. · Neutron irradiation hardening in tungsten](https://www.sciencedirect.com/science/article/pii/S0022311516303543) · [Nordlund et al. · Primary radiation damage in materials](https://www.mv.helsinki.fi/home/knordlun/pub/Nor18.pdf)

## 27:53 · Vickers hardness of neutron-irradiated tungsten

Hu and colleagues measured hardness in a tungsten specimen irradiated in a fission reactor at 90 degrees Celsius to 0.03 displacements per atom.

Vickers hardness was 3.69 gigapascals in the reference specimen and 4.30 in the irradiated sample. At fixed indentation load, the diagonal becomes shorter as hardness increases.

The measured increase was 16.5 percent. Applying that result to a fusion component would require evidence that the irradiation spectrum, temperature and microstructural conditions are comparable.

[Hu et al. · Neutron irradiation hardening in tungsten](https://www.sciencedirect.com/science/article/pii/S0022311516303543) · [Hu et al. · HFIR specimen 1W25, table 1](https://www.osti.gov/servlets/purl/1327659#page=8)

## 28:33 · NRT and arc-dpa in the tungsten baffle tile

In this LAMMPS trajectory, the peak of 31 Frenkel pairs falls to three. A tungsten atom fills a neighbouring vacancy, removing one vacancy and one self-interstitial from the local count.

How much displacement damage accumulates across the entire tile? Consider five millimetres of natural tungsten exposed to 14.1 MeV neutrons. We prescribe one megawatt per square metre for 365 days. This is a hypothetical exposure in a geometry based on Wendelstein 7-X.

An oblique track can be longer than the thickness of the plate. Scattering and secondary neutrons also contribute to the path length. This explains why the scalar fluence inside the tungsten is about twice the number of incident neutrons per unit area.

The earlier estimate of 1.040 displacements per atom came from a linear conversion of the damage energy scored by OpenMC. Lowering the displacement threshold from 90 to 70 eV raises that estimate to 1.337. Only the denominator has changed.

For a direct comparison we use two displacement cross sections from the same tungsten evaluation in JEFF 3.3. At the source energy, the NRT response is 1,134 barns. The linear conversion at the same threshold gives 554 barns. This discrepancy already exists before any recombination correction.

OpenMC weights each track segment by its length and by the cross section at that neutron energy. We sum over tracks, average over source histories, and multiply by the incident count per unit area divided by the thickness. The cross sections already include the distribution of recoil energies.

After one year, NRT predicts 2.628 displacements per atom. The model with athermal recombination gives 0.416. The two estimates use the same neutron tracks. Their ratio is about 0.158, so the correction reduces the predicted displacement dose by 84.18 percent.

The dose varies with depth. We divided the tungsten into twenty layers of equal volume. In the first quarter of a millimetre the corrected dose is 0.516 displacements per atom. In the last layer it falls to 0.342. Averaging all twenty layers recovers the whole-tile value.

We also scored the neutron spectrum separately. A window just one electron volt wide around the source energy accounts for 82 percent of the corrected dose. Integrating the binned spectrum reproduces both direct estimates to within one part per million. This checks the numerical integration using the same histories.

For an independent check, we changed the random seed and doubled the number of histories to 2.4 million. Both results agree with the reference to within a tenth of a combined standard error. The error bars quantify Monte Carlo sampling alone. Uncertainty in the nuclear data remains.

The two scores fluctuate together because they share the same tracks. To estimate the uncertainty of their ratio, we also score their sum. Its variance gives us the covariance. The resulting precision applies to this comparison within the chosen set of nuclear data.

A dose of 0.416 displacements per atom counts damage production over the exposure. A given atom can move more than once. To predict how many vacancies persist, we need the temperature history, defect migration rates and the density of sinks. Component lifetime also depends on the failure criterion.

[OpenMC · Three runs, response functions and normalization](ARC_DPA.md) · [JEFF-3.3 · Displacement data](https://doi.org/10.82555/328e3-swx19) · [Plompen et al. · MF 3 MT 900 and 901, §2.6](https://doi.org/10.1140/epja/s10050-020-00141-9) · [Nordlund et al. · Athermal recombination](https://doi.org/10.1038/s41467-018-03415-5) · [Hu et al. · Irradiation hardening](https://www.sciencedirect.com/science/article/pii/S0022311516303543)
