# Registro de decisiones de arquitectura (ADR)

> **Resumen:** 11 decisiones. Aceptadas por el usuario: 0001, 0010 y 0011. Reemplazada: 0009. Propuestas 0002 a 0004, 0006 y 0008: implementadas en lo esencial. Propuestas 0005 (Dagster) y 0007 (IA con citas): no se implementaron.

Cada decisión relevante queda en un archivo `NNNN-titulo.md` (plantilla: `0000-plantilla.md`, skill: `adr`). La IA crea los ADR como **Propuesto** y solo el usuario los marca **Aceptado**.

| ADR | Título | Estado |
|---|---|---|
| [0001](0001-producto-ficha-360.md) | Producto: Ficha 360° de Cumplimiento por Faena | Aceptado (2026-12-05, por el usuario) |
| [0002](0002-monolito-modular.md) | Monolito modular y workers de ingesta separados | Propuesto |
| [0003](0003-postgres-postgis-pgvector.md) | PostgreSQL + PostGIS + pgvector como almacén principal | Propuesto |
| [0004](0004-bronze-object-storage.md) | Bronze en object storage compatible con S3 | Propuesto |
| [0005](0005-orquestacion-dagster.md) | Orquestación con Dagster | Propuesto |
| [0006](0006-stack-aplicacion.md) | Stack: Python/FastAPI y Next.js/TypeScript | Propuesto |
| [0007](0007-llm-claude-rag-citas.md) | LLM con Claude tras una abstracción; RAG con citas obligatorias | Propuesto |
| [0008](0008-despliegue-compose-a-nube.md) | Docker Compose local, portable a la nube | Propuesto |
| [0009](0009-kanban-json-hitl.md) | Kanban en JSON como fuente de verdad, con revisión humana | Reemplazado por 0011 |
| [0010](0010-idioma.md) | Idioma: código en inglés, documentación en español | Aceptado (acordado 2026-12-04) |
| [0011](0011-kanban-editable-servidor-local.md) | Kanban editable con servidor local y guardado inmediato | Aceptado (pedido 2026-12-04) |
