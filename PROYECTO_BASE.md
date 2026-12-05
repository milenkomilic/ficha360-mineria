# Inteligencia Minera con Datos Públicos — Documento Base del Proyecto

> **Versión:** v0.3 (cierre) · **Fecha:** 2026-12-05 · **Estado:** desarrollo comercial congelado
> **Este documento conserva la investigación y el marco originales.** Las secciones 0 a 4 describen lo que se planificó el 2026-12-04, antes de validar. El resultado real está en [`docs/CIERRE_DEL_PROYECTO.md`](docs/CIERRE_DEL_PROYECTO.md).
>
> **Resumen final:** se construyó el flujo completo con datos reales de SNIFA (Bronze, Silver, Gold, API y web). Al validar, la data resultó delgada (144 unidades mineras en Antofagasta, 19 sancionatorios), INZAI ya cubre el uso corporativo y el uso comercial no está autorizado. La matriz de la sección 2 puntuó la disponibilidad de datos sin medirla: es el error principal.
> **Tipo de proyecto:** personal, basado en investigación documental, sin acceso a usuarios ni a faenas.
> **Versión anterior:** [`docs/historial/PROYECTO_BASE_v1.md`](docs/historial/PROYECTO_BASE_v1.md)

### Cambios respecto de v0.1
- **Nuevo contexto:** no hay acceso a usuarios. Las entrevistas se reemplazan por **validación con evidencia documental** y por **casos testigo** (§1.3 y §4.1).
- **Nuevo enfoque:** **consolidación de datos** dispersos alrededor de una arista del negocio minero.
- **Matriz re-ponderada:** los criterios ahora son los de un proyecto individual: evidencia pública del dolor, calidad de los datos y factibilidad para una persona.
- **Decisión propuesta:** **"Ficha 360° de Cumplimiento por Faena"** (§2).
- **Ajustes de ingeniería:** el marco se adapta a un equipo de una persona. Se mantiene una arquitectura robusta, pero con un alcance acotado.

---

## 0. Visión

Consolidar en **una sola vista por faena minera** la información pública que hoy está repartida en 6 o más organismos del Estado (SEA, SMA, Sernageomin, DGA, Cochilco, CMF). Sobre esa vista se agregan indicadores, comparativos y un asistente de IA que **cita siempre su fuente**.

**Referente:** [INZAI](https://inzai.cl/soluciones/) (PIA y SIGSA).
- PIA está orientada a **documentos**: buscar y analizar expedientes y normativa.
- Este proyecto se orienta a **entidades**: parte de la faena y la empresa, y cruza todos los organismos.

### Principios no negociables
1. **Solo datos públicos y obtenidos lícitamente.** Respetamos términos de uso, `robots.txt` y límites de tasa, y preferimos los datos abiertos oficiales.
2. **Trazabilidad total.** Cada dato y cada respuesta de la IA incluyen la fuente, la URL y la fecha de captura.
3. **Datos personales mínimos.** Cumplimos la Ley 19.628 y la Ley 21.719, cuya entrada en vigencia está prevista para diciembre de 2026 (verificar la fecha). El foco está en empresas y faenas, no en personas.
4. **La IA asiste y no decide.** Un cargo formulado no es una sanción firme: el estado procesal se muestra siempre.

---

## 1. Investigación

### 1.1 El dolor, con evidencia pública

| Evidencia | Qué indica | Fuente |
|---|---|---|
| Sanciones de la SMA a mineras por cerca de **$93.065 millones CLP en una década**, con alza en 2024 `(verificar: solo prensa)` | El incumplimiento ambiental tiene un costo alto y creciente | [El Desconcierto (2024)](https://eldesconcierto.cl/2024/12/21/costosa-decada-en-multas-para-mineras-por-no-respetar-medioambiente-montos-equivalen-a-construccion-de-mas-de-66-colegios) |
| Multa de **809 UTA (≈ $675 millones según prensa)** a Minera Centinela por incumplir el **monitoreo hídrico** del EIA del proyecto El Tesoro, clasificación leve (sancionatorio D-254-2022, término 13-01-2026, verificado en SNIFA) | Hay compromisos de la RCA que se "pierden" en la operación, un problema de gestión de información | [DF](https://www.df.cl/empresas/mineria/sma-aplica-multa-a-la-empresa-minera-centinela-tras-constatar), [Reporte Minero](https://www.reporteminero.cl/noticia/noticias/2026/01/sma-multa-minera-centinela-incumplimientos-ambientales-monitoreo-hidrico-el-tesoro) |
| Cargos graves de la SMA contra Codelco Ministro Hales (nov-2026), con riesgo de **revocación de la RCA** | El riesgo regulatorio llega incluso a los actores más grandes | [Emol](https://www.emol.com/noticias/Economia/2026/11/19/1217584/sma-cargos-graves-codelco.html), [Reporte Minero](https://reporteminero.cl/noticia/noticias/2026/11/sma-cargos-codelco-ministro-hales-emisiones-calama) |
| Cargos a Minera Gatico por operar fuera del área autorizada (2026) | Hay desalineamiento entre lo aprobado y lo que se ejecuta | [DF](https://www.df.cl/regiones/tarapaca/empresas/sma-formula-cargos-contra-minera-gatico-por-operar-fuera-del-area) |
| **122 trámites con exceso de plazo** en 40 proyectos mineros; costo de los retrasos estimado sobre **US$ 2.000 millones** (Sofofa y U. de Chile) `(verificar: la fuente citada no trae estas cifras, ver docs/fuentes/verificacion-cifras.md)` | La "permisología" es un dolor sectorial cuantificado | [MCH – PerProMin 2026](https://www.mch.cl/perpromin-2026-que-esta-retrasando-realmente-la-tramitacion-de-los-permisos-sectoriales/), [Reporte Minero](https://www.reporteminero.cl/noticia/videos/2025/09/permisos-sectoriales-frenan-proyectos-mineros) |
| Proyectos greenfield de 8 a 12 años en Chile, contra 4 a 7 años en Australia y Canadá; cientos de permisos por proyecto | Hay que gestionar un gran volumen de obligaciones dispersas | [Consejo Minero](https://consejominero.cl/wp-content/uploads/2026/04/PPT-IMET-JV-10-04-26-FN.pdf), [CNEP](https://cnep.cl/wp-content/uploads/2024/04/Medicion-Tiempos-para-Tramitar-Permisos-de-Inversion-en-Mineria-resumen-ejecutivo.pdf) |
| Ley 21.770, Marco de Autorizaciones Sectoriales (sept-2025) | El sector regulatorio está cambiando y crece la demanda de seguimiento | [UDD](https://derecho.udd.cl/noticias/2026/08/permisos-que-demoran-proyectos-que-se-atrasan-el-verdadero-costo-de-la-burocracia-ambiental/) |
| Plataforma Pública de Relaves de Sernageomin, con **839 depósitos** y datos geo descargables (nov-2026) | Hay datos abiertos nuevos que aún nadie cruza con otros organismos | [Reporte Minero](https://reporteminero.cl/noticia/noticias/2026/11/sernageomin-portal-geomin-plataforma-relaves-839-depositos) |

**Conclusión:** el dolor mejor documentado públicamente es el de **cumplimiento y permisos**. La información de una misma faena está fragmentada entre organismos, y los compromisos se pierden entre la evaluación, la operación y la fiscalización.

> ⚠️ Las cifras provienen de prensa y gremios, con metodologías distintas. Hay que verificarlas en la fuente oficial (SMA, CNEP) antes de usarlas en material externo.

### 1.2 Las 7 opciones (resumen; el detalle está en la v0.1)

| # | Opción | Arista que consolida | Observación v0.2 |
|---|---|---|---|
| 1 | Regulatoria y ambiental | SEIA, SMA, tribunales | El dolor más documentado y datos buenos, pero PIA ya cubre la búsqueda documental |
| 2 | Concesiones | Boletín de Minería, Rol Minero | Poca evidencia pública del dolor y extracción difícil (PDF y datums) |
| 3 | Seguridad, cierre y relaves | Sernageomin | Datos abiertos nuevos (relaves); complementa bien la opción 1 |
| 4 | Mercado e inversión | Cochilco, BCCh, CMF | Mucha competencia global y poca diferenciación |
| 5 | Riesgo territorial | INDH, CONADI, prensa | Alto riesgo ético y datos difíciles; no recomendable para un proyecto individual |
| 6 | Agua | DGA | Dolor real (caso Centinela), pero datos irregulares |
| 7 | Proveedores | Mercado Público, DT, CMF | Factible, pero con dolor menos documentado |

### 1.3 Método de validación sin usuarios

Las entrevistas se reemplazan por tres instrumentos:
1. **Evidencia documental:** cada problema que se ataque debe tener al menos 2 fuentes públicas independientes (prensa, informes de la CNEP, gremios o resoluciones). Se registra en §1.1.
2. **Personas proxy:** perfiles de usuario construidos a partir de ofertas laborales públicas del sector (por ejemplo, "Jefe de Cumplimiento Ambiental"), memorias anuales y reportes de sostenibilidad de las mineras. Se extraen sus tareas reales y las herramientas que se les exigen.
3. **Casos testigo (backtesting):** se toman sanciones reales y se verifica si la plataforma, con los datos públicos disponibles *antes* de la sanción, habría mostrado señales de alerta. Ejemplos: Centinela por monitoreo hídrico y Gatico por operar fuera del área. Es la prueba de valor más fuerte disponible sin clientes.

---

## 2. Matriz re-ponderada (proyecto individual)

Escala de 1 a 5, donde más alto es mejor.

| Criterio (peso) | 1 Regul. | 2 Conces. | 3 Seg/Relaves | 4 Mercado | 5 Territ. | 6 Agua | 7 Proveed. |
|---|---|---|---|---|---|---|---|
| Dolor documentado públicamente (25%) | 5 | 3 | 4 | 2 | 4 | 5 | 3 |
| Disponibilidad y calidad de los datos (25%) | 5 | 3 | 4 | 4 | 2 | 3 | 4 |
| Factibilidad para 1 persona (20%) | 4 | 2 | 4 | 4 | 2 | 3 | 4 |
| Diferenciación frente a lo existente (15%) | 2 | 5 | 4 | 1 | 4 | 4 | 3 |
| Riesgo legal/ético bajo (15%) | 5 | 3 | 5 | 5 | 1 | 4 | 3 |
| **Puntaje** | **4.35** | **3.10** | **4.15** | **3.20** | **2.65** | **3.80** | **3.45** |

### Decisión propuesta (ADR-001): "Ficha 360° de Cumplimiento por Faena"

Combina las **tres opciones mejor evaluadas**: la 1, la 3 y la 6. Toma la fuerza de la opción 1 y resuelve su punto débil, que es la diferenciación:

| PIA (referente) | Ficha 360° (este proyecto) |
|---|---|
| Parte del documento: "busca en el SEIA" | Parte de la **faena**: "todo lo público sobre Centinela, en un lugar" |
| Cubre varios sectores ambientales | **Especializado en minería** (taxonomía de componentes: agua, aire, relaves, cierre) |
| Organiza por organismo | **Cruza organismos**: RCA ↔ fiscalizaciones ↔ sanciones ↔ relaves ↔ agua |
| Usa IA conversacional | Agrega **indicadores cuantitativos y comparativos** entre faenas y empresas |

**Pregunta que responde el producto:** *"¿Cuál es el estado regulatorio público de esta faena y cómo se compara con sus pares?"*

**Usuarios proxy:**
- Jefe de Cumplimiento o Medio Ambiente de una faena, para comparar su situación con la de sus pares y anticipar los focos de fiscalización.
- Gerencia corporativa o directorio, para tener una vista consolidada del portafolio de faenas.
- Analistas ESG, inversionistas y consultoras, para hacer due diligence regulatoria.

### Alcance del MVP
- **Territorio:** Región de Antofagasta.
- **Faenas:** las 20 a 30 faenas de cobre de gran minería.
- **Fuentes:**
  - Fase 1: SEIA (RCA de las faenas) y SMA/SNIFA (fiscalizaciones, procesos sancionatorios, programas de cumplimiento).
  - Fase 2: relaves de Sernageomin.
  - Fase 3: DGA.
- **Fuera del alcance del MVP:** concesiones, prensa, actores sociales y otras regiones.

---

## 3. Marco de trabajo de ingeniería (adaptado a 1 persona)

**Método:** Kanban personal con **ciclos de 2 semanas**. Cada ciclo cierra con una demo grabada y una revisión escrita en `docs/bitacora/`. Las decisiones relevantes se registran como ADR en `docs/adr/`.

```
Investigación → Requerimientos → Arquitectura → Construcción → Pruebas → Despliegue → Revisión ─┐
      ▲                                                                                         │
      └──────────────────────────── (casos testigo + evidencia) ◄───────────────────────────────┘
```

### 3.1 Investigación (fase actual)
- **Entregables:**
  - §1.1 completa.
  - 3 personas proxy.
  - Inventario de fuentes con un **spike técnico** por cada fuente de la fase 1 (§4.2).
  - 3 casos testigo seleccionados.
  - ADR-001 aprobado.
- **Criterio de salida:** se demuestra que se puede extraer y vincular, de forma automatizada, la RCA y los procesos de la SMA de al menos **una faena**.

### 3.2 Requerimientos

**Funcionales (MVP):**

| ID | Historia (usuario proxy) | Criterio de aceptación (resumen) | Prioridad |
|---|---|---|---|
| RF-01 | Como analista, quiero buscar una faena y ver su ficha 360° | Muestra datos de la faena, el titular, sus RCA vigentes, fiscalizaciones y procesos sancionatorios, cada uno con su fuente | Must |
| RF-02 | Como analista, quiero una línea de tiempo regulatoria de la faena | Eventos ordenados por fecha (RCA, fiscalización, cargo, sanción, programa de cumplimiento), cada uno con un enlace a la fuente | Must |
| RF-03 | Como jefe de cumplimiento, quiero ver los cargos por componente ambiental | Clasificación de cargos en agua, aire, residuos, relaves, flora y fauna, entre otros; un experto valida el resultado en el set dorado | Must |
| RF-04 | Como gerente, quiero comparar faenas y titulares | Tabla y gráfico de indicadores: n.º de procesos, multas en UTA, gravedad y estado | Should |
| RF-05 | Como analista, quiero preguntar en lenguaje natural sobre una faena | Respuesta con citas verificables; responde "no tengo información" si no hay respaldo | Should |
| RF-06 | Como usuario, quiero alertas cuando haya un nuevo proceso de la SMA o una nueva resolución para las faenas que sigo | Se notifica en 24 h o menos desde que se publica en la fuente | Could |
| RF-07 | Como analista, quiero ver los depósitos de relaves asociados a la faena en un mapa | Cruce espacial de la faena con el catastro de Sernageomin (fase 2) | Could |

**No funcionales:**

| ID | Atributo | Requerimiento |
|---|---|---|
| RNF-01 | Trazabilidad | El 100% de los registros incluye la fuente, la URL, la fecha de captura y el hash del documento crudo |
| RNF-02 | Frescura | Las fuentes de la fase 1 se actualizan cada 24 h o menos |
| RNF-03 | Calidad de datos | La vinculación faena ↔ expediente tiene una precisión de 95% o más, medida con el set dorado |
| RNF-04 | Calidad de la IA | Precisión de citas de 95% o más; 0 afirmaciones sin fuente en el set de evaluación |
| RNF-05 | Rendimiento | La ficha carga en p95 bajo 2 s; el asistente responde en p95 bajo 15 s |
| RNF-06 | Resiliencia | Un cambio de formato en una fuente pasa a cuarentena, genera una alerta y no corrompe los datos |
| RNF-07 | Reproducibilidad | Todo se levanta con `docker compose up`; la infraestructura está definida como código |
| RNF-08 | Costo | Operación bajo un tope mensual definido (hosting y LLM); se monitorea el costo por consulta |
| RNF-09 | Cumplimiento | Ficha legal por fuente; sin datos personales innecesarios |

### 3.3 Arquitectura

```
FUENTES ── SEIA · SMA/SNIFA · Sernageomin (relaves) · DGA ── (fases)
   │
   ▼
[1] INGESTA        Conector por fuente · scheduler · rate-limit · proveniencia · detección de cambios
   │
   ▼
[2] LAKEHOUSE      Bronze: crudo inmutable (object storage, hash)
                   Silver: parseado + validado por contrato de datos (si falla → cuarentena)
                   Gold:   entidades de dominio vinculadas
   │
   ▼
[3] CONOCIMIENTO   PostgreSQL + PostGIS + pgvector · resolución de entidades (faena/titular)
                   Búsqueda híbrida (texto + vectorial) · grafo relacional faena↔RCA↔proceso
   │
   ▼
[4] SERVICIOS      API (FastAPI) · motor de indicadores · motor de alertas
                   Servicio IA: RAG + herramientas SQL, con citas obligatorias · servidor MCP (opcional)
   │
   ▼
[5] UI             Next.js: buscador · ficha 360° · línea de tiempo · comparativo · mapa · chat
Transversal: observabilidad (OpenTelemetry) · CI/CD (GitHub Actions) · IaC · gobierno de datos
```

**Modelo de dominio (núcleo):**
```
Titular (empresa, RUT) 1─* Faena (nombre, región, sustancia, geometría)
Faena *─* Proyecto SEIA ─1─* RCA ─1─* Compromiso/Componente
Faena (unidad fiscalizable SMA) 1─* Fiscalizacion
Faena 1─* ProcesoSancionatorio 1─* Cargo (componente, gravedad) ─ Sancion (UTA, estado)
Faena *─* DepositoRelave (fase 2) · Faena *─* DerechoAgua (fase 3)
Todo registro → DocumentoFuente (url, fecha_captura, hash, fuente)
```
> El reto técnico central es la **resolución de entidades**: la misma faena aparece con nombres distintos en el SEA, la SMA y Sernageomin. Se resuelve con una tabla maestra `faena_alias`, reglas de vinculación, revisión manual en el MVP y luego un modelo asistido.

**ADRs iniciales:**

| ADR | Decisión | Motivo |
|---|---|---|
| 001 | Producto: Ficha 360° de Cumplimiento por Faena | §2 |
| 002 | Monolito modular (API) y workers de ingesta separados | Simplicidad para 1 persona, con fronteras claras |
| 003 | PostgreSQL + PostGIS + pgvector | Un solo motor para datos relacionales, geo y vectoriales |
| 004 | Bronze en almacenamiento compatible con S3 (SeaweedFS en local) | Reprocesamiento y auditoría |
| 005 | Orquestación con Dagster | Linaje de assets y observabilidad de datos sin infraestructura extra |
| 006 | Python 3.12 + FastAPI · Next.js + TypeScript · MapLibre | Ecosistema de datos e IA |
| 007 | LLM con Claude detrás de una interfaz propia; RAG con citas obligatorias | Calidad con documentos largos; evita el lock-in |
| 008 | Despliegue: docker-compose en una VPS para el MVP; Kubernetes solo si se justifica | Costo y simplicidad |

### 3.4 Construcción
- **Estructura:** monorepo con `/ingestion`, `/api`, `/web`, `/ai`, `/infra`, `/docs` (adr, bitacora, fuentes).
- **Git:** trunk-based, Conventional Commits y PR propios con un checklist (el autor se revisa a sí mismo, con apoyo de IA).
- **Calidad:** ruff, mypy, pytest, eslint, vitest y pre-commit.
- **Definition of Done:**
  - Tests en verde, con cobertura de 80% o más en dominio y parsers.
  - Contrato de datos actualizado.
  - Observabilidad instrumentada.
  - Documentación o ADR si corresponde.
  - Demo funcionando.

### 3.5 Pruebas

| Nivel | Qué valida | Herramientas |
|---|---|---|
| Unitarias | Parsers, normalización, clasificación de cargos | pytest |
| Golden files | Parsers sobre snapshots reales guardados del SEIA y la SMA | pytest + fixtures versionados |
| Contratos de datos | Esquemas, nulos, rangos, unicidad (Silver y Gold) | Pandera / Great Expectations |
| Resolución de entidades | Precisión y recall de la vinculación faena ↔ expedientes | Set dorado etiquetado a mano (~100 pares) |
| Integración | Ingesta → BD → API | Testcontainers |
| E2E | Buscar faena → ficha → línea de tiempo → chat | Playwright |
| Evaluación de IA | Fidelidad, precisión de citas, rechazo sin evidencia | Set de más de 50 preguntas con respuestas verificadas manualmente contra la fuente |
| **Casos testigo** | ¿La plataforma muestra señales previas a sanciones reales? | Escenarios de backtesting (§1.3) |
| Seguridad | Dependencias, SAST, prompt injection contenido en documentos | Dependabot, Semgrep, tests específicos |

### 3.6 Despliegue
- **Pipeline:** lint → tests → build → escaneo → deploy a staging → evals de IA y smoke tests → producción (manual).
- **Entornos:** local (compose), staging y producción.
- **Migraciones:** Alembic.
- **Feature flags:** para la IA.

### 3.7 Operación
- **Dashboard por fuente:** última captura exitosa, n.º de registros, errores, deriva de esquema y registros en cuarentena.
- **Monitoreo del LLM:** costo, latencia, tokens y regresión de las evals.
- **Runbooks:** fuente caída, cambio de formato y dato erróneo publicado.

### 3.8 Gobierno de datos y aspectos legales
- **Ficha legal por fuente:** acceso, términos de uso, presencia de datos personales y frecuencia permitida.
- **Scraping ético:** user-agent identificable, throttling, caché y preferencia por los datos abiertos oficiales.
- **Presentación responsable:** el estado procesal se muestra siempre (cargo, sanción, reclamada o firme), sin juicios de valor ni rankings que puedan ser difamatorios.

---

## 4. Anexos

### 4.1 Casos testigo candidatos

| Caso | Hecho público | Pregunta de backtesting |
|---|---|---|
| Minera Centinela – El Tesoro | Multa de $675 MM por monitoreo hídrico (ene-2026) | ¿Existían compromisos de monitoreo hídrico en la RCA y fiscalizaciones previas visibles? |
| Minera Gatico | Cargos por operar fuera del área (2026) | ¿Se puede cruzar el área autorizada en la RCA con otras fuentes? |
| Minera Candelaria | Programa de cumplimiento ejecutado y proceso cerrado (nov-2026) | ¿La línea de tiempo refleja bien el ciclo completo 2021–2026? |

### 4.2 Inventario de fuentes (a validar con los spikes)

| Fuente | Fase | Acceso esperado | Formato | Datos personales | Spike |
|---|---|---|---|---|---|
| SEIA (proyectos y RCA) | 1 | Web pública | HTML/PDF | Parcial | ⏳ |
| SMA – SNIFA (fiscalizaciones, sancionatorios, PdC) | 1 | Web y datos abiertos (verificar) | HTML/CSV/PDF | Parcial | ⏳ |
| Sernageomin – Plataforma de Relaves | 2 | Descarga geo | SHP/GeoJSON | No | ⏳ |
| Sernageomin – faenas / atlas | 1–2 | Web/visor (verificar) | Geo/tabla | No | ⏳ |
| DGA – Catastro Público de Aguas | 3 | Descarga | XLS/Geo | Sí | ⏳ |
| Tribunales Ambientales | 2 | Web | HTML/PDF | Parcial | ⏳ |

### 4.3 Roadmap (individual, ~12 semanas)

| Semanas | Hito | Entregable verificable |
|---|---|---|
| 1–2 | Spikes SEIA + SMA para 1 faena; ADR-001; personas proxy | Notebook que vincula una faena con sus RCA y procesos |
| 3–4 | Esqueleto: monorepo, compose, CI, BD, Bronze/Silver | `docker compose up` + pipeline en verde |
| 5–6 | Ingesta fase 1 completa + resolución de entidades (20–30 faenas) | Tabla Gold de faenas vinculadas, con su métrica de precisión |
| 7–8 | API + UI: buscador, ficha 360° y línea de tiempo | Demo navegable |
| 9–10 | Clasificación de cargos + comparativo + asistente RAG con citas + evals | Reporte de evals |
| 11–12 | Casos testigo, relaves (fase 2), pulido y documentación | Informe de backtesting + demo pública |

### 4.4 Preguntas abiertas
- [ ] ¿La SMA ofrece hoy datos abiertos descargables o hay que extraerlos de SNIFA? → spike de la semana 1.
- [ ] ¿Cómo se identifica de forma estable una faena entre organismos? (unidad fiscalizable de la SMA, ID de proyecto del SEIA, nombre de Sernageomin)
- [ ] ¿Cuál es el tope de costo mensual para el hosting y el LLM?
- [ ] ¿El proyecto será público (portafolio) o privado?
