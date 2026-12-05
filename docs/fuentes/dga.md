# Ficha de fuente: Dirección General de Aguas (DGA) — Derechos de agua y datos hidrológicos

> **Resumen:** Ficha de la DGA (derechos de agua y datos hidrológicos). Conclusión: viable con restricciones; su `robots.txt` no bloquea los datos, la licencia no está confirmada y hay que minimizar datos personales. No se integró al producto.

- **Organismo:** Dirección General de Aguas (DGA), Ministerio de Obras Públicas (MOP), Chile
- **Tarjeta:** T-035
- **Fecha del spike:** 2026-12-05
- **Conclusión:** Viable con restricciones

> Alcance de este spike: solo lectura de páginas públicas. **No se descargó ningún archivo de datos** (ni muestra ni completo), por lo que los campos de los archivos figuran como `(verificar)`. Ver §4.

## 1. Acceso

Orden de preferencia del skill: API o datos abiertos → descargas masivas → HTML/PDF. En esta fuente **no se encontró API**: (verificar).

| Tipo (API / datos abiertos / descarga / HTML / PDF) | URL probada | ¿Funciona? | Notas |
|---|---|---|---|
| HTML (índice de derechos) | https://dga.mop.gob.cl/derechos-de-agua/derechos-registrados/ | Sí (HTTP 200) | Sin visor ni tabla en la página. Enlaza a los archivos de descarga y menciona un "buscador de derechos" sin URL (verificar). |
| Descarga (xlsx, consolidado nacional) | https://dga.mop.gob.cl/uploads/sites/13/2026/11/DerechosConcedidos.xlsx | No probado | Enlazado desde la página anterior. Fecha de corte indicada: 12/11/2026 (verificar formato dd/mm). |
| Descarga (xls, por región; Antofagasta = II) | https://dga.mop.gob.cl/uploads/sites/13/2026/11/Derechos_Concedidos_II_Region.xls | No probado | Nombre inferido del patrón de los enlaces de la página; (verificar) que exista. Hay un archivo por región (I a XVI). |
| HTML (estadísticas de estaciones) | https://dga.mop.gob.cl/estadisticas-estaciones-dga/ | Sí (HTTP 200) | Enlaza a los demás servicios de esta sección. |
| Descarga (xlsx, listado de estaciones activas) | https://dga.mop.gob.cl/uploads/sites/13/2026/09/Informe-Nacional-25.09.2026.xlsx | No probado | Fecha de actualización indicada: 25/09/2026. La página advierte que "está sujeta a modificaciones". Número total de estaciones: (verificar). |
| Consulta en línea (aplicación) | https://snia.mop.gob.cl/BNAConsultas/reportes | No abierta directamente | Aplicación de reportes estadísticos. Límites declarados: máximo 10 estaciones por reporte; rango de 40 años (anual), 10 años (mensual) y 4 años (diario). Es una consulta, no un archivo. |
| HTML (inventario hidrológico y meteorológico) | https://dga.mop.gob.cl/servicios-de-informacion/catastro-publico-de-aguas/inventario-publico-de-informacion-hidrologica-y-meteorologica/ | Sí (HTTP 200) | Sin enlaces de descarga; solo remite a la consulta en línea. |
| HTML (registro de derechos, descripción) | https://dga.mop.gob.cl/servicios-de-informacion/catastro-publico-de-aguas/registro-publico-de-derechos-de-aprovechamientos-de-aguas/ | Sí (HTTP 200) | Describe el registro. No tiene descargas directas. |
| Portal de datos abiertos (organización) | https://datos.gob.cl/organization/direccion_general_de_aguas | Sí (HTTP 200) | Lista dos conjuntos: "Mapoteca" (última actualización 2025-06-06) y "Derechos de aprovechamiento de aguas a nivel nacional registrados en DGA 2025" (xlsx, última actualización 2025-06-06). |
| Portal de datos abiertos (ficha del dataset de derechos) | https://datos.gob.cl/dataset/https-dga-mop-gob-cl-derechos-de-agua-derechos-registrados | Sí (HTTP 200), **sin contenido legible** | La respuesta trae solo la plantilla del portal. Título, recursos, licencia y diccionario: (verificar) en el navegador. |
| Solicitud de datos (formulario) | https://dga.mop.gob.cl/uploads/sites/13/2025/05/Formato-requerimiento2025.xls | No usado | Vía Portal de Transparencia para datos no publicados. No es descarga. No se envió nada. |
| Visualizador georreferenciado (MOP) | Observatorio Georreferenciado (https://www.mop.gob.cl/serviciosmop/observatorio-georreferenciado/) | No abierto | Aparece en búsqueda; según la búsqueda permite consultar los registros del CPA. Revisar en un spike posterior (verificar). |

Cuando la DGA cambie la estructura de su sitio, las URLs de descarga cambian de carpeta (`uploads/sites/13/AAAA/MM/`). Un conector debería leer el índice de la página y no codificar las URLs (ver §5).

## 2. Aspectos legales

- **Términos de uso** (URL y extracto relevante): **No encontrados** en dga.mop.gob.cl. Se revisó el pie de página de la portada y de las cuatro páginas leídas; no hay enlace a "términos de uso", "aviso legal" ni "condiciones de uso". Lo que sí existe: los términos de datos.gob.cl, que aplican al portal y no a la DGA (verificar la existencia de un aviso legal de la DGA en otra sección).
- **robots.txt** (rutas permitidas o prohibidas): `https://dga.mop.gob.cl/robots.txt` (HTTP 200). `User-agent: *`; `Disallow: /wp-admin/`; `Allow: /wp-admin/admin-ajax.php`; sin `Crawl-delay`; `Sitemap: https://dga.mop.gob.cl/wp-sitemap.xml`. **Las rutas de datos (`/uploads/`, `/derechos-de-agua/`, `/estadisticas-estaciones-dga/`) no están bloqueadas.**
- **Licencia de los datos:** el portal datos.gob.cl muestra a nivel de organización el filtro "Creative Commons Attribution" (cc-by). La licencia del dataset de derechos **no se pudo confirmar** (verificar). No hay licencia declarada en las páginas de la DGA leídas.
- **Datos personales** (cuáles y cómo se minimizan):
  - **Riesgo confirmado por la naturaleza del registro (verificar en los archivos):** el registro lo informan los titulares (la página dice "informada por sus titulares"). Por lo tanto, es probable que haya nombres de personas naturales, y posiblemente RUT. La página de descripción no los nombra.
  - **Minimización propuesta (decisión conservadora, pendiente de aplicar en el conector):**
    1. No guardar RUT. Si el archivo lo trae, eliminarlo en la capa Bronze o antes de Silver.
    2. Para nombres de personas naturales: no publicarlos en la ficha 360. Guardar un seudónimo estable (hash con sal fuera del repositorio) solo si hace falta para vincular.
    3. Conservar solo los campos necesarios: identificadores, cuenca, coordenadas, caudal, uso y tipo de derecho.
    4. Nombres de personas jurídicas (p. ej. una sociedad minera) sí son públicos y son el dato útil para vincular con faenas.
  - Marco: Ley 19.628 y Ley 21.719 (la ficha no hace análisis jurídico; ver §5).
- **Frecuencia de consulta acordada** (throttling): **3 s entre peticiones** para este spike. Se cumplió en la primera tanda. **Incumplimiento registrado:** en la segunda tanda se pidieron dos páginas en paralelo (dos peticiones casi simultáneas), contra la instrucción. Fueron solo dos peticiones, a páginas públicas. Se deja constancia para que el conector no lo repita.
- **Identificación del cliente:** user-agent identificable exigido por el proyecto. No se configuró (no se ejecutó ningún cliente propio en este spike).

## 3. Estructura de los datos

Solo se confirman los campos que la página describe. Los demás están pendientes de abrir un archivo.

| Campo | Tipo | Ejemplo | ¿Identificador estable? | Calidad observada |
|---|---|---|---|---|
| Código de estación | (verificar) | (verificar) | (verificar) | Listado "sujeto a modificaciones". |
| Nombre de estación | (verificar) | (verificar) | No | — |
| Tipo de estación | (verificar) | (verificar) | No | — |
| Cuenca | (verificar) | (verificar) | No (nombre); código BNA de cuenca/subcuenca (verificar) | Aparece "Subsubcuencas BNA" en búsqueda; no verificado. |
| Coordenadas | (verificar) (sistema de referencia y datum) | (verificar) | No (es un dato geográfico) | Necesarias para vincular por proximidad. |
| N° Certificado/Año | (verificar) | (verificar) | (verificar) | Mencionado en la página como celda al final de la fila del archivo Excel, para derechos informados por sus titulares. |
| Titular (nombre) | (verificar) | (verificar) | No | Probable; ver §2 (datos personales). |
| RUT del titular | (verificar) | (verificar) | Sí, pero es dato personal | No confirmado. Excluir (ver §2). |
| Comuna, caudal, uso, tipo de derecho, expediente, rol de inscripción | (verificar) | (verificar) | (verificar) | No listados en la página. Se mencionan tipos de registro: concedidos, catastrados, traslados, cambios de punto de captación y transferencias (art. 122 del Código de Aguas). |

- **Identificadores para vincular con Faena:**
  - **No existe un identificador común** entre el registro de derechos de la DGA y una faena. Hay que construir el vínculo.
  - Opción 1 (más confiable, a probar): **coordenadas de la captación** comparadas con la **ubicación de la faena** (de su RCA en SEIA, ver ficha SEIA). Requiere la misma proyección o transformación.
  - Opción 2: **cuenca + comuna + nombre de la persona jurídica titular**. Requiere normalizar nombres (las sociedades aparecen con razón social variable) (verificar).
  - Opción 3: **N° de certificado o expediente**, si aparece en las resoluciones del SEIA (no verificado).
- **Frecuencia de actualización de la fuente:**
  - Derechos (registro): la página indica **actualización mensual** (fecha de corte 12/11/2026, verificar formato).
  - Listado de estaciones: fecha de actualización 25/09/2026 (en la página).
  - Datos hidrométricos en línea: "en su mayoría cada 1 hora", con posibles revisiones (según búsqueda; verificar en la consulta en línea).
- **Inconsistencias observadas:**
  - El dataset de datos.gob.cl "Derechos ... 2025" está fechado 2025-06-06, mientras la página de la DGA tiene corte 12/11/2026. **El portal puede estar desactualizado frente a la DGA.** Usar la fuente de la DGA como referencia principal y citar la fecha de corte.
  - Cantidad de estaciones: una página anterior de la DGA habla de 650 estaciones del Servicio Hidrométrico Nacional; una FAQ de 2026 habla de 1.330 estaciones "en línea" (según búsqueda). Probablemente son fechas y criterios distintos; no está aclarado (verificar).
  - La numeración de regiones en los archivos (sufijo `XIII_Region` para la Región Metropolitana) es coherente con la numeración oficial, no es un error. La Región de Antofagasta corresponde al sufijo `II`.

## 4. Muestra

- **No se descargó muestra** en este spike: no se ejecutó ningún cliente y los archivos de derechos no se abrieron. Motivo: el skill pide una muestra de una faena, y para eso hace falta leer el archivo; queda como primer paso del siguiente spike, con 3 s de throttling y user-agent identificable.
- Crudos guardados en `data/bronze/dga/` (no versionado): **no hay**.
- Fixtures en `tests/fixtures/dga/`: **no hay**. Un fixture debe salir de una muestra anonimizada (sin RUT ni nombres de personas naturales).

## 5. Riesgos y estimación del conector

- **Riesgos:**
  1. **Datos personales** (nombres y posiblemente RUT de titulares). Mitigación en §2. Es el riesgo principal para la privacidad del proyecto.
  2. **Vinculación débil** con faenas: sin identificador común. El cruce por coordenadas puede dar falsos positivos si la faena tiene varias captaciones o si las coordenadas tienen datum distinto.
  3. **Vigencia:** la DGA aclara que el registro **no acredita la vigencia del dominio**. Un derecho inscrito no significa que se use. No mostrar "extracción" como dato real sin fuente de medición (verificar).
  4. **URLs que cambian:** las descargas están en carpetas por año y mes. El conector debe descubrirlas desde el índice y no fijarlas.
  5. **Términos de uso no encontrados** en la DGA. Riesgo jurídico bajo, pero no confirmado: consultar con la DGA antes de publicar datos derivados (verificar).
  6. **Licencia y dataset del portal no confirmados** (datos.gob.cl no cargó el contenido).
  7. **Formato desconocido:** los archivos son `.xls` y `.xlsx`; un `.xls` antiguo requiere librería específica (verificar).
  8. **Calidad:** cifras de estaciones inconsistentes; el portal puede estar desactualizado (§3).
  9. **Dos peticiones en paralelo** en este spike (§2). Sin efecto práctico, pero el conector debe respetar el throttling de forma estricta.
- **Estimación:** **M** (medio). Razón: la descarga es simple (archivos planos), pero el cruce con faenas requiere geolocalización, normalización de nombres y la minimización de datos personales. Si el cruce resulta poco confiable, pasa a L.
- **Decisión de alcance:** el cruce con faenas queda para una tarjeta posterior. Este spike no lo implementa.

## 6. Conclusión

**Viable con restricciones.** Los datos son públicos y se descargan como archivos. No hay identificador común con faenas, y el registro probablemente incluye datos personales que hay que minimizar antes de guardarlos. Antes de construir el conector, hay que abrir un archivo de derechos (la muestra de una faena de la Región de Antofagasta) para confirmar campos, formato, presencia de RUT y nombres, y la licencia.

### Pendientes de verificar (resumen)
- Campos y formato de `DerechosConcedidos.xlsx` y del `.xls` de la Región II.
- Presencia de RUT y nombres de personas en los archivos.
- Licencia del dataset y contenido de la ficha en datos.gob.cl.
- Existencia de términos de uso o aviso legal de la DGA.
- Existencia de API (no se encontró).
- Observatorio Georreferenciado (MOP) y "Mapas DGA" (no abiertos).
- Número total de estaciones y formato de la fecha de corte.

## Actualizaciones pendientes fuera de esta ficha

- `PROYECTO_BASE.md` §4.2: la tabla debe actualizarse con la conclusión. **No se modificó**, porque el encargo era solo crear esta ficha.
- Tarjeta T-035 en el kanban: **no se tocó**, según la instrucción.
