---
name: doc-viva
description: Mantener la documentación viva sincronizada con el código, actualizando diagramas Mermaid, CHANGELOG.md, la bitácora diaria y las referencias cruzadas. Usar al cerrar una tarea o tras cualquier cambio de arquitectura, flujo o estructura.
---

# Skill: doc-viva

## Pasos
1. **Diagramas:** si el cambio afecta los contenedores, puertos, redes, volúmenes o flujos, actualizar `docs/arquitectura/diagrama-fisico.md` y/o `docs/arquitectura/diagramas-flujo.md`. Los diagramas describen **lo que existe o está decidido**; lo futuro se marca como `(planificado)`.
2. **CHANGELOG.md:** agregar la entrada bajo `## [Sin publicar]` en la categoría que corresponda (Agregado, Cambiado, Corregido, Eliminado, Seguridad), citando el id de la tarjeta.
3. **Bitácora:** en `docs/bitacora/YYYY-MM-DD.md` (crearla si no existe), registrar las tarjetas trabajadas, las decisiones, los problemas encontrados y los próximos pasos. Ser breve y factual.
4. **Referencias cruzadas:** si cambió algo descrito en `CLAUDE.md`, `PROYECTO_BASE.md`, `RESUMEN.md` o `README.md` (estructura, comandos, stack), actualizarlo.
5. **Validación Mermaid:** revisar que cada bloque de Mermaid tenga una sintaxis válida (ids sin espacios y etiquetas con caracteres especiales entre comillas).

## Principio
La documentación se actualiza **en el mismo commit** que el cambio que describe. Si hay diferencias entre el código y los documentos, se considera un bug.
