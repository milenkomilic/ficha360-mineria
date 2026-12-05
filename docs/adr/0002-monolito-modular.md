# ADR-0002: Monolito modular y workers de ingesta separados

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-013

## Contexto
El proyecto lo desarrolla una sola persona, pero debe poder crecer y desplegarse en la nube. Los microservicios agregan costo operativo (red, despliegue, observabilidad) sin beneficio en esta etapa.

## Opciones consideradas
1. **Microservicios desde el inicio:** escalado independiente, pero con complejidad alta para una persona.
2. **Monolito modular:** un deployable de API con módulos de dominio con fronteras explícitas (`faenas`, `regulatorio`, `ia`, `alertas`), más workers de ingesta separados porque tienen otro ciclo de vida y otros recursos.

## Decisión
Opción 2. Estructura del repositorio: `ingestion/` (worker Dagster), `api/` (FastAPI modular), `web/` (Next.js), `ai/` (prompts, evals), `infra/`, `tests/`. Los módulos se comunican por interfaces internas y no comparten modelos ORM fuera de su módulo.

## Consecuencias
- **Positivas:** simplicidad; la ingesta escala por separado; extraer un módulo después es directo.
- **Negativas:** exige disciplina con las fronteras. Se puede reforzar con import-linter (verificar).
- **Cómo se verifica:** en revisión no aparecen imports cruzados entre módulos de dominio.
