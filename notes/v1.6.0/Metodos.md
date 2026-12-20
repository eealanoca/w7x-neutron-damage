# Tracción del tungsteno bajo irradiación neutrónica

**Versión 1.6.0 · Vídeo a 1920 × 1080, 60 fps · Audio y subtítulos en español e inglés**

En el [visor interactivo](https://eealanoca.github.io/w7x-neutron-damage/?lang=es), pulse **Reproducir** o elija un día en la barra. El visor funciona localmente. La referencia gris corresponde siempre a una probeta sin irradiar a la misma temperatura de ensayo. El selector cambia tanto la temperatura de ensayo como el intervalo de temperaturas de irradiación. El archivo Curvas.html también funciona sin conexión. La descarga CSV corresponde a la curva seleccionada.

## Recorrido

| Película | Capítulo de tracción | Sección |
|---|---|---|
| 37:31 | 00:00 | Probeta 1W59, definiciones de tensión y deformación nominales, máximo y caída de carga |
| 38:14 | 00:43 | Transporte en tungsteno y comparación por fluencia de neutrones rápidos |
| 38:55 | 01:24 | Ensayos a 500 °C y pérdida de ductilidad |
| 39:44,5 | 02:13,5 | Ensayos a 300 °C y punto de comparación del día 365 |
| 40:36 | 03:05 | Probetas irradiadas a 90 °C y ensayadas a 90 o 300 °C |
| 41:16 | 03:45 | Endurecimiento de la loseta D–T calculado a partir de Xolotl |

La película dura 47 min 51 s. El corte de 101 s reúne las dos series centrales. Los MP4 contienen narración masculina sintética, con español predeterminado y una pista alternativa en inglés. Los rótulos de la película se mantienen en inglés. El GIF de 18 s está en español.

## Alcance físico

Las pruebas proceden de [L. M. Garrison y colaboradores, DOE/ER-0313/61, sección 4.4, tabla 1 y figuras 7, 8, 13 y 17](https://fmp.ornl.gov/semiannual-progress-reports/fusion-materials-semiannual-progress-report-61.pdf#page=122). Las figuras presentan ensayos destructivos independientes de monocristales con eje de tracción ⟨110⟩. Las irradiaciones se realizaron en el reactor de fisión HFIR. Se digitalizaron 15 trazas de 14 probetas, con 1W57 presente en dos figuras. La dispersión entre probetas, las temperaturas, la orientación y la composición isotópica influyen en la interpretación. Una trayectoria suave entre ensayos no demuestra una ley cinética.

| Serie | Ensayo | Irradiación | Rango de la comparación |
|---|---|---|---|
| A500 | 500 °C | 800, 690, 700 °C | 0 a 287,67 días |
| A300 | 300 °C | 370, 461, 360, 430 °C | 0 a 368,74 días |
| C90 | 90 °C | 90 °C | 0 a 13,08 días |
| B300 | 300 °C | 90 °C | 0 a 13,08 días |

La fuente D–T es un escenario hipotético sobre una geometría inspirada en el deflector BM1v. [El IPP describe el uso de hidrógeno y deuterio en Wendelstein 7-X](https://www.ipp.mpg.de/16931/einfuehrung). La temperatura media de la loseta calculada anteriormente fue de unos 349,5 K (76,35 °C). Las dos series más próximas en temperatura de irradiación llegan a apenas 13,08 días de fluencia equiparable. La serie anual corresponde a otras temperaturas. Una predicción de rotura de la loseta requeriría caracterizar el mismo material y su microestructura, con espectro, temperatura y estado de carga representativos.

## Reconstrucción de la curva

Se representa tensión nominal σ = F/A₀ y deformación nominal ε = ΔL/L₀. La abscisa está en porcentaje. El informe explica en la [página 105](https://fmp.ornl.gov/semiannual-progress-reports/fusion-materials-semiannual-progress-report-61.pdf#page=125) que se midió el desplazamiento del cabezal. Los autores sustituyeron la región elástica por una línea vertical y desplazaron al origen la parte plástica. El movimiento de la máquina impide recuperar la pendiente elástica original.

1. Se extraen los trazos vectoriales del PDF y se quitan los desplazamientos gráficos de cada probeta. Para abscisas coincidentes por cuantización se conserva la tensión mayor. Antes de normalizar, las diferencias máximas respecto de la tabla fueron de 0,981 MPa y 0,105 puntos porcentuales, redondeadas por exceso. Estos valores miden consistencia de la digitalización, no incertidumbre experimental.
2. Se ajusta el máximo a UTS y el alargamiento a TE de la tabla. Se estima el módulo direccional con las rigideces adiabáticas de [Lowrie y Gonas (1967)](https://doi.org/10.1063/1.1709158) a la temperatura del ensayo. Para elasticidad cúbica, S = C⁻¹ y 1/E₁₁₀ = (S₁₁ + S₁₂)/2 + S₄₄/4. Se supone que la irradiación no modifica E. Se obtienen 406,96, 399,75 y 392,36 GPa a 90, 300 y 500 °C.
3. Se inserta una recta azul desde cero hasta la primera tensión finita σ₀ de la rama digitalizada. El resto se traslada en 100 σ₀/E puntos porcentuales, con ambas magnitudes en las mismas unidades. De ahí la diferencia entre alargamiento publicado y deformación final dibujada. La cruz marca el último punto disponible. La forma de la probeta en pantalla es esquemática. No se fabrican una descarga ni un tramo posterior a la rotura.
4. Se alinean el origen, la unión elástica, el máximo y el final. Cada rama se parametriza por su avance relativo en deformación. Se combinan puntos homólogos linealmente con peso (t−tᵢ)/(tᵢ₊₁−tᵢ). Una rama ausente se reduce a un punto. Los trazos a rayas son guías gráficas. Las pausas indican ensayos y los intervalos de reproducción tienen velocidades distintas. El deslizador HTML es lineal en días.

**Ejemplo de lectura.** A 300 °C, la referencia 1W57 alcanzó 299 MPa con TE de 50,9 %. La probeta 1W49 alcanzó 471 MPa con TE de 35,0 % a unos 68 días. La siguiente, 1W08, rompió a 683 MPa sin alargamiento plástico medible a 368,74 días. El 0,171 % dibujado para esta última corresponde al tramo elástico supuesto. La interpolación a 365 días implica unos 680 MPa y 0,44 % de alargamiento. No hay probetas entre los días 68 y 368,74 para evaluar el error de esa transición. Los datos de estas series tampoco justifican prolongar la trayectoria a dos o tres años.

## Conversión a días de fluencia rápida

Se ejecutaron tres cálculos OpenMC 0.16.0 con ENDF/B-VII.1, 60 lotes de 20 000 partículas cada uno, sobre la geometría previa WDT. Se usó una fuente de 14,1 MeV uniforme sobre 50 × 100 mm, con densidad angular p(μ)=2μ, potencia incidente de 5 kW y 25 cm³ de W. Se promedió la longitud de trayectoria dentro del tungsteno para E ≥ 100 keV. Se comprobó la suma de los dos intervalos contra el flujo de todo el espectro y se reprodujo el resultado previo con la semilla original.

La fluencia diaria es Φ₁ = 86 400 (P/Eₙ) ⟨ℓ⟩/V, en unidades SI. Se obtuvo (7,648 ± 0,004) × 10²² m⁻² por día. La desviación estándar de la media combina los errores de transporte de las tres corridas independientes. Excluye incertidumbres de modelo y material. En 365 días, Φ = 2,791 × 10²⁵ m⁻². Los tiempos se calculan como t = Φ_HFIR/Φ₁, en días de operación continua.

Igualar la fluencia rápida no iguala el espectro, la producción de defectos, la transmutación ni los dpa. En el cálculo previo de la loseta al día 365 se obtuvieron 2,628 NRT-dpa y 0,416 arc-dpa. La tabla del HFIR asigna 0,55 dpa a 1W08 usando la conversión propia de aquel reactor. No se convierten entre sí esos resultados.

## Endurecimiento de la loseta

La serie diaria proveniente de Xolotl se muestra por separado. Con el umbral de 1 nm del modelo de obstáculos dispersos, Δσ = √(Δσᵢ² + Δσᵥ²) da 1 338 MPa al día 7 y 1 360 MPa al día 365. Es un incremento de tensión de fluencia dependiente de los parámetros del modelo. Sumarlo al máximo de los ensayos del HFIR carecería de justificación. El área bajo una curva de tracción, integrada como ∫σ dε en MJ/m³, tampoco es una medida de tenacidad a la fractura K_IC.

## Datos y verificación

El archivo ZIP contiene los CSV de ensayos, coordenadas antes y después de la reconstrucción, historia diaria, resultados originales de OpenMC, fuentes del visor y guion bilingüe. La columna source identifica cada ensayo o una interpolación. En daily.csv las filas intermedias son gráficas. En tile.csv las filas corresponden al modelo de la loseta. El archivo README.md del paquete describe la reproducción. Los informes control-*.json registran el control de tiempos, vídeo, audio y subtítulos.
