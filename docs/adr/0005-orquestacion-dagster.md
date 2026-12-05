# ADR-0005: Orquestación de pipelines con Dagster

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-020

## Contexto
Se necesitan ejecuciones programadas, reintentos, linaje entre las capas Bronze, Silver y Gold, y visibilidad del estado de cada fuente (RNF-02, RNF-06).

## Opciones consideradas
1. **Cron + scripts:** mínimo, pero sin linaje ni interfaz de operación.
2. **Airflow:** maduro, pero pesado en local y orientado a tareas, no a datos.
3. **Dagster:** orientado a *assets* (datos), con linaje, chequeos de calidad, interfaz e instalación ligera.
4. **Prefect:** liviano, pero con menos foco en el linaje de assets.

## Decisión
Opción 3. Los assets se definen por capa y fuente, y los asset checks implementan los contratos de datos.

## Consecuencias
- **Positivas:** linaje y estado de frescura visibles; los chequeos de calidad están integrados.
- **Negativas:** curva de aprendizaje y dos contenedores extra (webserver y daemon).
- **Cómo se verifica:** la fase 1 se materializa a diario sin intervención y las fallas se ven en la UI.
