# Resumen rápido — v0.2

**Idea:** reunir en **una sola ficha por faena minera** toda la información pública que hoy está repartida entre el SEA, la SMA, Sernageomin y la DGA. La ficha incluye indicadores, comparativos y un asistente de IA que siempre cita su fuente.

**Por qué esta opción:**
- **El dolor está documentado públicamente:**
  - Cerca de $93 mil millones CLP en multas a mineras en 10 años.
  - Centinela recibió una multa de $675 MM por fallas en el monitoreo hídrico.
  - Los retrasos en permisos cuestan más de US$ 2.000 millones.
- **Los datos son públicos y de buena calidad**, sobre todo los del SEIA y la SMA.
- **Se diferencia de PIA:** PIA busca en documentos; este proyecto parte de la faena y cruza organismos.
- **Es factible para una persona.**

**Cómo validamos sin usuarios:**
1. Evidencia documental: al menos 2 fuentes por cada problema.
2. Personas proxy construidas a partir de ofertas laborales y memorias anuales.
3. **Casos testigo:** ¿la plataforma habría mostrado señales antes de sanciones reales (Centinela, Gatico)?

**MVP:**
- Región de Antofagasta, con 20 a 30 faenas de cobre.
- Fuentes: SEIA + SMA. Después se suman relaves y, al final, agua.
- Funcionalidades: buscador, ficha 360°, línea de tiempo regulatoria, cargos por componente ambiental, comparativo y chat con citas.

**Stack:** Python/FastAPI · Dagster · PostgreSQL + PostGIS + pgvector · Next.js + MapLibre · Claude · Docker · GitHub Actions.

**Reto técnico n.º 1:** reconocer que la misma faena, con nombres distintos en cada organismo, es una sola (resolución de entidades).

**Próximos 3 pasos (semanas 1–2):**
1. Spike en el SEIA: extraer el proyecto y las RCA de **una** faena (por ejemplo, Centinela).
2. Spike en la SMA: extraer las fiscalizaciones y los procesos sancionatorios de esa misma faena.
3. Vincular ambos resultados y aprobar el ADR-001.

Detalle completo: [`PROYECTO_BASE.md`](PROYECTO_BASE.md)
