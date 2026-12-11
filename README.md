# UTU Engine

**Free self-hosted, AI-powered, application-centric incident investigation platform** for production troubleshooting and root cause analysis (RCA).

Light up your app. Find the root.

UTU Engine helps SRE, DevOps and application support engineers investigate production incidents using existing telemetry and scoped diagnostic tools. It correlates metrics, logs, traces and diagnostic evidence across observability, Kubernetes, databases, messaging systems, caches, hosts, deployment history and other supported sources, and follows configured application dependencies where permitted. Engineers review the evidence and validate AI-generated findings.

## Why UTU Engine?

- **Application context:** investigate a specific application and its declared dependencies rather than treating every signal as an isolated alert.
- **AI-assisted diagnostics:** the LLM selects permitted operations; the backend executes them within configured access boundaries.
- **Self-hosted:** deploy using Kubernetes and Helm; configure your own LLM provider and credentials (BYOK where required).
- **Free proprietary license:** no license fee for authorized personal and internal business use. Infrastructure and LLM provider charges are separate. UTU Engine is not open source.
- **Complementary to observability:** use your existing monitoring systems, not a replacement for them or a full incident management platform.

This repository provides the Helm chart, installation instructions and versioned
release information. It does not host the UTU Engine application source code.

## Diagnostic coverage

Examples of documented provider families (not an exhaustive list):

| Evidence family | Example providers |
| --- | --- |
| Metrics | Prometheus, VictoriaMetrics, Grafana Mimir |
| Logs, traces and audit | Elasticsearch, OpenSearch, Elastic APM, Grafana Loki/Tempo, VictoriaLogs/VictoriaTraces |
| Infrastructure and hosts | Kubernetes, Linux, Windows |
| Databases | PostgreSQL |
| Messaging and caches | Kafka, RabbitMQ, Redis/Valkey |
| Change and deployment metadata | GitHub, GitLab, Argo CD |

See the [provider catalogue](https://docs.utu-engine.com/connections/providers), [diagnostic Tools](https://docs.utu-engine.com/tools/overview) and [backend compatibility](https://docs.utu-engine.com/connections/versions) for release-specific availability and scope.

## Official links

- **Website:** [utu-engine.com](https://utu-engine.com/)
- **Documentation:** [docs.utu-engine.com](https://docs.utu-engine.com/)
- **Community:** [Join the official UTU Engine Discord](https://discord.gg/FBjQnTGqDX)
- **Product facts:** [product.json](https://utu-engine.com/product.json)
- **Changes:** [CHANGELOG.md](CHANGELOG.md) · [Release notes](RELEASE_NOTES.md)

## Distribution and installation

The `1.0.0` Helm chart is available in the repository under
[`helm/utu-engine`](helm/utu-engine). Check the [installation guide](https://docs.utu-engine.com/getting-started/installation) and [Releases](https://github.com/utu-engine/platform/releases) for version-specific instructions. Verify registry availability before installing a pinned image or OCI chart; the chart source alone does not establish registry availability.

| Artifact | Version-pinned reference |
| --- | --- |
| Docker image | `ghcr.io/utu-engine/platform:1.0.0` |
| Latest stable alias | `ghcr.io/utu-engine/platform:latest` |
| Helm OCI chart | `oci://ghcr.io/utu-engine/charts/utu-engine` |
| Helm chart version | `1.0.0` |

## Helm chart source

The source chart can be inspected in `helm/utu-engine`. With Helm 3:

```bash
git clone https://github.com/utu-engine/platform.git
cd platform
helm lint helm/utu-engine
helm template utu-engine helm/utu-engine --namespace utu-engine
```

If the matching image and OCI chart are available, install with:

```bash
helm upgrade --install utu-engine oci://ghcr.io/utu-engine/charts/utu-engine \
  --version 1.0.0 --namespace utu-engine --create-namespace
```

The chart is configured for `ghcr.io/utu-engine/platform:1.0.0` with
`IfNotPresent`, not a floating `main` or `latest` image.

## Configuration examples

See [Helm values overlays](helm/examples/README.md) for HTTPS Ingress and namespace-scoped diagnostic RBAC. Examples are illustrative; adapt and validate them before deployment.

## Security and operation

The official production distribution is designed to exclude the internal Test
Tool Lab and Full Technical Audit from user-configurable options. The standard
RCA report and redacted Technical Audit are retained.

The Helm chart uses Kubernetes Secrets for credentials and may deploy a
PostgreSQL 18 StatefulSet with persistent storage. Preserve Secrets and PVCs
across upgrades. Review RBAC, ingress TLS, egress and backups before production
installation. This chart does not automatically migrate existing Helm releases
with different names.

## Technical resources

- [Investigation workflow](https://docs.utu-engine.com/investigations/overview)
- [Connections and supported providers](https://docs.utu-engine.com/connections/overview)
- [Diagnostic tools](https://docs.utu-engine.com/tools/overview)
- [Cross-Application investigations](https://docs.utu-engine.com/investigations/cross-app)
- [Security and operational considerations](https://docs.utu-engine.com/administration/security)
- [Pricing and license boundaries](https://utu-engine.com/pricing/)

## Feedback and support

Join the [UTU Engine Discord community](https://discord.gg/FBjQnTGqDX) for technical discussions, community support, feature suggestions and product announcements. Community support is provided on a best-effort basis.

Report reproducible bugs or request integrations through [GitHub Issues](https://github.com/utu-engine/platform/issues). Do not include credentials, private endpoints, customer data or unredacted investigation evidence. For security vulnerabilities use security@utu-engine.com privately; for other questions use support@utu-engine.com.

## Release policy

Production versions are published as deliberately selected, verified SemVer
releases, not on every change to development. Version tags must not be silently
overwritten.

## License

UTU Engine is proprietary freeware for authorized personal and internal business use. See the [LICENSE](LICENSE) distributed in this repository and the [official license page](https://utu-engine.com/license/) for the applicable terms; review the license accompanying your installed release. Redistribution and third-party-facing commercialization are restricted. Third-party components retain their respective licenses;
see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for the initial public
inventory and third-party attribution information. For source references and release-specific source-access instructions, see [third-party source availability](third-party/SOURCES.md).
