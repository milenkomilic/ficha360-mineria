# Ficha 360° de Cumplimiento por Faena

Plataforma que consolida en una vista por faena minera la información **pública y verificable** del SEA (SEIA), la SMA (SNIFA), Sernageomin y la DGA. Incluye indicadores, comparativos y un asistente de IA que siempre cita su fuente.

> Estado: **Fase 0 — Fundaciones**. Todavía no hay código del producto.

## Empezar aquí
| Documento | Para qué |
|---|---|
| [RESUMEN.md](RESUMEN.md) | Vista de una página |
| [PROYECTO_BASE.md](PROYECTO_BASE.md) | Visión, investigación, requerimientos y marco de ingeniería |
| [CLAUDE.md](CLAUDE.md) | Reglas de trabajo con IA |
| [docs/arquitectura/](docs/arquitectura/) | Diagrama físico y diagramas de flujo |
| [docs/adr/](docs/adr/) | Decisiones de arquitectura |

## Kanban
```bash
python -m http.server 8765 --bind 127.0.0.1 -d kanban
# abrir http://127.0.0.1:8765
python kanban/validate.py   # validar kanban.json
```
