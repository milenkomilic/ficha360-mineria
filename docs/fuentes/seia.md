# Ficha de fuente: SEIA (Servicio de Evaluación de Impacto Ambiental)

- **Organismo:** Servicio de Evaluación Ambiental (SEA)
- **Tarjeta:** T-008
- **Fecha del spike:** 2026-12-04
- **Conclusión:** **Viable con restricciones (acceso directo bloqueado).** El buscador `seia.sea.gob.cl` tiene una defensa anti-bot y no se evade. Los proyectos y las RCA de una faena se obtienen por **SNIFA** (ver `sma-snifa.md`), que enlaza cada RCA con su `id_expediente` del SEIA.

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
  - `seia.sea.gob.cl/robots.txt`: **no leído**. Responde HTTP 500, igual que la home. Pendiente de revisión manual.
- **Términos de uso y robots de `seia.sea.gob.cl`: no leídos.** El sitio devuelve HTTP 500 desde el script, con la defensa anti-bot ya documentada en la sesión 3. No se evadió. Pendiente de revisión manual en un navegador.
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
