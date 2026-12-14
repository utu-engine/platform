# UTU Engine v1.1.0 — distribution information

Published version-pinned references (Linux AMD64 and ARM64 verified):

- Container image: `ghcr.io/utu-engine/platform:1.1.0` (Linux AMD64 and ARM64)
- OCI Helm chart: `oci://ghcr.io/utu-engine/charts/utu-engine`, version `1.1.0`
- Helm defaults: image tag `1.1.0`, `IfNotPresent`
- Managed database: official `postgres:18.7-trixie`
- EULA: unchanged version 1.0

See [CHANGELOG.md](CHANGELOG.md) for the release highlights and [documentation](https://docs.utu-engine.com/reference/releases) for details. Standard RCA Report and Partial Technical Audit remain available; Tool Testing Lab, Full Technical Audit and PDF worker are excluded.

## Fresh installation

```bash
helm upgrade --install utu-engine oci://ghcr.io/utu-engine/charts/utu-engine \
  --version 1.1.0 --namespace utu-engine --create-namespace
```

## Existing 1.0 installation

1. Review the current release name, namespace and custom Helm values, persistent storage, RBAC and TLS. Schedule a maintenance window and stop active investigations.
2. Take a verified restorable database backup and securely back up the existing bootstrap Secret and keys. Never disclose those values publicly.
3. Retain the existing release name, namespace, fullnameOverride, database identity, PVC, StorageClass and Secrets. Review custom overrides against the new chart; do not blindly reuse old values, image tags or internal flags. For managed PostgreSQL use the official Debian-based patch image; do not replace existing data with a fresh PVC.
4. Render the proposed values and confirm the resulting resource names and database destination before upgrade. Apply the chart with reviewed values using the existing release/namespace (replace the example identifiers if different):

```bash
helm upgrade utu-engine oci://ghcr.io/utu-engine/charts/utu-engine \
  --version 1.1.0 --namespace utu-engine \
  -f reviewed-values.yaml --wait --timeout 15m
```

5. Confirm application and database health, version, existing access and investigation data. Review migration logs and validate a representative investigation. A Helm rollback does not undo database migrations; use the verified restore procedure when necessary.

For a separate test installation, explicitly set a unique fullnameOverride, namespace and release name and use independent database storage/credentials.

See [installation guide](https://docs.utu-engine.com/getting-started/installation), [configuration examples](helm/examples/README.md) and [GitHub Releases](https://github.com/utu-engine/platform/releases).

## Immutable release artifacts and source notices

See [release artifact digests](third-party/releases/1.1.0.json) and [Third-party source availability](third-party/SOURCES.md).
