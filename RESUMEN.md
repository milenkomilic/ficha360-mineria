# Resumen final

> **Estado (2026-12-05):** desarrollo comercial **congelado**. El detalle completo está en [docs/CIERRE_DEL_PROYECTO.md](docs/CIERRE_DEL_PROYECTO.md).

**Idea:** una ficha por faena minera que reúne la información pública de fiscalización ambiental (RCA, fiscalizaciones y sanciones) con la fuente de cada dato.

**Qué se logró**
- Flujo completo y verificable con datos reales de la SMA: recolector ético, capas Bronze, Silver y Gold, API y web.
- Caso testigo Minera Centinela: 32 RCA, 6 fiscalizaciones y el sancionatorio `D-254-2022` (809 UTA) vinculado a la RCA 31/1997.
- 49 tests, CI en verde, tablero con revisión humana y 11 decisiones de arquitectura documentadas.
- Un panel con todos los datos acumulados: `docs/panel/`.

**Qué mostró la validación**
- **Data delgada:** 144 unidades mineras en Antofagasta, 19 sancionatorios y solo 17 fichas con datos ricos.
- **Competencia:** INZAI (SIGSA y PIA) ya cubre el uso corporativo; el SEA ofrece un buscador con IA gratuito.
- **Legal:** el uso comercial de los datos no está autorizado, y el `robots.txt` del SEIA prohíbe el acceso automatizado.

**Decisión:** no seguir con el producto de pago. Queda como portafolio y base reutilizable. La única apuesta abierta es un comparador sectorial para públicos externos a la empresa (tarjeta T-042), sin validar.

**Lección principal:** antes de diseñar, pasar cuatro puertas (demanda, competencia, datos y valor) y escribir los criterios de término el día 1.

**Documentos clave**
| Documento | Para qué |
|---|---|
| [docs/CIERRE_DEL_PROYECTO.md](docs/CIERRE_DEL_PROYECTO.md) | Contexto, causas y lecciones |
| [docs/producto/validacion-rapida.md](docs/producto/validacion-rapida.md) | Las tres pruebas con números |
| [docs/producto/modelo-de-negocio.md](docs/producto/modelo-de-negocio.md) | Hipótesis de negocio y supuestos |
| [PROYECTO_BASE.md](PROYECTO_BASE.md) | Investigación y marco de ingeniería originales |
| [README.md](README.md) | Cómo ejecutarlo |
