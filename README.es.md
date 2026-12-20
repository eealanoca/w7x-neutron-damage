# Daño por irradiación neutrónica en tungsteno

**[English](README.md)** · [Película completa][full] · **[Visor de tensión–deformación][viewer]** · [Datos][tensile] · [v1.6.0][release]

![El ensamblaje de Wendelstein 7-X se abre para mostrar la vasija, los puertos y las bobinas magnéticas.](notes/animations/assembly.gif)

En una cascada simulada en tungsteno se registran hasta **31 pares de Frenkel**. A los 10,392 ps quedan **3**. ¿Qué permiten deducir esos tres pares sobre el comportamiento mecánico de una loseta al cabo de un año?

La película sigue al átomo primario de retroceso y cuenta los defectos que sobreviven. Un cálculo independiente de transporte neutrónico proporciona la distribución en profundidad de la fuente para un año de cinética de defectos. El último capítulo compara ensayos de tracción de tungsteno irradiado y vuelve a la loseta modelada para estudiar el endurecimiento, el hinchamiento y la transferencia de calor al agua.

La geometría toma como referencia el [deflector vertical BM1v de Wendelstein 7-X][baffle]. La **irradiación D–T a 14,1 MeV es hipotética**. [W7-X prescinde del tritio como combustible][ipp]. Los resultados anuales corresponden a la loseta modelada.

## Ensayos de tracción del tungsteno irradiado

**[Abrir el visor interactivo][viewer]** · [Descargar el visor sin conexión][offline] · [Ver la comparación en 1 min 41 s][curves]

[![Tracción del tungsteno a 300 °C. La referencia gris sin irradiar permanece fija mientras cambia la curva tensión–deformación. El recuadro amplía el primer 1 % de deformación.](notes/animations/stress-strain-es.gif)][viewer]

Elige una serie y pulsa **Reproducir** para seguir la curva desde el inicio de la carga hasta el último punto registrado. Puedes detenerla en cualquier día, saltar a una probeta o exportar las coordenadas en CSV. El recuadro amplía el primer 1 % de deformación. La referencia gris sin irradiar permanece fija.

En los ensayos a **300 °C**, la referencia alcanzó **299 MPa** con un alargamiento del **50,9 %**. La probeta 1W08 se rompió a **683 MPa** sin alargamiento plástico medible. Los [ensayos de Oak Ridge][ornl] corresponden a distintos monocristales irradiados en el reactor de fisión HFIR. El tramo azul reconstruye la pendiente elástica que se retiró del informe original.

**Cómo interpretar los días.** La escala iguala la fluencia de neutrones por encima de 100 keV con la del [cálculo de OpenMC](data/tensile/fast.json). La curva discontinua del día 365 es una interpolación entre ensayos correspondientes a 68,00 y 368,74 días. Las temperaturas de irradiación y los espectros neutrónicos difieren. Estos ensayos no permiten predecir cuándo se rompería la loseta del W7-X.

[Probetas y condiciones de ensayo](data/tensile/tests.csv) · [Puntos de las curvas](data/tensile/paths.csv) · [Comparación diaria](data/tensile/daily.csv) · [Método de reconstrucción](notes/v1.6.0/Metodos.md)

## Videos en español e inglés

| Video · 1080p a 60 fps | Duración | Subtítulos |
|---|---:|---|
| [De la fusión a la respuesta mecánica del tungsteno][full] | 47:51 | [ES](voice/v1.6.0/W7X-completo-v1.6-ES-EN.es.srt) · [EN](voice/v1.6.0/W7X-completo-v1.6-ES-EN.en.srt) |
| [Tracción, fluencia rápida y endurecimiento][tension] | 04:28,5 | [ES](voice/v1.6.0/W7X-traccion-v1.6-ES-EN.es.srt) · [EN](voice/v1.6.0/W7X-traccion-v1.6-ES-EN.en.srt) |
| [Curvas tensión–deformación a 500 °C y 300 °C][curves] | 01:41 | [ES](voice/v1.6.0/W7X-evolucion-v1.6-ES-EN.es.srt) · [EN](voice/v1.6.0/W7X-evolucion-v1.6-ES-EN.en.srt) |

Cada MP4 incluye dos narraciones y dos pistas de subtítulos. La reproducción comienza en español. En un reproductor que admita varias pistas, selecciona el idioma en **Audio** y los subtítulos en su menú correspondiente. Ambas voces son sintéticas. Los rótulos de las figuras están en inglés.

[Guion en español](voice/v1.6.0/transcript-es.md) · [Guion en inglés](voice/v1.6.0/transcript-en.md) · [Fotogramas](notes/v1.6.0/overview.jpg) · [Cascada editable en Blender][blend]

El capítulo de tracción comienza en **37:31**. Los dos cortes anteriores siguen disponibles en la versión 1.4.0 · [Cascadas de desplazamiento][md] · [Endurecimiento e hinchamiento][mech]

## De la fusión a la primera colisión

Los tiempos indican el inicio de cada tema en la película completa. Los GIF aceleran la reproducción. Cuando aparece el reloj de la simulación, su lectura corresponde al tiempo físico.

| 04:16 · Fusión D–T | 06:58 · Dispersión elástica en tungsteno |
|:---|:---|
| ![Los núcleos de deuterio y tritio se fusionan y producen helio-4 y un neutrón.](notes/animations/fusion.gif) | ![Desviación del neutrón y retroceso de un núcleo de tungsteno-183.](notes/animations/scattering.gif) |
| El neutrón se lleva unos 14,1 MeV y el núcleo de helio-4 unos 3,5 MeV. | En la [historia 67 335 de Geant4](data/geant4/replay_w.csv), el neutrón transfiere 1 997,5 eV a un núcleo de ¹⁸³W. |

El vuelo en vacío de OpenMC y la colisión de Geant4 proceden de historias independientes. La dirección de retroceso y la [energía de daño estimada](notes/METHODS.md) fijan las condiciones iniciales de la dinámica molecular.

## ¿Qué defectos sobreviven a la cascada?

| 09:39 · Transferencia balística | 10:52 · Recuperación de la red |
|:---|:---|
| ![Un anillo sigue al átomo 32 957 al transferir energía cinética a sus vecinos.](notes/animations/cascade.gif) | ![Aparición y desaparición de vacancias y autointersticiales.](notes/animations/recovery.gif) |
| **LAMMPS** inicia el movimiento del átomo 32 957 con 1 682,2 eV en tungsteno a 300 K. El anillo identifica al átomo primario. El ámbar destaca a los vecinos energéticos. | **OVITO** asigna los átomos a sitios de referencia. Los círculos marcan vacancias y los rombos señalan sitios con autointersticiales (SIA). La etiqueta ×2 indica dos SIA en un sitio. |

En **10:13** y **11:30**, dos vistas sincronizadas en 3D y 2D muestran [dos transferencias locales](data/dense/events.json). Una genera una vacancia. En la otra, el átomo 33 014 ocupa un sitio vacío. Las [cuatro cascadas superpuestas](data/ovito) de **15:35** se producen en la misma celda periódica. Se comprobaron las ocupaciones de **342 estados completos de 43 904 átomos**. La escena de Blender muestra 261 átomos en 741 estados con mayor resolución temporal.

## De la dosis al endurecimiento

En **27:11** se comparan dos respuestas evaluadas sobre las mismas trayectorias de OpenMC en una loseta de tungsteno natural de 5 mm. Se impone una corriente energética de neutrones de 1 MW/m² durante 365 días.

| Magnitud | Resultado | Cálculo |
|---|---:|---|
| Conversión lineal de la energía de daño | 1,0396 dpa | [MT 444](data/openmc/WDT/responses.csv), umbral de 90 eV |
| NRT-dpa | **2,627918 ± 0,001697** | [JEFF-3.3 DPA, MT 901](notes/ARC_DPA.md) |
| arc-dpa | **0,415722 ± 0,000271** | [Mismas historias, MT 900](data/arc/comparison.csv) con recombinación atérmica |

Los errores citados corresponden al muestreo de Monte Carlo. La respuesta arc-dpa es un 84,18 % menor que la respuesta NRT comparable. Estima el daño primario tras la recombinación inmediata. El inventario al final del año depende además de la migración, la formación de agregados y las pérdidas durante la irradiación.

## Respuesta mecánica y térmica de la loseta

| 33:57 · Anclaje de dislocaciones | 34:28,5 · Indentación Vickers |
|:---|:---|
| ![Una dislocación se arquea entre obstáculos cuya separación disminuye.](notes/animations/pinning.gif) | ![El penetrador Vickers deja distintas huellas en la muestra de referencia y la irradiada.](notes/animations/vickers.gif) |
| El esquema ilustra la separación entre obstáculos en el modelo de endurecimiento por barreras dispersas. | La animación ilustra las [mediciones de la muestra 1W25][hu], irradiada en un reactor de fisión. La dureza pasó de **3,69 a 4,30 GPa**. A igual fuerza, la muestra más dura conserva una huella menor. |

| 42:35 · Malla mecánica y desplazamiento nodal | 44:25,5 · Transferencia de calor entre capas |
|:---|:---|
| ![La malla hexaédrica se vuelve transparente y se colorea según el desplazamiento en micrómetros.](notes/animations/mesh.gif) | ![La malla triangular de tungsteno, grafito y CuCrZr deja paso al campo de temperatura.](notes/animations/thermal.gif) |
| **CalculiX** resuelve un cuarto de loseta con 2 560 hexaedros. El color indica el desplazamiento en µm. La animación revela una solución estática con los desplazamientos ampliados hasta 400 veces. | **FEniCSx** resuelve la semisección sólida con 683 758 triángulos. La malla da paso al campo de temperatura estacionario con una carga superficial adicional de 100 kW/m². |

En el [caso de referencia](data/annual/day-365.csv) a 349,5 K, el incremento de dureza calculado es **4,35 GPa** si cuentan como obstáculos los agregados de al menos 1 nm. Al elevar ese umbral a 2 nm, el incremento baja a **1,71 GPa**. Para calcular el hinchamiento se conservan todos los tamaños.

El modelo da un **hinchamiento volumétrico libre del 0,1037 %**. Una loseta libre de 100 mm se alarga **34,56 µm**. Al bloquear ambas direcciones del plano a temperatura fija, la [tensión media en el plano](data/annual/calculix.csv) es **−195,73 MPa**. Las condiciones de apoyo ideales y la distribución inicial de agregados limitan la interpretación. El cálculo no permite determinar la vida útil de la pieza.

### Transferencia de calor al refrigerante

En **44:58** se aplican 500 W adicionales a la superficie de la loseta. Durante el primer minuto, el modelo transfiere **17,72 kJ** al agua y almacena **12,28 kJ** en los sólidos. Las secciones siguientes muestran el flujo de calor en la pared y el aumento de entalpía del agua a lo largo del canal de 100 mm. [Datos y cálculos termomecánicos][thermo]

## Datos y verificación

[Método de reconstrucción](notes/v1.6.0/Metodos.md) · [Datos de tracción, cálculos de OpenMC y código][tensile] · [Huellas SHA-256](notes/v1.6.0/SHA256SUMS) · [Control de vídeo](notes/v1.6.0/control-completo.json)

Los [cálculos anteriores](notes/v1.4.0/README.md), el [archivo numérico][methods], los [métodos de transporte](notes/METHODS.md), la [bibliografía](notes/SOURCES.md) y las [licencias de geometría](notes/licenses) documentan las simulaciones de base.

<details>
<summary>Comprobar el visor y los archivos publicados</summary>

El visor se abre en el navegador sin instalar programas. Para verificar las cuatro series y ambos idiomas desde el repositorio, utiliza Node.js. La comprobación en Python usa FFprobe y FFmpeg para comparar los archivos de la versión 1.6.0 con las huellas, los subtítulos y los tiempos de cada capítulo.

~~~sh
node research/check_tensile_viewer.js
python3 research/check_v16.py /ruta/a/descargas
~~~

</details>

[viewer]: https://eealanoca.github.io/w7x-neutron-damage/?lang=es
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
