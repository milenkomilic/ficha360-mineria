# Cómo funciona el servicio

> **Resumen:** Recorrido de punta a punta del servicio con cada paso marcado Hoy o Planificado. Hoy funcionan buscar una faena, abrir su ficha y ver la fuente de cada dato.

Recorrido de punta a punta, de la fuente pública al cliente. Marca qué existe hoy y qué está planificado.

<!-- diagrama:06-experiencia-servicio.mmd -->
```mermaid
flowchart LR
  subgraph FUENTES["1. Fuentes públicas"]
    SNIFA["SNIFA (SMA)<br/>RCA, fiscalizaciones,<br/>sancionatorios · HOY"]
    OTRAS["Sernageomin y DGA<br/>relaves y agua · PLANIFICADO"]
    SEIAM["SEIA<br/>descarga manual o por<br/>solicitud formal · MANUAL"]
  end
  subgraph PLAT["2. La plataforma (lo que se construye)"]
    COL["Recolector<br/>pausas, originales guardados"]
    GOLD[("Base de datos<br/>una ficha por faena<br/>cada dato con su fuente")]
    IA["Asistente de IA<br/>responde citando la fuente<br/>PLANIFICADO"]
    ALERT["Alertas<br/>cambios en una faena<br/>PLANIFICADO"]
  end
  subgraph USO["3. Lo que ve el cliente"]
    BUSCA["Buscar faena"]
    FICHA["Ficha 360°<br/>línea de tiempo, multas,<br/>fiscalizaciones, RCA · HOY"]
    COMP["Comparar faenas<br/>PLANIFICADO"]
    INFORME["Informe descargable<br/>con fuentes PLANIFICADO"]
  end
  SNIFA --> COL
  OTRAS -.-> COL
  SEIAM -.-> GOLD
  COL --> GOLD
  GOLD --> FICHA
  GOLD --> IA
  GOLD --> ALERT
  BUSCA --> FICHA
  FICHA --> COMP
  FICHA --> INFORME
  IA --> FICHA
  ALERT -.-> FICHA
```
<!-- /diagrama -->

## Un día de uso (persona proxy P3, analista de cumplimiento ambiental)
Basado en [personas-proxy.md](../fuentes/personas-proxy.md). Los pasos 1 a 3 **funcionan hoy** con datos reales de Minera Centinela; el resto es el mock-up de lo que sigue.

| # | Qué hace la persona | Qué hace la plataforma | Estado |
|---|---|---|---|
| 1 | Escribe «centinela» en el buscador | Busca la faena y la lista | Hoy |
| 2 | Abre la ficha de Minera Centinela | Muestra 32 RCA, 6 fiscalizaciones y el sancionatorio `D-254-2022` (809 UTA, pagado) | Hoy |
| 3 | Hace clic en «fuente» de la multa | Abre la ficha oficial en `snifa.sma.gob.cl` (cada dato lleva URL, fecha de captura y hash) | Hoy |
| 4 | Le pregunta al asistente «¿qué compromisos de agua tiene esta faena?» | Responde solo con lo que está en las fuentes y cita cada afirmación; si no hay evidencia, lo dice | Planificado (T-025) |
| 5 | Compara Centinela con otras faenas de la región | Tabla comparativa de multas y fiscalizaciones | Planificado (T-024) |
| 6 | Se suscribe a alertas | Avisa cuando SNIFA publica algo nuevo sobre la faena | Planificado (T-026) |
| 7 | Descarga un informe para su gerente | PDF con los datos y sus fuentes | Planificado |

## Qué hace distinto a este servicio
- **Cada dato cita su fuente:** URL oficial, fecha de captura y hash del documento original. El cliente puede verificarlo.
- **Una sola vista por faena:** hoy la persona recorre varios portales (SEA, SMA, Sernageomin, DGA) y arma planillas a mano.
- **Solo datos públicos y lícitos:** sin acceso a información interna de las empresas.

## Lo que todavía no es verdad (límites honestos)
- El SEIA no se consulta de forma automática: su `robots.txt` lo prohíbe ([ficha](../fuentes/seia.md)).
- No hay clientes ni validación con usuarios: las necesidades salen de fuentes públicas ([personas proxy](../fuentes/personas-proxy.md)).
- Vender el servicio requiere confirmar la licencia de uso comercial de los datos ([modelo de negocio](../producto/modelo-de-negocio.md)).
