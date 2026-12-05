# Panel del proyecto

> **Resumen:** una sola página con todos los datos acumulados: unidades mineras de Antofagasta, sancionatorios, caso Centinela, lo construido y el cierre.

- **Abrir:** `docs/panel/index.html` en el navegador.
- **Versión publicada (privada, solo el dueño):** https://claude.ai/artifact/1RjTqnfLutvVxijG2SRf5T
- **Datos:** `data.json` (derivado de los CSV de datos abiertos de SNIFA y de la API local).
- **Regenerar:** `python tools/analysis/build_panel.py` con los CSV en `data/bronze/snifa/` y la API activa en `127.0.0.1:8000`.
- `artifact.html` es el mismo panel sin la envoltura HTML, para el visor de artefactos.
