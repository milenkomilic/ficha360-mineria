---
name: kanban
description: Crear, mover o actualizar tarjetas del tablero del proyecto en kanban/kanban.json. Usar siempre que se inicie, termine, bloquee o agregue una tarea, o cuando el usuario pida ver o mover el backlog.
---

# Skill: kanban

`kanban/kanban.json` es la **fuente de verdad** del trabajo. `kanban/index.html` es solo una vista y no se edita para cambiar datos.

## Reglas
1. **Human-in-the-loop:** la IA puede mover tarjetas hasta `en-revision`. Solo se registra un movimiento a `hecho` con `"por": "usuario"` cuando el usuario lo pidió **explícitamente en la conversación**. Nunca se infiere.
2. **WIP:** no se superan `meta.wip_en_progreso` tarjetas en `en-progreso`. Si hay que iniciar otra, se pregunta cuál se pausa.
3. **Dependencias:** no se mueve a `en-progreso` una tarjeta cuyo `depende_de` tenga tarjetas que no estén en `hecho`. Antes se avisa al usuario.
4. **Ids:** al crear una tarjeta se usa el siguiente `T-NNN` libre (máximo existente + 1). Nunca se reutilizan ids.

## Pasos
1. Leer `kanban/kanban.json` completo.
2. Aplicar el cambio con Edit, de forma mínima y localizada:
   - **Mover:** cambiar `columna`, agregar una entrada al final de `historial` (`{"fecha","de","a","por","nota"}`, donde `de` es la columna anterior) y actualizar `actualizada`.
   - **Crear:** completar todos los campos (`id, titulo, descripcion, columna, tipo, prioridad, fase, estimacion, refs, criterios, depende_de, creada, actualizada, historial`). El historial inicial lleva `"de": null`.
   - En todos los casos, actualizar `meta.actualizado`.
3. El hook PostToolUse ejecuta `kanban/validate.py`. Si reporta errores, corregirlos antes de seguir. Para validar a mano: `python kanban/validate.py`.
4. Informar al usuario en una línea qué tarjeta cambió y a qué columna.

## Valores válidos
- `columna`: backlog · por-hacer · en-progreso · en-revision · hecho
- `tipo`: investigacion · spike · infra · feature · test · docs · proceso
- `prioridad`: Must · Should · Could · Wont
- `estimacion`: S · M · L · XL
- `por`: ia · usuario
