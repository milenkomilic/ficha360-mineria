# ADR-0008: Docker Compose en local, portable a la nube

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-013

## Contexto
Por ahora solo existe un sandbox local (Windows 11, Docker Desktop sobre WSL2), pero el diseño debe poder pasar a producción sin rediseño. La nube de destino es agnóstica, con AWS como ejemplo.

## Decisión
- **Local:** Docker Compose con perfiles `core`, `pipeline`, `app` y `observability`, red `back` interna y puertos solo en `127.0.0.1`. Los servicios usan nombres descriptivos: `web-app`, `backend-api`, `database`, `file-storage`, `data-collector`, `pipeline-scheduler`, `pipeline-ui`, `telemetry-collector` y `trace-viewer` (glosario en `docs/arquitectura/diagrama-fisico.md` §1).
- **Portabilidad:** principios 12-factor (configuración por entorno, servicios sin estado, almacenamiento vía API S3 y `DATABASE_URL`), el mismo Dockerfile en todos los entornos e IaC con Terraform cuando exista la nube.
- El mapeo de cada pieza a producción está en `docs/arquitectura/diagrama-fisico.md` §2.

## Consecuencias
- **Positivas:** el entorno local es reproducible; la migración solo cambia configuración e infraestructura.
- **Negativas:** Compose no simula autoescalado ni fallas de red reales.
- **Cómo se verifica:** `docker compose up` desde un clon limpio funciona solo con `.env` completado desde `.env.example`.
