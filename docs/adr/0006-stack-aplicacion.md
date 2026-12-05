# ADR-0006: Stack de aplicación

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-013, T-021, T-022

## Contexto
El entorno disponible tiene Python 3.12.10 y Node v24.22.1. El dominio es intensivo en datos e IA, y la interfaz necesita mapas y tablas.

## Decisión
- **Backend e ingesta:** Python 3.12, FastAPI, SQLAlchemy 2 + Alembic, Pydantic v2, pytest. Calidad con ruff y mypy. Gestor de dependencias: uv (verificar disponibilidad).
- **Frontend:** Next.js + TypeScript, MapLibre GL para mapas, vitest + Playwright.
- **Contrato entre backend y frontend:** OpenAPI generado por FastAPI y cliente TypeScript generado a partir de él.

## Consecuencias
- **Positivas:** ecosistema líder en datos e IA; tipos de extremo a extremo vía OpenAPI.
- **Negativas:** dos lenguajes que mantener.
- **Cómo se verifica:** la CI falla si el cliente generado no coincide con la API.
