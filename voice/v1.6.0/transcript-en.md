# Neutron damage and the mechanical response of tungsten

[Español](transcript-es.md) · [Film guide](../../README.md)

## 00:00 · Neutron displacement damage in tungsten

Fusion of deuterium and tritium releases a neutron. In the collision shown here, it sets a tungsten atom in motion. The cascade peaks at 31 Frenkel pairs. The last frame contains three vacancies and three self-interstitial atoms. The tile geometry is based on the vertical baffle in Wendelstein 7-X. The device operates without tritium fuel. The deuterium–tritium neutron source is hypothetical.

## 00:36 · Cryostat, plasma vessel and diagnostic ports

At the Max Planck Institute for Plasma Physics in Greifswald, the stellarator has a major radius of about five and a half metres. The superconducting coils lie between the outer cryostat shell and the plasma vessel. An insulating vacuum limits heat transfer by gas conduction. The machine has 254 ports for access, heating and diagnostics. The reconstruction follows the coil centre lines, but the layout of the ports is approximate.

## 01:10 · Fivefold periodicity of the superconducting coil system

Magnetic forces on the coils produce mechanical loads that the central support structure must carry. The system repeats every 72 degrees. Each sector contains ten nonplanar coils and four planar coils. The 70 coils form seven families. In the vacuum field calculation, all five nonplanar families carry current. Both planar families are switched off.

## 01:39 · Vacuum field from discrete current filaments

The Biot–Savart law gives the vacuum field. The cross product fixes the direction of the field from each current element. We divide each of the 70 coil paths into 96 straight segments. At the reference point, the field magnitude is 2.492 tesla. Integrating each segment in eight subintervals changes the answer by 0.218 millitesla. This tests the quadrature while keeping the same filament geometry.

## 02:16 · Fourier representation of the plasma boundary

Watch the cross-section change as the toroidal angle increases. The factor of five in the Fourier phase imposes the fivefold periodicity of the boundary. The prescribed Fourier surface encloses 27.78 cubic metres. Visible light is concentrated near the edge in this rendering. Brightness here is not a measure of plasma temperature. Following the unit vector along the vacuum field gives the field lines. Their paths come from the calculation. The apparent motion of the luminous filaments is illustrative.

## 02:56 · Divertor targets and vertical baffle materials

In this campaign, the island divertor had carbon fibre composite targets. The heat shields used graphite and the wall panels were made of stainless steel. The baffle helps restrict neutral gas flow near the divertor. For the first actively cooled campaign, forty tiles of pure tungsten or tungsten heavy alloy were installed at selected baffle locations. Module two was fitted with pure tungsten because of the potential heat load from neutral beam injection. This row shows four central metal tiles and graphite at both ends.

## 03:36 · Radial flight scale and local transport geometry

In a symmetry plane, the flight starts about 5.986 metres from the vertical axis. The plasma and vessel contours come from separate geometrical descriptions. The radial gap from the source to the bare vessel measures 479.2 millimetres. We use that gap as a flight scale. It does not specify the actual position of the baffle. At the entrance plane we switch to a local model of the baffle. It includes tungsten, flexible graphite, a copper alloy heat sink and a water-cooled stainless steel tube.

## 04:16 · Energy partition in deuterium–tritium fusion

A deuterium nucleus fuses with a tritium nucleus. The products are a helium-four nucleus and a neutron. The reaction releases about 17.6 MeV. In the centre-of-mass frame, the two products have equal and opposite momenta. At fixed momentum, classical kinetic energy varies inversely with mass. With negligible initial kinetic energy, the alpha particle receives roughly 3.5 MeV. For transport, we use the conventional neutron source energy of 14.1 MeV.

## 04:54 · Time of flight of a 14.1 MeV neutron

The neutron has no electric charge. In this model it flies straight across the magnetic field. The radial markers are one centimetre apart. OpenMC records a vacuum path of 479.2 millimetres. At the relativistic speed of a 14.1 MeV neutron, that flight takes 9.33 nanoseconds. A separate Geant4 history starts at the tungsten surface at normal incidence. About 19.25 picoseconds later, an elastic collision launches the tungsten recoil.

## 05:33 · First-collision probability in 5 mm of tungsten

In Geant4, two hundred thousand neutrons entered a five millimetre tungsten plate at normal incidence. There were 30,374 first interactions, or 15.19 percent of the incident histories. For a homogeneous plate, the probability of crossing without a collision decreases exponentially with thickness. The total macroscopic cross section sets the attenuation rate. The simulated uncollided fraction gives a macroscopic cross section of 0.329 per centimetre. Of the first collisions, 16,097 were elastic with an identified recoil ion.

## 06:12 · Elastic recoil spectrum in natural tungsten

The maximum energy transfer in an elastic collision occurs head-on. With a target-to-neutron mass ratio of 184, the classical estimate is about 303 keV. The median recoil energy is 4.23 keV. Geant4 resolves individual tungsten isotopes. The observed tail reaches about 311 keV, beyond the approximate estimate for one mass ratio. To examine the atomic response, we replayed a separate event chosen near two keV. The replay used the saved random generator state and the five millimetre plate geometry.

## 06:58 · Energy and direction of the ¹⁸³W recoil

In event 67,335, the neutron strikes a tungsten 183 nucleus. The impact is 989 micrometres below the surface, just inside the first millimetre of metal. The neutron turns by 9.16 degrees. The tungsten recoil takes up 1,997.5 eV and leaves at 85.4 degrees to the inward normal. Its transverse momentum balances that of the scattered neutron. The struck tungsten atom is the primary knock-on atom, or PKA. After accounting for electronic losses, LAMMPS follows the transfer of energy to neighbouring atoms.

## 07:42 · Lindhard–Robinson partition for tungsten self-recoils

The recoil excites electrons as well as other nuclei. The Robinson approximation to the Lindhard partition estimates the energy available to drive atomic motion. The reduced energy accounts for screening of the nuclear interaction. Here both the projectile and the target atoms are tungsten. Of the recoil energy, about 315 eV go into electronic excitation. The remaining 1,682 eV are the damage energy. We use this energy to set the initial recoil speed at 42 kilometres per second, with no additional electronic stopping force.

## 08:24 · Body-centred cubic tungsten at 300 K

A conventional tungsten cell has one atom at its centre and eight corner atoms. Each corner contributes one eighth, giving two atoms per cell. Repeating 28 cells along each axis gives 43,904 atoms in a periodic cube. Each edge measures about 8.86 nanometres. After equilibration at 300 kelvin, the central atom receives the recoil velocity. We retain the Geant4 direction and use the mean atomic mass of natural tungsten.

## 09:01 · Embedded-atom potential and time integration

In the embedded-atom model, the energy of placing an atom depends on the local electron density contributed by its neighbours. A second term describes pair interactions. The force is the negative gradient of potential energy. LAMMPS adjusts the time step to limit the estimated displacement to 2.5 picometres per step. A Langevin thermostat acts on an outer group of atoms. Atoms in the core exchange energy with their surroundings through interatomic forces, without direct thermostat forces.

## 09:39 · Ballistic energy transfer in the cascade

The ring follows the primary knock-on atom. The first changes in its trajectory accompany the transfer of kinetic energy to its neighbours. Some secondary recoils acquire enough energy to displace other tungsten atoms. The cascade spreads as the primary recoil slows down. In a replacement sequence, an atom moves into a site vacated by its neighbour. The identity of the occupant can change while the site remains occupied.

## 10:13 · Wigner–Seitz analysis of lattice occupancy

A Wigner–Seitz cell contains the points nearest to a particular lattice site. The dashed line shows the boundary between two such cells in projection. About four femtoseconds after the impulse, the amber atom crosses into an occupied cell. The empty cell it leaves behind is a vacancy. Two tungsten atoms now share a cell. We count one self-interstitial atom, abbreviated SIA. A vacancy and a self-interstitial together constitute a Frenkel pair.

## 10:52 · Frenkel pair population during cascade recovery

Circles mark vacancies. Diamonds mark cells with self-interstitials. Three atoms in one cell contribute two self-interstitials. The graph covers the entire crystal. The recorded peak is 31 Frenkel pairs at about 185 femtoseconds. During the ballistic phase, repeated crossings can change the count from one instant to the next. As the cascade cools, the count falls to three pairs. The decrease of 28 is a net change. New defects can form while others recombine.

## 11:30 · Vacancy and self-interstitial recombination

Elsewhere in this cascade, cell A contains two tungsten atoms and cell B is empty. The two cells account for one self-interstitial and one vacancy. Atom 33,014 fills the vacancy. Both cells now have one occupant. This is local recombination. Saving every fourth step bracketed the crossing within 3.343 femtoseconds. With every LAMMPS step recorded, the interval narrows to 0.836 femtoseconds.

## 12:07 · Residual point defects after 10.392 ps

At 10.392 picoseconds the crystal contains three vacancies and three self-interstitial atoms. The residual Frenkel pair count is 9.7 percent of the recorded peak. A thermal control at the same temperature ends with zero pairs. Estimating cascade variability would require more recoil directions and independent thermal configurations. At longer times, defects may migrate, cluster or reach sinks such as dislocations and grain boundaries. The residual population provides initial conditions for those processes.

## 12:46 · Norgett–Robinson–Torrens displacement function

The Norgett–Robinson–Torrens model, abbreviated NRT, predicts a displacement count from the damage energy. The threshold displacement energy in a crystal depends on the recoil direction. The model replaces this angular dependence with an effective threshold. Below it, the count is zero. The count is one until the linear branch begins. For comparison with the tungsten fit of Nordlund and colleagues, we use a 70 eV threshold. The linear branch starts at 175 eV. Dividing this recoil's damage energy by that value gives 9.61 displacements.

## 13:32 · Athermal recombination correction in tungsten

As the cascade cools, vacancies and self-interstitials recombine. The arc-dpa model corrects the NRT prediction for this early athermal recombination. On the linear branch we multiply the NRT count by an efficiency. In tungsten the exponent is minus 0.56 and the high-energy limit is 0.12. For this recoil, the corrected model predicts a mean of 3.54 Frenkel pairs. The LAMMPS trajectory ends with three pairs. Testing that mean requires an ensemble of cascades.

## 14:12 · Event-wise averaging of the arc-dpa response

For each of the 16,097 elastic recoils, we first calculate its damage energy. We then evaluate both displacement functions at the same 70 eV threshold. The NRT mean is 93.50 displacements per selected recoil. The arc-dpa model gives 15.93. Evaluating the same model at the mean damage energy gives 17.70. Reversing these operations overestimates the corrected mean by 11.1 percent. This result applies specifically to first elastic collisions at normal incidence.

## 14:55 · Contribution of recoils above 100 keV

The three cumulative curves use the same recoil energies. Their weights are event count, NRT displacements and recombination-corrected displacements. Recoil energies above one hundred keV account for just 6.52 percent of events, yet these events supply 48.06 percent of the NRT displacements. After the athermal correction their contribution falls to 40.14 percent. The high-energy tail still has a substantial influence on the sample mean.

## 15:35 · Spatial overlap of four displacement cascades

We next restart from the previous cascade and apply another impulse in the same neighbourhood. These four impulses deliberately force overlap within a single periodic cell. The first cascade leaves three pairs. The second leaves five and the third leaves ten. The fourth peaks at 37 and returns to ten. Equal final counts can conceal both creation and annihilation of defects. The picosecond intervals were chosen for this overlap study and do not describe a reactor dose rate.

## 16:13 · Volume relaxation at zero external pressure

We minimize the energy of each configuration at zero applied pressure. The reference is an undamaged crystal relaxed with the same procedure. After the fourth impulse, the relative volume increase is 229.5 parts per million. The third and fourth states have different volumes despite equal pair counts. Macroscopic swelling also depends on cavity nucleation and growth. Predicting it would require a temperature history, gas retention and a model of defect evolution during exposure.

## 16:53 · Incident neutron current density at 1 MW/m²

To compare configurations we prescribe one megawatt of incident neutron power per square metre. This engineering reference does not describe an operating condition of Wendelstein 7-X. Dividing the incident power per area by the neutron energy gives a current density of 4.43 times ten to the thirteenth neutrons per square centimetre per second. Integrating that incoming current density over 365 days gives 1.396 times ten to the twenty-first neutron crossings per square centimetre. This counts entries through the front surface.

## 17:37 · Damage energy from the MT 444 response

For each track segment, OpenMC multiplies the path length by the neutron weight and the macroscopic damage energy cross section at that energy. The processed response, identified by MT 444, already accounts for electronic losses. Applying the Lindhard partition again would subtract those losses twice. The reference calculation follows 1.2 million neutron histories with a distribution of incidence angles. The mean damage energy in tungsten is 5,297 eV per source neutron, including histories with no collision in the tile.

## 18:19 · NRT displacement dose in the tungsten tile

Mass density times the Avogadro constant divided by molar mass gives atomic number density. Multiplying by thickness gives the number of atoms per unit area. We convert the integrated damage energy to an NRT displacement dose using a 90 eV threshold. The earlier comparison of NRT and arc-dpa for individual recoils used 70 eV in both models. The mean displacement dose in the tile is 1.040 displacements per atom, or dpa, over the reference year. An atom can be displaced repeatedly, and vacancies can recombine with self-interstitials.

## 19:04 · Angular dependence of the displacement dose

At the same incoming neutron current density, normal incidence gives a mean NRT dose of 0.659 displacements per atom. For isotropic intensity over the inward hemisphere, crossing probability includes the projection onto the surface normal. The density of the polar cosine is twice that cosine. In a laterally infinite collisionless slab, the mean path would be twice its thickness. The dose ratio in the finite model is 1.58, with side leakage, scattering and backscatter from other materials.

## 19:43 · Depth profile and transverse variation of NRT dose

Each of the twenty depth intervals is a quarter of a millimetre thick. The mean NRT dose falls from 1.28 to 0.86 displacements per atom across the tile. Each interval spans 24 columns. The projection integrates ten centimetres along the tube. Neutrons near the edges can escape through the sides. The damage energies of the 480 cells sum to the integral tally. Each cell contains the same number of atoms, so their arithmetic mean dose recovers the dose of the whole tile.

## 20:22 · Sensitivity to tungsten thickness

Five millimetres is an approximate thickness for the metal tiles. We also ran four and six millimetre cases to measure sensitivity to that choice. Damage energy rises from 4.37 to 6.17 keV per neutron. The tile now contains fifty percent more atoms. Mean dose therefore decreases from 1.073 to 1.009 displacements per atom. Selecting a service thickness also requires thermal stress and erosion analyses.

## 21:00 · Cross-section of the BM1v baffle model

Four metal tiles occupy the centre of the row, flanked by graphite. The transport domain covers a local section with just one of the tungsten tiles. The section contains tungsten, a flexible graphite interface, a copper chromium zirconium heat sink and a steel tube filled with water. The outer tube diameter is twelve millimetres. The graphite baffle design provides the cooling reference. The one millimetre interface under tungsten, the section width and the tube fit are assumptions in this reconstruction.

## 21:41 · Nuclear heating in the baffle cross-section

The local heating response estimates energy deposition in each material. It assigns the energy of secondary photons to their production site. The energy deposited per neutron times the incident neutron current density gives power per frontal area. Multiplying by that area and dividing by material volume gives volumetric heating. At full reference loading the contributions sum to 91.1 kilowatts per square metre of frontal area. Both the geometry and the local photon approximation affect this result.

## 22:19 · Proton and alpha production in the tungsten tile

The baffle also receives radiation and particles from the plasma. This calculation isolates nuclear heating from the hypothetical deuterium–tritium neutron source. Across the five millimetres of tungsten the heating is 37.53 kilowatts per square metre, equivalent to an average of 7.51 megawatts per cubic metre. For every million tungsten atoms, the calculation gives 5.72 protons and 1.93 alpha particles produced in a year. Transport and trapping determine what fraction is retained.

## 23:00 · Damage energy in the CuCrZr heat sink

The eleven millimetre heat sink uses a copper chromium zirconium alloy. Copper conducts heat to the cooling tube. Chromium and zirconium contribute to precipitation hardening. The calculated damage energy in the heat sink is 22.38 keV per incident neutron. Local heating contributes 43.70 kilowatts per square metre of frontal area. The three elements have different displacement responses. Converting the alloy's damage energy into a dose requires an explicit convention for species-dependent thresholds.

## 23:41 · Elastic scattering in the cooling channel

The stainless steel tube has a one millimetre wall and a ten millimetre bore. The water channel runs along its axis. In the water model, elastic scattering accounts for 91.39 percent of interactions. The similar masses of the proton and neutron favour efficient energy transfer. Heating contributes 3.18 kilowatts per square metre in steel and 5.04 in water. Both use the assembly's frontal area. The outlet temperature also depends on flow rate and inlet conditions.

## 24:23 · Graphite and tungsten baffle configurations

The conventional baffle uses fine-grain graphite. In the comparison model, eight millimetres of graphite replace the tungsten, within the published six to ten millimetre range. The cooling assembly and interface are unchanged. At the same incident neutron current density, the heating per frontal area decreases from 91.1 to 79.1 kilowatts per square metre. The tile thickness and atomic density both change. This comparison therefore concerns two configurations. A separate calculation at fixed geometry would help isolate the effect of composition.

## 25:06 · Dependence on neutron source energy

One branch of deuterium–deuterium fusion produces a helium-three nucleus and a neutron of about 2.45 MeV. This gives a second monoenergetic source for the same geometry. For equal numbers of incident neutrons, damage energy in tungsten falls from 5.30 to 2.76 keV per neutron. The NRT dose falls from 1.040 to 0.541 dpa. The exposure time and incident neutron current density are the same. The lower neutron energy reduces the incident power. An experimental estimate would require measured neutron yields and a spatial source model.

## 25:49 · Scalar flux and damage energy above 13.07 MeV

We divide the spectrum into eighty energy groups. The two highest groups span 13.07 to 20 MeV and include the 14.1 MeV source. In tungsten these groups supply 77.5 percent of the scalar flux and 90 percent of the damage energy. In the heat sink the fractions are 71.5 and 89.6 percent. The damage response depends on energy. Calculating displacements requires weighting the local neutron spectrum by the response function of the material at that position.

## 26:32 · Sampling error and interface sensitivity

Each run uses sixty batches of twenty thousand histories. In tungsten, the standard error is about seven ten-thousandths of a displacement per atom. An independent random seed changes the mean by 1.13 combined standard errors. That comparison tests Monte Carlo repeatability with the same nuclear data. Reducing the assumed graphite contact from one millimetre to ten micrometres changes the dose from 1.040 to 1.043 displacements per atom. This is a separate test of sensitivity to geometry.

## 27:11 · NRT and arc-dpa under the same neutron exposure

Comparing displacement cross sections requires the scalar fluence in the tungsten. Every segment of a neutron track contributes, including oblique paths and tracks of secondary neutrons. This nearly doubles the fluence relative to the number of incoming neutrons per unit area. The earlier estimate of 1.040 displacements per atom came from a linear conversion of the damage energy scored by OpenMC. Lowering the displacement threshold from 90 to 70 eV raises that estimate to 1.337. Only the denominator has changed. For a direct comparison we use two displacement cross sections from the same tungsten evaluation in JEFF 3.3. At the source energy, the NRT response is 1,134 barns. The linear conversion at the same threshold gives 554 barns. This discrepancy already exists before any recombination correction. OpenMC weights each track segment by its length and by the cross section at that neutron energy. We sum over tracks, average over source histories, and multiply by the incident count per unit area divided by the thickness. The cross sections already include the distribution of recoil energies. After one year, NRT predicts 2.628 displacements per atom. The model with athermal recombination gives 0.416. The two estimates use the same neutron tracks. Their ratio is about 0.158, so the correction reduces the predicted displacement dose by 84.18 percent. The dose varies with depth. We divided the tungsten into twenty layers of equal volume. In the first quarter of a millimetre the corrected dose is 0.516 displacements per atom. In the last layer it falls to 0.342. Averaging all twenty layers recovers the whole-tile value. We also scored the neutron spectrum separately. A window just one electron volt wide around the source energy accounts for 82 percent of the corrected dose. Integrating the binned spectrum reproduces both direct estimates to within one part per million. This checks the numerical integration using the same histories. For an independent check, we changed the random seed and doubled the number of histories to 2.4 million. Both results agree with the reference to within a tenth of a combined standard error. The error bars quantify Monte Carlo sampling alone. Uncertainty in the nuclear data remains. The two scores fluctuate together because they share the same tracks. To estimate the uncertainty of their ratio, we also score their sum. Its variance gives us the covariance. The resulting precision applies to this comparison within the chosen set of nuclear data.

## 30:21 · Nuclear heating and the coolant boundary

Over one year, the corrected dose reaches 0.416 displacements per atom. How many of the defects produced during that year are still present at the end? Their migration rates depend on the temperature of the metal. In the baffle tile, nuclear heating deposits nearly 188 watts in the tungsten. Heat passes through the graphite foil and the copper alloy heat sink to the water-cooled tube.

## 30:47.5 · Temperature gradient across the tungsten tile

The cross section shows the steady solution of the heat conduction equation. The water temperature is set to 300 kelvin. Heat from the plasma is excluded to isolate nuclear heating. The mean temperature of the tungsten reaches 349.5 kelvin. The mean temperature difference between the two faces is only 0.54 kelvin. A one-dimensional calculation reproduces this gradient using the rear face temperature as its boundary condition.

## 31:18 · Interstitial migration after four overlapping cascades

After four successive recoil events, ten Frenkel pairs remained in the molecular dynamics cell. Starting from those positions, kinetic Monte Carlo tracks defect migration through discrete jumps. Open circles mark vacancies. When a vacancy recombines with a self-interstitial atom, both defects disappear. In this trajectory, four pairs are lost in about 192 picoseconds. Of the six remaining interstitials, three belong to clusters.

## 31:49.5 · Frenkel pair survival at ten nanoseconds

Even with identical starting positions, the sequence of jumps varies from one run to the next. Each row represents 64 simulations of a single configuration. At ten nanoseconds, an average of 1.83 pairs remain out of the three left by the first cascade. In the cell subjected to four recoils, the mean is 5.72 pairs out of the initial ten. These two tests describe the early evolution of individual cells. Over a year, new cascades continue to introduce defects.

## 32:23 · Depth dependence of the Frenkel pair source

Each slice represents a quarter of a millimetre of tungsten. In each layer, the corrected dose times the atomic density, divided by the exposure time, gives the equivalent pair production rate. The rate in the first layer exceeds that in the last by 51 percent. The correction already accounts for athermal recombination in the primary cascade. Applying the survival fraction of either small cell would bias this source.

## 32:51 · Vacancy production and removal during continuous irradiation

Cumulative production grows at a constant rate. The vacancy concentration changes very little after the second week. In the model, recombination removes about half of the pairs produced. A later cascade can pass through previously damaged material and rearrange its structure. Cascade overlap is represented by a volume renewal rate shared by all cluster sizes. Under this assumption, about 0.29 percent of cumulative production remains after one year.

## 33:22 · Cluster size truncation in the kinetic equations

A steady concentration can also result from a numerical constraint. In the initial calculation, almost all interstitials accumulated in clusters at the largest allowed size. The revised formulation introduces clusters in the source and accounts for cascade overlap. Raising the limit from 256 to 768 interstitials reduces the fraction at the boundary by over seven orders of magnitude. The increase in flow stress barely changes. The remaining question is which clusters impede plastic deformation.

## 33:57 · Dislocation bowing between irradiation defects

The bright line represents a dislocation on its slip plane. Under shear stress, free segments advance while obstacles pin points along the line. The closer the obstacles, the greater the stress required for the dislocation to pass them. For one obstacle population, the dispersed barrier model relates the stress increment to number density and mean diameter. At fixed diameter and barrier strength, a fourfold increase in number density doubles the predicted hardening.

## 34:28.5 · Vickers indentation of neutron-irradiated tungsten

In a Vickers test, a diamond pyramid is pressed into the metal surface. After unloading, both diagonals of the residual impression are measured. At constant force, hardness is inversely proportional to the square of the mean diagonal. In a tungsten specimen irradiated in a fission reactor at 90 degrees Celsius, hardness rose from 3.69 to 4.30 gigapascals. This corresponds to a reduction of just over seven percent in the diagonal.

## 34:58.5 · Dislocation loop contribution to the measured hardness

In the same specimen, electron microscopy revealed dislocation loops with a mean diameter of 3.08 nanometres. The measured size and number density give the loop contribution to the increase in flow stress. Multiplying that contribution by the empirical factor of 3.2 gives a hardness increase of 0.64 gigapascals. The measured total increase was 0.61 gigapascals. The closeness of these values gives a sense of scale. The measurement includes other defects and was made under a fission spectrum.

## 35:34 · Sensitivity of hardening to the minimum obstacle diameter

For the tile, diameters are derived from the calculated cluster distribution at the end of the year. Interstitial clusters are represented as loops and vacancy clusters as spherical cavities. If clusters act as barriers from one nanometre upwards, hardness increases by 4.35 gigapascals. Raising the threshold to two nanometres reduces the estimate to 1.71 gigapascals. The difference comes from the contribution of the smallest clusters to slip resistance.

## 36:07.5 · Axial stress at fixed lateral dimensions

Does the crystal stiffness change as well? We return to the same tungsten cell, before the first recoil and after four cascades. We extend the cell along one axis, hold both lateral dimensions fixed, and relax the atomic positions at each step. The two curves nearly coincide. The lower plot resolves the difference between the stress increments. With the transverse strains fixed, the initial slope measures the longitudinal elastic stiffness. It falls from five hundred and twenty two to five hundred and twenty one gigapascals. This small difference belongs to one particular atomic configuration. The test is confined to the elastic regime.

## 36:50 · Hardening during continuous neutron exposure

Stiffness describes reversible deformation. Hardening depends on the resistance to dislocation motion. To follow this resistance over the year, we calculate the daily contribution from the clusters present in all twenty tungsten layers. With a threshold of one nanometre, the increase in flow stress reaches thirteen hundred and thirty eight megapascals in the first week. At the end of the year, the increase is thirteen hundred and sixty megapascals. The estimated hardness rises by four point three five gigapascals. These are changes relative to the initial material. Establishing the fracture stress would require tensile tests.

## 37:31 · Uniaxial tension of a tungsten single crystal

To examine fracture, we turn to a tensile test. This unirradiated tungsten specimen was tested at five hundred degrees Celsius. The horizontal axis gives the extension divided by the original length. The vertical axis gives the force divided by the original area. The Oak Ridge team removed the elastic portion because the testing machine also deforms. We reconstruct it from the elastic constants of the crystal. As the specimen extends, the engineering stress reaches a maximum of one hundred and sixty seven megapascals. The load falls after the peak. By the end of the test, the reported elongation is fifty three point four percent.

## 38:14 · Fast neutron fluence and exposure time

Each curve comes from a separate specimen. To arrange them in time, we need a common measure of exposure. The laboratory reported the neutron fluence above one hundred kiloelectronvolts. We calculate the same quantity in tungsten with Open M C. We divide each experimental fluence by the mean fast neutron flux in the deuterium and tritium scenario. The result tells us how many days the tile would take to accumulate that fluence. The two spectra can produce very different defect populations at equal fluence. The markers on the scale identify tests. Between markers, the dashed curve is a graphical interpolation.

## 38:55 · Loss of elongation at a test temperature of 500 °C

The grey curve stays fixed as the unirradiated reference. We follow the coloured curve on the same stress and strain scales. For the first irradiated specimen, the ultimate tensile strength rises to two hundred and thirty eight megapascals. Elongation falls to twenty point six percent. The next test reaches five hundred and thirty megapascals. The specimen now breaks at a reported elongation of eleven point nine percent. The last specimen received a fluence that the simulated source would deliver in about two hundred and eighty eight days. The enlarged view shows where the curve ends. The ultimate strength reaches twelve hundred and fourteen megapascals and the reported elongation falls to half a percent. The gain in strength comes with a pronounced loss of ductility.

## 39:44.5 · Tensile response over one year of matched fast fluence

In this second series, all tensile tests were performed at three hundred degrees Celsius. The temperature during irradiation varied between specimens. At the first exposure, elongation falls from fifty point nine to eighteen point seven percent. It then increases again. At the point corresponding to about sixty eight days, the specimen reaches thirty five percent elongation. There is a gap of nearly three hundred days between this test and the last one. The dashed line shows one possible path through this gap. At day three hundred and sixty five we are still interpolating. The fluence of the final test is reached almost four days later. That specimen failed by brittle fracture at six hundred and eighty three megapascals, before any appreciable plastic deformation could be measured.

## 40:36 · Effect of tensile test temperature after irradiation at 90 °C

The specimens irradiated at ninety degrees Celsius are closest to the mean temperature of the simulated tile, about seventy six degrees Celsius. On the left, tungsten is tested at ninety degrees. On the right, at three hundred. Notice the different horizontal scales. The two panels compare specimens with the same crystal orientation and the same fast neutron fluence. In the last pair of tests, the reported elongation is zero point three percent at ninety degrees and forty three point two percent at three hundred degrees. The difference shows why a tensile curve must always be accompanied by the test temperature.

## 41:16 · Dispersed barrier hardening in the tungsten tile

Back in the tile, the kinetic model estimates the increase in flow stress from obstacles to dislocation motion. In the reference case, most of the calculated hardening develops within the first week. With a minimum diameter of one nanometre, the increase after one year is thirteen hundred and sixty megapascals. Fracture stress also depends on microstructure, cracks and transmutation products. The fission reactor curves describe the specimens that were actually tested. Predicting tile fracture would require tests on tungsten with the same processing history under comparable irradiation and loading conditions.

## 41:59.5 · Relaxation volumes and net volumetric strain

The volume change is calculated from the entire defect population, including clusters that barely impede dislocations. In a periodic tungsten cell, relaxation around a vacancy reduces the cell volume by 0.36 atomic volumes. A self-interstitial increases it by 1.38 atomic volumes. Weighting relaxation volumes by the concentration of each species shows that interstitial expansion outweighs vacancy contraction. The net result is a free swelling strain of 0.104 percent by volume.

## 42:35 · Expansion of the tile under two support conditions

For a freely expanding tile one hundred millimetres long, the calculated swelling adds 34.6 micrometres to the length. The mesh shows nodal displacements magnified four hundred times. Preventing expansion in both in-plane directions produces a mean compressive stress of 196 megapascals. This stress arises solely from irradiation swelling at fixed temperature. Determining the load on the actual supports would require joint stiffness and assembly preload.

## 43:08 · Free expansion and stress under restraint

The same evolving defect population lets us track the change in tile dimensions. By the third day, a freely expanding length of one hundred millimetres has grown by almost twenty seven micrometres. When both directions in the plane are restrained, swelling causes compression. The magnitude of the mean stress approaches one hundred and eighty nine megapascals on day seven. The dose keeps rising. In the kinetic model, defect production and loss come close to balancing within the first few weeks. How soon that balance is reached depends on the assumed sink strengths and recombination rates.

## 43:48 · Equibiaxial loading of the tungsten tile

To isolate the effect of swelling, we impose equal strains along the two directions in the plane. The top and bottom faces are free of traction. The horizontal axis measures total strain relative to the original dimensions. Each line represents a different exposure time. The slopes agree because the elastic modulus and Poisson’s ratio are held constant. After one year, the stress vanishes at an expansion of about three hundred and forty six parts per million in each direction. At the other limit, zero total strain recovers the compressive stress of the fully restrained tile.

## 44:25.5 · Effect of an additional surface heat flux

Heat from the plasma also affects the temperature of the tungsten. In a sensitivity test, an additional one hundred kilowatts per square metre is applied to the exposed face at the same neutron loading. The mean temperature rises from 349.5 to 420.8 kelvin. Integrating the kinetic equations again over one year reduces swelling from 0.104 to 0.095 percent. The magnitude of this change depends on the assumed defect mobilities.

## 44:58 · Heat storage after a step in surface power

The temperature field we just saw describes steady operation. How long does it take the extra heat to reach the water? At time zero, the power applied to the tungsten face increases by five hundred watts. Nuclear heating stays constant. Tungsten heats up first. The other three curves track the mean temperatures of the graphite, the copper alloy heat sink and the steel wall. The lower graph separates the rate of energy storage in the solids from the extra heat flow through the wall to the water. After about twenty seconds, the two contributions are comparable. At one minute, the water receives close to ninety percent of the added power. These times depend on the specific heat capacities and the thermal resistance assumed for the interface.

## 45:45 · Heat flux at the steel–water interface

Once temperatures have settled, we can examine the distribution of heat flux around the tube. The angle starts at the point on the tube closest to the tungsten. At each point on the inner wall, the heat flux equals the heat transfer coefficient times the temperature difference between steel and water. In the reference case, nearly eighty six percent of the heat passes through the upper half of the tube. Integrating over the entire inner surface of this section gives four hundred and thirty watts. With the added surface heating from the plasma, the power transferred through the wall to the water rises to nine hundred and thirty watts.

## 46:25 · Coolant enthalpy rise over a 100 mm channel

Neutrons deposit a further twenty five watts directly in the water. We add that contribution once to the heat crossing the steel. We use published design conditions for the baffles to estimate the temperature rise of the water. The speed is six metres per second and the pressure is two point five megapascals. With an internal diameter of ten millimetres, the mass flow rate is zero point four seven kilograms per second. Over these ten centimetres, the bulk water temperature rises by about zero point two three kelvin. With the extra surface load, the rise is about zero point four nine kelvin. The energy balance covers only this section of the circuit. The model ends at the coolant and contains no breeding blanket in which to calculate tritium production.

## 47:14 · Primary cluster size and uncertainty in the annual response

At the reference temperature, the initial size distribution has an even larger effect. The three curves share the same dose. They differ in how the defects produced in each cascade are partitioned between monomers and clusters. Annual swelling ranges from 0.057 to 0.104 percent. Distinguishing these hypotheses requires hardness and volume measurements, together with loop and cavity counts in tungsten of the same manufacturing history. The deuterium and tritium exposure is hypothetical. The available data leave the service life of the tile undetermined.
