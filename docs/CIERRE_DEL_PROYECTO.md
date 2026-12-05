# Cierre del proyecto: contexto completo y lecciones aprendidas

- **Proyecto:** Ficha 360° de Cumplimiento por Faena
- **Fecha de cierre:** 2026-12-05
- **Estado:** desarrollo comercial **congelado** por decisión del usuario. El repositorio queda como portafolio y base reutilizable.
- **Para qué sirve este documento:** que la próxima iteración (otro proyecto, u este mismo si se retoma) arranque sabiendo qué se hizo, por qué se detuvo y qué reglas evitan repetir el error principal.

## 1. Resumen en 30 segundos
Se construyó, de punta a punta y con datos reales, una plataforma que consolida la información pública de una faena minera (RCA, fiscalizaciones y sanciones) con la fuente de cada dato. **Funciona.** Pero al validar el producto, **al final del proceso**, aparecieron tres problemas que debieron revisarse **al principio**: la data pública disponible es delgada, un competidor (INZAI) ya cubre gran parte de la propuesta y el uso comercial de los datos no está autorizado. Por eso se decidió no seguir invirtiendo en el producto comercial.

**La lección central:** se construyó mucho antes de comprobar que valía la pena. La próxima vez, primero se prueba la demanda, la competencia, el acceso legal y el volumen de datos, y solo después se diseña y se programa.

## 2. Qué era el proyecto

### Objetivo y restricciones
- Plataforma de inteligencia con datos **públicos y lícitos** para la gran minería, inspirada en INZAI (PIA y SIGSA).
- **Proyecto personal de investigación:** sin acceso a usuarios ni a faenas. La validación debía hacerse con evidencia pública, personas proxy y casos testigo.
- Desarrollado con IA bajo seis principios: diseño antes que código, ingeniería de contexto, TDD, revisión humana, seguridad por defecto y documentación viva.

### Cómo se llegó a la idea
1. Se investigaron siete opciones de producto y se puntuaron en una matriz ponderada ([PROYECTO_BASE.md](../PROYECTO_BASE.md) §2).
2. Ganó la combinación de regulatorio, relaves y agua: la **Ficha 360° por faena** (ADR-0001), con la promesa de "todo lo público sobre una faena, en un lugar, comparable con sus pares".
3. Alcance del MVP: Región de Antofagasta, faenas de cobre, fuentes SEIA y SNIFA en la fase 1.

### Arquitectura resultante (resumen)
- **Capas de datos:** Bronze (originales inmutables en almacenamiento S3), Silver (datos validados con cuarentena) y Gold (entidades con procedencia obligatoria).
- **Pila:** PostgreSQL con PostGIS y pgvector, FastAPI, Next.js, Docker Compose, Alembic, Testcontainers y GitHub Actions. Detalle en [docs/adr/](adr/) y [diagrama físico](arquitectura/diagrama-fisico.md).
- **Diseño agnóstico de la nube**, con ejemplos de producción en AWS.

## 3. Qué se construyó (verificable en el repositorio)
| Entregable | Estado |
|---|---|
| Documento base, resumen y 11 ADR | Hecho |
| Diagramas físico y de flujo (6 diagramas validados con el parser de Mermaid) | Hecho |
| Tablero kanban editable con guardado inmediato y reglas de revisión humana | Hecho (42 tarjetas) |
| Entorno Docker (base de datos y almacén de archivos) | Hecho |
| Conector de SNIFA con pausas, Bronze, Silver y cuarentena | Hecho |
| Modelo de datos Gold, migraciones y carga idempotente | Hecho |
| Resolución de entidades con cola de revisión (set dorado de 14 pares) | Hecho, set dorado pequeño |
| API (búsqueda, ficha, línea de tiempo) y web con demo visual | Hecho |
| Pre-commit (gitleaks, ruff, mypy, pytest), CI en verde y 49 tests | Hecho |
| Fichas técnico-legales de SEIA, SNIFA, DGA y Sernageomin | Hecho (Sernageomin pendiente de URL oficial) |
| Modelo de negocio, recorrido del servicio y validación rápida | Hecho ([docs/producto/](producto/)) |
| Mapa, comparativo, alertas, asistente de IA, orquestación | **No se hizo** |

Caso testigo cargado: **Minera Centinela**, con 32 RCA, 6 fiscalizaciones y un sancionatorio de 809 UTA (`D-254-2022`), todo enlazado a su fuente oficial.

## 4. Por qué se decidió no continuar
Evidencia en [validacion-rapida.md](producto/validacion-rapida.md).

| # | Causa | Evidencia | Cuándo se supo | Cuándo debió saberse |
|---|---|---|---|---|
| 1 | **Poca data** | 144 unidades mineras en Antofagasta, 19 sancionatorios y solo 17 fichas "ricas" | Al final, al cargar los CSV oficiales | Semana 1: bastaba descargar y contar |
| 2 | **Competidor que ya cubre la propuesta** | INZAI: SIGSA (compromisos de RCA, mapas, alertas, IA) y PIA (SEIA y SNIFA con IA). El SEA ofrece además un buscador con IA gratuito | Al final, al leer su página | Semana 1: lectura de 10 minutos de una fuente primaria |
| 3 | **Uso comercial sin autorización** | El SEA exige permiso escrito para uso comercial de su contenido; SNIFA no declara licencia | Tarjeta T-030, a mitad de camino | Antes de elegir el producto |
| 4 | **La fuente principal no es automatizable** | `seia.sea.gob.cl/robots.txt` con `Disallow: /` | Tarjeta T-008, tras diseñar toda la arquitectura | Antes del ADR-0001 |
| 5 | **No hay evidencia de que alguien pague** | Las personas proxy muestran dolores, no disposición a pagar | Al final | Nunca se midió |

**Lo que sí se mantiene:** una apuesta sin validar, el comparador sectorial para públicos externos a la empresa (analistas ESG, aseguradoras, periodistas). Está en la tarjeta T-042.

## 5. Errores y aprendizajes

### De método (los que costaron el proyecto)
1. **Se puntuó la matriz con supuestos sin medir.** En la matriz, "Disponibilidad y calidad de los datos" recibió 5 de 5 para la opción ganadora, sin haber descargado un solo dato. Un puntaje sin evidencia es una opinión. **Regla:** cada puntaje de una matriz lleva su evidencia o se marca "supuesto" y pesa menos.
2. **Se describió mal al competidor.** El documento base presentaba a PIA como una herramienta que "busca en el SEIA" y se diferenciaba de ella por especializarse en la faena. La página de INZAI muestra que PIA y SIGSA ya cubren SNIFA, sanciones, compromisos de RCA y alertas. **Regla:** toda afirmación sobre un competidor cita una página que se abrió ese día.
3. **Se construyó la infraestructura antes de un corte vertical mínimo.** Se hicieron Docker, CI, modelo de datos, API y web antes de saber cuánta data había. Un script de 20 líneas habría mostrado el tamaño real en una hora. **Regla:** primero un prototipo desechable con datos reales; la arquitectura viene después.
4. **La viabilidad legal se dejó para el final.** Los términos de uso, el `robots.txt` y la licencia de cada fuente se revisaron tarjeta por tarjeta, cuando ya había decisiones tomadas encima.
5. **Nunca se definió qué resultado detendría el proyecto.** Los criterios de término se escribieron cuando el usuario preguntó si valía la pena. **Regla:** escribirlos el día 1.

### De ejecución (errores concretos, corregidos)
- La primera matriz tenía tres puntajes mal sumados.
- Se escribió de memoria una versión de imagen de contenedor que no existía, y MinIO ya no publica imágenes oficiales. Se verificó con `docker pull` y se cambió a SeaweedFS.
- Un servidor del kanban siguió con reglas viejas en memoria y rechazaba movimientos válidos; ahora recarga el validador.
- Cifras de prensa del documento base eran incorrectas o no tenían fuente (por ejemplo, la multa a Centinela correspondía al estudio ambiental de El Tesoro y no a un compromiso de la RCA). Las verificó un modelo liviano y se corrigieron.
- Un modelo liviano reportó como error del sitio lo que era un fallo de su herramienta, y dio por cierta una licencia que no pudo confirmar. **Regla:** todo lo que entrega un modelo delegado se verifica antes de aceptarlo.

## 6. Qué funcionó y debe repetirse
- **Revisión humana en el kanban:** el validador impide cerrar tarjetas sin evidencia, y esa regla detectó trabajo incompleto.
- **Verificar en vez de suponer:** correr los tests, abrir las URLs y mirar las capturas evitó dar por bueno lo que no lo estaba.
- **Scraping ético:** pausas, user-agent identificable y respeto de `robots.txt`. Cuando el SEIA bloqueó, no se evadió, y eso era lo correcto.
- **Trazabilidad por diseño:** cada dato guarda fuente, URL, fecha y hash. Es un activo reutilizable.
- **TDD y pruebas con datos reales** (archivos guardados como fixtures): los parsers se mantuvieron estables.
- **Delegar a un modelo liviano con una cola y reglas fijas**, siempre con revisión posterior.
- **Documentación viva** (bitácora, changelog, ADR): permitió cambiar de modelo y de sesión sin perder el hilo.

## 7. Reglas para la próxima iteración
**Antes de escribir arquitectura, se pasan cuatro puertas (máximo un día en total):**

| Puerta | Pregunta | Prueba mínima | Se detiene si |
|---|---|---|---|
| 1. Demanda | ¿Hay alguien que pague por esto? | 3 señales públicas verificables: ofertas de trabajo, licitaciones, precios de competidores | No hay ninguna |
| 2. Competencia | ¿Ya existe y qué cubre? | Leer la página oficial de 3 competidores y registrar sus funciones | Ya cubren la propuesta sin hueco claro |
| 3. Datos | ¿Se puede acceder, usar y alcanza el volumen? | Para cada fuente: `robots.txt`, términos, licencia y una descarga real con conteo | Una fuente clave está prohibida o el volumen es insuficiente |
| 4. Valor | ¿Se ve algo útil con un prototipo desechable? | Un script y un gráfico con datos reales | Lo que se ve ya está en la fuente original |

**Además:**
- Escribir **criterios de término** el día 1 y revisarlos cada semana.
- **Marcar todo supuesto** y no puntuar nada sin evidencia.
- Construir **un corte vertical mínimo** (fuente real a pantalla) antes de la infraestructura.
- Verificar toda cifra y toda afirmación sobre terceros en su fuente primaria.
- Dar a cada fase un presupuesto de esfuerzo y decidir si seguir al final de cada una.

## 8. Activos que se pueden reutilizar
- **Kanban con revisión humana:** `kanban/` (servidor, validador y reglas de evidencia).
- **Pipeline de datos:** cliente cortés, Bronze/Silver/Gold con cuarentena y procedencia (`ingestion/`).
- **Resolución de entidades con cola de revisión** (`ingestion/resolution.py`).
- **Plantillas y skills:** ADR, ficha de fuente técnico-legal, spike, revisión y documentación viva (`.claude/skills/`, `docs/fuentes/_plantilla.md`).
- **Cola de trabajo para modelos livianos** (`tools/haiku/`).
- **Pre-commit y CI** (gitleaks, ruff, mypy, pytest).
- **Web con visualizaciones a escala y fuente a un clic** (`web/`).

## 9. Opciones abiertas (decisión del usuario)
1. **Congelar** como portafolio. Es lo recomendado hoy.
2. **Probar el comparador sectorial** (T-042) con las puertas 1 y 2 aplicadas a analistas ESG, aseguradoras y periodistas, antes de más código.
3. **Empezar otro proyecto** con las reglas de la sección 7, reutilizando los activos de la sección 8.

## 10. Cómo retomar
1. Leer este documento y [CLAUDE.md](../CLAUDE.md).
2. Leer la bitácora más reciente en `docs/bitacora/`.
3. Abrir el tablero (`python kanban/server.py`) y la tarjeta T-042.
4. Si se retoma el producto, primero resolver las consultas de licencia a SEA y SMA (T-033 y T-041).

## 11. Siguiente iteración
El 2026-12-05 se inició el proyecto **Observatorio de Relaves** aplicando estas reglas: pasó las cuatro puertas antes de escribir código (ver `docs/estudios/2026-12-05-ideas-datos-publicos.md`). Vive en un repositorio aparte: `milenkomilic/observatorio-relaves`.
