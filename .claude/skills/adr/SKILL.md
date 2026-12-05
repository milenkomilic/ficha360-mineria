---
name: adr
description: Registrar una decisión de arquitectura, tecnología o proceso como ADR en docs/adr/. Usar antes de introducir una tecnología, patrón o cambio estructural, o al reemplazar una decisión anterior.
---

# Skill: adr

## Cuándo
- Agregar o cambiar una tecnología, un servicio, el modelo de datos troncal, un patrón de integración o una regla de proceso.
- Una decisión que sería costoso revertir o que alguien podría preguntar "¿por qué se hizo así?".

## Pasos
1. Listar `docs/adr/` y revisar si ya existe un ADR sobre el tema. **No duplicar.**
2. Copiar `docs/adr/0000-plantilla.md` a `docs/adr/NNNN-titulo-en-kebab.md`, con el siguiente número libre de 4 dígitos.
3. Completar: contexto (con hechos y enlaces), opciones consideradas (al menos 2), decisión, consecuencias (positivas y negativas) y cómo se verifica.
4. El estado inicial es siempre **`Propuesto`**. Solo el usuario lo cambia a `Aceptado`. Si reemplaza a otro ADR, marcar el anterior como `Reemplazado por NNNN` y enlazarlos entre sí.
5. Actualizar la tabla de índice en `docs/adr/README.md`.
6. Si la decisión afecta los diagramas, invocar el skill `doc-viva`.
7. Agregar el id del ADR en `refs` de la tarjeta del kanban relacionada.

## Calidad
- Ser concreto: "PostgreSQL 16 + PostGIS 3.4 + pgvector", no "una base de datos".
- No afirmar capacidades no verificadas. Lo no confirmado se marca `(verificar)`.
