# Changelog

This file tracks the public distribution repository, not unreleased development builds. A chart version or an entry here does not by itself establish availability of a matching image or OCI package.

## Distribution 1.1.0

### Investigation engine

- Optional Hypothesis Validation, Investigation Feedback, Application Knowledge and Investigation Quality Analytics.
- Source code RCA for GitHub/GitLab with scoped read-only analysis; improved evidence presentation and investigation context management.
- Telegram approval and eligible failed-step retry, improved linked and cross-application investigation handling.
- Unified Logs configuration, named Prometheus Entities, native Kafka and Redis/Valkey diagnostics, cluster-aware PostgreSQL and extended Argo CD configuration analysis.
- Improved application topology, report presentation, LLM response repair and diagnostic limits.

### Production distribution

- Helm 1.1.0 and application 1.1.0, AMD64 and ARM64.
- Official managed PostgreSQL image default updated to `postgres:18.7-trixie`; retain existing Debian-based PVCs and credentials.
- Updated deployment security controls and runtime dependencies. See the release-specific security documentation for confirmed fixes.
- Standard RCA and Partial Technical Audit remain; internal Tool Testing Lab, Full Technical Audit and PDF worker are excluded.
- EULA version 1.0 unchanged.

## Distribution chart 1.0.0

- Kubernetes and Helm deployment with a version-pinned image reference, a PostgreSQL StatefulSet, persistent storage and generated bootstrap credentials.
- Authentication enabled by default; HTTPS session-cookie configuration and optional Ingress.
- Configurable cluster or namespace-scoped read-only Kubernetes diagnostics; optional active network probes disabled by default.
- Public chart validation excludes configuration of internal Tool Testing Lab and Full Technical Audit features.

See [version-specific documentation](https://docs.utu-engine.com/reference/releases), [release artifact status](RELEASE_NOTES.md) and [GitHub Releases](https://github.com/utu-engine/platform/releases).

## Distribution repository improvements

- Public product and diagnostic-coverage descriptions, installation examples, issue templates and security reporting instructions.
- Links to the official product facts, documentation and compatibility catalogues.

These repository/documentation improvements are not a new application release. No image or chart version is changed by this entry.
