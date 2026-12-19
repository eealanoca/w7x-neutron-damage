**Neutron displacement damage in tungsten** · 1080p60 · 32 min 44 s · 44 chapters

The closing chapter starts at **28:33**. It follows a LAMMPS cascade into a calculation of displacement dose in a 5 mm tungsten tile. The film shows the track-length estimator, the depth profile, the neutron spectrum and an independent Monte Carlo repeat.

| OpenMC run | Histories | NRT-dpa | arc-dpa |
|---|---:|---:|---:|
| Reference | 1,200,000 | 2.627918 ± 0.001697 | 0.415722 ± 0.000271 |
| Control | 1,200,000 | 2.629941 ± 0.001447 | 0.416105 ± 0.000233 |
| New repeat | 2,400,000 | 2.627724 ± 0.001122 | 0.415731 ± 0.000180 |

The [matched JEFF-3.3 calculation](https://github.com/eealanoca/w7x-neutron-damage/blob/v1.3.0/notes/ARC_DPA.md) gives a ratio of **0.158194 ± 0.000010**. The earlier estimate of 1.040 dpa uses a linear conversion of MT 444 at 90 eV. The ratio uses only MT 900 and MT 901. Uncertainties cover Monte Carlo sampling alone.

Wendelstein 7-X supplies the geometric reference. The 14.1 MeV neutron exposure of 1 MW/m² for 365 days is hypothetical.

- **W7X-60fps-ES-EN.mp4** and **W7X-60fps.mp4** contain the full film.
- **W7X-dose-ES-EN.mp4** and **W7X-dose.mp4** contain the new 4 min 11 s chapter.
- Files ending in **ES-EN** include Spanish and English narration and selectable subtitles. Spanish plays first. The other films have English narration and subtitles. Both voices are synthetic.
- **OpenMC-W-arc-dpa.zip** includes the calculation scripts, response table, statepoints and verification results.
- **W7X-render-assets.zip** contains four Blender scenes and both lossless narration tracks. **SHA256SUMS** covers the media and calculation archives.

[Film guide and animations](https://github.com/eealanoca/w7x-neutron-damage#readme) · [Literature by chapter](https://github.com/eealanoca/w7x-neutron-damage/blob/v1.3.0/notes/SOURCES.md) · [Fusion and cascade excerpts](https://github.com/eealanoca/w7x-neutron-damage/releases/tag/v1.2.0)
