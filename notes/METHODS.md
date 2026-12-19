# From an incident neutron to a displacement dose

> The [v1.4.0 supplement](v1.4.0/README.md) documents the revised cascade views, thermal fields and annual kinetics. The original transport campaign and earlier film production instructions are retained below.

## Scope of the calculation

Wendelstein 7-X supplies a geometric reference. The stellarator uses hydrogen and deuterium. A 14.1 MeV D–T source is imposed for a fusion materials study. The baffle belongs to the divertor region. The selected tungsten tile represents a specific plasma-facing component in module 2 during OP2.1. Extrapolating its composition to the entire first wall would be incorrect. [Gao et al.](https://doi.org/10.1088/1741-4326/acaf0e) distinguish pure tungsten in that module from an alloy in other modules. See the [IPP tile layout, figure 7](https://pure.mpg.de/rest/items/item_3480715_2/component/file_3480716/content#page=70).

The idealized local section covers 50 × 100 mm. The reference calculation uses 5 mm W, an assumed 1 mm flexible graphite interface and 11 mm CuCrZr. A water-filled steel tube has 12 mm outside and 10 mm inside diameters. Its axis lies at the back plane of the heat sink. The nominal alloy compositions, finite side boundaries and interface geometry are modelling choices. The alternative graphite case uses 8 mm carbon. A 10 µm vacuum margin beyond the tube prevents tangency between the cylindrical surface and the escape boundary. No breeding blanket is included.

### Three scales

1. A vacuum track provides the scale for neutron flight. The distance from a selected radial coordinate to the bare vessel is 479.2 mm. The distance to the actual three-dimensional baffle varies. Only the vacuum portion of the recorded OpenMC history is used here.
2. A Geant4 calculation at **normal incidence** supplies first-collision statistics. A separate replay supplies the initial condition for a single LAMMPS cascade. The two angles in the plane of scattering follow the outgoing neutron track and recoil direction in the saved replay.
3. The OpenMC reference ensemble launches neutrons at uniformly sampled entrance positions with a cosine-weighted angular density $p(\mu)=2\mu$ for $0<\mu<1$. The incident current is held constant in the normal-incidence comparison. This is a finite tile with side leakage.

## Event selection and displacement models

Among 200,000 incident Geant4 histories, 30,374 have a first collision in W. Filtering for the incident neutron, its first interaction, process subtype 111 and a recorded recoil ion leaves 16,097 entries. The median kinetic energy is 4.234 keV. These are conditional statistics. The selected event 67,335 was replayed with its own saved random-generator state in the 5 mm plate. It is excluded from the calculation of the ensemble mean as a separate replay.

For a W self-recoil, define the kinetic energy $T$ in eV, nuclear charge $Z=74$ and mean atomic mass $A=183.84$ in atomic mass units. The Robinson partition used here is

$$
\epsilon=\frac{T}{86.931 Z^{7/3}},\qquad
T_d=\frac{T}{1+0.1337 Z^{2/3} A^{-1/2}(3.4008\epsilon^{1/6}+0.40244\epsilon^{3/4}+\epsilon)} .
$$

At $T=1997.515$ eV the damage energy $T_d$ is 1682.165 eV. The ¹⁸³W ion gives the direction. The monoatomic simulation uses the natural tungsten mean mass. The imposed speed is 42.02 km/s. The electronic loss is deducted once before the impulse. Electronic stopping during the ensuing trajectory is omitted.

For the [Nordlund tungsten fit, table 1](https://doi.org/10.1038/s41467-018-03415-5), use $E_d=70$ eV and $E_0=2 E_d/0.8=175$ eV. The NRT count is zero for $T_d<E_d$, one from $E_d$ to $E_0$, and $N=T_d/E_0$ above $E_0$. In the last branch the arc-dpa count per recoil is

$$N_{\rm arc}=N\left(0.88N^{-0.56}+0.12\right).$$

Lower branches stay unchanged. Apply this nonlinear function to individual recoils before averaging. The means are 93.50 NRT and 15.93 corrected displacements per selected event. Applying the correction to the average damage energy gives 17.70. These numbers have no incident-fluence normalization. A single trajectory with three remaining pairs cannot validate the statistical fit.

### Molecular dynamics and occupancy

The periodic BCC crystal contains $2(28)^3=43,904$ atoms. The cell edge is 8.86256 nm. An outer Langevin bath removes energy. The adaptive integrator limits estimated motion to 0.025 Å per step. For site occupancies $n_i$,

$$N_v=\sum_i {\bf1}_{n_i=0},\qquad N_{\rm SIA}=\sum_i\max(0,n_i-1).$$

Each atom is assigned to its nearest reference site using the periodic boundaries. An empty cell contributes one vacancy. A cell with two atoms contributes one self-interstitial atom (SIA), and a cell with three contributes two. The diamond locates the reference site for that count. The [terminology guide](TERMINOLOGY.md) describes the limits of this assignment. The two counts agree because the periodic crystal contains as many atoms as reference sites. During the ballistic stage they quantify instantaneous disorder. The final configurations can be checked independently from the five full-cell dumps. The trajectory archives contain a display subset, full-box disorder counts and the positions of the corresponding reference sites. The replay captures atom 33,014 moving from a doubly occupied cell to an empty neighbour between 0.292971 and 0.296314 ps. The saved interval brackets the transfer.

| Sequential impulse | Peak empty sites | Remaining | Relaxed volume change relative to the control |
|---|---:|---:|---:|
| 1 | 31 | 3 | 69.38 ppm |
| 2 | 23 | 5 | 118.72 ppm |
| 3 | 34 | 10 | 231.31 ppm |
| 4 | 37 | 10 | 229.50 ppm |

These impulses overlap by design. A small periodic cell over picoseconds cannot determine macroscopic swelling, service lifetime or long-time defect migration. The HFIR hardness comparison in the film is an independent experiment with a different neutron spectrum.

## Linear conversion of tile-averaged MT 444 damage energy

For a normal energy current $q=10^6$ W/m² and $\tau=365$ days the number of incoming crossings per unit frontal area is $F=q\tau/E_n=1.39597\times10^{21}$ neutrons/cm², after converting joules and square metres. The 2.45 MeV case holds the number of crossings per unit area fixed. This time-integrated inward partial current weights directions by their normal cosine. Scalar fluence integrates the angular flux over time and direction without this weight. Using the [90 eV engineering convention](https://pure.mpg.de/rest/items/item_3012092_5/component/file_3012458/content?download=true#page=143), the integrated damage-energy approximation gives

$$D_{\rm NRT}=\frac{0.8 F \langle T_{\rm dam}\rangle}{2 E_d\, n_{\rm W} h}.$$

Here $n_{\rm W}$ is number density, $h$ is tile thickness and the OpenMC MT 444 tally gives damage energy in eV per incident source particle. In WDT the mean is 5296.73 eV. This linear conversion does not reconstruct an arc-dpa spectrum from a single integral.

| Case | NRT dpa | One Monte Carlo standard error |
|---|---:|---:|
| WDT, cosine weighted | 1.039605 | 0.000696 |
| Independent repeat | 1.040650 | 0.000604 |
| Normal incidence | 0.658951 | 0.000262 |
| 4 mm W | 1.073226 | 0.000778 |
| 6 mm W | 1.008669 | 0.000571 |
| 10 µm contact layer | 1.043456 | 0.000775 |
| D–D at equal incident crossings per area | 0.540801 | 0.000319 |

The effective displacement threshold is a model parameter. The [IAEA meeting presentation, slide 6](https://www-nds.iaea.org/CRPdpa/RCM1_Presentations/Sublet_Beyond-dpa-IAEA.pdf#page=6) questions the use of 90 eV as a physical average. It is retained here to make the engineering convention explicit. At fixed integrated damage energy the linear formula scales as $1/E_d$. At 70 eV the same calculation gives 1.336635 dpa. The [matched response calculation in chapter 44](ARC_DPA.md) uses JEFF-3.3 MT 901 for NRT and MT 900 for arc. It gives 2.627918 and 0.415722 dpa for the same WDT histories. The nuclear responses differ even at the same threshold.

The eighth case is a graphite comparison. No 90 eV tungsten conversion is reported for graphite. Each run uses 60 batches of 20,000 particles. The quoted errors describe sampling only. Material composition, threshold energy, incident spectrum and geometric simplifications introduce separate uncertainties. Local heating assumes that secondary photon energy is deposited locally. The predicted H and He production yields do not specify retained gas inventories.

## Rebuilding the calculations

Run commands from the repository root in suitable solver environments. The [38 nuclear data hashes](neutron-data.sha256) identify the local continuous-energy neutron files. Supply these libraries and set OPENMC_CROSS_SECTIONS to the XML index. The archive contains all input XML, statepoints, CSV exports and selected tracks for the baffle calculations. OpenMC 0.16.0 writes new runs under builds/openmc. To analyze new runs, use those files in a separate working copy of data/openmc.

~~~sh
python research/transport.py
cmake -S research/geant4 -B builds/geant4 -DCMAKE_BUILD_TYPE=Release
cmake --build builds/geant4 --parallel 2
builds/geant4/plate builds/geant4/ 200000 89743 0
REPLAY_BM=1 builds/geant4/plate builds/geant4/replay_ 1 707 67335
~~~

The Geant4 11.5 setup uses FTFP_BERT_HP with G4NDL 4.7.1. The optional prepare executable preserves the legacy random-state selection procedure in an earlier geometry. Its only contribution is the state immediately before the selected history. The plate executable defines the 5 mm Geant4 sample and the selected replay. Additional examples of recoil directions for the overlap experiment are documented separately below.

Supply the [Mason–Nguyen-Manh–Becquart W potential](https://doi.org/10.1088/1361-648X/aa9776) as data/W_MNB_JPCM17.eam.fs with SHA-256 1c2fc709d0f0b7e11e98a2baeffd619bd6ad070afae3a641001621fbff0d288e. Run the inputs in order in a fresh working copy with sufficient storage for full trajectories. Parallel decomposition, thermal velocities, random sequences and floating point differences can change individual cascades.

~~~sh
mkdir -p build results work
cp research/lammps/kick.in build/
export OMP_NUM_THREADS=1
for name in cascade control replay hit2 hit3 hit4
do
    mpirun --bind-to none -np 4 lmp -in "research/lammps/$name.in"
done
for name in relax0 relax1 relax2 relax3 relax4
do
    mpirun --bind-to none -np 3 lmp -in "research/lammps/$name.in"
done
python research/trajectory.py .
~~~

Use the 30 September 2026 LAMMPS release, update 2, for the closest reproduction. The original runs used one OpenMP thread per rank with a 1 × 2 × 2 MPI grid for the dynamics and a 1 × 1 × 3 grid for energy minimization. The last command verifies arrays on each saved frame, including energy and all recorded defect positions. Use the optional --write argument with an output directory to export newly compacted arrays.

### Local trajectories and occupancy changes

The replay uses the same impulses, MPI decomposition and run boundaries. An additional dump follows fixed groups of atoms selected inside a 20 Å sphere before each impulse. In the first cascade the sampling interval changes from two steps to ten and then to 25. A 13 Å group is sampled every step during the first two runs. For the other three cascades the sampling intervals are five and then 25 steps. The first LAMMPS close-up at the end of the flight chapter covers approximately 12 fs in a nearly stationary view. The primary trajectories are available under [data/dense](../data/dense).

From the repository root, after placing the potential in data, run the following in Bash using a new output directory.

~~~sh
root="$PWD"
run=builds/local-md
python research/lammps/detail.py "$run"
cp data/W_MNB_JPCM17.eam.fs "$run/data/"
(
    cd "$run" || exit 1
    export OMP_NUM_THREADS=1
    for i in 1 2 3 4
    do
        mpirun --bind-to none -np 4 lmp -in "case$i.in" || exit 1
        final="data/c$i.dump"
        if [ "$i" = 1 ]; then final=results/final.dump; fi
        cmp "$final" <(gzip -dc "$root/data/end$i.dump.gz") || exit 1
    done
)
python research/sampling.py "$run" 1 zoom 2 3 4
python research/events.py
~~~

The last command also works on the archived arrays alone. It recomputes assignments with both BCC sublattices and periodic images, checks the identity of each occupant in the two highlighted cells and prints the [recorded transitions](../data/dense/events.json). Each diagram uses a horizontal axis between reference sites and a transverse axis through the moving atom near the crossing. The dashed bisector is a guide to the projected geometry. The full three-dimensional distance determines the site index. A change from (1,1) to (0,2) and a separate change from (2,0) to (1,1) illustrate creation and recombination. Neither example identifies a unique partner for a defect across the entire trajectory.

### Provenance of the overlap sequence

The [four impulses](../data/impulses.csv) are deliberately selected tungsten recoil examples. The first is event 67,335 replayed in the 5 mm W tile. For impulses 2–4, kinetic energies and directions come from a separate earlier Geant4 library of elastic collisions within 0.5–1.5 mm of the entrance surface of a 2 mm W plate. The source geometry for that library is retained in prepare.cc. The selection targeted 1.5, 2.5 and 2.0 keV in that order. The chosen impact sites in the MD box force spatial overlap. These three independent directions have no statistical weight in the baffle dose or the 16,097-recoil sample. The optional box_dpa column uses the 90 eV linear NRT conversion for these four imposed impulses divided by the number of atoms.

### Independent hardness comparison

In [Hu et al., table 1](https://www.osti.gov/servlets/purl/1327659#page=8), the reference hardness is 3.69 GPa and the measured increment in specimen 1W25 is 0.61 GPa. Their sum gives 4.30 GPa. The relative increase is 0.61 / 3.69 = 16.53%. Neither the spectrum nor the dose of the HFIR sample is equated to the modelled baffle exposure.

## Rendering

The [render archive](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.3.0/W7X-render-assets.zip) includes four editable Blender 5.2 scenes and lossless English and Spanish narration. The renderer projects the device meshes at each exposure, with four-sample antialiasing. The [baffle exporter](../research/baffle.py) extracts the evaluated mesh from the Blender scene. Successive camera positions, cutaway planes, atomic coordinates and annotations are evaluated at 60 Hz. The Fourier surface is shaded with several translucent layers. Colours and optical intensity are illustrative. The reaction is a schematic depiction of particle content and two-body kinematics, with visual scales chosen for legibility.

The central region uses higher-cadence LAMMPS coordinates wherever the atom IDs match. Linear interpolation between stored states is for display. The camera target is smoothed independently of atomic displacements. Full-box counts, markers and graph values use the nearest full-box record. The two local projections display the nearest local time and occupancy, with coordinates interpolated for display. A full render needs several GB of working space, a working EGL environment, FFmpeg with libx264 and a compatible PyAV build.

~~~sh
python -m pip install -r requirements.txt
unzip -n W7X-render-assets.zip
mkdir -p builds
cp voice/cues.json builds/en-cues.json
ffmpeg -i cache/en.flac cache/en.wav
ffmpeg -i cache/es.flac cache/es.wav
g++ -O3 -march=native -fopenmp-simd -shared -fPIC film/convert.cpp -o builds/convert.so
python film/render.py render $(seq 0 43)
python film/master.py
python film/master.py --spanish-first
~~~

The optional native pixel conversion has a Python fallback. The layout uses locally installed SF Pro, SF Mono and New York with DejaVu fallbacks. Typeface substitution can change line breaks. The English voice was synthesized with [Piper Joe medium](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/joe/medium). To regenerate the narration, install piper-tts 1.9.2 and onnxruntime, supply cache/joe.onnx and cache/joe.onnx.json, and run the voice/narrate.py script in place of the FLAC and cue import. The model SHA-256 is abf4b998e34045cbd00eaf050de2de620f81ded6eb8b85a24b022a1c2b3f08d2. The voice model and font files are external dependencies.

The coil coordinates and plasma boundary come from the [VMEC++ coil file](https://github.com/proximafusion/vmecpp_large_cpp_tests/blob/394a09a6b264057ad08e28c22fa84517e4a96d8d/test_data/coils.w7x) and [W7-X input](https://github.com/proximafusion/vmecpp/blob/f5dbf764fb3627cfaea72747a06a77fcc32e7938/examples/data/w7x.json). Vessel, target and baffle meshes use [ORNL geometric data](https://github.com/ORNL-Fusion/util-library/tree/9d82a89b3e947bab0d1578a64babd11bcfec8abc/matlab/bfield_library_jdl) via [w7x-twin](https://github.com/CharlesCNorton/w7x-twin/blob/2d09c0d33811f5d5f4c0825a635bdbeeb835d51e/artifact/w7x_twin3d.html). See [license notices](licenses).

## Additional checks and short film

The auxiliary sampling can be repeated in four independent Geant4 jobs. Each writes a separate state file just before its local event 17,335. Batch 1 starts with global ID 50,000 and therefore supplies the state for event 67,335. The first elastic recoils in the chosen depth interval are in [overlap.csv.gz](../data/geant4/overlap.csv.gz). The verification script compares the recorded and regenerated library, checks the original state, identifies the closest target atoms and recomputes every imposed velocity.

~~~sh
for i in 0 1 2 3
do
    builds/geant4/prepare "builds/geant4/batch$((i))_" 50000 $((82477+1373*i)) $((50000*i))
done
python research/overlap.py builds/geant4
~~~

Use the following commands to check the published film or extract the selected nine chapters as a continuous 1080p60 segment. The [release excerpt](https://github.com/eealanoca/w7x-neutron-damage/releases/download/v1.2.0/Cascade-60fps.mp4) uses the original 1080p60 video stream.

~~~sh
python film/inspect_movie.py W7X-60fps.mp4
python film/excerpt.py W7X-60fps.mp4
python film/excerpt.py W7X-60fps.mp4 --dose
python film/excerpt.py W7X-60fps-ES-EN.mp4 --dose --dual --spanish-first
~~~

The [timing record](video-check.json) compares each frame timestamp with its zero-based index divided by 60, and checks the subtitle text and chapter boundaries. The [pixel audit](pixel-check.json) uses every decoded luma and chroma sample of the full movie. Each chapter lists exact repeats, runs with fewer than ten pixels changing by at least six luma levels, bright-pixel dropouts outside fades and transitions affecting over 500,000 pixels. Frame indices in that report start at zero within each chapter. The reported motion is a display property. Interpolation cannot add physical time resolution.
