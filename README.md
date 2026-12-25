# DevOpsFlow Platform

**An automated CI/CD, container deployment, and observability platform.**

DevOpsFlow demonstrates an end-to-end software delivery workflow using modern DevOps tools and practices.

**Build → Test → Package → Publish → Deploy → Monitor**

## Project Overview

DevOpsFlow automates application testing, Docker image building, publishing to GitHub Container Registry (GHCR), and deployment using Docker Compose.

It also provides application monitoring through Prometheus and Grafana.

## Technology Stack

| Category | Technology |
|---|---|
| Application | Python, FastAPI |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Reverse Proxy | Nginx |
| Metrics Collection | Prometheus |
| Monitoring Dashboard | Grafana |
| Automation | Bash |

## Architecture

1. Developers push application changes to GitHub.
2. GitHub Actions automatically runs application tests.
3. After successful tests, Docker builds the application image.
4. The image is published to GHCR.
5. The deployment script pulls the latest image and updates containers using Docker Compose.
6. Prometheus collects application metrics.
7. Grafana displays monitoring information through a dashboard.

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application welcome message |
| `/health` | Application health check |
| `/info` | Application information |
| `/docs` | Interactive Swagger API documentation |
| `/metrics` | Prometheus metrics |

## Project Structure

```text
devopsflow-platform/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── app/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_main.py
├── nginx/
│   └── nginx.conf
├── prometheus/
│   └── prometheus.yml
├── grafana/
│   └── provisioning/
│       └── datasources/
│           └── prometheus.yml
├── scripts/
│   └── deploy.sh
├── docs/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## CI/CD Pipeline

The GitHub Actions workflow performs:

- Automated application testing using Pytest.
- Docker image building.
- Authentication with GHCR using GitHub Actions permissions.
- Publishing the Docker image after successful tests.

The image is available at:

`ghcr.io/shahzaibsaeed055-droid/devopsflow-api:latest`

## Deployment

Deployment is performed manually using the included Bash script.

```bash
./scripts/deploy.sh
```

The script:

1. Pulls the latest API image from GHCR.
2. Updates application containers using Docker Compose.
3. Displays the running container status.

## Monitoring

DevOpsFlow uses Prometheus and Grafana for observability.

**Prometheus:** `http://localhost:9090`

**Grafana:** `http://localhost:3000`

The Grafana dashboard includes:

- API Availability
- Target Health
- API Memory Usage
- API CPU Usage

Prometheus collects the custom application metric:

`devopsflow_app_up`

## Run Locally

Start the platform:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

Stop the platform:

```bash
docker compose down
```

## Testing

Run the automated tests:

```bash
python -m pytest -v
```

## Project Status

**Core implementation and end-to-end verification completed.**

- FastAPI application implemented.
- Automated tests passing.
- Docker containerization completed.
- GitHub Actions CI/CD workflow configured.
- Docker image publishing to GHCR verified.
- Nginx reverse proxy configured.
- Manual deployment automation implemented.
- Prometheus metrics collection verified.
- Grafana monitoring dashboard configured.

**Documentation and final project review are in progress.**

## Author

**Shahzaib Saeed**

GitHub: https://github.com/shahzaibsaeed055-droid

Repository: https://github.com/shahzaibsaeed055-droid/devopsflow-platform