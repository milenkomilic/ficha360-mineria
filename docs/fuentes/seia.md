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
| Vía alternativa | https://snifa.sma.gob.cl/ (sección RCA) | Sí | SNIFA enumera "Resoluciones de Calificación Ambiental" (ver `snifa.md`). |

## 2. Aspectos legales
- **Términos de uso:** (verificar) pendiente de lectura manual.
- **robots.txt:**
  - `www.sea.gob.cl`: solo bloquea rutas administrativas (`/admin/`, `/search/`, `/user/...`, `/core/`). No restringe las páginas de contenido.
  - `seia.sea.gob.cl`: no se pudo leer por la defensa anti-bot. (verificar manualmente en un navegador).
- **Licencia de los datos:** (verificar)
- **Datos personales:** (verificar) las fichas de proyecto incluyen nombres de titulares y representantes.
- **Frecuencia de consulta acordada:** ≥ 2 s entre requests, user-agent `ficha360-research/0.1 (personal research)`.

## 3. Estructura de los datos
Por la vía SNIFA (ver `sma-snifa.md` §3). Para Minera Centinela se identificaron 5 RCA recientes con su `id_expediente` SEIA (p. ej. `2130056928`, `2130502645`, `2140811184`, `2147474041`). Las fichas `fichaPrincipal.php?id_expediente=...` no se abrieron (bloqueo anti-bot): (verificar manualmente en un navegador).

## 4. Muestra
Ninguna directa del SEIA. Véanse los fixtures de SNIFA.

## 5. Riesgos y estimación del conector
- **Riesgo alto:** el buscador de proyectos no es automatizable de forma legítima sin autorización. No se evaden bloqueos.
- **Mitigaciones:** datos abiertos oficiales, SNIFA como fuente de RCA, solicitud formal al SEA.
- **Estimación:** S, si SNIFA basta como puente. Documentos de la RCA (PDF) pendientes: dependen de poder abrir el SEIA manualmente.
