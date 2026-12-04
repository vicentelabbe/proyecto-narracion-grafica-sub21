# Ficha técnica vigente — panel provisional 285

# Reconstrucción provisional de cohortes 2015–2021

Ejecutar `python reconstruir.py` con pandas y numpy. El insumo es la base maestra provisional de 5.969 filas, derivada de las tablas históricas aportadas en el chat y la base API del equipo. Las coincidencias de nombre/año son candidatas, no verificaciones individuales.

Unidad: jugador-período. Se asigna 2015–2016 a 2015, 2016–2017 a 2016 y Transición 2017 a 2017; desde 2018 se conserva la temporada API. Edad índice = año de referencia menos año de nacimiento. No es edad exacta ni elegibilidad reglamentaria. Cada identidad que figura a edad índice 21 entre 2015 y 2021 ingresa al panel, con cuatro observaciones hasta edad índice 24. No se exige registro posterior. No se suman los campeonatos históricos entre sí. Los minutos de Transición se multiplican por dos únicamente en una columna descriptiva de equivalencia a 30 jornadas; no se usa para las cifras de presencia. No se normalizan minutos API sin verificar duración y ámbito.

Estados: minutos positivos, cero minutos, minutos desconocidos (si cualquier fila del período tiene minutos faltantes), sin registro en las fuentes. El estado detallado distingue sin vínculo API para identidades históricas no enlazadas que carecen de fila desde 2018; no prueba ausencia deportiva. Los registros con MP=0 de Transición ya se codificaron como cero minutos en el insumo. La cobertura de convocados sin minutos difiere entre fuentes y torneos. La API tiene cantidad de clubes variable y su cobertura de competición debe revisarse. No se certifica universo de inscritos ni causalidad.

Resultados: 285 identidades (199 originales y 86 históricas), 1.140 observaciones, 164 sin fila vinculada a los 24 (57,5%), de las cuales 23 carecen de vínculo API. Las 63 identidades históricas con candidato único son una sensibilidad condicionada a vinculación posterior, no una muestra alternativa insesgada. La entrada positiva contiene 213 identidades, 106 sin registro a los 24. La cohorte original conserva los resultados de 199 y 121 sin registro a los 24. No comparar directamente minutos de torneos de diferente duración. No se han validado las 1.355 transcripciones celda por celda ni resuelto los cruces pendientes.

Archivos: panel_21_24_ampliado.csv (panel principal provisional), jugador_periodo.csv (agregación observada), cohortes.csv (identidades de entrada), tamano_cohortes.csv, resumen_por_cohorte.csv, resumen_identidad.csv, resumen_ampliado.csv, resumen_original.csv, resumen_historico.csv, resumen_historico_vinculado.csv, resumen_entrada_positiva.csv. El ZIP no modifica la webstory.

## Diccionario del panel
| Variable | Definición |
|---|---|
| id_provisional | Clave API o histórica; coincidencia candidata, no certificada |
| nombre | Nombre disponible en la fuente |
| nacimiento | Año de nacimiento |
| cohorte | Año índice de entrada a los 21 |
| cruce_entrada | Estado de vinculación al ingresar |
| edad | Edad índice, 21 a 24 |
| periodo | Año de referencia |
| torneo | Etiqueta original del campeonato |
| clubes | Clubes observados, separados por / |
| filas | Número de registros agregados |
| minutos_conocidos | Filas con minutos informados |
| minutos | Total si todos los minutos están informados; vacío en otro caso |
| partidos | Total si todos los partidos están informados |
| estado_cruce | Estado de vinculación observado |
| estado | Positivos, cero, desconocidos, sin registro |
| minutos_por_30_jornadas_historico | Equivalencia descriptiva histórica, no utilizada en hallazgos de presencia |
| identidad_pendiente | Clave histórica sin ID API |
| estado_detallado | Distingue sin vínculo API de otras ausencias |

## Versiones
Los CSV de 199 y 331 son antecedentes, no denominadores vigentes. Consultar versiones_anteriores y metodología.


## Integración reglamentaria (versión vigente)
Segundo panel de 219 identidades y 876 observaciones desde el último período potencialmente elegible. 126/219 (57,5%) sin registro al tercer período posterior; sensibilidad sin 2019 condicional: 111/186 (59,7%). No sumar a las 285 identidades por edad. Comparten fuentes e identidades; no son evidencia causal. El ingreso exige registro en el último período compatible y excluye ausencias anteriores. Períodos de duración desigual; elegibilidad legal y vínculos individuales no certificados. Insumos, fuentes y código: `visualizaciones/base_datos/cruce_reglamentario/`.
