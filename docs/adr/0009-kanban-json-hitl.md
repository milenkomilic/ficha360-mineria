# ADR-0009: Kanban en JSON como fuente de verdad, con revisión humana

- **Estado:** Reemplazado por [ADR-0011](0011-kanban-editable-servidor-local.md) (la vista de solo lectura no permitía mover tarjetas)
- **Fecha:** 2026-12-04
- **Tarjetas:** T-003

## Contexto
El trabajo se coordina entre el usuario y la IA. Se requiere un tablero visual, versionado en git y con revisión humana obligatoria. Un HTML abierto con `file://` no puede escribir archivos.

## Opciones consideradas
1. **A:** servidor local que guarda los cambios hechos desde el HTML.
2. **B:** HTML de solo lectura; la IA actualiza el JSON a pedido del usuario.
3. **C:** File System Access API (solo Chromium y con permisos en cada sesión).

## Decisión
Opción B (elegida por el usuario). `kanban/kanban.json` es la fuente de verdad, `kanban/index.html` es la vista (servida con `python -m http.server`, con opción de abrir el JSON manualmente) y `kanban/validate.py` valida la estructura en cada edición mediante un hook de Claude Code. La IA mueve tarjetas hasta `en-revision`; solo el usuario autoriza pasarlas a `hecho`.

## Consecuencias
- **Positivas:** historial completo en git; cada movimiento queda auditado en `historial`; el validador impide saltarse la revisión humana.
- **Negativas:** el usuario no arrastra tarjetas; los cambios se piden en la conversación.
- **Cómo se verifica:** `python kanban/validate.py` falla si una tarjeta llega a `hecho` con `por: ia`.
