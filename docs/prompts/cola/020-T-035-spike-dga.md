# Tarea T-035: spike de la fuente DGA (derechos de agua y datos hidrológicos)

Contexto: lee `CLAUDE.md`, `docs/fuentes/_plantilla.md` y el skill `.claude/skills/spike-fuente/SKILL.md` (sigue sus pasos y prohibiciones). La Dirección General de Aguas (DGA) publica información de derechos de agua y estaciones de monitoreo. Interesa saber si se puede vincular con faenas mineras de la Región de Antofagasta.

Haz esto:
1. Ubica las fuentes públicas oficiales de la DGA (Catastro Público de Aguas, Banco Nacional de Aguas, datos abiertos, mapas) y abre solo páginas públicas. Throttling de 3 s, sin login, sin evadir bloqueos.
2. Crea `docs/fuentes/dga.md` desde la plantilla: acceso (API, descarga o HTML), términos de uso, `robots.txt`, licencia, datos personales (los derechos de agua pueden incluir nombres de personas: indica cómo se minimizan), campos, identificadores para vincular con faena, frecuencia de actualización, riesgos y conclusión.
3. Todo lo no abierto o no confirmado va como `(verificar)`. No inventes URLs.
4. No toques el kanban.
