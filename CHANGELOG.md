# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Sin publicar]

### Agregado
- Documento base v0.2 (`PROYECTO_BASE.md`) y resumen (`RESUMEN.md`); v0.1 archivada en `docs/historial/`.
- `CLAUDE.md` con reglas de trabajo con IA (T-002).
- Kanban: `kanban/index.html`, `kanban/kanban.json` y `kanban/validate.py`, más un hook PostToolUse en `.claude/settings.json` (T-003).
- Skills del proyecto: kanban, adr, spike-fuente, tdd, revision y doc-viva (T-004).
- Diagrama físico del sandbox local con su mapeo a producción (T-005).
- Diagramas de flujo de datos, de resolución de entidades, de la consulta a la IA y del flujo de desarrollo (T-006).
- ADR 0001–0010 y su plantilla (T-007).
- Plantilla de ficha de fuente y bitácora inicial.

### Seguridad
- `.gitignore` excluye `.env`, `data/` y la configuración local de Claude (T-001).
