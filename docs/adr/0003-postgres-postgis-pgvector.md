# ADR-0003: PostgreSQL + PostGIS + pgvector como almacén principal

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-013, T-016

## Contexto
Se necesitan datos relacionales (faenas, procesos), geoespaciales (faenas, relaves, cuencas) y vectoriales (búsqueda semántica para RAG). Tener tres motores distintos multiplica la operación.

## Opciones consideradas
1. **Postgres + base vectorial dedicada (Qdrant u otra) + Elasticsearch:** potente, pero con tres sistemas que operar.
2. **PostgreSQL 16 con PostGIS y pgvector:** un solo motor, con búsqueda de texto completo nativa.

## Decisión
Opción 2. Imagen local propia basada en `postgis/postgis:16-3.4` más el paquete `postgresql-16-pgvector` (versiones a verificar en T-013). Bases separadas: `ficha360` (aplicación) y `dagster` (orquestador).

## Consecuencias
- **Positivas:** una sola tecnología; joins entre geo, relacional y vector; servicios administrados disponibles (por ejemplo, RDS).
- **Negativas:** a gran escala vectorial puede requerir un motor dedicado; se reevaluará con métricas.
- **Cómo se verifica:** con el volumen del MVP, la búsqueda híbrida tiene un p95 menor a 2 s.
