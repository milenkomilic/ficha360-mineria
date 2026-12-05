# Ficha 360° de Cumplimiento por Faena

Consolida en una sola vista por faena minera la información **pública y verificable** que hoy está repartida entre el SEA (SEIA), la SMA (SNIFA), Sernageomin y la DGA. Incluye línea de tiempo, indicadores y, más adelante, un asistente de IA que **siempre cita su fuente**.

> Proyecto personal de investigación, basado solo en datos públicos y lícitos. No hay acceso a usuarios ni a faenas: la validación usa evidencia pública y casos testigo (por ejemplo, Minera Centinela).

[![ci](https://github.com/milenkomilic/ficha360-mineria/actions/workflows/ci.yml/badge.svg)](https://github.com/milenkomilic/ficha360-mineria/actions/workflows/ci.yml)

## Estado
> **Desarrollo comercial congelado (2026-12-05).** Se construyó el flujo completo, pero la validación mostró poca data, un competidor que ya cubre la propuesta y una licencia comercial sin resolver. Léelo en [docs/CIERRE_DEL_PROYECTO.md](docs/CIERRE_DEL_PROYECTO.md).

**Fase 1 (MVP: Región de Antofagasta, cobre).** El flujo completo funciona de punta a punta para el caso Minera Centinela:

| Capa | Qué hay |
|---|---|
| Fuentes | SNIFA (SMA) como fuente automatizada. El SEIA queda fuera: su `robots.txt` prohíbe el acceso automatizado (ver [ficha](docs/fuentes/seia.md)). |
| Ingesta | Cliente con pausas y user-agent identificable, original a Bronze (S3), validación a Silver con cuarentena |
| Datos | PostgreSQL + PostGIS + pgvector, modelo Gold con procedencia obligatoria (fuente, URL, fecha y hash) |
| Resolución de entidades | Alias de faena, puntaje y cola de revisión manual |
| API | FastAPI: búsqueda, ficha y línea de tiempo |
| Interfaz web | Next.js: buscador, ficha 360° y línea de tiempo, con enlace a la fuente en cada dato |
| Pendiente | Mapa, orquestación con Dagster, asistente de IA, otras fuentes |

El tablero del proyecto (`kanban/`) es la fuente de verdad del avance.

## Panel con todos los datos
`docs/panel/index.html` reúne en una sola página los datos acumulados: las 144 unidades mineras de Antofagasta con mapa y tabla, los 19 sancionatorios, el caso Centinela, lo construido y el cierre. Se abre directo en el navegador (el diagrama de la pestaña Proyecto solo se dibuja en el visor de artefactos).
```bash
python tools/analysis/build_panel.py   # regenera el panel (necesita los CSV de SNIFA en data/bronze/snifa/ y la API activa)
```

## Cómo se ve
![Inicio](docs/capturas/01-inicio.png)
![Ficha 360° de Minera Centinela](docs/capturas/02-ficha.png)

Datos reales de Minera Centinela tomados de SNIFA; cada hecho enlaza a su fuente oficial.

## Empezar
Requisitos: Docker Desktop, Python 3.12 y Git.

```bash
# 1. Configuración (los valores de .env.example son ficticios: cámbialos)
cp .env.example .env

# 2. Base de datos y almacén de archivos
docker compose --profile core up -d --build
python -m pip install -r requirements-dev.txt

# 3. Esquema y datos de demostración (fixtures de Minera Centinela)
export DATABASE_URL="postgresql+psycopg://<POSTGRES_USER>:<POSTGRES_PASSWORD>@127.0.0.1:5432/<POSTGRES_DB>"
python -m alembic upgrade head
python -m ingestion.snifa.load_fixtures

# 4. API en http://127.0.0.1:8000  (documentación interactiva en /docs)
python -m uvicorn api.app:app --host 127.0.0.1 --port 8000
```

Prueba rápida: `curl "http://127.0.0.1:8000/faenas?q=centinela"`.

```bash
# 5. Interfaz web en http://127.0.0.1:3000 (necesita la API del paso 4)
cd web && npm install && npm run build && npm run start
npx playwright install chromium && npm run e2e   # prueba E2E del flujo principal
```

## Desarrollo
```bash
python -m pytest -q        # tests (los de integración usan Docker)
python -m mypy             # tipos
ruff check .               # estilo
pre-commit install         # hooks: gitleaks, ruff, mypy, pytest, validador del kanban
```

Los tests se escriben primero (TDD). Los parsers de fuentes se prueban con archivos reales guardados en `tests/fixtures/`.

## Kanban
```bash
python kanban/server.py    # http://127.0.0.1:8765 · arrastra tarjetas: se guardan al instante en kanban.json
python kanban/validate.py  # validar kanban.json
```
Reglas de trabajo con IA (una tarjeta a la vez, evidencia para cerrar, revisión humana): [CLAUDE.md](CLAUDE.md).

## Diagramas
```bash
python tools/diagramas/sync.py                         # copia docs/arquitectura/diagramas/*.mmd a los .md
cd tools/diagramas && npm install && node check.mjs    # valida la sintaxis Mermaid
```

## Estructura
```
api/          API FastAPI (búsqueda, ficha, línea de tiempo)
ingestion/    conectores y parsers de fuentes, Bronze/Silver/Gold, resolución de entidades
infra/        imagen de la base de datos y migraciones Alembic
kanban/       tablero (index.html), servidor, validador y kanban.json
docs/         ADR, arquitectura, fichas de fuente, producto, panel, cierre, bitácora, prompts
tests/        unitarios, de integración, fixtures reales y set dorado
tools/        diagramas, análisis y panel, y cola de trabajo para modelos livianos
web/          interfaz Next.js + prueba E2E con Playwright
ai/           reservado para el asistente de IA
```

## Documentación
| Documento | Para qué |
|---|---|
| [docs/CIERRE_DEL_PROYECTO.md](docs/CIERRE_DEL_PROYECTO.md) | Contexto completo, por qué se detuvo y lecciones |
| [docs/producto/](docs/producto/) | Modelo de negocio y validación rápida |
| [RESUMEN.md](RESUMEN.md) | Vista de una página |
| [PROYECTO_BASE.md](PROYECTO_BASE.md) | Visión, investigación, requerimientos y marco de ingeniería |
| [CLAUDE.md](CLAUDE.md) | Reglas de trabajo con IA y cómo retomar una sesión |
| [docs/arquitectura/](docs/arquitectura/) | Diagrama físico (con glosario de nombres) y diagramas de flujo |
| [docs/adr/](docs/adr/) | Decisiones de arquitectura |
| [docs/fuentes/](docs/fuentes/) | Fichas técnico-legales de cada fuente |
| [docs/bitacora/](docs/bitacora/) | Bitácora de sesiones con "Próximos pasos" |
| [CHANGELOG.md](CHANGELOG.md) | Cambios |

## Principios
Diseño antes que código, TDD, revisión humana, seguridad y privacidad por defecto y documentación viva. Solo datos públicos, scraping ético (`robots.txt`, pausas, user-agent identificable) y ningún secreto en el repositorio.
