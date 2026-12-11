# ELK.js 0.12.2 — independently reproduced candidate

This candidate is derived from the pinned upstream ELK.js and Java ELK revisions, with explicit functional-interface adapters substituted for eight static Java lambda expressions and a fixed build toolchain. Two independent builds produced identical API and worker bytes, patches, dependency locks and the contents of 719 generated source files. Upstream tests and UTU topology tests in Chromium and WebKit passed.

The [source transformation](prepare_elk_stable_adapters.py) applies only to two pinned upstream Java source blobs. Original source headers and upstream license terms are preserved. The [qualification record](qualification.json) records the exact candidate output and build input hashes. Hashes alone are not source delivery; the generated sources, full build patch and dependency verification files must be made available as part of any complete candidate source offer. This is not the original upstream generated worker, a product release, or a distribution approval. The previous [upstream reference package](../README.md) remains distinct.

The historical MELK snapshot is not claimed to have been reproduced. This experiment uses a fixed MELK 0.12.0 build configuration. Final embedded-component inventory, source completeness, release-digest linkage and applicable licensing review remain required. No proprietary UTU application source is provided or required by this candidate record.

Source and licensing inquiries: support@utu-engine.com.

## Source archive and dependency correction

[Source-only candidate archive](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-reproducible-candidate-sources), SHA-256 `b88437d0c6a53a2e6f55d6fdf5680ff28a8476928e926684f28f65f46d57959a`. See [resolved dependency evidence](RESOLVED-DEPENDENCIES.md): Guava 33.3.0-jre requires additional matching source materials. The archive is not approved corresponding-source delivery.

The required [resolved source supplement](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-resolved-source-supplement) is now published; see its exact checksum and evidence in [RESOLVED-DEPENDENCIES.md](RESOLVED-DEPENDENCIES.md). Final source completeness review remains pending.

The [GWT runtime source supplement](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-gwt-runtime-sources) covers the additional compiler-intrinsic source paths; see RESOLVED-DEPENDENCIES.md for the mapping evidence.
