# Tarea T-031: inspeccionar los datos abiertos de SNIFA

Contexto: lee `CLAUDE.md` y `docs/fuentes/sma-snifa.md`. La página https://snifa.sma.gob.cl/DatosAbiertos enlaza carpetas de Google Drive con datos (Fiscalizaciones históricas, Sancionatorios históricos, Sanciones firmes, Unidades fiscalizables e instrumentos).

Haz esto:
1. Obtén los enlaces exactos de las carpetas desde esa página (WebFetch o curl con user-agent `ficha360-research/0.1 (personal research)`, pausa de 3 s entre requests).
2. Intenta abrir cada carpeta pública SIN iniciar sesión y SIN evadir nada. Anota qué archivos hay, formato (csv, xlsx, json), tamaño, fecha y columnas si se pueden ver.
3. Si una carpeta no se puede abrir sin login o con script, anótalo y sigue.
4. Actualiza SOLO la sección "Datos abiertos" de `docs/fuentes/sma-snifa.md` (fila de la tabla §1 y §3) con lo verificado y una recomendación: usar Drive o el HTML. Lo no confirmado va como `(verificar)`.
5. No toques el kanban.
