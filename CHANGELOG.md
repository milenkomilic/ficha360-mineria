# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Sin publicar]

## [0.1.0] - 2026-12-05 (cierre)

### Agregado
- Panel con todos los datos acumulados (`docs/panel/`, `tools/analysis/build_panel.py`): 144 unidades mineras de Antofagasta, sancionatorios, caso Centinela, proyecto y cierre.
- Resúmenes concisos al inicio de los documentos principales, de las fichas de fuente y de los ADR; `RESUMEN.md` reescrito con el estado final.
- Documento base v0.2 (`PROYECTO_BASE.md`) y resumen (`RESUMEN.md`); v0.1 archivada en `docs/historial/`.
- `CLAUDE.md` con reglas de trabajo con IA (T-002).
- Kanban: `kanban/index.html`, `kanban/kanban.json` y `kanban/validate.py`, más un hook PostToolUse en `.claude/settings.json` (T-003).
- Skills del proyecto: kanban, adr, spike-fuente, tdd, revision y doc-viva (T-004).
- Diagrama físico del sandbox local con su mapeo a producción (T-005).
- Diagramas de flujo de datos, de resolución de entidades, de la consulta a la IA y del flujo de desarrollo (T-006).
- ADR 0001–0010 y su plantilla (T-007).
- Plantilla de ficha de fuente y bitácora inicial.
- `kanban/server.py`: tablero editable con arrastrar y soltar y guardado inmediato en `kanban.json`, con control de conflictos por etag (ADR-0011, T-003).
- Diagramas como fuentes `.mmd` independientes, más `tools/diagramas/sync.py` (mmd → md) y `tools/diagramas/check.mjs` (validador Mermaid) (T-006).
- Glosario de componentes en el diagrama físico (T-005).
- Sección "Cómo retomar una sesión" en `CLAUDE.md`.

- Fichas de fuente `seia.md` y `sma-snifa.md` con fixtures de SNIFA (T-008, T-009).
- Prompts para modelos livianos en `docs/prompts/`.

- Parser de SNIFA y vinculador RCA ↔ sancionatorio con tests (`ingestion/snifa/`, T-010).

- `docker-compose.yml` perfil `core` (database + file-storage), `.env.example`, carpetas `api/ web/ ai/ infra/` (T-013).

- Pre-commit (gitleaks, ruff, mypy estricto, pytest, validador de kanban) y `pyproject.toml` (T-014).

- Modelo Gold y migración Alembic 0001 con tests de integración (Testcontainers) y CI con build de la imagen de base (T-015, T-016).

- Conector SNIFA: cliente con pausas, capa Bronze en S3, contrato Silver con cuarentena y detección de cambio de formato (T-017).

- Parsers de unidad fiscalizable, fiscalización y sancionatorio y carga idempotente a Gold (`ingestion/snifa/gold.py`) con tests de integración (T-018).

- Resolución de entidades faena ↔ nombres de fuente: normalización, puntaje, cola de revisión y `faena_alias`; set dorado inicial de 14 pares (T-019).

- API FastAPI: búsqueda de faenas, ficha y línea de tiempo con fuente en cada dato (T-021).

- Interfaz web Next.js: buscador, ficha 360° y línea de tiempo con fuente en cada dato, y prueba E2E con Playwright (T-022).
- README con arranque verificable y cargador de datos de demostración.

- Demo visual: inicio con explicación del servicio, ficha con cifras clave, línea de tiempo a escala, actividad por año e historia de la multa, con capturas en `docs/capturas/` (T-039).
- Documentos de producto: `docs/producto/modelo-de-negocio.md` y `docs/arquitectura/experiencia-servicio.md` con diagrama 06 (T-037, T-038).

- Validación rápida del producto con datos abiertos de SNIFA y comparación con INZAI (`docs/producto/validacion-rapida.md`, `tools/analysis/`).

- Documento de cierre con el contexto completo, las causas de la decisión y las reglas para la siguiente iteración (`docs/CIERRE_DEL_PROYECTO.md`).

### Cambiado
- Componentes con nombres genéricos y servicios compose descriptivos (`web-app`, `backend-api`, `database`, `file-storage`, `data-collector`, `pipeline-scheduler`, `pipeline-ui`, `telemetry-collector`, `trace-viewer`); el perfil `obs` pasa a `observability` (T-005).
- ADR-0009 queda reemplazado por ADR-0011.

### Corregido
- `file-storage` usa SeaweedFS (MinIO ya no publica imágenes) y la base usa `postgis:16-3.6` (la 3.4 tenía un repositorio retirado) (T-013).
- Diagrama de secuencia roto por un `;` dentro de un mensaje.
- Los diagramas fallaban al abrirse en visores de Mermaid: ahora cada uno es un `.mmd` independiente (T-006).

### Seguridad
- `.gitignore` excluye `.env`, `data/` y la configuración local de Claude (T-001).
