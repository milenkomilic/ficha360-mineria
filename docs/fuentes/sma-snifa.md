# Ficha de fuente: SNIFA (Superintendencia del Medio Ambiente)

- **Organismo:** Superintendencia del Medio Ambiente (SMA)
- **Tarjeta:** T-009 (con hallazgos de T-008)
- **Fecha del spike:** 2026-12-04
- **Conclusión:** **Viable con restricciones.** Accesible sin anti-bot, expone RCA, fiscalizaciones y sancionatorios con identificadores estables. Quedan por verificar términos de uso y licencia.

## 1. Acceso
| Tipo | URL probada | ¿Funciona? | Notas |
|---|---|---|---|
| HTML (búsqueda RCA) | `POST https://snifa.sma.gob.cl/Instrumento/Resultado` | Sí | Enviar **todos** los campos del formulario (`nombre, region, numero, idSea, via, tipologia, fase, fiscalizacion, sancion`), aunque vayan vacíos. Con solo `nombre` devuelve sin filtrar. `region=3` = Antofagasta. |
| HTML (ficha unidad fiscalizable) | `GET /UnidadFiscalizable/Ficha/11667` | Sí | Pesa 4 MB (incluye 2784 registros de seguimiento ambiental). |
| HTML (ficha sancionatorio) | `GET /Sancionatorio/Ficha/3134` | Sí | Con estado, multa, documentos. |
| HTML (ficha fiscalización) | `GET /Fiscalizacion/Ficha/1001041` | Sí | Con documentos (.docx, .zip) y instrumentos fiscalizados. |
| Datos abiertos | `GET /DatosAbiertos` | Sí | Enlaces a carpetas de Google Drive: Unidades fiscalizables e instrumentos, Fiscalizaciones (históricas), Sancionatorios (históricos), Sanciones firmes, Monitoreo de biodiversidad, RILES, termoeléctricas. **Formato y contenido de las carpetas: (verificar)**, no se abrieron. |

Preferencia según el skill: los **datos abiertos masivos** (Drive) van primero; el HTML es respaldo y sirve para enriquecer.

## 2. Aspectos legales
- **robots.txt:** `https://snifa.sma.gob.cl/robots.txt` responde 404, o sea, no declara restricciones. No es una autorización: los términos de uso están por revisar (verificar).
- **Licencia de los datos:** (verificar)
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

## 4. Muestra
- Crudos en `data/bronze/snifa/` (no versionado).
- Fixtures en `tests/fixtures/snifa/`: `rca_search_minera_centinela.html` y `fiscalizacion_ficha_1001041.html`.

## 5. Riesgos y estimación del conector
- **Riesgos:** el HTML puede cambiar sin aviso. Los datos abiertos están en Google Drive, y su estabilidad es incierta. La búsqueda por nombre no es exhaustiva: unir por ID de unidad fiscalizable.
- **Estimación:** M (S si los datos abiertos alcanzan sin tocar el HTML).
