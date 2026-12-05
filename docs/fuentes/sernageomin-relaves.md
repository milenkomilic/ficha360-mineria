# Ficha de fuente: Sernageomin — Plataforma Pública de Relaves (Catastro Nacional de Relaves 2026)

> **Resumen:** Ficha provisoria de la plataforma de relaves de Sernageomin (839 depósitos según la prensa). El `robots.txt` de `www.sernageomin.cl` solo bloquea `/wp-admin/`. Falta ubicar la URL oficial (la de la prensa devolvió 404) y confirmar licencia y formatos. No se integró.

- **Organismo:** Servicio Nacional de Geología y Minería (Sernageomin)
- **Tarjeta:** T-034
- **Fecha del spike:** 2026-12-05
- **Conclusión:** **Pendiente (provisional: viable con restricciones, falta la URL oficial).** `www.sernageomin.cl` es accesible y su `robots.txt` permite el contenido. La URL de la plataforma que cita la prensa (`/plataforma-publica-de-relaves/`) devolvió 404 el 2026-12-05, y no se ha ubicado el enlace oficial ni los formatos de descarga.

> **Nota sobre la verificación.** Todas las URLs de `www.sernageomin.cl` fallaron con el error `unable to verify the first certificate` (fallo de verificación del certificado TLS, sin respuesta HTTP). No se desactivó la verificación del certificado ni se usó ninguna vía alternativa. Lo que sigue en esta ficha que proviene de prensa está marcado como **prensa (no oficial)**. Todo lo demás no confirmado está marcado como `(verificar)`.

## 1. Acceso
| Tipo (API / datos abiertos / descarga / HTML / PDF) | URL probada | ¿Funciona? | Notas |
|---|---|---|---|
| HTML (plataforma) | https://www.sernageomin.cl/plataforma-publica-de-relaves/ | No | Error TLS (`unable to verify the first certificate`), sin HTTP status. 1 intento. |
| HTML (catastro) | https://www.sernageomin.cl/catastro-relaves.html | No | Error TLS. URL tomada de la nota de MCH (prensa), no abierta. |
| Texto legal (robots) | https://www.sernageomin.cl/robots.txt | Sí | Verificado por la IA el 2026-12-05 con curl (HTTP 200): `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, sin Crawl-delay. El error TLS que vio Haiku era de su herramienta, no del sitio. |
| PDF oficial (manual SIMIN relaves externos) | https://www.sernageomin.cl/wp-content/uploads/2018/12/Manual_Simin_Relaves_Externos.pdf | No | Error TLS. Documento de 2018; URL tomada de un resultado de búsqueda, no abierta. |
| Portal GeoMin (sitio general) | (verificar) | No verificado | Nombrado en prensa; ninguna URL confirmada. |
| API (ArcGIS REST u otra) | (verificar) | No verificado | La prensa menciona un visor cartográfico desarrollado con Esri Chile. No hay evidencia de un endpoint público. |
| Descarga masiva (CSV, XLSX, shapefile u otro) | (verificar) | No verificado | Prensa: "bases de datos descargables", "descarga de registros en distintos formatos", "datos geoespaciales abiertos". Formatos no nombrados. |
| Prensa (fuente secundaria, no oficial) | redimin.cl, reporteminero.cl, mch.cl (ver §6) | Sí (HTTP 200) | Solo sirven para describir la plataforma. No reemplazan la verificación oficial. |

**Qué sí se sabe (prensa, no oficial):**
- Nota de 2026-11-18 en tres medios (Redimin, Reporte Minero, MCH): Sernageomin presentó la Plataforma Pública de Relaves y el renovado Portal GeoMin en el Encuentro de Usuarios Esri 2026 (Santiago). Desarrollo con apoyo de Esri Chile.
- El visor reúne el **Catastro Nacional de Relaves 2026** con **839 depósitos**.
- MCH indica que el acceso es gratuito.

**Requests realizados a sernageomin.cl:** 4 intentos, uno por URL (robots.txt, plataforma-publica-de-relaves, PDF del manual SIMIN, catastro-relaves.html). Los 4 fallaron con el mismo error TLS antes de recibir respuesta. No hubo reintentos automáticos. Los demás sitios (Redimin, Reporte Minero, MCH) se consultaron aparte. El throttling pedido es de 3 s entre requests; las llamadas se hicieron en serie, no en paralelo. Un diagnóstico con `curl` no se pudo ejecutar porque el permiso de Bash fue denegado en esta sesión.

## 2. Aspectos legales
- **Términos de uso** (URL y extracto relevante): (verificar). No se pudo abrir ninguna página oficial. No hay extracto.
- **robots.txt** (rutas permitidas o prohibidas): solo bloquea `/wp-admin/`. No bloquea el contenido. Es una ausencia de restricción, no una autorización. Términos de uso y licencia: (verificar).
- **Licencia de los datos:** (verificar). La prensa habla de "datos geoespaciales abiertos", pero no hay licencia citada (p. ej., Creative Commons o Ley de Transparencia). Confirmar en la fuente oficial antes de reutilizar.
- **Datos personales** (cuáles y cómo se minimizan): (verificar). Se espera que los campos sean del depósito (ubicación, estado, geoquímica). No está confirmado si incluyen titular persona natural, RUT, contacto de responsable u otros datos personales. Regla propuesta: si aparecen, no se guardan en `data/bronze/` ni en la base; solo se conserva el identificador del depósito y los datos técnicos.
- **Frecuencia de consulta acordada (throttling):** 3 s entre requests, sin bulk. No hay acuerdo formal con Sernageomin (verificar si existe alguno).

## 3. Estructura de los datos
No se descargó ningún dato. Los campos siguientes provienen de prensa; ninguno está confirmado en la fuente oficial.

| Campo | Tipo | Ejemplo | ¿Identificador estable? | Calidad observada |
|---|---|---|---|---|
| Ubicación (coordenadas) | (verificar) | (verificar) | (verificar) | No observada. Prensa solo dice "ubicación" y "catastro georreferenciado". |
| Estado administrativo | (verificar) | activo / inactivo / abandonado (prensa) | No | No observada. Prensa (Redimin): es una clasificación administrativa, **no** una evaluación de riesgo. |
| Antecedentes geoquímicos | (verificar) | (verificar) | No | No observada. Prensa: "composición química de los materiales depositados". |
| Fichas técnicas | (verificar) | (verificar) | No | No observada. Prensa (Portal GeoMin y relaves): "fichas técnicas actualizadas". |
| Comuna / región | (verificar) | (verificar) | No | Prensa: la comuna es **filtro de consulta**, no está claro que sea campo descargable. |
| Nombre del depósito / código del depósito | (verificar) | (verificar) | (verificar) | No observado. |
| Titular / empresa / faena asociada | (verificar) | (verificar) | (verificar) | No observado. |

- **Identificadores para vincular con Faena:** ninguno confirmado. Candidatos a verificar: código de depósito de la plataforma (si existe), coordenadas, nombre del titular o de la faena. Ninguno se puede usar como clave hasta verlo en la descarga. Si solo hay nombre de faena o titular, el vínculo sería por coincidencia de texto y necesitaría una tabla de correspondencia revisada a mano.
- **Frecuencia de actualización de la fuente:** (verificar). Prensa: el catastro se describe como "actualizado" y hubo un cambio puntual (146 instalaciones reclasificadas con imágenes satelitales; 120 depósitos pasaron de "abandonado" a "inactivo"). Esos son eventos, no un calendario.

## 4. Muestra
- Crudos guardados en `data/bronze/sernageomin-relaves/`: **no** (no hubo acceso a datos; no se creó carpeta).
- Fixtures en `tests/fixtures/sernageomin-relaves/`: **no** (no hay muestra para anonimizar ni versionar).

## 5. Riesgos y estimación del conector
- **Riesgos:**
  1. **Fuente oficial no verificada.** Todo el spike depende de prensa. El error TLS en `sernageomin.cl` impide revisar términos, robots, licencia y campos. Desbloqueo: probar desde otra red o revisar el certificado del servidor; no desactivar la verificación.
  2. **Cifras inconsistentes entre fuentes (prensa).** La nota de 2026-11 dice 839 depósitos (Catastro 2026). Una nota de Reporte Minero de 2026-09 cita 795 depósitos (Agenda minera 2025-2026), con más de 650 no operativos. Un resultado de búsqueda de 2019 cita 742 (verificar). Usar el catastro de 2026 como referencia, con la diferencia anotada.
  3. **Clasificación administrativa mal leída.** El estado activo/inactivo/abandonado no es una evaluación de riesgo (Redimin). La Ficha 360 no debe mostrarlo como riesgo ambiental.
  4. **Vínculo con faena frágil.** Sin una clave estable, el cruce con faenas puede generar errores de entidad (dos faenas con el mismo nombre, un depósito con dos titulares).
  5. **Licencia y reutilización.** Sin licencia confirmada, no se puede redistribuir el dato en el producto.
  6. **Dependencia de un visor.** Si solo hay visor y no descarga real, el conector sería scraping de HTML, que requiere revisar robots y términos antes de construir nada.
  7. **Datos personales.** Sin confirmación, el conector debe excluir cualquier campo personal por defecto.
- **Estimación:** L (provisional). Si hay API o descarga oficial con licencia clara, bajaría a S o M. Si solo hay visor, sigue en L, o se descarta.

## 6. Fuentes consultadas (prensa, no oficiales)
- Redimin, 2026-11-18: "Sernageomin abre datos de 839 relaves: la distinción clave para leer el catastro" — https://www.redimin.cl/sernageomin-abre-datos-de-839-relaves-la-distincion-clave-para-leer-el-catastro (abierta, HTTP 200)
- Reporte Minero, 2026-11-18: "sernageomin portal geomin plataforma relaves 839 depositos" — https://reporteminero.cl/noticia/noticias/2026/11/sernageomin-portal-geomin-plataforma-relaves-839-depositos (abierta, HTTP 200)
- MCH, 2026-11-18: "Plataforma digital permite consultar información de 839 depósitos de relaves en Chile" — https://www.mch.cl/plataforma-digital-permite-consultar-informacion-de-839-depositos-de-relaves-en-chile/ (abierta, HTTP 200)
- Reporte Minero, 2026-09: cifra de 795 depósitos (Agenda minera 2025-2026) — visto solo en resultados de búsqueda, no abierto (verificar).

## 7. Pendiente para cerrar el spike
1. Abrir sernageomin.cl desde una conexión que valide el certificado y confirmar: URL oficial de la plataforma, `robots.txt`, términos, licencia, campos y formatos de descarga, código de depósito, frecuencia de actualización.
2. Si hay descarga oficial, guardar una muestra de 1 depósito en `data/bronze/` (no versionado) y el fixture anonimizado en `tests/fixtures/`.
3. Actualizar la conclusión y la tabla de §4.2 de `PROYECTO_BASE.md` (no se tocó en esta tarea).
