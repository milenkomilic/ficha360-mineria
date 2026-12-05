# Diagrama físico — Sandbox local (escalable a producción)

> **Resumen:** Sandbox local en Docker Compose (WSL2) con un glosario de nombres genéricos por componente y su equivalente en producción (ejemplos AWS). Hoy solo corren `database` y `file-storage`; el resto está diseñado.

> **Estado:** diseño aprobado para construir. Todavía no hay contenedores levantados; se crean en la tarjeta T-013 y siguientes.
> **Fuente del diagrama:** `diagramas/01-fisico-local.mmd`. Edita ese archivo y luego ejecuta `python tools/diagramas/sync.py`.
> **Relacionado:** ADR-0002, ADR-0003, ADR-0004, ADR-0005 y ADR-0008.

## 1. Glosario de componentes: ¿a qué acudo cuando quiero cambiar algo?

Cada componente tiene un **nombre en español** (qué es), un **servicio de compose** (cómo se llama en `docker-compose.yml`) y una **tecnología** (qué herramienta lo implementa).

| Nombre | Servicio compose | Tecnología | Qué hace, en simple | Acudes aquí cuando… | Puerto local |
|---|---|---|---|---|---|
| Aplicación web | `web-app` | Next.js (TypeScript) | Las pantallas que ve el usuario: buscador, ficha, mapa, chat | Cambias algo visual o una pantalla | 3000 |
| API del backend + asistente IA | `backend-api` | FastAPI (Python) | Entrega los datos a la web y orquesta el asistente con citas | Cambias una regla de negocio, un endpoint o el comportamiento de la IA | 8000 |
| Base de datos | `database` | PostgreSQL + PostGIS (mapas) + pgvector (búsqueda semántica) | Guarda los datos limpios (Silver/Gold), las geometrías y los vectores | Cambias el modelo de datos (migraciones) | 5432 |
| Almacén de archivos | `file-storage` | SeaweedFS (compatible con S3) | Guarda los documentos originales descargados (Bronze), sin modificarlos | Necesitas revisar o reprocesar un documento original | 9000 (API S3) |
| Recolector de datos públicos | `data-collector` | Código Python ejecutado por Dagster | Descarga y lee las fuentes (SEIA, SMA…) y las transforma en datos | Agregas una fuente o una fuente cambió de formato | — |
| Programador de tareas | `pipeline-scheduler` | Dagster daemon | Dispara el recolector a la hora programada (p. ej., cada día) | Cambias la frecuencia de actualización | — |
| Panel de pipelines | `pipeline-ui` | Dagster UI | Pantalla para ver qué se ejecutó, qué falló y relanzar | Una actualización de datos falló | 3070 |
| Colector de telemetría | `telemetry-collector` | OpenTelemetry Collector | Recibe métricas y trazas de los servicios y las reenvía | Agregas monitoreo o cambias su destino | 4317 |
| Visor de trazas | `trace-viewer` | Jaeger | Pantalla para ver cuánto demora cada paso de una solicitud | Algo está lento y quieres saber dónde | 16686 |

> **Glosario rápido:**
> - **Bronze, Silver y Gold** son las tres capas de los datos: el original tal cual, los datos limpios y las entidades del negocio ya vinculadas.
> - **Pipeline:** cadena automática de pasos que procesa los datos.
> - **Traza:** registro del recorrido de una solicitud a través de los servicios.

## 2. Vista física local

Host: Windows 11 Home con Docker Desktop 29.x sobre WSL2 (Ubuntu) y Compose v5.

<!-- diagrama:01-fisico-local.mmd -->
```mermaid
flowchart TB
  subgraph HOST["Tu PC · Windows 11"]
    BROWSER["Navegador<br/>(solo 127.0.0.1)"]
    EDITOR["VS Code + Claude Code<br/>(repositorio git)"]
  end

  subgraph DOCKER["Docker Desktop sobre WSL2 · proyecto compose: ficha360"]
    subgraph FRONT["Red front · lo que ve el usuario"]
      WEBAPP["Aplicación web<br/>servicio: web-app<br/>Next.js · puerto 3000"]
    end
    subgraph BRIDGE["Puente front + back"]
      API["API del backend + asistente IA<br/>servicio: backend-api<br/>FastAPI · puerto 8000"]
    end
    subgraph BACK["Red back · interna, sin acceso desde la web"]
      DB[("Base de datos<br/>servicio: database<br/>PostgreSQL + PostGIS + pgvector · puerto 5432")]
      FILES[("Almacén de archivos<br/>servicio: file-storage<br/>SeaweedFS compatible S3 · puerto 9000")]
      PUI["Panel de pipelines<br/>servicio: pipeline-ui<br/>Dagster UI · puerto 3070"]
      SCHED["Programador de tareas<br/>servicio: pipeline-scheduler<br/>Dagster daemon"]
      COLLECT["Recolector de datos públicos<br/>servicio: data-collector<br/>conectores SEIA y SMA"]
      TEL["Colector de telemetría<br/>servicio: telemetry-collector<br/>OpenTelemetry · puerto 4317"]
      TRACES["Visor de trazas<br/>servicio: trace-viewer<br/>Jaeger · puerto 16686"]
    end
    VDB[/"Volumen: db_data"/]
    VFILES[/"Volumen: files_data"/]
    VPIPE[/"Volumen: pipeline_home"/]
  end

  subgraph NET["Internet · solo salida HTTPS"]
    SRC["Fuentes públicas<br/>SEIA · SMA/SNIFA · Sernageomin · DGA"]
    LLM["Modelo de IA<br/>Anthropic API · Claude"]
  end

  BROWSER -->|"127.0.0.1:3000"| WEBAPP
  BROWSER -->|"127.0.0.1:3070"| PUI
  EDITOR -->|"docker compose"| DOCKER

  WEBAPP -->|"REST/JSON"| API
  API -->|"SQL"| DB
  API -->|"lee documentos"| FILES
  API -->|"HTTPS"| LLM

  SCHED -->|"dispara ejecuciones"| COLLECT
  PUI -->|"ejecución manual"| COLLECT
  COLLECT -->|"HTTPS con pausas"| SRC
  COLLECT -->|"guarda originales"| FILES
  COLLECT -->|"guarda datos limpios"| DB
  PUI --> DB
  SCHED --> DB

  API -.->|"métricas y trazas"| TEL
  COLLECT -.->|"métricas y trazas"| TEL
  TEL -.-> TRACES

  DB --- VDB
  FILES --- VFILES
  SCHED --- VPIPE
```
<!-- /diagrama -->

### Reglas físicas
- **Todo puerto publicado usa `127.0.0.1:<puerto>`**: nada queda expuesto a la red local.
- **Red back interna:** la base de datos y el almacén de archivos no son alcanzables desde la aplicación web. Solo la API, el recolector y los servicios de pipelines acceden a ellos.
- **Salida a internet** solo desde el recolector (fuentes públicas) y la API (modelo de IA).
- **Secretos** en `.env`, que no se versiona. Se publica `.env.example` con valores ficticios.
- **Base de datos con imagen propia:** `postgis/postgis:16-3.6` + paquete `postgresql-16-pgvector`. La imagen oficial de PostGIS no incluye pgvector (verificar las versiones en T-013).
- Los servicios de pipelines guardan su historial en la misma base de datos, pero en una base `dagster` separada.

### Perfiles de compose: levantar solo lo necesario (ahorra RAM)

| Perfil | Servicios | Cuándo usarlo | RAM aprox. |
|---|---|---|---|
| `core` | database, file-storage | Siempre | ~1 GB |
| `pipeline` | data-collector, pipeline-scheduler, pipeline-ui | Trabajas en la recolección de datos | +1.5–2 GB |
| `app` | backend-api, web-app | Trabajas en el producto | +1–1.5 GB |
| `observability` | telemetry-collector, trace-viewer | Buscas problemas de rendimiento | +0.5 GB |

Ejemplo: `docker compose --profile core --profile app up -d`. Las cifras de RAM son estimaciones y se miden en T-013.

## 3. Del sandbox a producción (agnóstico, ejemplo AWS)

| Componente local | Principio que lo hace portable | Equivalente en producción (AWS como ejemplo) | Alternativas |
|---|---|---|---|
| Base de datos | Conexión por `DATABASE_URL`; migraciones Alembic | Amazon RDS for PostgreSQL (con extensiones PostGIS y pgvector) | Cloud SQL, Azure Database for PostgreSQL |
| Almacén de archivos | Se usa solo la API S3 (`S3_ENDPOINT_URL`) | Amazon S3 (versionado + Object Lock para Bronze) | GCS, Azure Blob |
| Aplicación web, API, recolector | Contenedores sin estado, configurados por variables de entorno (12-factor) | ECS Fargate (o EKS si crece) | Cloud Run, Azure Container Apps |
| Programador y panel de pipelines | Su estado vive en la base de datos | ECS (o Dagster+ administrado) | GKE, Container Apps |
| Puertos en 127.0.0.1 | Un único punto de entrada | ALB + CloudFront + WAF; TLS con ACM | Cloud Load Balancing, Front Door |
| Red back | Segmentación por red | Subredes privadas en una VPC + Security Groups | VPC/VNet equivalentes |
| `.env` | Secretos fuera del código | AWS Secrets Manager / SSM Parameter Store | Secret Manager, Key Vault |
| Colector de telemetría y visor de trazas | OpenTelemetry estándar | AWS Distro for OpenTelemetry → CloudWatch / X-Ray | Cloud Trace, Azure Monitor |
| docker compose | Mismo Dockerfile en todos los entornos | Terraform (IaC) + GitHub Actions → ECR → ECS | Pulumi, OpenTofu |

**Regla de oro:** ningún servicio debe saber si corre en local o en la nube. Todo lo que cambia entre entornos (URLs, credenciales, tamaños) es configuración.
