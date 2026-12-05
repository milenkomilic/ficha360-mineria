# Ficha de fuente: SNIFA (Superintendencia del Medio Ambiente)

> **Resumen:** Fuente automatizable principal del proyecto: sin anti-bot, sin `robots.txt` (404) y con datos abiertos en Google Drive (CSV de unidades, fiscalizaciones y sancionatorios de todo Chile). No declara licencia ni términos de reutilización.

- **Organismo:** Superintendencia del Medio Ambiente (SMA)
- **Tarjeta:** T-009 (con hallazgos de T-008)
- **Fecha del spike:** 2026-12-04
- **Conclusión:** **Viable con restricciones.** Accesible sin anti-bot, expone RCA, fiscalizaciones y sancionatorios con identificadores estables. Términos de uso: no hay página específica (T-030). Licencia: no declarada en las páginas revisadas; falta revisar las carpetas de Drive.

## 1. Acceso
| Tipo | URL probada | ¿Funciona? | Notas |
|---|---|---|---|
| HTML (búsqueda RCA) | `POST https://snifa.sma.gob.cl/Instrumento/Resultado` | Sí | Enviar **todos** los campos del formulario (`nombre, region, numero, idSea, via, tipologia, fase, fiscalizacion, sancion`), aunque vayan vacíos. Con solo `nombre` devuelve sin filtrar. `region=3` = Antofagasta. |
| HTML (ficha unidad fiscalizable) | `GET /UnidadFiscalizable/Ficha/11667` | Sí | Pesa 4 MB (incluye 2784 registros de seguimiento ambiental). |
| HTML (ficha sancionatorio) | `GET /Sancionatorio/Ficha/3134` | Sí | Con estado, multa, documentos. |
| HTML (ficha fiscalización) | `GET /Fiscalizacion/Ficha/1001041` | Sí | Con documentos (.docx, .zip) y instrumentos fiscalizados. |
| Datos abiertos | `GET /DatosAbiertos` | Sí | HTML estático (verificado 2026-12-05). Contiene 8 enlaces a carpetas de Google Drive, sin enlaces directos a archivos. Las carpetas se abrieron sin login y se listaron (ver §3, bloque "Datos abiertos"). Los archivos **no se descargaron**: columnas (verificar). |

Preferencia según el skill: los **datos abiertos masivos** (Drive) van primero; el HTML es respaldo y sirve para enriquecer.

## 2. Aspectos legales
- **Términos de uso:** no existe una página de términos de uso para SNIFA ni para el portal SMA en las páginas revisadas (T-030, 2026-12-05). Lo que sí se encontró:
  - Política de cookies del Portal SMA (https://portal.sma.gob.cl/index.php/politica-de-cookies/). Usa Google Analytics y Hotjar, y cookies de terceros de Google.
  - Política General de Seguridad de la Información (PDF, https://transparencia.sma.gob.cl/doc/ssi/PoliticaGeneraldeSeguridadInformacion.pdf). Es un documento interno de la SMA sobre publicación de contenidos y responsabilidades. **No regula la reutilización de datos.**
- **robots.txt:**
  - `https://snifa.sma.gob.cl/robots.txt` responde 404, y `https://portal.sma.gob.cl/robots.txt` también. Un 404 significa que no hay reglas declaradas. **No es una autorización.**
  - `https://www.sma.gob.cl/robots.txt` redirige a `portal.sma.gob.cl`.
- **Datos abiertos** (https://snifa.sma.gob.cl/DatosAbiertos, leído en T-030). Dice: "Acceso a datos reportados por empresas y a datos de procesos de la SMA". Incluye Termoeléctricas (desde 2014), Unidades Fiscalizables e Instrumentos, y Sancionatorios históricos. **La página no declara licencia ni condiciones de reutilización.** Las carpetas de Google Drive no se han abierto, así que sus condiciones siguen pendientes.
- **Licencia de los datos:** no declarada en las páginas revisadas. Pendiente de confirmar con la SMA o en las carpetas de Drive.
- **Datos personales:** titulares son empresas (razón social y RUT empresarial). Los documentos de los expedientes pueden contener nombres de personas: no se descargan ni se indexan en el MVP.
- **Frecuencia de consulta acordada:** ≥ 3 s entre requests, user-agent `ficha360-research/0.1 (personal research)`, sin credenciales ni evasión.

## 3. Estructura de los datos (caso Minera Centinela)
| Campo | Ejemplo | ¿ID estable? | Notas |
|---|---|---|---|
| ID unidad fiscalizable (SNIFA) | `11667` | Sí | Clave para vincular fiscalizaciones y sanciones. |
| Instrumento RCA: número-año | `215`-`2015`, `0058`-`2019` | Sí | El número tiene ceros a la izquierda variables (`0058`, `215`): normalizar. |
| Expediente SEIA (`id_expediente`) | `2130056928` | Sí | Viene en el enlace al SEIA: **puente entre SNIFA y SEIA**. |
| Sancionatorio | `D-254-2022` (ficha 3134) | Sí | Inicio 06-12-2022, término 13-01-2026, "Terminado - Sanción", multa 809 UTA, pagada. |
| Fiscalización | `DFZ-2014-110-II-RCA-IA` (ficha 1001041) | Sí | Año 2014, inspección ambiental. |

- **Resumen de la unidad 11667 "MINERA CENTINELA"** (Sierra Gorda, Antofagasta, categoría Minería): 4 titulares, 35 instrumentos aplicables, 6 fiscalizaciones, 1 procedimiento sancionatorio, 5 sanciones. Titulares: Minera Centinela, Cía. Contractual Minera El Tesoro, Red Eléctrica del Norte 2 y Cía. Contractual Minera Leonor.
- **RCA de Minera Centinela (búsqueda `region=3`, `nombre=Minera Centinela`, 5 resultados):** Integración Minera Centinela (215/2015, DIA), Desarrollo Minera Centinela (436/2016, EIA), Actualización Proyecto Desarrollo (0058/2019, DIA), Polo Sur y Optimización (0267/2021, DIA) y un proyecto de 2026 aún no iniciado. La unidad también lista RCA antiguas (p. ej. Proyecto Esperanza 212/2008), que la búsqueda por nombre no devuelve.
- **Frecuencia de actualización:** (verificar)

**Datos abiertos (Drive), verificado 2026-12-05.** Listado público visto sin login; ningún archivo descargado ni leído.
Método: WebFetch sobre la página y luego sobre cada carpeta, en secuencia (~38 s para 8 carpetas). **Desviación:** no se fijó el user-agent ni la pausa de 3 s entre requests, porque la herramienta usada no lo permite. Las fechas sin año se dejan como aparecen en el listado.

| Carpeta | Archivos visibles | Formato | Tamaño | Fecha en listado |
|---|---|---|---|---|
| Unidades fiscalizables e instrumentos | `UF_Instrumentos.csv`, `UF_Instrumentos.xlsx`, `Descripción de los datos_UF.pdf` | csv, xlsx, pdf | 13.3 MB, 4.2 MB, 158 KB | 4 dic (csv/xlsx); 17 oct 2021 (pdf) |
| Fiscalizaciones | `Fiscalizaciones.csv`, `Fiscalizaciones.xlsx`, `Descripción de los datos_Fisc.pdf` | csv, xlsx, pdf | 22 MB, 7.1 MB, 159 KB | 4 dic; 17 oct 2021 |
| Sancionatorios | `Sancionatorios.csv`, `Sancionatorios.xlsx`, `Descripción de los datos_Sanciones.pdf` | csv, xlsx, pdf | 1.3 MB, 541 KB, 158 KB | 4 dic; 17 oct 2021 |
| Sanciones firmes SMA | 3 PDF: 2021, 2023, 2024 (sin datos tabulares) | pdf | 214 KB, 450 KB, 132 KB | 1 dic 2022; 9 abr 2024; 14 abr 2025 |
| Termoeléctricas | `2014.zip` a `2026.zip` (13 zips), `Descripción de los datos.pdf` | zip, pdf | 16.5 a 36.6 MB por zip | "4 ago" (año no visible) |
| RILES | `2017.zip` a `2026.zip` (10 zips), subcarpeta "Histórico SISS", `0.INFORMACIÓN IMPORTANTE SOBRE LA ACTUALIZACIÓN DE DATOS.txt`, `Descripción de los datos_Riles.pdf` | zip, txt, pdf | 4.4 a 7.9 MB por zip (2026: 202 bytes) | "1 dic" (zips); 15 jun 2022 (pdf) |
| Responsabilidad extendida del productor (REP) | `ConsumidoresIndustriales(20260529).xlsx`, `DatosAbiertos2023.xlsx`, `DatosAbiertos2024.xlsx`, `Descripción de los datos_REP_v27Nov2025.pdf` | xlsx, pdf | 38 KB, 19 KB, 28 KB, 147 KB | 29 may; 9 oct 2025; 27 nov 2025 (pdf) |
| Monitoreo de biodiversidad | subcarpetas `Datos_Monitoreo` y `Datos_Rescate`, mapa `.jpg`, `Descripción datos_Biodiversidad.pdf`, un `.txt` | carpetas, jpg, pdf, txt | 752 KB (jpg), 422 KB (pdf) | 18 dic 2025; 2 mar; 3 mar |

**Lectura de la tabla:**
- Solo Unidades, Fiscalizaciones y Sancionatorios traen **CSV/XLSX tabulares** con los datos masivos. Sanciones firmes son solo PDF.
- Columnas y encabezados: **(verificar)**. Están descritos en los PDF "Descripción de los datos" y no se han leído.
- Licencia, propietario y frecuencia de actualización: **(verificar)**. El listado no muestra texto sobre ellos, salvo la etiqueta "Compartido".
- El `.txt` de RILES sobre "actualización de datos" existe, pero **su contenido no se leyó (verificar)**.

**Recomendación:** usar **Drive como fuente primaria** para los masivos (CSV de Unidades/Instrumentos, Fiscalizaciones y Sancionatorios), porque son tabulares y traen el ID de unidad fiscalizable. Usar el **HTML como respaldo y para enriquecer**: para sanciones firmes (solo PDF en Drive) y para el detalle de documentos. Antes de construir el conector, quedan pendientes **(verificar)**: (1) que la descarga por script funcione sin login (no probado, y no se intentará evadir pantallas de Drive); (2) la licencia de reutilización; (3) las columnas, leyendo los PDF de descripción; (4) la estabilidad de los enlaces de Drive.

## 4. Muestra
- Crudos en `data/bronze/snifa/` (no versionado).
- Fixtures en `tests/fixtures/snifa/`: `rca_search_minera_centinela.html` y `fiscalizacion_ficha_1001041.html`.

## 5. Riesgos y estimación del conector
- **Riesgos:** el HTML puede cambiar sin aviso. Los datos abiertos están en Google Drive, y su estabilidad es incierta. La búsqueda por nombre no es exhaustiva: unir por ID de unidad fiscalizable.
- **Estimación:** M (S si los datos abiertos alcanzan sin tocar el HTML).
