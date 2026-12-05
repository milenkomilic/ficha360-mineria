# ADR-0004: Capa Bronze en object storage compatible con S3

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-013, T-017, T-018

## Contexto
La trazabilidad (RNF-01) exige conservar el documento original de cada dato para poder auditarlo y reprocesarlo cuando cambia un parser.

## Opciones consideradas
1. **Sistema de archivos local:** simple, pero no portable y sin versionado.
2. **Object storage con la API S3:** SeaweedFS en local (MinIO dejó de publicar imágenes oficiales) y S3 (o equivalente) en producción, con la misma interfaz.

## Decisión
Opción 2. Clave de objeto: `bronze/<fuente>/<YYYY>/<MM>/<DD>/<sha256>.<ext>`, con metadatos `url` y `fecha_captura`. El código solo usa la API S3 configurada por `S3_ENDPOINT_URL`.

## Consecuencias
- **Positivas:** inmutable y deduplicado por hash; portable; permite reprocesar.
- **Negativas:** agrega un servicio en local (~200 MB de RAM).
- **Cómo se verifica:** se puede reprocesar Silver completo desde Bronze sin volver a descargar las fuentes.
