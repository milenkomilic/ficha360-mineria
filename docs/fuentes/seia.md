# Ficha de fuente: SEIA (Servicio de Evaluación de Impacto Ambiental)

> **Resumen:** El acceso automatizado al SEIA no está permitido: `seia.sea.gob.cl/robots.txt` dice `Disallow: /` (leído a mano por el usuario el 2026-12-05). Las RCA y sus expedientes se obtienen por SNIFA; los documentos, de forma manual o por solicitud formal (Ley 20.285).

- **Organismo:** Servicio de Evaluación Ambiental (SEA)
- **Tarjeta:** T-008
- **Fecha del spike:** 2026-12-04
- **Conclusión:** **Acceso automatizado a `seia.sea.gob.cl` NO permitido** (su `robots.txt` prohíbe todo, ver §2). Los proyectos y RCA de una faena se obtienen por **SNIFA** (`sma-snifa.md`), que enlaza cada RCA con su `id_expediente` del SEIA, y por vías formales (§6).

## 1. Acceso
| Tipo | URL probada | ¿Funciona? | Notas |
|---|---|---|---|
| HTML (buscador SEIA) | https://seia.sea.gob.cl/ y /robots.txt | No (con curl) | Devuelve un script que genera una cookie y reintenta. No se evade (ver §2). |
| HTML (sitio institucional) | https://www.sea.gob.cl/robots.txt | Sí | Drupal 10. |
| HTML | https://www.sea.gob.cl/informacion-estadistica-del-seia | Sí | Paneles interactivos con datos desde 2011. Enlace de datos descargables: (verificar). |
| Datos abiertos | datos.gob.cl | (verificar) | La búsqueda web no encontró fichas del SEA. |
| Vía alternativa | https://snifa.sma.gob.cl/ (sección RCA) | Sí | SNIFA enumera "Resoluciones de Calificación Ambiental" (ver `sma-snifa.md`). |

## 2. Aspectos legales
- **Términos de uso del e-SEIA** (leídos en https://www.sea.gob.cl/terminos-y-condiciones, T-030, 2026-12-05). Regulan el registro y uso del e-SEIA por parte de titulares. Extractos:
  - Cláusula 12: "La información contenida en el e-SEIA es de exclusiva responsabilidad de quien la genera… el Servicio se exime de cualquier responsabilidad al momento de hacer públicos dichos documentos en los respectivos expedientes".
  - Cláusula 14: "los datos personales que los usuarios del SEIA deban entregar al SEA, sólo serán utilizados por el SEA para los fines para los cuales hubieren sido recolectados, y podrán ser comunicados a terceros, y en particular, publicados en los respectivos expedientes de evaluación ambiental".
  - No hay una cláusula explícita sobre scraping ni sobre reutilización de expedientes.
- **Política de uso del sitio www.sea.gob.cl** (leída en https://www.sea.gob.cl/politicas-privacidad, T-030). Extractos:
  - "…los/as usuarios/as… sólo podrán copiarla en su computador, para fines personales que no sean comerciales."
  - "No se permite copiar, duplicar, emitir, adaptar o cambiar en cualquier forma… el contenido de la página web de www.sea.gob.cl para fines comerciales, a menos que haya un permiso escrito… (OIRS)."
  - "La información proporcionada por www.sea.gob.cl siempre podrá ser referenciada por terceros, sólo si se indica en forma clara su procedencia."
  - **Implicancia:** si el producto tiene fines comerciales, hay que pedir permiso escrito al SEA antes de publicar contenido de su sitio. Citar siempre la URL de origen.
- **robots.txt:**
  - `www.sea.gob.cl/robots.txt` (leído, T-030): `User-agent: *`. Bloquea rutas administrativas y de Drupal (`/admin/`, `/search/`, `/user/…`, `/core/`, `/profiles/`, `/node/add/`). No bloquea páginas de contenido.
  - `seia.sea.gob.cl/robots.txt` (leído a mano por el usuario en un navegador, 2026-12-05): `User-agent: *` / `Disallow: /`. **Prohíbe el rastreo automatizado de todo el sitio.** Decisión: ningún conector ni script accede a `seia.sea.gob.cl`; los enlaces `fichaPrincipal.php?id_expediente=...` se guardan solo como referencia, sin visitarlos.
- **Términos de uso de `seia.sea.gob.cl`:** no leídos, y ya no son necesarios para decidir: el `robots.txt` basta para excluir el acceso automatizado. La consulta manual por una persona en el navegador es libre.
- **Licencia de los datos:** la política de `www.sea.gob.cl` dice que "Todos los derechos de las páginas de este sitio… pertenecen a este organismo público". No hay licencia abierta (tipo Creative Commons) declarada. Uso no comercial con cita de origen.
- **Datos personales:**
  - Cláusula 14 (arriba): los datos entregados al SEA se publican en los expedientes según el principio de transparencia.
  - Cláusula 16 y la política de privacidad: las bases de datos de usuarios del e-SEIA están inscritas en el Registro de Bancos de Datos Personales (Ley 19.628). Los usuarios pueden acceder, rectificar y eliminar sus datos (art. 12).
  - Las fichas de proyecto incluyen nombres de titulares y representantes, que son públicos por la cláusula 14. No se indexan personas naturales en el MVP.
- **Frecuencia de consulta acordada:** ≥ 2 s entre requests, user-agent `ficha360-research/0.1 (personal research)`.

## 3. Estructura de los datos
Por la vía SNIFA (ver `sma-snifa.md` §3). Para Minera Centinela se identificaron 5 RCA recientes con su `id_expediente` SEIA (p. ej. `2130056928`, `2130502645`, `2140811184`, `2147474041`). Las fichas `fichaPrincipal.php?id_expediente=...` no se abrieron (bloqueo anti-bot): (verificar manualmente en un navegador).

## 4. Muestra
Ninguna directa del SEIA. Véanse los fixtures de SNIFA.

## 5. Riesgos y estimación del conector
- **Riesgo alto:** el buscador de proyectos no es automatizable de forma legítima sin autorización. No se evaden bloqueos.
- **Mitigaciones:** datos abiertos oficiales, SNIFA como fuente de RCA, solicitud formal al SEA.
- **Estimación:** S, si SNIFA basta como puente. Documentos de la RCA (PDF) pendientes: dependen de poder abrir el SEIA manualmente.

## 6. Vías legítimas de acceso

Investigación de T-032 (2026-12-05). Ninguna vía abre el buscador `seia.sea.gob.cl` por medios automatizados. Todo lo que aparece como **leído** se abrió con un cliente web y devolvió HTTP 200 salvo que se indique. Lo que solo apareció en resultados de búsqueda figura como (verificar).

### 6.1 Tabla de vías

| # | Vía | URL verificada | Qué entrega | Formato | Cómo se solicita | Plazo legal | ¿Sirve para automatizar? |
|---|---|---|---|---|---|---|---|
| 1 | Listados de proyectos del e-SEIA exportables | https://www.sea.gob.cl/soporte/preguntas-frecuentes-ley-transparencia (leída). Buscador enlazado: http://seia.sea.gob.cl/busqueda/buscarProyecto.php (no abierto) | Listados por región, año, titular y comuna, y listados de pertinencias. La FAQ dice que se "puede descargar en una planilla Excel" | Excel (según FAQ) | Descarga desde el buscador del e-SEIA. Sin cuenta ni formulario (verificar) | No aplica | No. Descargar a mano es un uso manual, pero no automatizar el buscador |
| 2 | Paneles estadísticos y reportes mensuales | https://www.sea.gob.cl/informacion-estadistica-del-seia (leída); https://www.sea.gob.cl/documentacion/reportes (leída) | Agregados: número de proyectos, montos en MMUS$, DIA/EIA, regiones, plazos de tramitación (desde 2011). Reportes mensuales desde 2015 | HTML interactivo y reportes con tablas y gráficos. Formato de exportación no confirmado (verificar) | No requiere solicitud | No aplica | Parcial. Sirve para cifras agregadas, no para expedientes |
| 3 | Revisiones de RCA publicadas por el SEA | https://www.sea.gob.cl/rca (leída, 25 páginas listadas); banner en https://www.sea.gob.cl/banner/banner-revision-rca (leída) | Páginas HTML de procesos de revisión de RCA, con enlaces a expedientes. Solo cubre revisiones, no todas las RCA | HTML | No requiere solicitud | No aplica | Sí, como lectura de HTML público, con ≥ 2 s entre requests y user-agent identificable (acuerdo de la ficha). Cubre un subconjunto |
| 4 | Datos abiertos del SEA en datos.gob.cl | https://datos.gob.cl/organization/servicio_evaluacion_ambiental (leída) | 4 conjuntos: número de proyectos presentados al SEIA a nivel nacional y días hábiles de evaluación de DIA. Datasets en https://datos.gob.cl/dataset/4771, /30530, /4735, /30594 | XLSX. Licencia `cc-nc` (verificar: no se pudo confirmar en la revisión) (no comercial) | Descarga directa | No aplica | Sí técnicamente, pero los datos son obsoletos: última actualización 2015-10-30. No sirven para RCA ni expedientes |
| 5 | Solicitud de acceso a la información pública (Ley 20.285) | Portal: https://www.portaltransparencia.cl (no abierto: HTTP 403 al acceso automatizado. No se evadió). Referencia en FAQ y en https://www.sea.gob.cl/informacion-estadistica-del-seia | Documentos no publicados o expedientes incompletos. La FAQ indica que, si el expediente está incompleto, "se debe ingresar una solicitud de acceso a la información pública (Ley N°20.285)" | Lo que indique el organismo. PDF habitual (verificar) | Formulario en el Portal de Transparencia (requisitos de identificación: (verificar)) | 20 días hábiles, prorrogables por 10 (art. 12 y 14; fuentes secundarias, texto BCN no cargó: (verificar)). Reclamo ante el Consejo para la Transparencia tras vencer el plazo (ChileAtiende, https://www.chileatiende.gob.cl/fichas/58527, HTTP 403: (verificar)) | No como scraping. Sí como trámite manual con registro propio de fechas y respuestas |
| 6 | Correo de consultas de documentos del SEA | https://www.sea.gob.cl/acceso-la-informacion-ambiental (leída): comentarios.documentos@sea.gob.cl | Consultas sobre documentos | Correo | Contacto humano | No citado (verificar) | No |
| 7 | Archivo histórico digitalizado de EIA y DIA | https://www.sea.gob.cl/noticias/servicio-de-evaluacion-ambiental-envia-documentacion-historica-de-proyectos-al-archivo (leída, nota de 2012) | Expedientes EIA y DIA hasta 2002: 5.522 expedientes, 3.923.480 páginas. Redactado en futuro: no confirma publicación | PDF | No definido | No aplica | No confirmado (verificar). Sin relación con RCA recientes |
| 8 | API oficial del SEIA | No encontrada. Búsqueda sin resultados de documentación de API ni términos de máquina | No aplica | No aplica | Consulta formal al SEA (OIRS) | No aplica | No existe evidencia pública (verificar) |

### 6.2 Notas sobre la tabla

- **Excel de RCA de revisión:** una noticia del SEA indica un buscador con descarga en Excel, pero solo para revisiones de RCA. Solo aparece en resultados de búsqueda: https://www.sea.gob.cl/noticias/sea-implemento-nuevas-mejoras-en-la-plataforma-e-seia-relacionadas-proyectos-con-revision (verificar).
- **Portal de datos del SEA:** https://www.sea.gob.cl/sistema-de-informacion-de-lineas-de-bases-de-los-proyectos-sometidos-al-seia (leída). Dice que es "georreferenciado y de acceso público". No describe formato ni descarga (verificar).
- **Datos abiertos generales:** según una guía del portal, se puede consumir datos.gob.cl "directamente su API". No se verificó el endpoint ni sus términos (verificar).
- **Texto de la Ley 20.285:** el texto oficial en https://www.bcn.cl/leychile/navegar?i=276363 no cargó (pantalla de espera). Los plazos de la fila 5 vienen de fuentes secundarias. El plazo de 15 días hábiles para el amparo ante el Consejo (art. 24) no está verificado (verificar en BCN).

### 6.3 Recomendación (orden de prioridad)

1. **Solicitud formal al SEA por Ley 20.285** (fila 5). Pedir: los expedientes completos de las 5 RCA ya identificadas (ver §3) y el listado de RCA de faenas de la Región de Antofagasta, en formato electrónico y con su fecha de emisión. Es la única vía que cubre documentos no publicados y tiene plazo legal. Registrar fecha de envío, plazo y respuesta.
2. **Exportación manual del e-SEIA en Excel** (fila 1). Hacerla una vez por lote, a mano, con filtro por región Antofagasta. Guardar el archivo con `fuente`, `url`, `fecha_captura` y `hash`, como exige CLAUDE.md §2 punto 6. No automatizar el buscador.
3. **Paneles y reportes mensuales** (fila 2) para cifras agregadas del MVP, citando la URL y la fecha de captura.
4. **SNIFA como puente** (ver `sma-snifa.md`), que ya enlaza cada RCA con su `id_expediente`.
5. **Consulta formal al SEA** sobre existencia de una API o de un acuerdo de datos (fila 8). Como el uso es comercial a futuro, la política de `www.sea.gob.cl` exige permiso escrito (ver §2). Esta consulta requiere aprobación del usuario antes de enviarse.

Descartado: scraping de `seia.sea.gob.cl`, evasión del bloqueo anti-bot y uso de datos.gob.cl como fuente de RCA (datos obsoletos).

### 6.4 Lo no verificado

- Formato exacto y campos de las exportaciones del e-SEIA (fila 1).
- Si la exportación requiere cuenta o pasa por el anti-bot.
- Plazo de 15 días hábiles para el amparo (art. 24) y el texto literal de los arts. 12, 14 y 24.
- Contenido real de Transparencia Activa del SEA.
- Existencia y términos de cualquier API del SEIA o del Portal de Transparencia.
