# ADR-0001: Producto — Ficha 360° de Cumplimiento por Faena

- **Estado:** Aceptado (2026-12-05, aprobado por el usuario al cerrar T-010; evidencia en `docs/fuentes/centinela-vinculo.md`)
- **Fecha:** 2026-12-04
- **Tarjetas:** T-008, T-009, T-010

## Contexto
Se evaluaron 7 opciones (`PROYECTO_BASE.md` §1–2). El dolor mejor documentado públicamente es el de cumplimiento y permisos: multas de la SMA, el caso Centinela y los retrasos en permisos sectoriales. La información de una faena está fragmentada entre el SEA, la SMA, Sernageomin y la DGA. El referente INZAI/PIA ya cubre la búsqueda documental en el SEIA y SNIFA.

## Opciones consideradas
1. **Regulatoria documental (opción 1 pura):** datos excelentes, pero sin diferenciación frente a PIA.
2. **Concesiones (opción 2):** diferenciada, pero con poca evidencia pública del dolor y una extracción difícil.
3. **Ficha 360° por faena (1 + 3 + 6):** se centra en la entidad faena, cruza organismos y agrega indicadores.

## Decisión
Opción 3. MVP en la Región de Antofagasta, con 20 a 30 faenas de cobre y las fuentes SEIA + SMA. Luego relaves de Sernageomin (fase 2) y la DGA (fase 3).

## Consecuencias
- **Positivas:** diferenciación clara; datos públicos de buena calidad; los casos testigo permiten validar sin usuarios.
- **Negativas:** la resolución de entidades entre organismos es el riesgo técnico principal; hay riesgo reputacional si se muestran cargos como sanciones firmes.
- **Cómo se verifica:** T-010 demuestra la vinculación automatizada SEIA ↔ SMA de al menos una faena, con trazabilidad completa.

## Actualización 2026-12-05
Tras la validación rápida (`docs/producto/validacion-rapida.md`) el usuario decidió no continuar el desarrollo comercial. La decisión sigue Aceptada como registro histórico; el contexto y las causas están en `docs/CIERRE_DEL_PROYECTO.md`.
