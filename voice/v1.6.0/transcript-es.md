# Daño neutrónico y respuesta mecánica del tungsteno

[English](transcript-en.md) · [Guía de la película](../../README.es.md)

## 00:00 · Daño por desplazamiento en tungsteno

La fusión de deuterio y tritio libera un neutrón. Al dispersarse en el tungsteno, el neutrón pone en movimiento a un átomo de la pieza. El máximo es de 31 pares de Frenkel. Al final quedan tres vacancias y tres átomos autointersticiales. La geometría se basa en el deflector vertical de Wendelstein 7-X. El dispositivo funciona sin tritio como combustible. La fuente de neutrones de deuterio y tritio es hipotética.

## 00:36 · Criostato y vasija

El Wendelstein 7-X es un estelarátor del Instituto Max Planck de Física del Plasma, en el nordeste de Alemania. Su radio mayor es de unos cinco metros y medio. Entre la envolvente exterior del criostato y la vasija de plasma se alojan las bobinas superconductoras. El vacío de aislamiento limita el aporte de calor por conducción gaseosa. Los 254 puertos permiten el acceso a la vasija. La reconstrucción sigue las líneas centrales de las bobinas y aproxima la posición de los puertos.

## 01:10 · Bobinas superconductoras

La corriente en cada bobina interactúa con el campo de las demás. Las fuerzas resultantes se transmiten al anillo central de soporte. El sistema magnético presenta cinco períodos de campo. Cada sector de 72 grados contiene diez bobinas no planas y cuatro planas. Las 70 bobinas se distribuyen en siete familias. En la configuración estudiada circula corriente por las cinco familias no planas. Las dos familias planas permanecen sin corriente.

## 01:39 · Campo magnético de vacío

La ley de Biot y Savart permite calcular el campo de vacío a partir del trazado de los conductores. El producto vectorial determina la dirección de la contribución de cada elemento de corriente. Al representar cada bobina mediante 96 segmentos rectos, se obtienen 6720 segmentos en total. En el punto de referencia, el módulo del campo es de 2,492 teslas. Una segunda integración con ocho subdivisiones por segmento modifica el resultado en 0,218 militeslas. Esta diferencia estima la sensibilidad a la cuadratura sobre la misma geometría de filamentos.

## 02:16 · Superficie del plasma

En un corte meridiano, el contorno del plasma cambia de forma con el ángulo toroidal. El factor cinco en la fase de cada armónico de Fourier impone la periodicidad del sistema magnético. Los coeficientes de Fourier de la superficie de referencia delimitan un volumen de 27,78 metros cúbicos. El brillo se concentra en la periferia para representar la emisión visible del plasma de borde. Los colores son ilustrativos. El trazado de líneas de campo integra el vector unitario tangente al campo de vacío. Los filamentos luminosos ilustran la estructura del borde. Su movimiento no procede de una simulación de turbulencia.

## 02:56 · Materiales del divertor y el deflector

En la campaña de referencia, los blancos del divertor de islas son de carbono reforzado con fibras. Las protecciones térmicas emplean grafito y los paneles de pared son de acero inoxidable. El deflector vertical contiguo al divertor limita el paso de partículas neutras. En la primera campaña con refrigeración activa se instalaron cuarenta piezas de tungsteno puro o de aleación pesada en zonas concretas de los deflectores. En el módulo dos se instaló tungsteno puro por las cargas térmicas previstas durante la inyección de haces neutros. El espesor de cinco milímetros es aproximado. Los extremos son de grafito.

## 03:36 · Distancia de vuelo

En el plano de simetría de la geometría de referencia, el origen se sitúa a 5,986 metros del eje vertical. El contorno del plasma y el de la vasija se obtienen por separado. La distancia radial hasta la vasija desnuda es de 479,2 milímetros. Esta longitud fija la escala del vuelo ilustrado. La posición exacta del deflector dentro de la máquina queda fuera de este cálculo local. En la cara de entrada comienza el modelo local del deflector. Incluye tungsteno, grafito flexible, un disipador de aleación de cobre y un tubo de acero inoxidable refrigerado por agua.

## 04:16 · Reacción de fusión D–T

Un núcleo de deuterio y un núcleo de tritio se fusionan. Se forman un núcleo de helio cuatro y un neutrón. Se liberan unos 17,6 MeV. En el centro de masas, los dos productos tienen momentos lineales de igual magnitud y sentidos opuestos. En la aproximación clásica, el producto más ligero recibe más energía cinética. Si se desprecia la energía cinética inicial frente a la liberada, la partícula alfa recibe unos 3,5 MeV. Para el transporte se adopta una energía neutrónica de 14,1 MeV.

## 04:54 · Transporte hasta el tungsteno

La carga eléctrica del neutrón es nula. En ausencia de colisiones, su trayectoria en este modelo es rectilínea. Las marcas de la escala radial están separadas por un centímetro. OpenMC calcula un recorrido en vacío de 479,2 milímetros. A la velocidad relativista correspondiente a 14,1 MeV, el tiempo de vuelo es de 9,33 nanosegundos. A la entrada del tungsteno comienza una historia independiente de Geant4 a incidencia normal. Tras 19,25 picosegundos, el neutrón se dispersa y un núcleo de tungsteno retrocede.

## 05:33 · Probabilidad de primera colisión

En Geant4 se lanzaron doscientos mil neutrones sobre cinco milímetros de tungsteno a incidencia normal. Se registraron 30374 primeras interacciones, el 15,19 por ciento de los casos. En una placa homogénea, la probabilidad de atravesar el espesor sin colisión disminuye exponencialmente. El parámetro que determina la atenuación del haz directo es la sección eficaz macroscópica total. La fracción simulada sin colisión da una sección eficaz macroscópica de 0,329 por centímetro. En 16097 primeras colisiones elásticas se identificó el ion de retroceso.

## 06:12 · Espectro de retrocesos

En una colisión elástica frontal, la transferencia de energía es máxima. Para una razón de masas de 184 entre el núcleo y el neutrón, la estimación clásica es de unos 303 keV. La mediana de la energía de retroceso es de 4,23 keV. Geant4 distingue los isótopos del tungsteno. La distribución llega a unos 311 keV, por encima de la estimación para una sola razón de masas. Se eligió por separado un caso de retroceso cercano a dos keV. Para repetirlo en la placa de cinco milímetros se recuperó el estado del generador de números aleatorios.

## 06:58 · Energía y dirección del átomo primario

En el suceso 67335, el neutrón choca con un núcleo de tungsteno 183. La colisión ocurre a 989 micrómetros de profundidad, en el primer milímetro del metal. El neutrón se desvía 9,16 grados. El átomo primario de retroceso recibe 1997,5 eV y sale a 85,4 grados de la normal. Las componentes transversales de los momentos se compensan. El átomo de tungsteno que recibe el impacto es el átomo primario de retroceso, o PKA. Tras descontar las pérdidas electrónicas, LAMMPS calcula la transferencia de energía a sus vecinos.

## 07:42 · Partición de la energía

El ion de retroceso pierde energía por excitación electrónica y por colisiones con otros núcleos. La partición de Lindhard, en la aproximación de Robinson, permite estimar la energía disponible para desplazamientos. La energía reducida incorpora la escala de apantallamiento de la interacción entre los núcleos. En este caso, tanto el proyectil como los átomos del blanco son de tungsteno. De la energía de retroceso, unos 315 eV se destinan a excitación electrónica. Los 1682 eV restantes constituyen la energía de daño. Con ella se fija la velocidad inicial en 42 kilómetros por segundo. Durante la cascada se omite el frenado electrónico adicional.

## 08:24 · Estructura cristalina del tungsteno

En el tungsteno, la celda cúbica convencional tiene un átomo en el centro y ocho en los vértices. Cada vértice pertenece a ocho celdas. La contribución neta es de dos átomos por celda. La caja periódica tiene 28 celdas por lado y 43904 átomos. Cada arista mide 8,863 nanómetros. Tras equilibrar el cristal a 300 K, se asigna al átomo central la velocidad inicial del retroceso. Se conserva la dirección obtenida con Geant4 y se emplea la masa atómica media del tungsteno natural.

## 09:01 · Fuerzas y paso de integración

En el potencial de átomo embebido, la energía de inserción depende de la densidad electrónica local aportada por los vecinos. El segundo término de la energía representa la interacción entre pares de átomos. La fuerza sobre cada átomo es el gradiente de la energía potencial con signo negativo. Durante la cascada, LAMMPS ajusta el paso de integración para limitar el avance estimado a 2,5 picómetros por paso. Un termostato de Langevin actúa sobre el grupo inicial de átomos de la periferia. El núcleo intercambia energía con esos átomos a través de las fuerzas interatómicas.

## 09:39 · Fase balística de la cascada

El círculo sigue al átomo primario de retroceso. Al cambiar de dirección, este átomo transfiere energía cinética a sus vecinos. Algunos átomos de retroceso secundarios adquieren suficiente energía para desplazar a otros. La cascada se extiende mientras se frena el átomo primario. En una secuencia de reemplazos, cada átomo ocupa el sitio que acaba de abandonar el siguiente. Los sitios intermedios conservan su ocupación, aunque los átomos que los ocupan hayan cambiado.

## 10:13 · Celdas de Wigner y Seitz

La celda de Wigner y Seitz contiene los puntos más próximos a un sitio de la red. La línea discontinua representa la frontera entre dos celdas en esta proyección. Unos cuatro femtosegundos después del impulso, el átomo de color ámbar entra en una celda ya ocupada. La celda que deja vacía identifica una vacancia. Dos átomos de tungsteno comparten ahora una celda. Contamos un átomo autointersticial, cuya sigla en inglés es SIA. Una vacancia y un autointersticial forman un par de Frenkel.

## 10:52 · Evolución de los pares de Frenkel

Los círculos señalan vacancias y los rombos, celdas con autointersticiales. Tres átomos en una celda cuentan como dos autointersticiales. La curva abarca los 43904 sitios. El máximo registrado es de 31 pares de Frenkel a los 185 femtosegundos. En la fase balística, un átomo puede cruzar varias veces la frontera entre celdas. Durante el enfriamiento quedan tres pares. La disminución de 28 pares es un balance neto. Mientras unos defectos se recombinan, pueden formarse otros.

## 11:30 · Recombinación local

En otra zona de la misma cascada, la celda A contiene dos átomos de tungsteno y la celda B está vacía. Hay un autointersticial y una vacancia. El átomo 33014 ocupa la vacancia. Queda un átomo en cada celda. Se ha producido una recombinación local. Al guardar cada cuatro pasos, el cruce quedaba acotado a 3,343 femtosegundos. Al registrar cada paso de integración de LAMMPS, el intervalo se reduce a 0,836 femtosegundos.

## 12:07 · Defectos residuales a los 10,392 ps

A los 10,392 picosegundos hay tres vacancias y tres autointersticiales. El número residual de pares de Frenkel equivale al 9,7 por ciento del máximo registrado. En una simulación de control a la misma temperatura, sin retroceso inicial, el recuento final es cero. Para estimar la dispersión entre cascadas se requieren otras orientaciones y condiciones térmicas iniciales. A tiempos mayores, los defectos pueden migrar, agruparse o alcanzar sumideros como dislocaciones y límites de grano. La población residual calculada aquí es una condición inicial para esos procesos.

## 12:46 · Función de desplazamiento NRT

El modelo de Norgett, Robinson y Torrens, o NRT, predice el número de desplazamientos a partir de la energía de daño. La energía umbral de desplazamiento depende de la dirección del retroceso. La función NRT aproxima la dependencia direccional mediante un umbral efectivo. Por debajo del umbral asigna cero desplazamientos. A continuación asigna uno, hasta alcanzar el inicio de la rama lineal. En el ajuste de Nordlund para tungsteno se adopta un umbral de 70 eV. La rama lineal comienza en 175 eV. El cociente entre la energía de daño y ese valor da 9,61 desplazamientos.

## 13:32 · Recombinación atérmica y arc-dpa

Durante el enfriamiento inicial de la cascada se recombinan vacancias y autointersticiales. El modelo arc-dpa corrige la predicción de NRT por esta recombinación atérmica. En la rama lineal, el número de desplazamientos NRT se multiplica por una eficiencia. Para el tungsteno, el exponente es menos 0,56 y la eficiencia tiende a 0,12 al aumentar la energía. Para este retroceso, el modelo corregido predice una media de 3,54 pares de Frenkel. La trayectoria de LAMMPS termina con tres. Para contrastar esa media hace falta un conjunto de cascadas.

## 14:12 · Promedios sobre retrocesos

El promedio sobre el espectro requiere aplicar la partición de energía a cada uno de los 16097 retrocesos. Para cada energía de daño se evalúan ambas funciones con el mismo umbral de 70 eV. Por cada retroceso seleccionado, NRT predice en promedio 93,50 desplazamientos y arc-dpa, 15,93. Evaluar este último modelo a la energía de daño media da 17,70. La respuesta corregida es no lineal. Invertir el orden de las operaciones sobrestima la media en un 11,1 por ciento. Esta muestra solo incluye primeras colisiones elásticas a incidencia normal.

## 14:55 · Cola de alta energía

Se muestran tres curvas acumuladas. Una cuenta los sucesos. Las otras dos ponderan cada retroceso por los desplazamientos que predicen los modelos NRT y arc-dpa. Los retrocesos con energías superiores a 100 keV representan el 6,52 por ciento de la muestra. Esos mismos sucesos aportan el 48,06 por ciento de los desplazamientos NRT. Con la corrección por recombinación atérmica, su contribución se reduce al 40,14 por ciento. El peso de estos sucesos explica la sensibilidad de la media al muestreo de la región de alta energía.

## 15:35 · Solapamiento de cuatro cascadas

Cada cascada parte de la configuración anterior. Se aplican cuatro impulsos en la misma región de la caja. Esta secuencia fuerza el solapamiento de las zonas dañadas. Después del primer impulso quedan tres pares de Frenkel. Después del segundo quedan cinco y tras el tercero se cuentan diez. La cuarta cascada alcanza un máximo de 37 pares y termina de nuevo con diez. La igualdad de los dos últimos recuentos es compatible con la creación y la aniquilación simultáneas de defectos. El solapamiento se impuso para estudiar esa interacción. Los intervalos entre impulsos son artificiales.

## 16:13 · Relajación de la celda

Para estimar el cambio de volumen, se minimiza la energía de cada configuración a presión externa nula. El volumen de referencia corresponde a un cristal sin irradiar, relajado mediante el mismo procedimiento. Después del cuarto impulso, el incremento relativo de volumen es de 229,5 partes por millón. Esta magnitud expresa la diferencia entre dos configuraciones microscópicas minimizadas. El hinchamiento macroscópico depende, entre otros factores, de la nucleación y el crecimiento de cavidades. Para predecirlo hacen falta la temperatura de operación, la retención de gases y la evolución de los defectos durante la exposición.

## 16:53 · Corriente neutrónica incidente

La comparación de materiales requiere especificar la exposición. Como referencia de ingeniería se adopta una carga neutrónica incidente de un megavatio por metro cuadrado. Es una condición impuesta al modelo y ajena al régimen de operación del Wendelstein 7-X. La potencia por unidad de área dividida entre la energía del neutrón da una densidad de corriente de 4,43 por diez elevado a trece neutrones por centímetro cuadrado y segundo. Al integrar esa densidad de corriente durante 365 días se obtienen 1,396 por diez elevado a veintiuno neutrones incidentes por centímetro cuadrado. Se cuentan las entradas por la superficie frontal.

## 17:37 · Energía de daño de MT 444

Para cada tramo de trayectoria, OpenMC multiplica la longitud recorrida por el peso del neutrón y por la sección eficaz macroscópica de producción de energía de daño. La respuesta MT 444 de la biblioteca ya incluye la partición entre pérdidas electrónicas y energía de daño. Una segunda aplicación de la partición de Lindhard descontaría dos veces las pérdidas electrónicas. En la sección del deflector se simularon un millón doscientas mil historias de neutrones con incidencia angular. La energía de daño media en el tungsteno es de 5297 eV por neutrón incidente, incluidas las historias sin colisión.

## 18:19 · Dosis NRT a partir de MT 444

La densidad atómica del tungsteno se obtiene multiplicando su densidad másica por la constante de Avogadro y dividiendo por la masa molar. El producto de la densidad atómica por el espesor da el número de átomos por unidad de área. Para convertir la energía de daño integrada en dosis de desplazamiento NRT se usa un umbral de 90 eV. En la comparación anterior de retrocesos individuales se usaron 70 eV tanto en NRT como en arc-dpa. En el año de referencia la dosis media es de 1,040 desplazamientos por átomo, abreviado dpa. Un mismo átomo puede desplazarse varias veces y las vacancias pueden recombinarse con los autointersticiales.

## 19:04 · Ángulo de incidencia

A igual densidad de corriente neutrónica incidente, la dosis NRT media para incidencia normal es de 0,659 desplazamientos por átomo. Para una intensidad isotrópica en el hemisferio incidente, la probabilidad de cruce incluye la proyección sobre la normal. La densidad de probabilidad del coseno del ángulo polar es dos veces ese coseno. En una lámina infinita sin colisiones, la longitud media de trayectoria sería el doble del espesor. En la probeta finita, la razón de dosis es de 1,58. Influyen las fugas laterales, la dispersión y el retorno desde otras capas.

## 19:43 · Distribución espacial de la dosis

Se divide el espesor en veinte intervalos de un cuarto de milímetro. La dosis NRT media baja de 1,28 a 0,86 desplazamientos por átomo entre el primero y el último. Cada franja se subdivide en 24 columnas. La proyección integra los diez centímetros de longitud del tubo. La probabilidad de fuga lateral aumenta cerca de los bordes de la pieza. La suma de las energías de daño en las 480 celdas coincide con el resultado integral. Puesto que todas las celdas contienen el mismo número de átomos, la media aritmética de las dosis locales reproduce la dosis global.

## 20:22 · Espesor del tungsteno

El espesor de cinco milímetros es aproximado. Repetimos el cálculo con cuatro y seis milímetros para medir la sensibilidad del resultado a esa elección. Entre cuatro y seis milímetros la energía de daño aumenta de 4,37 a 6,17 keV por neutrón. En ese mismo intervalo, el número de átomos aumenta en un cincuenta por ciento. La dosis media disminuye de 1,073 a 1,009 desplazamientos por átomo. La selección de un espesor para servicio exigiría estudiar también los esfuerzos térmicos y el desgaste de la superficie.

## 21:00 · Sección del deflector

La vista en despiece representa una fila del deflector vertical con cuatro piezas metálicas centrales y dos de grafito en los extremos. El cálculo de transporte se restringe a una sección con una sola pieza. El modelo incluye cinco milímetros de tungsteno, una interfaz de grafito flexible, un disipador de cobre con cromo y circonio, y un tubo de acero inoxidable con agua. El tubo tiene doce milímetros de diámetro exterior. El diseño publicado de los deflectores de grafito sirve de referencia para el disipador y el tubo. La interfaz de un milímetro bajo el tungsteno, el ancho de la sección y el encaje del tubo son hipótesis geométricas.

## 21:41 · Calentamiento nuclear

La respuesta de calentamiento local estima la energía depositada en cada material. En esta aproximación se atribuye la energía de los fotones secundarios al lugar de emisión. El producto de la energía depositada por neutrón y la densidad de corriente da la potencia por área frontal. La potencia volumétrica se obtiene al dividir la potencia total entre el volumen. La suma del calentamiento local equivale a 91,1 kilovatios por metro cuadrado de área frontal. Este resultado depende del volumen de cada material y de la aproximación de depósito local de los fotones.

## 22:19 · Producción de protones y partículas alfa

La pieza de tungsteno del deflector recibe partículas y radiación del plasma. El cálculo que se presenta a continuación aísla el calentamiento de origen nuclear para la fuente hipotética de deuterio y tritio. Los cinco milímetros de tungsteno absorben 37,53 kilovatios por metro cuadrado. Al dividir esta potencia superficial por el espesor se obtienen 7,51 megavatios por metro cúbico. En un año, por cada millón de átomos de tungsteno se producen 5,72 protones y 1,93 partículas alfa. El transporte y el atrapamiento de los gases determinan la fracción retenida.

## 23:00 · Disipador de CuCrZr

El disipador de once milímetros está fabricado con una aleación de cobre, cromo y circonio. El cobre facilita la conducción térmica hasta el tubo. El cromo y el circonio contribuyen al endurecimiento por precipitación. La energía de daño en este volumen alcanza 22,38 keV por neutrón incidente. El calentamiento local equivale a 43,70 kilovatios por metro cuadrado de superficie frontal. Esta aleación contiene tres elementos con distintas respuestas al desplazamiento. Para convertir la energía de daño en una dosis de la aleación se requiere un criterio explícito para los umbrales de cada especie.

## 23:41 · Canal de refrigeración

El tubo de acero inoxidable tiene una pared de un milímetro y diez milímetros de diámetro interior. El canal de agua sigue el eje del tubo. En el agua, la dispersión elástica representa el 91,39 por ciento de las interacciones. La similitud entre las masas del protón y del neutrón favorece la transferencia de energía durante la moderación. El calentamiento equivale a 3,18 kilovatios por metro cuadrado en el acero y a 5,04 en el agua. Ambas potencias se refieren al área frontal del modelo. La temperatura de salida requiere además el caudal y las condiciones de entrada.

## 24:23 · Comparación con grafito

La configuración convencional del deflector emplea baldosas de grafito de grano fino. Para comparar ambas superficies se sustituye el tungsteno por ocho milímetros de grafito, dentro del intervalo publicado de seis a diez milímetros. La interfaz y el sistema de refrigeración se mantienen. A igual densidad de corriente neutrónica incidente, el calentamiento por área frontal disminuye de 91,1 a 79,1 kilovatios por metro cuadrado. Los espesores y las densidades atómicas difieren entre ambas piezas. El resultado caracteriza dos configuraciones del deflector. Para aislar la dependencia con la composición habría que controlar también la geometría.

## 25:06 · Dependencia con la energía de la fuente

En una de las ramas de la fusión de dos núcleos de deuterio se producen un núcleo de helio tres y un neutrón de unos 2,45 MeV. Es la segunda energía de referencia. Con igual número de neutrones incidentes por área, la energía de daño en tungsteno baja de 5,30 a 2,76 keV por neutrón. La dosis NRT pasa de 1,040 a 0,541 desplazamientos por átomo. A igual densidad de corriente, la menor energía del neutrón reduce la potencia incidente. Para estimar una exposición real se necesita la producción y la distribución espacial de los neutrones.

## 25:49 · Espectro neutrónico y energía de daño

El espectro se ha dividido en ochenta grupos de energía. Los dos grupos superiores abarcan desde 13,07 hasta 20 MeV e incluyen la energía de emisión de la fuente de deuterio y tritio. En tungsteno, estos dos grupos representan el 77,5 por ciento del flujo escalar y el 90 por ciento de la energía de daño. En el disipador, las fracciones respectivas son del 71,5 y del 89,6 por ciento. La diferencia entre ambas fracciones refleja la dependencia energética de la sección eficaz de daño. El cálculo de desplazamientos requiere ponderar el espectro neutrónico con la respuesta específica de cada material.

## 26:32 · Error estadístico y contacto térmico

Cada cálculo de OpenMC consta de sesenta lotes de veinte mil historias. El error estándar en tungsteno es de unas siete diezmilésimas de desplazamiento por átomo. Una repetición independiente, con una semilla distinta, difiere del cálculo principal en 1,13 errores estándar combinados. Ese contraste mide la repetibilidad estadística del cálculo. Al reducir la interfaz de grafito flexible de un milímetro a diez micrómetros, la dosis pasa de 1,040 a 1,043 desplazamientos por átomo. Esta variación ilustra la sensibilidad a una hipótesis del modelo de contacto.

## 27:11 · Comparación anual de NRT y arc-dpa

El cálculo de desplazamientos requiere la fluencia escalar en el tungsteno. Se suman todos los recorridos, incluidos los oblicuos y los de neutrones secundarios. El resultado casi duplica el número de neutrones incidentes por unidad de área. La estimación anterior de 1,040 desplazamientos por átomo procede de una conversión lineal de la energía de daño calculada con OpenMC. Al reducir el umbral de desplazamiento de 90 a 70 eV, obtenemos 1,337. Solo ha cambiado el denominador. Para comparar ambos modelos usamos dos secciones eficaces de desplazamiento de la misma evaluación de tungsteno de JEFF 3,3. A la energía de la fuente, la respuesta NRT vale 1134 barns. La conversión lineal al mismo umbral da 554 barns. La diferencia ya existe antes de corregir por recombinación. OpenMC pondera cada tramo por su longitud y por la sección eficaz a la energía del neutrón. Sumamos las contribuciones y promediamos sobre las historias de la fuente. Multiplicamos por el número de neutrones incidentes por unidad de área y dividimos por el espesor. Las secciones eficaces ya incorporan la distribución de energías de retroceso. Al cabo de un año, el modelo NRT predice 2,628 desplazamientos por átomo. Con la corrección por recombinación atérmica obtenemos 0,416. Ambas estimaciones usan las mismas trayectorias de neutrones. El cociente es aproximadamente 0,158. La corrección reduce la dosis de desplazamiento calculada en un 84,18 por ciento. La dosis varía con la profundidad. Dividimos el tungsteno en veinte capas de igual volumen. En el primer cuarto de milímetro, la dosis corregida es de 0,516 desplazamientos por átomo. En la última capa baja a 0,342. Al promediar las veinte capas recuperamos el valor de la placa completa. También registramos por separado el espectro de neutrones. Un intervalo de apenas un electronvoltio alrededor de la energía de la fuente aporta el 82 por ciento de la dosis corregida. La integración por intervalos reproduce ambos resultados con una diferencia inferior a una parte por millón. Esta prueba numérica usa las mismas historias. Para una comprobación independiente, cambiamos la semilla aleatoria y duplicamos el número de historias hasta llegar a 2,4 millones. En ambos modelos, la diferencia respecto de la referencia es inferior a una décima del error estándar combinado. Las barras solo representan el error estadístico del muestreo. Persiste la incertidumbre de los datos nucleares. Las dos estimaciones fluctúan juntas porque comparten las mismas trayectorias. Para determinar la incertidumbre del cociente también acumulamos la suma de ambas respuestas. Su varianza permite calcular la covarianza. La precisión obtenida se refiere a la comparación dentro de esta evaluación de datos nucleares.

## 30:21 · Depósito de energía en el deflector

En un año, la dosis corregida alcanza 0,416 desplazamientos por átomo. ¿Cuántos de esos defectos siguen presentes al terminar la irradiación? La velocidad de migración depende de la temperatura del metal. En la loseta del deflector, el tungsteno absorbe cerca de 188 vatios de origen nuclear. El calor atraviesa la lámina de grafito y el disipador de cobre aleado hasta llegar al tubo refrigerado por agua.

## 30:47,5 · Gradiente térmico

El corte muestra la solución estacionaria de la ecuación de conducción. Para aislar el calentamiento nuclear, se fija la temperatura del agua en 300 kelvin y se excluye el flujo de calor del plasma. El tungsteno alcanza una temperatura media de 349,5 kelvin. Entre las dos caras de la loseta, la diferencia media es de apenas 0,54 kelvin. Con la temperatura de la cara posterior como condición de contorno, un cálculo unidimensional reproduce ese gradiente.

## 31:18 · Migración y recombinación

Tras los cuatro impulsos de retroceso, la celda de dinámica molecular conservaba diez pares de Frenkel. A partir de esas posiciones, el método de Monte Carlo cinético resuelve la migración mediante saltos discretos. Los círculos vacíos señalan las vacancias. Al recombinarse con un autointersticial, desaparecen ambos defectos. En esta trayectoria se pierden cuatro pares en unos 192 picosegundos. De los seis intersticiales restantes, tres forman parte de agregados.

## 31:49,5 · Supervivencia en 128 trayectorias

Incluso con idénticas posiciones iniciales, la secuencia de saltos varía entre réplicas. Cada fila reúne 64 simulaciones de una misma configuración. A los diez nanosegundos, de los tres pares que dejó la primera cascada quedan, en promedio, 1,83. En la celda sometida a cuatro impulsos, la media es de 5,72 pares de los diez iniciales. Ambos ensayos describen la evolución temprana de celdas concretas. La exposición anual exige incorporar nuevas cascadas.

## 32:23 · Producción de pares por capa

Cada lámina representa un cuarto de milímetro de tungsteno. La dosis corregida de cada capa, multiplicada por la densidad atómica y dividida por el tiempo de exposición, da la tasa de producción de pares equivalentes. En la cara expuesta, esa tasa supera en un 51 por ciento a la de la última capa. La dosis ya incorpora la recombinación atérmica de la cascada primaria. Aplicar además la fracción de supervivencia de las dos celdas introduciría un sesgo en la fuente.

## 32:51 · Balance de defectos durante un año

La producción acumulada crece a ritmo constante. La concentración de vacancias, en cambio, apenas varía después de la segunda semana. En el modelo, la recombinación elimina cerca de la mitad de los pares producidos. Una cascada posterior puede atravesar una región ya dañada y reorganizar su estructura. Ese solapamiento se aproxima mediante una tasa de renovación del volumen, común a todos los tamaños de agregado. Con esta hipótesis, al cabo de un año permanece alrededor del 0,29 por ciento de la producción acumulada.

## 33:22 · Convergencia de la red cinética

Una concentración estable también puede ser consecuencia de un límite numérico. En el cálculo inicial, casi todos los intersticiales se acumulaban en los agregados de mayor tamaño permitido. La formulación revisada incluye agregados en la fuente y tiene en cuenta el solapamiento de cascadas. Al ampliar el límite de 256 a 768 intersticiales, la fracción que alcanza el borde de la red cae más de siete órdenes de magnitud. El incremento de tensión de flujo apenas cambia. Queda por determinar qué agregados obstaculizan la deformación plástica.

## 33:57 · Curvatura de dislocaciones

La línea clara representa una dislocación en su plano de deslizamiento. Bajo una tensión cortante, los segmentos libres avanzan mientras los obstáculos retienen puntos de la línea. Cuanto menor es la separación entre obstáculos, mayor es la tensión necesaria para que la dislocación los supere. Para una sola familia de obstáculos, el modelo de barreras dispersas relaciona ese incremento de tensión con la densidad y el diámetro medio. A diámetro y resistencia constantes, cuadruplicar la densidad duplica el endurecimiento calculado.

## 34:28,5 · Indentación Vickers

En el ensayo Vickers se presiona una pirámide de diamante contra la superficie del metal. Al retirar la carga se miden las dos diagonales de la huella residual. A igual fuerza, la dureza es inversamente proporcional al cuadrado de la diagonal media. En una muestra de tungsteno irradiada en un reactor de fisión a 90 grados Celsius, la dureza pasó de 3,69 a 4,30 gigapascales. Eso equivale a una reducción de algo más del siete por ciento en la diagonal.

## 34:58,5 · Lazos observados en la muestra 1W25

En esa misma muestra, la microscopía electrónica reveló lazos de dislocación de 3,08 nanómetros de diámetro medio. Con el diámetro y la densidad medidos se calcula la contribución de los lazos a la tensión de flujo. Al multiplicarla por el factor empírico de 3,2 se obtiene un aumento de dureza de 0,64 gigapascales. El incremento total medido fue de 0,61 gigapascales. La proximidad de ambas cifras es orientativa. El ensayo incluye otros defectos y corresponde a un espectro de fisión.

## 35:34 · Umbral de tamaño y endurecimiento

Para la loseta, los diámetros proceden de la distribución de agregados calculada al término del año. Los intersticiales agrupados se representan como lazos y las vacancias agrupadas, como cavidades esféricas. Si actúan como barreras a partir de un nanómetro, el aumento de dureza es de 4,35 gigapascales. Al elevar el umbral a dos nanómetros, la estimación baja a 1,71 gigapascales. La diferencia se debe al peso de los agregados más pequeños en el cálculo de la resistencia al deslizamiento.

## 36:07,5 · Tensión axial con dimensiones laterales fijas

¿Cambia también la rigidez del cristal? Para medirla, volvemos a la misma celda de tungsteno, antes del primer retroceso y después de cuatro cascadas. Alargamos la celda en una sola dirección, mantenemos fijas las dimensiones laterales y relajamos las posiciones atómicas en cada paso. Las curvas casi coinciden. La gráfica inferior amplía la diferencia entre los incrementos de tensión. Con esta restricción, la pendiente inicial mide la constante elástica longitudinal. Su valor baja de quinientos veintidós a quinientos veintiún gigapascales. Esta pequeña diferencia corresponde a una configuración atómica concreta. El ensayo se limita al régimen elástico.

## 36:50 · Endurecimiento durante la irradiación continua

La rigidez describe una deformación reversible. El endurecimiento depende de la resistencia al movimiento de las dislocaciones. Para seguir esa resistencia durante el año, calculamos cada día la contribución de los agregados presentes en las veinte capas de tungsteno. Con un umbral de un nanómetro, el incremento de la tensión de fluencia alcanza mil trescientos treinta y ocho megapascales en la primera semana. Al final del año, el incremento es de mil trescientos sesenta megapascales. La dureza estimada aumenta en cuatro coma treinta y cinco gigapascales. Son incrementos respecto al material inicial. Para establecer la tensión de rotura harían falta ensayos de tracción.

## 37:31 · Tracción uniaxial de un monocristal de tungsteno

Para estudiar la rotura hace falta un ensayo de tracción. Aquí seguimos una probeta de tungsteno sin irradiar, ensayada a quinientos grados Celsius. En el eje horizontal se representa el alargamiento dividido por la longitud inicial. En el vertical, la fuerza dividida por el área inicial. En el informe de Oak Ridge se retiró el tramo elástico por la deformación de la máquina. Lo reconstruimos con las constantes elásticas del cristal. A medida que la probeta se alarga, la tensión nominal alcanza un máximo de ciento sesenta y siete megapascales. La carga disminuye después del máximo. Al terminar el ensayo, el alargamiento registrado es del cincuenta y tres coma cuatro por ciento.

## 38:14 · Fluencia de neutrones rápidos y tiempo de exposición

Cada curva corresponde a una probeta distinta. Para ordenarlas en el tiempo necesitamos una medida común de la exposición. El laboratorio publicó la fluencia de neutrones con energía superior a cien kiloelectronvoltios. Calculamos esa misma magnitud en el tungsteno con Open MC. Dividimos la fluencia de cada ensayo por el flujo medio de neutrones rápidos del escenario de deuterio y tritio. El resultado indica cuántos días tardaría la loseta en acumular esa fluencia. En ambos espectros, un mismo recuento de neutrones puede producir cantidades muy distintas de defectos. Los puntos de la escala corresponden a ensayos. Entre ellos, la curva discontinua es una interpolación gráfica.

## 38:55 · Pérdida de ductilidad a 500 °C

La curva gris permanece fija. Es la referencia sin irradiar. Seguimos la evolución de la curva de color con la misma escala de tensión y deformación. En la primera probeta irradiada, la resistencia máxima sube a doscientos treinta y ocho megapascales. El alargamiento baja al veinte coma seis por ciento. En el siguiente ensayo se alcanzan quinientos treinta megapascales. Ahora la probeta se rompe con un alargamiento del once coma nueve por ciento. La última probeta recibió una fluencia que la fuente simulada acumularía en unos doscientos ochenta y ocho días. La ampliación muestra el extremo de la curva. La resistencia alcanza mil doscientos catorce megapascales y el alargamiento queda reducido al cero coma cinco por ciento. El aumento de resistencia viene acompañado de una pérdida muy acusada de ductilidad.

## 39:44,5 · Ensayos a 300 °C y comparación a un año de fluencia rápida

En esta segunda serie, todas las probetas se ensayaron a trescientos grados Celsius. La temperatura durante la irradiación varió entre probetas. En las primeras exposiciones, el alargamiento baja del cincuenta coma nueve al dieciocho coma siete por ciento. Después vuelve a aumentar. En el punto correspondiente a unos sesenta y ocho días, la probeta admite un alargamiento del treinta y cinco por ciento. Desde aquí hasta el último ensayo hay un intervalo de casi trescientos días sin datos intermedios. La línea discontinua muestra una de las trayectorias posibles. Al día trescientos sesenta y cinco todavía estamos interpolando. La fluencia del último ensayo se alcanza casi cuatro días más tarde. En ese ensayo la fractura fue frágil, a seiscientos ochenta y tres megapascales. La probeta se rompió antes de que pudiera medirse una deformación plástica apreciable.

## 40:36 · Efecto de la temperatura de ensayo tras irradiar a 90 °C

Las probetas irradiadas a noventa grados Celsius son las más próximas a la temperatura media de la loseta simulada, unos setenta y seis grados Celsius. A la izquierda se ensaya el tungsteno a noventa grados. A la derecha, a trescientos. Las escalas horizontales son distintas. En los dos paneles se comparan probetas de igual orientación y con la misma fluencia de neutrones rápidos. En el último par de ensayos, el alargamiento registrado es del cero coma tres por ciento a noventa grados y del cuarenta y tres coma dos por ciento a trescientos grados. La diferencia muestra por qué la temperatura de ensayo debe acompañar siempre a la curva de tracción.

## 41:16 · Endurecimiento por barreras dispersas en la loseta

Volvamos a la loseta. El modelo cinético permite calcular el incremento de la tensión de fluencia a partir de los obstáculos al movimiento de las dislocaciones. En el caso de referencia, la mayor parte del endurecimiento calculado se desarrolla durante la primera semana. Con un diámetro mínimo de un nanómetro, el incremento al cabo de un año es de mil trescientos sesenta megapascales. La tensión de rotura depende también de la microestructura, de las grietas y de los productos de transmutación. Las curvas del reactor de fisión ilustran la respuesta de sus propias probetas. Para predecir la rotura de la loseta habría que caracterizar tungsteno de la misma fabricación, bajo condiciones de irradiación y de carga comparables.

## 41:59,5 · Volúmenes de relajación

El cambio de volumen se calcula con la población completa de defectos, incluidos los que apenas frenan las dislocaciones. En el tungsteno, la contracción de la red alrededor de una vacancia equivale a 0,36 veces el volumen de un átomo. Un autointersticial produce una expansión de 1,38 volúmenes atómicos. Al ponderar los volúmenes de relajación por la concentración de cada especie, la contribución positiva de los intersticiales supera la contracción debida a las vacancias. El resultado neto es un hinchamiento libre del 0,104 por ciento.

## 42:35 · Hinchamiento y restricción mecánica

En una loseta libre de cien milímetros de longitud, el hinchamiento calculado produce un alargamiento de 34,6 micrómetros. La malla muestra el desplazamiento de los nodos amplificado cuatrocientas veces. Al impedir la expansión en las dos direcciones del plano, la tensión media de compresión alcanza 196 megapascales. Esta tensión corresponde exclusivamente al hinchamiento por irradiación a temperatura fija. Para determinar la carga sobre los apoyos reales hacen falta la rigidez de las uniones y la precarga del montaje.

## 43:08 · Expansión libre y tensión bajo restricción

La misma evolución de los defectos permite seguir el cambio de dimensiones de la loseta. Al tercer día, una longitud inicial de cien milímetros se ha extendido casi veintisiete micrómetros, si los apoyos permiten el movimiento. Si se bloquean ambas direcciones del plano, el hinchamiento induce compresión. La tensión media alcanza casi ciento ochenta y nueve megapascales en valor absoluto al séptimo día. La dosis sigue creciendo. En el modelo cinético, la producción y la pérdida de defectos llegan casi a compensarse durante las primeras semanas. La rapidez con que se alcanza ese equilibrio depende de los sumideros y de las tasas de recombinación adoptadas.

## 43:48 · Carga equibiaxial de la loseta

Para aislar el efecto del hinchamiento, imponemos la misma deformación en las dos direcciones del plano. Las caras perpendiculares al espesor quedan libres de carga. El eje horizontal mide la deformación total respecto a las dimensiones iniciales. Cada recta corresponde a un tiempo de irradiación. Las pendientes son iguales porque el módulo elástico y el coeficiente de Poisson se mantienen constantes. Al cabo de un año, la tensión se anula con una expansión de unas trescientas cuarenta y seis millonésimas en cada dirección. En el otro extremo, a deformación nula, recuperamos la compresión de la loseta inmovilizada.

## 44:25,5 · Efecto del calor superficial

La temperatura del tungsteno depende también del calor que recibe del plasma. Como prueba de sensibilidad, se añaden cien kilovatios por metro cuadrado a la cara expuesta, manteniendo la misma fuente de neutrones. La temperatura media pasa de 349,5 a 420,8 kelvin. Al integrar de nuevo las ecuaciones cinéticas durante un año, el hinchamiento disminuye del 0,104 al 0,095 por ciento. La magnitud de este cambio depende de las movilidades adoptadas para los defectos.

## 44:58 · Energía almacenada tras un aumento de la potencia superficial

El campo de temperatura que acabamos de ver corresponde al régimen estacionario. ¿Cuánto tarda el agua en recibir ese aporte adicional? En el instante inicial, la potencia sobre la cara de tungsteno aumenta en quinientos vatios. El calentamiento por neutrones se mantiene constante. El tungsteno se calienta primero. Las otras tres curvas siguen la temperatura media del grafito, del disipador de cobre y de la pared de acero. La gráfica inferior separa la potencia que se acumula como energía interna de la que atraviesa la pared hacia el agua. Al cabo de unos veinte segundos, ambas contribuciones son comparables. Al minuto, el agua recibe cerca del noventa por ciento de la potencia adicional. Estos tiempos dependen de los calores específicos adoptados y de la resistencia térmica del contacto.

## 45:45 · Flujo de calor en la interfaz entre el acero y el agua

Una vez estabilizadas las temperaturas, examinamos cómo se reparte el flujo de calor en el tubo. El ángulo se mide desde el punto del tubo más próximo al tungsteno. En cada punto de la pared interior, el flujo de calor se obtiene multiplicando el coeficiente de convección por la diferencia de temperatura entre el acero y el agua. En el caso de referencia, cerca del ochenta y seis por ciento del calor atraviesa la mitad superior del tubo. Al integrar sobre toda la superficie interior del tramo, obtenemos cuatrocientos treinta vatios. Con el aporte adicional del plasma, la potencia transferida al agua a través de la pared aumenta a novecientos treinta vatios.

## 46:25 · Entalpía del refrigerante en un canal de 100 mm

Los neutrones depositan otros veinticinco vatios directamente en el agua. Esta contribución se suma una sola vez al calor que atraviesa el acero. Para estimar el calentamiento del agua, adoptamos los valores de diseño publicados para los deflectores. La velocidad es de seis metros por segundo y la presión, de dos coma cinco megapascales. En un tubo de diez milímetros de diámetro interior, el caudal másico es de cero coma cuarenta y siete kilogramos por segundo. A lo largo de estos diez centímetros, la temperatura media del agua aumenta unas veintitrés centésimas de kelvin. Con la carga adicional, aumenta unas cuarenta y nueve centésimas. El balance se limita a este tramo del circuito. El modelo termina en el refrigerante y carece de manto reproductor para calcular la producción de tritio.

## 47:14 · Incertidumbre de la distribución inicial

A la temperatura de referencia, la distribución inicial de tamaños tiene un efecto aún mayor. Las tres curvas corresponden a la misma dosis. Difieren en la forma de repartir los defectos de cada cascada entre defectos aislados y agregados. El hinchamiento anual varía del 0,057 al 0,104 por ciento. Para distinguir entre esas hipótesis se necesitan medidas de dureza y de cambio de volumen, junto con recuentos de lazos y cavidades en tungsteno de la misma fabricación. La exposición de deuterio y tritio es hipotética. Con los datos disponibles, la vida útil de la loseta sigue sin determinarse.
