# Después de los 21 — Entrega 06
Sofía Carvajal y Vicente Labbé · COM-208

Tres crónicas y un seguimiento provisional de 285 identidades en siete generaciones exploran la continuidad y las discontinuidades en los registros después de los 21 años. La hipótesis inicial de menor participación se matizó al observar que los 50 casos completos originales aumentan su minutaje, mientras que 164 de 285 no tienen registro vinculado a los 24. De 161 ausentes a los 23, 19 reaparecen a los 24. No se establece causalidad ni retiro.

## Versión vigente
- Webstory: `../docs/index.html`
- Bases y procesamiento: `visualizaciones/base_datos/ampliacion_cohortes`, `visualizaciones/base_datos/cohortes_reconstruidas`, `visualizaciones/base_datos/hallazgos_recalculados`.
- Visualizaciones y explorador: carpetas correspondientes.
- Crónicas y conclusión: `diseno-historia/recursos/cronicas_y_conclusion.md`.

Los archivos anteriores de 199 identidades y 331 filas históricas se conservan como versiones de trabajo, no como resultados vigentes. Pendiente: validar identidades, cobertura, elegibilidad, fuentes periodísticas y créditos fotográficos; comprobar navegador. Redacción e implementación asistidas por IA, aprobación de integrantes pendiente.

## Auditoría
Ver `visualizaciones/base_datos/metodologia/auditoria_285.md`. Ficha técnica actualizada; página histórica de 1.355 filas. Los archivos heredados que no se regeneraron son antecedentes, no resultados vigentes.


## Integración reglamentaria (versión vigente)
Segundo panel de 219 identidades y 876 observaciones desde el último período potencialmente elegible. 126/219 (57,5%) sin registro al tercer período posterior; sensibilidad sin 2019 condicional: 111/186 (59,7%). No sumar a las 285 identidades por edad. Comparten fuentes e identidades; no son evidencia causal. El ingreso exige registro en el último período compatible y excluye ausencias anteriores. Períodos de duración desigual; elegibilidad legal y vínculos individuales no certificados. Insumos, fuentes y código: `visualizaciones/base_datos/cruce_reglamentario/`.

## Exportación Altair recibida
El equipo informó haber ejecutado el notebook en Colab y entregó `altair_estados.html`, integrado sin modificaciones. Sus 15 agregados coinciden exactamente con el panel de 1.140 observaciones. El notebook recibido contiene código Altair pero no salidas ni contadores de ejecución; no se certifica una ejecución independiente. La visualización utiliza Vega, Vega-Lite y Vega-Embed desde CDN; requiere conexión. Renderizado real pendiente.


## Auditoría adicional de destinos
# Auditoría de destinos a los 24 años

Corte inicial: 164 ausencias de 285 identidades. Primera ronda documental: 19 destinos; 145 pendientes, no investigados exhaustivamente. Selección intencional según posibilidad de identificar nombre, año y club. No es una muestra representativa. Se incluyen enlaces individuales en evidencias.csv. Fuentes consultadas el 3 de diciembre de 2026. Fichaje no equivale a jugar.

## Sensibilidad de identidad
Tomás Astaburuaga (H-7f4a185b571a) = T. Asta-Buruaga (API-11757), mismo nacimiento y trayectoria, confirmado por Cruzados. Se recuperan 2520, 1729 y 623 minutos en 2018, 2019 y 2020. El panel de sensibilidad mantiene 285 identidades y da 163/285 ausencias a los 24 (57,2%). No se han regenerado los demás análisis, el panel reglamentario ni Altair; se conservan como cortes provisionales históricos. No se certifican otros alias.

No hay evidencia para clasificar como retirados los casos pendientes. El destino en el año índice no describe toda la carrera.

La búsqueda y redacción documental fueron asistidas por IA; no se realizaron entrevistas nuevas.


## Segunda ronda documental
36 de 164 casos con fuente o contraste de identidad; 128 pendientes. Dos fuentes secundarias requieren corroboración. Se ampliaron los nombres de búsqueda desde la API y se distinguieron dos Nicolás Díaz de fechas de nacimiento diferentes. No se atribuye retiro a ausencias. Se reejecutaron ambos paneles con el alias confirmado de Asta-Buruaga; resultados en recalculo_identidades/edad y regla. Los tres pares API con nombre y fecha idénticos se dejan para revisión de duplicados y solapamientos. Los gráficos principales conservan el corte inicial, no constituyen resultados definitivos. Búsqueda y redacción asistidas por IA, sin entrevistas propias.


## Tercera ronda: barrido de los 128 pendientes
Se localizaron 66 antecedentes nuevos, para un acumulado de 102/164; 62 sin contraste concluyente. Se incluyen perfiles del mismo proveedor, fichas de transferencias, fuentes secundarias y coincidencias históricas candidatas: no todos son confirmaciones independientes. El archivo busquedas_128.csv individualiza la revisión, no es un historial exhaustivo de consultas. No se infiere retiro de una búsqueda fallida. Los paneles y Altair no cambian: no se han certificado nuevas fusiones de identificadores. El alias Asta-Buruaga permanece en la sensibilidad previamente calculada. Trabajo documental asistido por IA; sin entrevistas propias.


# Cierre editorial para publicación

Se conserva el corte inicial reproducible (285 por edad, 219 por regla) y se presenta separadamente la sensibilidad corregida: 163/285 y 125/219 sin registro final. Altair corresponde al corte inicial. La auditoría de 164 ausencias distingue 34 documentadas en rondas previas (incluye un alias), 2 por corroborar, 66 antecedentes no confirmados y 62 sin contraste concluyente. No hubo nuevas verificaciones externas en este cierre. No se certifica el destino de los 164 casos.

Pendientes: corroboración individual y normativa completa, derechos de imágenes, revisión por ambos autores y renderizado real. Publicar solo fotografías autorizadas. No se han realizado entrevistas propias.


## Organización de la entrega
- [Datos y fuentes](visualizaciones/base_datos/), [código](visualizaciones/codigo/) e [imágenes](visualizaciones/imagenes/). Los subdirectorios de datos contienen insumos, controles y resultados por etapa; los scripts reproducibles correspondientes están en código. Los scripts históricos de integración web con rutas absolutas son registros del proceso, no comandos de publicación.
- [Análisis de visualizaciones](visualizaciones/analisis_visualizaciones.md), [diseño](diseno-historia/analisis_diseno.md), [recursos narrativos](diseno-historia/recursos/) y [registro de IA](proceso_desarrollo_y_uso_ia.md).
- [Webstory publicada (enlace previsto)](https://vicentelabbe.github.io/proyecto-narracion-grafica-sub21/). En GitHub Pages seleccionar main y /docs. Conservar las entregas anteriores y el README general existente.
- Las versiones intermedias retiradas de esta estructura se conservan en el ZIP anterior; los resultados de sensibilidad y sus insumos permanecen en esta entrega.
