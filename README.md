# Kubernetes GitOps & Monitoring Platform

A hands-on DevOps project demonstrating an automated CI/CD workflow, container image publishing, GitOps-based Kubernetes deployments, and infrastructure monitoring with Prometheus and Grafana.

The project uses a local Kubernetes lab hosted on VMware Workstation and integrates GitHub Actions, GitHub Container Registry (GHCR), and Argo CD to automate application delivery.

## Architecture

![Kubernetes GitOps & Monitoring Platform](docs/architecture-diagram.png)


---

## Project Overview

This project demonstrates how application changes can move from source code to a running Kubernetes deployment through an automated delivery workflow.

It includes:

- A containerized FastAPI application.
- Automated Python testing with GitHub Actions and Pytest.
- Container image building and publishing to GitHub Container Registry.
- Automated Kubernetes manifest updates using GitHub Actions.
- GitOps continuous delivery with Argo CD.
- Kubernetes application health checks and resource management.
- Prometheus metrics collection and Grafana dashboards.
- Grafana alert rules with Gmail email notifications.
- A separate Nginx deployment demonstrating GitOps management of another application.

## Technology Stack

| Category | Technologies |
|---|---|
| Operating System | Ubuntu Server 26.04.1 LTS |
| Virtualization | VMware Workstation Pro |
| Container Runtime | containerd |
| Container Build | BuildKit / nerdctl (local lab), Docker Buildx (GitHub Actions runner) |
| Application | Python 3.12, FastAPI, Uvicorn |
| Testing | Pytest, HTTPX |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Orchestration | Kubernetes, kubeadm, kubectl |
| Networking | Calico CNI, Kubernetes Services |
| GitOps | Argo CD |
| Package Management | Helm |
| Monitoring | Prometheus, Grafana, Metrics Server |
| Notifications | Grafana Email Notifications (Gmail SMTP) |

## Lab Environment

The Kubernetes environment runs on a local virtual machine.

| Component | Version / Configuration |
|---|---|
| Hypervisor | VMware Workstation Pro |
| Operating System | Ubuntu Server 26.04.1 LTS |
| Kubernetes | v1.37.4 |
| Container Runtime | containerd 2.2.2 |
| CNI | Calico v3.33.1 |
| Helm | v4.3.3 |
| Argo CD | v3.6.6 |
| Metrics Server | 0.9.0 |
| Cluster Topology | Single-node Kubernetes cluster |

**Environment note:** This is a local learning and demonstration environment. It is not a production multi-node or high-availability Kubernetes cluster.

---

## CI/CD and GitOps Workflow

The main delivery workflow is:

1. A code change is pushed to the GitHub repository.
2. GitHub Actions checks out the repository and configures Python 3.12.
3. The test job installs development dependencies and executes the Pytest suite.
4. For pushes to `main`, the build job builds the container image using Docker Buildx.
5. The image is published to GitHub Container Registry.
6. The workflow updates the FastAPI Kubernetes Deployment manifest with the current Git commit SHA.
7. GitHub Actions commits and pushes the updated manifest.
8. Argo CD detects the Git repository change and synchronizes the desired state.
9. Kubernetes applies the updated Deployment and performs the application rollout.

The workflow runs tests for pushes and pull requests targeting `main`. Image publishing and GitOps manifest updates run only after pushes to `main`.

### GitHub Actions

The CI workflow includes:

- Python environment setup.
- Dependency installation.
- Automated tests with Pytest.
- Container image build.
- GHCR authentication using `GITHUB_TOKEN`.
- Image publishing with `latest` and commit-SHA tags.
- Automated Kubernetes manifest updates.

### GitHub Actions Execution

![GitHub Actions workflow publishing the container image to GHCR](docs/screenshots/github-actions-ghcr-publish.png)

### Published Container Images

![GHCR package tags](docs/screenshots/ghcr-package-tags.png)

![Additional GHCR package tags capture](docs/screenshots/ghcr-package-tags-copy.png)

### Image Pulled by Kubernetes

![Container image pulled from GHCR by Kubernetes](docs/screenshots/ghcr-image-pulled-kubernetes.png)

---

## GitOps with Argo CD

Argo CD continuously monitors the Git repository and reconciles the Kubernetes cluster with the manifests stored in Git.

Two Argo CD applications are configured:

| Application | Purpose | Namespace |
|---|---|---|
| `fastapi-api` | FastAPI application deployment | `platform` |
| `nginx-demo` | Nginx demonstration deployment | `gitops-demo` |

Both applications use automated synchronization with:

- **Prune:** Removes resources that are no longer defined in Git.
- **Self-Heal:** Reconciles manual cluster changes with the desired Git state.
- **CreateNamespace:** Creates the destination namespace when required.

### Argo CD Application Health

![Argo CD application synchronized and healthy](docs/screenshots/argocd-application-synced-healthy.png)

### Argo CD Resource Tree

![Argo CD application resource tree](docs/screenshots/argocd-application-resource-tree.png)

---

## Kubernetes Applications

### 1. FastAPI Application

The primary application is a containerized REST API built with FastAPI.

**Application endpoints:**

| Endpoint | Description |
|---|---|
| `/` | Application welcome information |
| `/health` | Application health status |
| `/ready` | Readiness status |
| `/api/v1/info` | Application metadata |
| `/docs` | Swagger UI API documentation |

The application supports environment-based configuration through:

- `APP_VERSION`
- `APP_ENV`

### Kubernetes Deployment Configuration

The FastAPI Deployment includes:

- Two replicas.
- Kubernetes startup, readiness, and liveness probes.
- CPU and memory requests and limits.
- Non-root container execution.
- Disabled privilege escalation.
- Dropped Linux capabilities.
- GHCR-hosted container image.

The application is exposed through a Kubernetes NodePort Service.

| Setting | Value |
|---|---|
| Namespace | `platform` |
| Deployment | `fastapi-api` |
| Replicas | 2 |
| Container Port | 8000 |
| Service Type | NodePort |
| NodePort | 30080 |

**Access the application from the local network:**

- API: `http://<KUBERNETES-NODE-IP>:30080/`
- Health: `http://<KUBERNETES-NODE-IP>:30080/health`
- Swagger UI: `http://<KUBERNETES-NODE-IP>:30080/docs`

Replace `<KUBERNETES-NODE-IP>` with the IP address of the Kubernetes VM.

### FastAPI Kubernetes Deployment

![FastAPI Kubernetes deployment](docs/screenshots/fastapi-kubernetes-deployment.png)

### FastAPI Swagger UI

![FastAPI Swagger UI](docs/screenshots/fastapi-swagger-ui.png)

### 2. Nginx Demonstration Application

A separate Nginx application is deployed through Argo CD to demonstrate GitOps management of another Kubernetes workload.

Its configuration includes:

- Two replicas.
- ClusterIP Service.
- Readiness and liveness probes.
- CPU and memory requests and limits.
- Automated synchronization through Argo CD.

![Nginx Kubernetes deployment running](docs/screenshots/nginx-kubernetes-deployment-running.png)

---

## Monitoring and Alerting

The lab includes a Prometheus and Grafana monitoring stack deployed using Helm.

### Prometheus

Prometheus collects monitoring metrics from the Kubernetes environment.

The monitoring setup includes metrics related to:

- Kubernetes pod information and status.
- Node CPU utilization.
- Node memory utilization.
- Monitoring target availability.

### Prometheus Targets

![Prometheus targets validation - capture 1](docs/screenshots/prometheus-targets-up1.png)

![Prometheus targets validation - capture 2](docs/screenshots/prometheus-targets-up2.png)

![Prometheus targets validation - capture 3](docs/screenshots/prometheus-targets-up3.png)

### Grafana Dashboard

A Grafana dashboard named **Complete DevOps Platform - Kubernetes Monitoring** provides an overview of the Kubernetes environment.

The dashboard includes:

- Total Kubernetes Pods.
- Running Pods.
- Node CPU Usage.
- Node Memory Usage.

![Grafana Kubernetes monitoring dashboard](docs/screenshots/grafana-kubernetes-monitoring-dashboard.png)

![Grafana Kubernetes pod status](docs/screenshots/grafana-kubernetes-pod-status.png)

![Grafana total Kubernetes pods](docs/screenshots/grafana-total-kubernetes-pods.png)

### Grafana Alerting

Grafana alert rules are configured to monitor high node resource utilization.

| Alert Rule | Condition | Pending Period | Severity |
|---|---|---|---|
| Kubernetes Node High CPU Usage | CPU usage above 80% | 2 minutes | Warning |
| Kubernetes Node High Memory Usage | Memory usage above 80% | 2 minutes | Warning |

The alert rules use the configured Gmail SMTP integration to deliver email notifications.

### Alert Rules Configuration

![Grafana alert rules](docs/screenshots/grafana-alert-rules-created.png)

### Alert Notification Testing

A temporary test alert was used to verify the notification workflow. The test alert successfully fired and delivered an email notification, then was removed after validation.

**Firing notification:**

![Grafana Gmail firing alert notification](docs/screenshots/grafana-gmail-alert-notification.png)

**Resolved notification:**

![Grafana Gmail resolved alert notification](docs/screenshots/grafana-gmail-Resolved-alert-notification.png)

**Alert firing test:**

![Grafana alert firing test](docs/screenshots/grafana-alert-firing-test.png)

---

## Testing and Validation

The FastAPI application includes automated tests covering:

- Root endpoint response.
- Health endpoint response.
- Readiness endpoint response.
- Application information endpoint.
- Unknown endpoint handling.

Tests are executed using Pytest as part of the GitHub Actions workflow.

The deployment was also validated through:

- Successful GitHub Actions execution.
- Successful container image publishing to GHCR.
- Kubernetes image pulling.
- Successful FastAPI rollout with two replicas.
- Argo CD application status showing `Synced` and `Healthy`.
- Prometheus target availability checks.
- Grafana dashboard validation.
- Gmail alert notification testing.

---

## Repository Structure

```text
complete-devops-platform/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   └── main.py
├── argocd/
│   └── applications/
│       ├── fastapi-api.yaml
│       └── nginx-demo.yaml
├── kubernetes/
│   └── apps/
│       ├── fastapi/
│       │   ├── deployment.yaml
│       │   └── service.yaml
│       └── nginx-demo/
│           ├── deployment.yaml
│           └── service.yaml
├── tests/
│   └── test_main.py
├── docs/
│   └── screenshots/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

---

## Current Scope and Limitations

This project focuses on application delivery, Kubernetes orchestration, GitOps, monitoring, and alerting in a local lab.

The current implementation has the following limitations:

- The Kubernetes cluster consists of a single node and is not a production high-availability cluster.
- The environment runs locally on VMware Workstation.
- Monitoring persistence and availability depend on the local lab environment.
- The project does not currently include a centralized logging stack.
- Container image security scanning is not currently implemented.
- Automated backup and restore workflows are not currently implemented.
- The Nginx application is a separate GitOps demonstration workload.

These limitations define the current project scope and provide opportunities for future improvements.

---

## Author

**Mohamed Gamal Nasser**

Linux Systems & Cloud Engineer | DevOps

- GitHub: [mohamedgamal546](https://github.com/mohamedgamal546)
- LinkedIn: [Mohamed Gamal](https://www.linkedin.com/in/mohamed-gamal546/)
