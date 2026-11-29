# UTU Engine v1.0.0 — distribution information

The public repository contains the Helm chart source for version 1.0.0. Check [GitHub Releases](https://github.com/utu-engine/platform/releases) and verify the matching registry artifacts before installing. A chart source version does not establish that the image or OCI package is available.

Version-pinned references:

- Container image: `ghcr.io/utu-engine/platform:1.0.0`
- OCI Helm chart: `oci://ghcr.io/utu-engine/charts/utu-engine` version `1.0.0`
- Helm defaults: image tag `1.0.0`, `IfNotPresent`
- Internal Test Tool Lab and Full Technical Audit are unavailable in the
  official production distribution; standard RCA and reduced Technical Audit
  remain available.

See [CHANGELOG.md](CHANGELOG.md), [configuration examples](helm/examples/README.md) and the [version-specific installation guide](https://docs.utu-engine.com/getting-started/installation).

Production installations require review of Kubernetes RBAC, persistent
PostgreSQL storage, TLS, network access and credential backups.
