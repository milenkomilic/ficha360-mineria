# ADR-0011: Kanban editable con servidor local y guardado inmediato

- **Estado:** Aceptado (pedido por el usuario el 2026-12-04)
- **Fecha:** 2026-12-04
- **Reemplaza a:** ADR-0009
- **Tarjetas:** T-003

## Contexto
Con ADR-0009 (tablero de solo lectura), el usuario no podía mover tarjetas. Ahora quiere moverlas desde el tablero y que **cada movimiento quede guardado en `kanban.json` de inmediato**, sin perder avances. También la IA edita el mismo archivo, así que hay que evitar que uno sobrescriba los cambios del otro.

## Opciones consideradas
1. **Mantener el tablero de solo lectura:** descartada, porque no cumple lo pedido.
2. **File System Access API:** solo funciona en Chromium y pide permiso en cada sesión.
3. **Servidor local mínimo en Python (sin dependencias):** sirve el tablero y aplica los movimientos sobre el JSON.

## Decisión
Opción 3, implementada en `kanban/server.py`:
- `POST /api/move {id, a, nota, etag}`: el **servidor** aplica el movimiento (el cliente no envía el JSON completo), lo registra con `por: "usuario"`, lo valida con `validate.py` y lo escribe de forma atómica (archivo temporal + reemplazo).
- **Control de concurrencia:** el `etag` es el hash SHA-256 del archivo. Si la IA modificó el JSON después de que el tablero lo cargó, el servidor responde 409 y el tablero se recarga.
- **Tiempo real:** el tablero consulta `GET /api/board` cada 3 s y se redibuja solo cuando el archivo cambió.
- **Seguridad:** escucha solo en `127.0.0.1`, valida los encabezados `Host` y `Origin` (protege contra DNS rebinding y CSRF), exige `application/json` y limita el tamaño del cuerpo.
- La regla de revisión humana se mantiene: los movimientos de la IA (editando el JSON) siguen sin poder llegar a `hecho`.

## Consecuencias
- **Positivas:** el usuario mueve tarjetas arrastrándolas; nada se pierde; el historial queda completo; git versiona el resultado.
- **Negativas:** hay que tener corriendo `python kanban/server.py` mientras se usa el tablero.
- **Cómo se verifica:** probado con curl sobre una copia del tablero: Host u Origin ajenos → 403, etag obsoleto → 409, movimiento válido → 200 con historial `por: usuario`, exceso de WIP → 422.
