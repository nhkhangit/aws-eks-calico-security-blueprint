# AWS EKS & Calico Zero-Trust Security Blueprint

[![EKS Policy CI](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/actions/workflows/eks-policy-ci.yml/badge.svg)](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/actions/workflows/eks-policy-ci.yml)

Reference **Cloud-Native Zero-Trust** architecture on **AWS EKS** using **Calico GlobalNetworkPolicy** default-deny isolation, hardened non-root Kubernetes workloads, and **Prometheus + Grafana** Golden Signals observability.

---

## Zero-Trust Network & Observability Topology

```mermaid
flowchart TB
    EKS["AWS EKS (Private API Endpoint · OIDC IRSA)"] --> Deny["Calico GlobalNetworkPolicy\nDefault-Deny Ingress + Egress"]
    Deny -->|"Port 53 UDP"| DNS["kube-dns"]
    API["app-api (tier=api)\nNon-Root · ReadOnlyRootFS · Drop ALL"] -->|"Calico Allow: 5432, 9092"| Data["app-data (tier=data)\nPostgreSQL & Kafka"]
    API -. "Scrape Metrics" .-> Prom["Prometheus Alerts + Grafana Golden Signals"]
```

[Edit this network diagram in Geometal](https://tools.geometal.store/mermaid-sandbox#mau=eks-calico) and add a backup job that reads PostgreSQL. Which connection does it need if Kafka must stay out of reach?

## Policy-as-Code Verification

```bash
python scripts/verify_zero_trust.py
python -m unittest discover -s tests -v
```
