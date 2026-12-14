# Ubuntu 26.04 internal runtime candidate — source reference

The [source inventory](runtime-candidate-source-index.tsv) records 87 exact source-package versions, identical for the internal AMD64 and ARM64 production-runtime candidates. The public references are not a product release or evidence of final image distribution approval. Matching sources must be retrieved using Ubuntu's authenticated source indexes and checked before external distribution. Each source package retains its original licenses and notices, including applicable OpenJDK Classpath Exception terms.

## Published source-only archives

[Download all four archives](https://github.com/utu-engine/platform/releases/tag/third-party-ubuntu-26.04-runtime-candidate-sources). The collection validated 87 distinct package/version pairs against Ubuntu's authenticated source indexes. See [source archive manifest](source-archive-manifest.json). This archive set corresponds to the inspected internal runtime candidate package inventory; final release-digest linkage and review remain pending.

## UTU Engine 1.1.0 release linkage

For the released image, the original 87-version inventory has one version difference on both architectures: gcc-16 16-20260322-1ubuntu1.1 replaces 16-20260322-1ubuntu1. The [exact GCC source supplement](https://github.com/utu-engine/platform/releases/tag/third-party-ubuntu-26.04-gcc16-source-supplement) provides the original source files and metadata. Archive SHA-256: d66f176566ffbe8664d43f415fc11387af412db91d4d3f9951f77ceb9f3e5854. See [release artifact record](../../releases/1.1.0.json) for the published OCI digests. The supplement completes the identified version delta, not a blanket legal or SBOM certification.
