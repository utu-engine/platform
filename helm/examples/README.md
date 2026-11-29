# UTU Engine Helm configuration examples

These are illustrative values overlays for the checked-in 1.0.0 chart. They contain no credentials or customer identifiers. Replace placeholders and check cluster compatibility before use. Do not apply the examples blindly to an existing installation.

| File | Purpose |
| --- | --- |
| [https-values.yaml](https-values.yaml) | HTTPS Ingress using an existing controller, DNS and TLS Secret in the release namespace. |
| [namespace-reader-values.yaml](namespace-reader-values.yaml) | Narrow in-cluster Kubernetes reader access to explicitly named namespaces; optional cluster reads and active network probes are disabled. |

From the repository root, validate without deploying:

```sh
helm lint ./helm/utu-engine -f helm/examples/https-values.yaml
helm template utu-engine ./helm/utu-engine --namespace utu-engine -f helm/examples/https-values.yaml
helm lint ./helm/utu-engine -f helm/examples/namespace-reader-values.yaml
helm template utu-engine ./helm/utu-engine --namespace utu-engine -f helm/examples/namespace-reader-values.yaml
```

For installation and upgrades, follow the [official guide](https://docs.utu-engine.com/getting-started/installation). The chart does not create the ingress controller, DNS or certificates. Namespace-scoped permissions can limit diagnostic coverage; externally configured kubeconfig credentials require their own scope. Review the migration from existing cluster-wide roles before upgrading.

Use local values files or existing Secrets for sensitive settings; never commit credentials. Verify image availability before deploying.
