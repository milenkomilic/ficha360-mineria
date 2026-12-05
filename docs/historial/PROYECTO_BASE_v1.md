# Inteligencia Minera con Datos Públicos — Documento Base del Proyecto

> **Estado:** Borrador v0.1 · **Fecha:** 2026-12-04 · **Fase actual:** Descubrimiento / selección de solución
> **Propósito:** recoger aquí la investigación, la decisión de producto y el marco de ingeniería. Este documento se actualiza a medida que conversamos y tomamos decisiones.

---

## 0. Visión

Construir una **plataforma de inteligencia basada en datos públicos** para grandes conglomerados mineros. La plataforma recopilará, normalizará y relacionará información pública, legal y verificable, y la entregará mediante búsqueda, alertas, paneles y un asistente de IA con citas a la fuente.

**Referente:** [INZAI](https://inzai.cl/soluciones/) ofrece:
- **PIA:** IA sobre SEIA, SNIFA, guías y normativa ambiental, con conectores para ChatGPT y Copilot.
- **SIGSA:** seguimiento de compromisos de las RCA, con mapas, calendarios y alertas.

Su patrón es **fuentes públicas fragmentadas → ingesta → estructura → IA con trazabilidad → flujo de trabajo del cliente**. Ese es el patrón que replicamos, aplicado al dominio minero.

### Principios no negociables
1. **Solo datos públicos y obtenidos lícitamente.** Respetamos términos de uso, `robots.txt` y límites de tasa, y preferimos APIs y descargas oficiales.
2. **Trazabilidad total.** Cada dato y cada respuesta de la IA cita su fuente, la fecha de captura y la URL original.
3. **Datos personales mínimos.** Cumplimos la Ley 19.628 y la **Ley 21.719**, la nueva ley de protección de datos personales, cuya entrada en vigencia está prevista para diciembre de 2026 (fecha por confirmar con un asesor legal). Ejemplo: los titulares de concesiones o de derechos de agua pueden ser personas naturales.
4. **La IA asiste y no decide.** Las respuestas son verificables y la decisión queda en manos del usuario experto.

---

## 1. Investigación: 7 opciones de solución

Cada opción indica: el problema que resuelve, las fuentes públicas que usaría, las funcionalidades clave, su diferenciación y sus riesgos.

### Opción 1 — Inteligencia Regulatoria y Ambiental Minera ("PIA minero")
- **Problema:** los equipos de medio ambiente y de asuntos legales revisan a mano miles de expedientes del SEIA, procesos sancionatorios de la SMA y normativa, para anticipar exigencias y comparar su proyecto con proyectos similares.
- **Fuentes:**
  - SEIA (RCA, ICSARA, adendas, PAC, consulta indígena).
  - SMA/SNIFA (fiscalizaciones y sanciones).
  - Tribunales Ambientales.
  - Ley Chile (BCN) y proyectos de ley.
  - Guías del SEA.
- **Funcionalidades:**
  - Benchmark de observaciones ICSARA por tipología minera (relaves, rajo, desaladoras).
  - Predicción de las observaciones probables de la autoridad.
  - Seguimiento de los compromisos de la RCA.
  - Alertas normativas.
- **Diferenciación:** especialización vertical en minería, con una taxonomía minera propia: componentes, sustancias y etapas.
- **Riesgos:** **es la opción con más competencia directa** (INZAI/PIA ya cubre la mayor parte); diferenciarse exigiría mucha profundidad sectorial.

### Opción 2 — Inteligencia de Propiedad Minera (concesiones)
- **Problema:** saber quién tiene qué concesión y dónde, si se superpone con otras, cuándo vencen sus patentes y qué movimientos hace la competencia. Hoy esa información está dispersa.
- **Fuentes:**
  - Catastro y Rol Minero de Sernageomin.
  - **Boletín Oficial de Minería**: pedimentos, manifestaciones y mensuras.
  - Tesorería (pago de patentes, remates de concesiones impagas).
  - Juzgados de Letras (vía PJUD).
- **Funcionalidades:**
  - Mapa de concesiones en tiempo casi real.
  - Alertas de pedimentos nuevos cerca de las faenas del cliente.
  - Detección de superposiciones.
  - Seguimiento de remates.
  - Perfil de la actividad de cada competidor.
- **Diferenciación:** casi no hay competencia con IA moderna, y el problema es muy concreto y "doloroso" para las áreas de exploración y legales.
- **Riesgos:**
  - El Boletín se publica en PDF poco estructurado, lo que vuelve compleja la extracción.
  - Hay datos personales de titulares que son personas naturales.
  - La cartografía exige conversión de coordenadas (PSAD56 y SAD69 a WGS84).

### Opción 3 — Seguridad, Cierre y Relaves (cumplimiento operacional)
- **Problema:** dar seguimiento a la fiscalización de seguridad minera, a la accidentabilidad del sector, a los planes de cierre (Ley 20.551) y al riesgo de los depósitos de relaves.
- **Fuentes:**
  - Sernageomin: estadísticas de accidentabilidad, **Plataforma Pública de Relaves** con el catastro 2026 de 839 depósitos y datos geoespaciales descargables, y resoluciones de planes de cierre.
  - DS 132 y DS 248.
  - SUSESO.
- **Funcionalidades:**
  - Benchmark de accidentabilidad por empresa y tipo de faena.
  - Mapa de riesgo de relaves (exposición de poblaciones y cauces).
  - Seguimiento de las garantías de cierre.
  - Asistente normativo de seguridad.
- **Diferenciación:** combina ESG y seguridad, con un dataset nuevo y abierto (relaves).
- **Riesgos:** menor volumen de datos estructurados de seguridad por faena, y parte de la información requiere solicitudes por Ley 20.285 de Transparencia.

### Opción 4 — Inteligencia de Mercado e Inversión Minera
- **Problema:** las áreas comerciales y de estrategia necesitan una vista consolidada de precios, producción, exportaciones, cartera de proyectos y movimientos de los pares.
- **Fuentes:**
  - Cochilco: precios, anuarios y **catastro de inversiones**, con una cartera cercana a US$ 68 mil millones a 2030.
  - Banco Central (API BDE).
  - Aduanas: exportaciones por glosa.
  - CMF: hechos esenciales y estados financieros.
  - Reportes de USGS y de bolsas internacionales.
  - Coordinador Eléctrico Nacional (costos de energía).
- **Funcionalidades:**
  - Dashboard de mercado.
  - Seguimiento de la cartera de proyectos por etapa.
  - Resúmenes con IA de los hechos esenciales de la competencia.
  - Comparación de costos energéticos.
- **Diferenciación:** consolidación y narrativa automática.
- **Riesgos:**
  - Compite con proveedores globales consolidados (S&P, Wood Mackenzie, CRU).
  - Los datos más valiosos (precios LME en tiempo real) son de pago.

### Opción 5 — Riesgo Territorial y Licencia Social
- **Problema:** los conflictos socioambientales, la consulta indígena y la oposición comunitaria retrasan o detienen proyectos. Las empresas necesitan anticiparse.
- **Fuentes:**
  - Mapa de Conflictos Socioambientales del INDH.
  - Consulta indígena y PAC del SEIA.
  - CONADI (Áreas de Desarrollo Indígena, ADI).
  - Áreas protegidas (MMA, SIMBIO).
  - Censo e indicadores comunales del INE.
  - Prensa regional (RSS) y votaciones de los Concejos Municipales.
  - Recursos de protección (PJUD).
- **Funcionalidades:**
  - Índice de riesgo territorial por polígono.
  - Mapa de actores y de su historial.
  - Monitoreo de prensa con análisis de sentimiento.
  - Alertas tempranas.
- **Diferenciación:** alto valor estratégico para la gerencia; combina un grafo de actores con información geoespacial.
- **Riesgos:**
  - **Sensibilidad ética y reputacional:** debe tener un enfoque de diálogo y nunca de vigilancia de personas o comunidades.
  - Hay datos personales de dirigentes.
  - Requiere un marco ético explícito.

### Opción 6 — Inteligencia Hídrica para Minería
- **Problema:** el agua es la principal restricción operacional en el norte. Las empresas necesitan entender los derechos de agua, la disponibilidad, los decretos de escasez y la competencia por el recurso.
- **Fuentes:**
  - DGA: Catastro Público de Aguas, estaciones fluviométricas y de pozos, decretos de escasez y zonas de prohibición.
  - CNR.
  - Ley 21.435 (reforma del Código de Aguas).
  - SISS.
  - Proyectos de desaladoras en el SEIA.
- **Funcionalidades:**
  - Mapa de derechos y usos de agua por cuenca.
  - Alertas de solicitudes de derechos cercanas a la faena.
  - Monitoreo de niveles de acuíferos.
  - Seguimiento de las obligaciones de la RCA asociadas al agua.
- **Diferenciación:** es un nicho crítico y poco atendido, con datos públicos bastante buenos.
- **Riesgos:** la calidad y la actualización de los datos de la DGA son irregulares, y el catastro está incompleto.

### Opción 7 — Inteligencia de Abastecimiento y Proveedores Mineros
- **Problema:** las mineras y sus proveedores necesitan visibilidad de licitaciones, desempeño de proveedores y riesgos de la cadena de suministro.
- **Fuentes:**
  - ChileCompra (API de Mercado Público), con las licitaciones de Codelco, Enami y organismos públicos.
  - Portales de licitación de las mineras privadas que sean públicos.
  - Registro de empresas (Diario Oficial).
  - Situación tributaria en el SII.
  - Dirección del Trabajo (multas laborales).
  - Sanciones de la SMA y de la CMF.
- **Funcionalidades:**
  - Due diligence automatizada de proveedores (sanciones, multas, juicios).
  - Radar de licitaciones.
  - Scoring de riesgo de contratistas.
- **Diferenciación:** sirve tanto a las mineras (compras y riesgo) como a los proveedores, lo que permite dos mercados.
- **Riesgos:**
  - Muchas licitaciones privadas no son públicas.
  - El scoring de personas o empresas requiere cuidado legal (Ley 21.719 y la regla de no discriminación arbitraria).

---

## 2. Matriz de evaluación

Escala de 1 a 5, donde un número más alto es mejor. En "Competencia", 5 significa poca competencia.

| Criterio (peso) | 1 Regulatoria | 2 Concesiones | 3 Seguridad/Relaves | 4 Mercado | 5 Territorial | 6 Hídrica | 7 Proveedores |
|---|---|---|---|---|---|---|---|
| Dolor del cliente (25%) | 5 | 4 | 4 | 3 | 5 | 5 | 3 |
| Disponibilidad de datos públicos (20%) | 5 | 4 | 3 | 4 | 3 | 3 | 4 |
| Competencia baja (20%) | 1 | 5 | 4 | 2 | 4 | 4 | 3 |
| Factibilidad técnica para un MVP (15%) | 4 | 3 | 3 | 4 | 2 | 3 | 4 |
| Riesgo legal/ético bajo (10%) | 5 | 3 | 5 | 5 | 2 | 4 | 3 |
| Potencial de expansión (10%) | 4 | 4 | 3 | 3 | 4 | 4 | 4 |
| **Puntaje ponderado** | **3.95** | **3.95** | **3.65** | **3.35** | **3.55** | **3.90** | **3.45** |

**Lectura preliminar:**
- **Opción 2 (Concesiones)** y **Opción 6 (Hídrica)** combinan un dolor real con poca competencia.
- La **Opción 1** empata en el primer lugar, pero solo porque el dolor del cliente y la disponibilidad de datos compensan una competencia muy fuerte (nota 1): tiene un competidor directo. Conviene usarla como **módulo complementario a futuro** (vía MCP o un partner) y no como núcleo del producto.

**Hipótesis de producto a validar:** un núcleo de **"Inteligencia Territorial Minera"** que empiece con un MVP de la Opción 2 (concesiones) y agregue luego capas de agua (6), relaves (3) y riesgo territorial (5) sobre el mismo motor geoespacial y el mismo grafo. Todas comparten la pregunta **"¿qué pasa alrededor de mi faena?"**.

> ⚠️ Los pesos y las notas son preliminares. Debemos validarlos con 5 a 10 entrevistas a usuarios objetivo (exploración, legal minero, medio ambiente, asuntos públicos) antes de cerrar la decisión (ver §4.1).

---

## 3. Marco de trabajo de ingeniería

Usamos un ciclo **iterativo e incremental**: Shape Up y Scrum ligero, con ciclos de 2 semanas. El trabajo avanza por estas fases y vuelve atrás cuando hace falta:

```
 Descubrimiento → Requerimientos → Arquitectura → Construcción → Pruebas → Despliegue → Operación → Feedback ─┐
       ▲                                                                                                    │
       └────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.1 Fase de Descubrimiento
- **Entregables:**
  - Entrevistas a usuarios (guion en §4.1).
  - Mapa de fuentes de datos, con un inventario en §4.2.
  - Análisis legal de cada fuente (términos de uso y presencia de datos personales).
  - Decisión de la opción, registrada como ADR-001.
- **Criterio de salida:** una opción elegida, de 3 a 5 casos de uso priorizados y las fuentes del MVP validadas técnicamente con un spike de extracción.

### 3.2 Toma de Requerimientos
- **Formato:**
  - Historias de usuario: *Como [rol], quiero [acción], para [beneficio]*.
  - Criterios de aceptación en Gherkin (Dado / Cuando / Entonces).
- **Priorización:** MoSCoW, más una estimación del esfuerzo.
- **Plantilla RF:**

| ID | Historia | Criterios de aceptación | Prioridad | Fuente de datos |
|---|---|---|---|---|
| RF-001 | Como geólogo de exploración, quiero recibir una alerta cuando se publique un pedimento a menos de X km de mis concesiones | Dado un pedimento nuevo en el Boletín… | Must | Boletín Oficial de Minería |

- **Requerimientos no funcionales (RNF) iniciales:**

| ID | Atributo | Requerimiento |
|---|---|---|
| RNF-01 | Trazabilidad | El 100% de los registros y de las respuestas de la IA incluye la fuente, la URL y la fecha de captura |
| RNF-02 | Frescura | Las fuentes críticas se actualizan cada 24 h o menos |
| RNF-03 | Disponibilidad | 99.5% mensual para la API y la UI |
| RNF-04 | Latencia | Búsqueda p95 bajo 2 s; respuesta de la IA p95 bajo 15 s |
| RNF-05 | Seguridad | SSO (OIDC), RBAC, aislamiento multi-tenant, cifrado en tránsito y en reposo |
| RNF-06 | Calidad de la IA | Exactitud de citas de 95% o más en el set de evaluación; tasa de alucinación medida |
| RNF-07 | Cumplimiento | Registro de tratamiento de datos personales, minimización y derechos ARCO+ (Ley 21.719) |
| RNF-08 | Observabilidad | Logs, métricas y trazas en el 100% de los servicios y pipelines |
| RNF-09 | Resiliencia de ingesta | Un cambio en una fuente se detecta con una alerta y no corrompe datos (cuarentena) |

### 3.3 Arquitectura (alto nivel)

```
┌──────────────────────────── FUENTES PÚBLICAS ────────────────────────────┐
│ Sernageomin · Boletín Minería · SEIA · SMA · DGA · Cochilco · CMF · BCN │
└───────────────┬──────────────────────────────────────────────────────────┘
                ▼
┌─ 1. INGESTA ─────────────────────────────────────────────────────────────┐
│ Conectores por fuente (API / descarga / scraping ético) · scheduler      │
│ Rate limiting · registro de proveniencia · detección de cambios          │
└───────────────┬──────────────────────────────────────────────────────────┘
                ▼
┌─ 2. LAKEHOUSE (Medallion) ───────────────────────────────────────────────┐
│ Bronze: crudo inmutable (PDF/HTML/JSON) en object storage, versionado    │
│ Silver: parseado, normalizado, validado (contratos de datos), geo-WGS84  │
│ Gold:  entidades de dominio (Concesión, Titular, Faena, Derecho Agua…)   │
└───────────────┬──────────────────────────────────────────────────────────┘
                ▼
┌─ 3. CAPA DE CONOCIMIENTO ────────────────────────────────────────────────┐
│ PostgreSQL + PostGIS (relacional/geo) · Índice vectorial (pgvector)      │
│ Grafo de entidades (relaciones empresa–concesión–proyecto–sanción)      │
│ Búsqueda híbrida (BM25 + vectorial) · Resolución de entidades           │
└───────────────┬──────────────────────────────────────────────────────────┘
                ▼
┌─ 4. SERVICIOS ───────────────────────────────────────────────────────────┐
│ API REST/GraphQL · Motor de alertas · Servicio IA (RAG + agentes con     │
│ herramientas y citas) · Servidor MCP (para Claude/Copilot/ChatGPT)       │
└───────────────┬──────────────────────────────────────────────────────────┘
                ▼
┌─ 5. EXPERIENCIA ─────────────────────────────────────────────────────────┐
│ Web app (mapa, buscador, fichas, dashboards, chat) · Email/Teams alerts  │
└──────────────────────────────────────────────────────────────────────────┘
 Transversal: IAM multi-tenant · Observabilidad · CI/CD · IaC · Gobierno de datos
```

**Decisiones de arquitectura iniciales.** Cada una se formalizará como ADR en `/docs/adr/`.

| ADR | Decisión propuesta | Motivo |
|---|---|---|
| 001 | Opción de producto | Pendiente: se decide con la §2 y las entrevistas |
| 002 | Monolito modular para la API y workers separados para la ingesta | Simplicidad en el MVP, con fronteras claras para extraer servicios más adelante |
| 003 | PostgreSQL + PostGIS + pgvector como almacén principal | Un solo motor para datos relacionales, geoespaciales y vectoriales; menos complejidad operativa |
| 004 | Object storage (S3-compatible) para Bronze, inmutable y versionado | Reprocesamiento y auditoría |
| 005 | Orquestación con Dagster (o Prefect) | Linaje de assets, reintentos y observabilidad de datos |
| 006 | Backend en Python (FastAPI) y frontend en TypeScript (Next.js), con MapLibre para mapas | Ecosistema de datos e IA, y mapas open source |
| 007 | LLM con Claude (Anthropic API) detrás de una capa de abstracción, y RAG con citas obligatorias | Calidad de razonamiento sobre documentos largos; evita el lock-in |
| 008 | Multi-tenant con aislamiento por `tenant_id` y Row-Level Security | Seguridad desde el diseño |
| 009 | Infraestructura como código (Terraform) y contenedores (Docker) | Reproducibilidad |

**Modelo de dominio inicial** (para la Opción 2, ampliable):
- `Fuente` → `Documento` (crudo, con hash y fecha) → `Registro`.
- `Concesion` (tipo, rol, estado, geometría, fechas) ↔ `Titular` (empresa o persona) ↔ `Faena` / `Proyecto`.
- `EventoLegal` (pedimento, manifestación, mensura, remate, sentencia), vinculado a una `Concesion`.
- `Alerta` (regla, tenant, área de interés, canal).

### 3.4 Construcción
- **Repositorio:** monorepo (`/ingestion`, `/api`, `/web`, `/ai`, `/infra`, `/docs`).
- **Flujo Git:** trunk-based, con ramas cortas, PR obligatorio, 1 revisión y Conventional Commits.
- **Estándares:**
  - Python: ruff, mypy y pytest.
  - TypeScript: eslint y vitest.
  - pre-commit hooks.
- **Contratos de datos:** un esquema (Pydantic o JSON Schema) por fuente en la capa Silver. Si un dato rompe el contrato, va a cuarentena y genera una alerta.
- **Definition of Done:**
  - Código revisado.
  - Tests en verde con cobertura mínima de 80% en el dominio.
  - Documentación y ADR si corresponde.
  - Observabilidad instrumentada.
  - Desplegado en staging.

### 3.5 Pruebas (estrategia por capas)

| Nivel | Qué valida | Herramientas |
|---|---|---|
| Unitarias | Parsers, normalizadores, reglas de negocio | pytest, vitest |
| Contrato de datos | Esquemas Silver/Gold, nulos, rangos, unicidad | Great Expectations / Pandera / dbt tests |
| Fixtures de fuentes | Los parsers sobre snapshots reales guardados (PDF y HTML del Boletín, SEIA, etc.) | pytest + golden files |
| Integración | Ingesta → BD → API de punta a punta con BD efímera | Testcontainers |
| Geoespacial | Conversión de datums, validez de polígonos, superposiciones | PostGIS + casos conocidos |
| E2E | Flujos de usuario (buscar, alertar, chatear) | Playwright |
| Evaluación de IA | Exactitud, fidelidad a la fuente, precisión de citas, rechazo de preguntas fuera de alcance | Set dorado de más de 100 preguntas validadas por expertos, LLM-as-judge y revisión humana |
| Carga | RNF-04 | k6 |
| Seguridad | SAST, dependencias, aislamiento de tenants, prompt injection desde documentos | Semgrep, Dependabot, pruebas específicas de RLS |

### 3.6 Despliegue (CI/CD)
- **Pipeline:** lint → tests → build de la imagen → escaneo de seguridad → deploy automático a **staging** → evals de IA y smoke tests → aprobación manual → **producción**.
- **Entornos:** `dev` (local con docker-compose), `staging` y `prod`.
- **Migraciones de BD** versionadas (Alembic), con plan de rollback.
- **Feature flags** para funcionalidades de IA nuevas.

### 3.7 Operación y observabilidad
- **Observabilidad:** OpenTelemetry (logs, métricas y trazas), con dashboards por servicio y **por fuente de datos** (última captura, registros, errores, deriva de esquema).
- **SLOs:** se derivan de los RNF, con alertas de *burn rate*.
- **Monitoreo del LLM:** costo por consulta, latencia, tokens, feedback de usuarios (👍/👎) y regresión de evals.
- **Runbooks:** una fuente caída, un cambio de formato, una alerta masiva errónea o un incidente de datos personales.

### 3.8 Gobierno de datos y cumplimiento legal
- **Ficha legal por fuente:**
  - URL y tipo de acceso.
  - Términos de uso y licencia.
  - Si contiene datos personales.
  - Base de licitud y frecuencia permitida.
- **Datos personales:**
  - Minimización y seudonimización cuando no se requiere la identidad.
  - Registro de actividades de tratamiento.
  - Procedimiento para los derechos de los titulares.
- **Scraping ético:**
  - User-agent identificable y respeto de `robots.txt`.
  - Throttling y caché.
  - Preferencia por datos abiertos o solicitudes formales (Ley 20.285).
- **Retención:**
  - Bronze se conserva sin límite por auditoría, salvo datos personales sujetos a supresión.
  - Los logs se conservan 90 días.

---

## 4. Anexos de trabajo

### 4.1 Guion breve de entrevista (descubrimiento)
1. Cuál es tu rol y qué decisiones tomas cada semana.
2. Qué información pública consultas hoy, dónde la consultas y cuánto tiempo te toma.
3. Cuál fue la última vez que te enteraste tarde de algo (un pedimento, una sanción, un conflicto, un derecho de agua…) y qué costó.
4. Qué herramientas usas o pagas hoy y qué les falta.
5. Si tuvieras un analista dedicado, qué le pedirías primero.
6. Quién aprueba la compra de una herramienta así y con qué presupuesto.

### 4.2 Inventario de fuentes (a completar en el spike)

| Fuente | Opción | Acceso | Formato | Frecuencia | Datos personales | Estado del spike |
|---|---|---|---|---|---|---|
| Boletín Oficial de Minería | 2 | Web/PDF | PDF | Diaria | Sí | ⏳ |
| Rol / Catastro Minero Sernageomin | 2 | Visor/descarga | Geo | ? | Sí | ⏳ |
| Plataforma Pública de Relaves Sernageomin | 3 | Descarga geo | SHP/GeoJSON | ? | No | ⏳ |
| SEIA | 1, 5, 6 | Web | HTML/PDF | Diaria | Parcial | ⏳ |
| SMA/SNIFA | 1, 3 | Web/datos abiertos | HTML/CSV | Diaria | Parcial | ⏳ |
| DGA – Catastro Público de Aguas | 6 | Descarga | XLS/Geo | Mensual? | Sí | ⏳ |
| Cochilco | 4 | Web | XLS/PDF | Mensual | No | ⏳ |
| Mercado Público | 7 | API oficial | JSON | Diaria | Parcial | ⏳ |
| CMF – hechos esenciales | 4, 7 | Web | HTML/PDF | Diaria | No | ⏳ |

### 4.3 Roadmap tentativo

| Semana | Hito |
|---|---|
| 1–2 | Entrevistas, spikes de fuentes y ADR-001 (elección de la opción) |
| 3–4 | Requerimientos del MVP, esqueleto de la arquitectura, CI/CD e IaC |
| 5–8 | Ingesta de 2 o 3 fuentes, Bronze/Silver/Gold, API y mapa básico |
| 9–10 | Motor de alertas, primera versión del asistente RAG con citas y evals |
| 11–12 | Piloto con 1 o 2 clientes y feedback → v1 |

### 4.4 Registro de decisiones y preguntas abiertas
- [ ] ¿Cubrimos solo Chile o también Perú y Argentina desde el inicio? (afecta las fuentes y la normativa)
- [ ] ¿Cuál es el perfil del primer cliente piloto?
- [ ] ¿Modelo SaaS por suscripción o por módulo?
- [ ] ¿Ofrecemos conector MCP para asistentes externos desde el MVP?
- [ ] Validar la puntuación de la §2 con las entrevistas.

---

### Referencias consultadas
- [INZAI – Soluciones (PIA, SIGSA)](https://inzai.cl/soluciones/)
- [Sernageomin: plataforma pública de relaves, 839 depósitos (Reporte Minero, 2026)](https://reporteminero.cl/noticia/noticias/2026/11/sernageomin-portal-geomin-plataforma-relaves-839-depositos)
- [MCH: plataforma digital de depósitos de relaves](https://www.mch.cl/plataforma-digital-permite-consultar-informacion-de-839-depositos-de-relaves-en-chile/)
- [INE: inventario de registros administrativos, Ministerio de Minería](https://www.ine.gob.cl/institucional/inventario-de-registros-administrativos/ministerios/mm/11304)
