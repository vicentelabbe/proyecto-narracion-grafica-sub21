# Después de los 21
**Narración Gráfica de No Ficción — Entrega 06**  
Integrantes del proyecto: Sofía Carvajal y Vicente Labbé.  
Versión de documentación: 3 de diciembre de 2026.

## Bajada
Tres carreras permiten explorar qué ocurre cuando los futbolistas dejan atrás los 21 años. Un seguimiento de 199 jugadores registrados en Primera División muestra que la visibilidad estadística disminuye, aun cuando los casos completos aumentan su minutaje.

## Pregunta e hipótesis
¿Qué ocurre con la participación y la presencia en los registros de Primera División después de los 21 años? La hipótesis inicial anticipaba una reducción de oportunidades tras la etapa juvenil. El análisis inicial de casos completos mostró aumento de minutos. Tras la observación docente sobre sesgo de supervivencia, se fijó una cohorte de entrada independiente de los registros posteriores. El resultado no demuestra un efecto causal de la regla juvenil.

## Resultados
121 de 199 no tienen registro a los 24 (60,8%); 65 de 133 con minutos positivos a los 21 tampoco tienen registro a los 24 (48,9%). Los 50 casos completos aumentan su media de 982,7 a 1.278,84 minutos (+30,1%). Los tres casos intencionales ilustran continuidad internacional, cambio de club e interrupción con retorno en otra categoría. No son representativos.

## Navegación de respaldo
- [Ficha técnica y diccionario](visualizaciones/base_datos/ficha_tecnica.md)
- [Fuentes](visualizaciones/base_datos/metodologia/fuentes.md)
- [Visualizaciones](visualizaciones/analisis_visualizaciones.md)
- [Diseño](diseno-historia/analisis_diseno.md)
- [Explorador](visualizaciones/base_datos/explorador/README.md)
- [Registro de IA](proceso_desarrollo_y_uso_ia.md)
- [Control de publicación](visualizaciones/base_datos/metodologia/control_publicacion.md)

La web final se publicará desde `/docs` del repositorio existente. La web integrada se encuentra en docs/index.html. La autoría efectiva de los nuevos materiales incluye asistencia de ChatGPT; la revisión y aprobación de los integrantes están pendientes de confirmación.

## Ampliación histórica 2015–2017
Se recuperó del ZIP original `fbref_juveniles_y_casos_pendientes_2015_2017.csv` (331 filas, 328 con año de nacimiento, 331 con minutos positivos, nacionalidad Chile). Se conserva como `historico_original.csv`. Se generaron `historico_cruzado.csv` y `historico_resumen.csv` con `ampliar_historico.py`. Cruce candidato: nombre normalizado, primer nombre o nombres completos y primer apellido o apellidos completos, y año de nacimiento; solo si hay un ID único. Resultado: 242 filas con candidato único, 132 IDs candidatos distintos. No equivale a validación manual. No se incorporan candidatos al denominador de 199. El formato 30/30/15 jornadas se conserva; los porcentajes son minutos divididos por 90 × jornadas programadas, no disponibilidad individual. No se puede inferir ausencia a partir de una selección histórica de minutos positivos. Fuentes para completar: https://fbref.com/en/comps/35/2015-2016/stats/2015-2016-Liga-de-Primera-Stats ; https://fbref.com/en/comps/35/2016-2017/stats/2016-2017-Liga-de-Primera-Stats ; https://tribuna.com/es/league/primera-chile/stats/2016-2017/players/ . No se pudieron recuperar las tablas completas externamente. Persiste la necesidad de cobertura equiparable, IDs verificados y reglas de elegibilidad.
