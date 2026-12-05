# Modelo de negocio (hipótesis verificables)

> **Resumen:** Hipótesis de negocio (suscripción por organización) con 6 supuestos verificables, sin precios ni cifras de mercado. Bloqueo principal: el uso comercial de los datos no está autorizado. El supuesto S-06 se resolvió: INZAI sí cubre el uso corporativo.

> **Respuesta corta:** sí, el proyecto está pensado como un producto que se pueda vender, pero hoy es un **prototipo de investigación sin clientes**. Este documento ordena qué se vendería, a quién y qué falta confirmar. Todo lo que no está respaldado por una fuente se marca **SUPUESTO**. No hay cifras de mercado ni precios inventados.

## 1. Qué se vendería
Una **suscripción por organización** a una plataforma que consolida, por faena minera, la información pública de cumplimiento ambiental, con la fuente de cada dato.

| Componente | Estado | Valor para el cliente |
|---|---|---|
| Ficha 360° por faena (RCA, fiscalizaciones, sancionatorios, línea de tiempo) | **Existe** (Minera Centinela) | Evita recorrer portales y armar planillas |
| Cada dato con su fuente verificable | **Existe** | Confianza y auditoría |
| Comparativos entre faenas | Planificado | Ubicar a la faena frente a sus pares |
| Alertas de cambios | Planificado | Enterarse antes que la competencia o la prensa |
| Asistente de IA que cita sus fuentes | Planificado | Preguntar en lenguaje natural sin perder trazabilidad |
| Informe descargable | Planificado | Compartir con gerencia y directorio |

## 2. A quién se vendería
Según las [personas proxy](../fuentes/personas-proxy.md), construidas solo con fuentes públicas (avisos de trabajo y prensa del sector):

| Persona | Dolor que la ficha ataca | Evidencia |
|---|---|---|
| P1. Gerente de permisos | No saber qué compromisos de la RCA siguen vigentes en cada faena | Fuentes S1, S3, S7 del documento de personas |
| P2. Ingeniero de permisos sectoriales | Rastrear observaciones y plazos entre servicios | Fuentes S2, S3 |
| P3. Analista de cumplimiento ambiental | Reportar y vigilar cumplimiento con datos dispersos | Fuente S4 (oferta cerrada, solo perfil) |
| Analista de inversión (ESG) | Evaluar riesgo ambiental de una operación | **Sin evidencia**: no se pudo armar la persona (ver pendiente) |

**SUPUESTO:** el comprador es la empresa minera o su consultora ambiental. **Cómo verificarlo sin usuarios:** buscar avisos de trabajo y licitaciones públicas que pidan estas tareas, y revisar quién contrata servicios de monitoreo ambiental.

## 3. Cómo se cobraría (estructura, sin precios)
**SUPUESTO**, a validar antes de fijar números:
- **Gratis:** buscador y ficha básica pública, para dar a conocer el producto.
- **Profesional:** más fichas, comparativos, alertas, historial y asistente.
- **Empresa:** API, informes a medida, múltiples usuarios.

Los **precios no se definen** hoy: no hay datos de disposición a pagar. Se podrían estimar con referentes públicos, pero sin inventar. **Pendiente de investigar** y no se ha hecho.

## 4. Referente y diferenciación
El referente declarado es [INZAI](https://inzai.cl/soluciones/) (PIA y SIGSA). **SUPUESTO:** esta propuesta se diferencia por foco en una vista de cumplimiento por faena, datos 100% públicos y verificables, y citas obligatorias. Falta comparar funciones y precios de INZAI con fuentes abiertas antes de afirmar esto.

## 5. Lo que podría impedir vender (riesgos reales)
| Riesgo | Qué sabemos hoy | Cómo se resuelve |
|---|---|---|
| **Uso comercial de los datos** | La política de `www.sea.gob.cl` exige permiso escrito del SEA para copiar su contenido con fines comerciales. SNIFA no declara licencia ni términos. | T-033: enviar la consulta al SEA (borrador listo: [consulta-sea-oirs.md](../fuentes/consulta-sea-oirs.md)) y consultar a la SMA |
| **SEIA no automatizable** | `robots.txt` con `Disallow: /` | SNIFA como puente, descarga manual o solicitud por Ley 20.285 |
| **Datos personales** | Ley 19.628 y Ley 21.719 | Solo empresas y expedientes públicos; sin personas naturales en el MVP |
| **Sin validación con usuarios** | No hay acceso a clientes | Casos testigo: revisar si, con datos previos, se habría visto una señal antes de una sanción real |

## 6. Cómo validar sin usuarios (experimentos baratos)
1. **Caso testigo:** Centinela, `D-254-2022` (sanción por monitoreo hídrico del EIA de El Tesoro). Ya está cargado, falta medir si la ficha habría mostrado señales antes. Hecho en parte, ver [vínculo](../fuentes/centinela-vinculo.md).
2. **Demostración pública:** una versión de demostración con datos reales de unas pocas faenas. **Necesita tu aprobación** antes de publicarse.
3. **Consultas formales** al SEA y a la SMA sobre la licencia de uso. Las envía el usuario.

## 7. Registro de supuestos
| ID | Supuesto | Cómo se verifica | Estado |
|---|---|---|---|
| S-01 | La empresa minera o su consultora es quien paga | Avisos de trabajo y licitaciones públicas | Sin verificar |
| S-02 | La ficha ahorra tiempo frente a recorrer cuatro portales | Medir pasos y tiempo del recorrido manual vs la ficha (prueba propia) | Sin verificar |
| S-03 | Se puede usar comercialmente la información de SNIFA | Respuesta de la SMA por escrito | Bloqueante |
| S-04 | Se puede usar comercialmente la información del SEA | Respuesta del SEA (T-033) | Bloqueante |
| S-05 | Las alertas tempranas tienen valor | Backtesting de casos testigo | Sin verificar |
| S-06 | INZAI no cubre esta vista | Comparar funciones con fuentes abiertas | **Falso para el uso corporativo** (ver [validación rápida](validacion-rapida.md)) |
