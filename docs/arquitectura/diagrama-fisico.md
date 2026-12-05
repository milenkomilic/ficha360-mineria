# Diagrama físico — Sandbox local (escalable a producción)

> **Estado:** diseño aprobado para construir. Todavía no hay contenedores levantados; se crean en la tarjeta T-013 y siguientes.
> **Relacionado:** ADR-0002 (monolito modular), ADR-0003 (Postgres), ADR-0004 (object storage), ADR-0005 (Dagster), ADR-0008 (despliegue).

## 1. Vista física local

Host: Windows 11 Home con Docker Desktop 29.x sobre WSL2 (Ubuntu) y Compose v5.

```mermaid
flowchart TB
  subgraph HOST["Windows 11 · navegador del desarrollador"]
    BROWSER["Navegador<br/>127.0.0.1"]
    VSCODE["VS Code + Claude Code<br/>repo git"]
  end

  subgraph WSL["WSL2 · Docker Desktop · proyecto compose: ficha360"]
    subgraph FRONT["red: front"]
      WEB["web<br/>Next.js · :3000"]
    end
    subgraph BOTH["front + back"]
      API["api<br/>FastAPI + servicio IA · :8000"]
    end
    subgraph BACK["red: back (interna)"]
      PG[("postgres<br/>PostGIS + pgvector<br/>imagen propia · :5432")]
      MINIO[("minio<br/>S3 API :9000 · consola :9001")]
      DAGWEB["dagster-webserver<br/>:3070"]
      DAGD["dagster-daemon<br/>schedules / sensores"]
      WORKER["ingest-worker<br/>code location Dagster<br/>conectores SEIA / SMA"]
      OTEL["otel-collector<br/>:4317 (perfil obs)"]
      JAEGER["jaeger UI<br/>:16686 (perfil obs)"]
    end
    VPG[/"vol: pg_data"/]
    VMINIO[/"vol: minio_data"/]
    VDAG[/"vol: dagster_home"/]
  end

  subgraph EXT["Internet (salida HTTPS)"]
    SRC["Fuentes públicas<br/>SEIA · SMA/SNIFA · Sernageomin · DGA"]
    LLM["Anthropic API<br/>(Claude)"]
  end

  BROWSER -->|"http 127.0.0.1:3000"| WEB
  BROWSER -->|"127.0.0.1:3070"| DAGWEB
  BROWSER -.->|"127.0.0.1:9001"| MINIO
  VSCODE -->|"docker compose"| WSL

  WEB -->|"REST/JSON"| API
  API -->|"SQL"| PG
  API -->|"S3 GET (documentos)"| MINIO
  API -->|"HTTPS"| LLM

  DAGD --> WORKER
  DAGWEB --> WORKER
  WORKER -->|"HTTPS throttled"| SRC
  WORKER -->|"S3 PUT Bronze"| MINIO
  WORKER -->|"Silver/Gold"| PG
  DAGWEB --> PG
  DAGD --> PG

  API -.-> OTEL
  WORKER -.-> OTEL
  OTEL -.-> JAEGER

  PG --- VPG
  MINIO --- VMINIO
  DAGD --- VDAG
```

### Reglas físicas
- **Todo puerto publicado usa `127.0.0.1:<puerto>`**: nada queda expuesto a la LAN.
- **Red `back` interna:** Postgres y MinIO no son alcanzables desde `web`. Solo `api`, `ingest-worker` y Dagster acceden a ellos.
- **Salida a internet** solo desde `ingest-worker` (fuentes públicas) y `api` (LLM).
- **Secretos** en `.env`, que no se versiona. Se publica `.env.example` con valores ficticios.
- **Postgres usa imagen propia:** `postgis/postgis:16-3.4` + paquete `postgresql-16-pgvector`. La imagen oficial de PostGIS no incluye pgvector (verificar las versiones al construir T-013).
- Dagster reutiliza Postgres (base `dagster` separada) para su almacenamiento de eventos.

### Perfiles de Compose (gestión de RAM)

| Perfil | Servicios | Uso | RAM aprox. |
|---|---|---|---|
| `core` | postgres, minio | Siempre | ~1 GB |
| `pipeline` | dagster-webserver, dagster-daemon, ingest-worker | Trabajar en la ingesta | +1.5–2 GB |
| `app` | api, web | Trabajar en el producto | +1–1.5 GB |
| `obs` | otel-collector, jaeger | Depurar el rendimiento | +0.5 GB |

Ejemplo: `docker compose --profile core --profile app up -d`. Las cifras de RAM son estimaciones y se miden en T-013.

## 2. Del sandbox a producción (agnóstico, ejemplo AWS)

| Pieza local | Principio que la hace portable | Equivalente en producción (AWS como ejemplo) | Alternativas |
|---|---|---|---|
| postgres (PostGIS + pgvector) | Conexión por `DATABASE_URL`; migraciones Alembic | Amazon RDS for PostgreSQL (con extensiones PostGIS y pgvector) | Cloud SQL, Azure Database for PostgreSQL |
| minio | Se usa solo la API S3 (`S3_ENDPOINT_URL`) | Amazon S3 (versionado + Object Lock para Bronze) | GCS, Azure Blob |
| api, web, ingest-worker | Contenedores sin estado, configurados por variables de entorno (12-factor) | ECS Fargate (o EKS si crece) | Cloud Run, Azure Container Apps |
| dagster webserver/daemon | Almacenamiento en Postgres; code location en contenedor | ECS (o Dagster+ administrado) | GKE, Container Apps |
| Puertos 127.0.0.1 | Un único punto de entrada | ALB + CloudFront + WAF; TLS con ACM | Cloud Load Balancing, Front Door |
| Red `back` | Segmentación por red | Subredes privadas en VPC + Security Groups | VPC/VNet equivalentes |
| `.env` | Secretos fuera del código | AWS Secrets Manager / SSM Parameter Store | Secret Manager, Key Vault |
| otel-collector + jaeger | OpenTelemetry estándar | AWS Distro for OpenTelemetry → CloudWatch / X-Ray (o Grafana administrado) | Cloud Trace, Azure Monitor |
| docker compose | Mismo Dockerfile en todos los entornos | Terraform (IaC) + GitHub Actions → ECR → ECS | Pulumi, OpenTofu |

**Regla de oro:** ningún servicio debe saber si corre en local o en la nube. Todo lo que cambia entre entornos (URLs, credenciales, tamaños) es configuración.
