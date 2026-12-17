"""Zero-Trust policy verifier for EKS, Calico NetworkPolicies, Pod Security, and Grafana."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def verify_all() -> dict[str, object]:
    eks = (ROOT / "eks" / "cluster-spec.yaml").read_text(encoding="utf-8")
    for token in ("withOIDC: true", "privateAccess: true", "publicAccess: false"):
        if token not in eks:
            raise AssertionError(f"EKS spec missing zero-trust setting: {token}")

    deny = (ROOT / "calico" / "01-global-default-deny.yaml").read_text(encoding="utf-8")
    for token in ("GlobalNetworkPolicy", "- Ingress", "- Egress"):
        if token not in deny:
            raise AssertionError(f"Calico default-deny missing: {token}")

    allow = (ROOT / "calico" / "02-allow-api-to-kafka-postgres.yaml").read_text(encoding="utf-8")
    for token in ('tier == "api"', 'tier == "data"', "5432", "9092"):
        if token not in allow:
            raise AssertionError(f"Calico least-privilege rule missing: {token}")

    dep = (ROOT / "k8s" / "hardened-backend-deployment.yaml").read_text(encoding="utf-8")
    for token in (
        "automountServiceAccountToken: false",
        "runAsNonRoot: true",
        "allowPrivilegeEscalation: false",
        "readOnlyRootFilesystem: true",
        'drop: ["ALL"]',
    ):
        if token not in dep:
            raise AssertionError(f"Deployment securityContext missing: {token}")

    alerts = (ROOT / "observability" / "prometheus-alerts.yaml").read_text(encoding="utf-8")
    if "HighApiLatencyP99" not in alerts or "ElevatedHttp5xxRate" not in alerts:
        raise AssertionError("Prometheus alerts missing Golden Signal rules")

    dashboard = json.loads(
        (ROOT / "observability" / "grafana-golden-signals.json").read_text(encoding="utf-8")
    )
    if len(dashboard.get("panels", [])) < 3:
        raise AssertionError("Grafana dashboard must define at least 3 Golden Signal panels")

    return {"status": "ZERO_TRUST_POLICIES_OK", "panels": len(dashboard["panels"])}


def main() -> int:
    print(verify_all())
    return 0


if __name__ == "__main__":
    sys.exit(main())
