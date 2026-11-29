# Changelog

This file tracks the public distribution repository, not unreleased development builds. A chart version or an entry here does not by itself establish availability of a matching image or OCI package.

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
