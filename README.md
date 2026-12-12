# Complete DevOps Platform

An end-to-end DevOps portfolio project built on a local Kubernetes lab.

## Current Lab Environment

- Ubuntu Server 26.04.1 LTS
- Kubernetes v1.37.4
- containerd 2.2.2
- Calico v3.33.1
- Helm v4.3.3
- Argo CD v3.6.6
- Metrics Server 0.9.0
- VMware Workstation Pro

## Project Goals

- Containerization and application deployment
- CI pipelines and automated testing
- Container image security scanning
- GitOps continuous delivery using Argo CD
- Kubernetes self-healing and scaling
- Monitoring, dashboards, logging and alerting
- Persistent storage and backup/restore
- Deployment rollback and failure-recovery scenarios

## Architecture

The current lab uses a single Kubernetes control-plane node
running on a VMware virtual machine.

This is a learning and demonstration environment.
It does not represent a production multi-node high-availability cluster.

## Project Status

- [x] Kubernetes cluster initialized
- [x] Calico networking installed
- [x] Helm installed
- [x] Metrics Server installed
- [x] Argo CD installed
- [ ] Application deployment through GitOps
- [ ] CI pipeline
- [ ] Container security scanning
- [ ] Monitoring and logging stack
- [ ] Backup and restore testing

## Repository Structure

- `app/` - Application source code
- `docker/` - Dockerfiles and container configuration
- `kubernetes/` - Kubernetes manifests
- `helm/` - Helm charts and values
- `argocd/` - GitOps application definitions
- `terraform/` - Infrastructure as Code
- `ansible/` - Configuration automation
- `monitoring/` - Monitoring and logging configuration
- `security/` - Security policies and scanning
- `scripts/` - Automation scripts
- `docs/` - Architecture and operational documentation
