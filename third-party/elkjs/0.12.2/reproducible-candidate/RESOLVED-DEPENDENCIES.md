# Resolved candidate dependency evidence — 2026-12-11

The reproducible candidate uses Guava and Guava GWT **33.3.0-jre**, not the declared 31.1-jre. The Gradle lock and GWT dependency graph prove dependency resolution. The compiler symbol map identifies com.google.common.collect, com.google.common.base, com.google.common.math, GWT runtime, EMF common/ecore, Xtext Xbase and ELK namespaces. Symbol presence is evidence of compiler participation, not a complete legal or binary inventory.

| Coordinate | Verified build input SHA-256 |
| --- | --- |
| com.google.guava:guava:33.3.0-jre | dfadc3bce3101eff1452aae47d7c833fee443b47bdf9ef13311b6c7cab663ddf |
| com.google.guava:guava-gwt:33.3.0-jre | 607038ed4f118a47f27ad1f0354ae2f31dc3eb807266f15b886bd57684a270ad |
| org.eclipse.elk:org.eclipse.elk.core.meta:0.12.0 | d95bed5b7d05569bb17bd2ad8d857879ad1033e9db9e31cdd1ccd69abfe04f8f |
| org.eclipse.elk:org.eclipse.elk.graph:0.12.0 | 44b0263d6206ab9c2d6a96e8db596a89c934f1223fabd2f209ada1b7300222eb |

The latter two coordinates belong to the fixed generator toolchain, not proven embedded in the worker at these versions. The Java ELK runtime source remains pinned to cd287dc28adc79628ebaaee93d4e47b9e54f4622.

The first candidate source archive is available at [source-only release](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-reproducible-candidate-sources), SHA-256 b88437d0c6a53a2e6f55d6fdf5680ff28a8476928e926684f28f65f46d57959a. It includes the exact patches, locks, generated sources and original upstream reference archive. Its earlier Guava source references are insufficient for this resolved candidate. Obtain the exact source JARs and notices before any distribution approval. No proprietary UTU code or product binaries are included. Status: pending review.

## Resolved source supplement published

[Download matching source materials](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-resolved-source-supplement). Archive SHA-256 `678b171223d7cb6577c81430469b8c0c9e568cb50fe1796595f056b0ac6694ab`; 3,429,051 bytes. Four exact resolved Maven binary inputs were checked against the locked build hashes before matching source JARs and POMs were collected. All 413 Java entries in Guava GWT's binary JAR are byte-identical to its matching source JAR. The source archive includes the original Guava binary license. [Guava 33.3.0 license](../../../../LICENSES/GUAVA-33.3.0-LICENSE.txt). This is candidate source material, not approval of product distribution.

## GWT runtime source correspondence

[Published GWT runtime source supplement](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-gwt-runtime-sources), SHA-256 `8f98851bc670316a01a2b7f3370a440b9eb3547a11b2a084e750c80e13407eef`, 2,071,252 bytes. Its Maven binary and POM match the exact prior verification lock. All nine missing compiler intrinsic/runtime Java paths were found in the GWT 2.13.0 source JAR. Across the three candidate source packages, 945 of 947 distinct minified-worker compiler source URIs map to source paths. The remaining two URIs are `Unknown` (ClassLiteralHolder and three synthetic array types) and a generated ElkJs EntryMethodHolder class. These are compiler-generated, not identified missing handwritten source. This is path correspondence and reproducibility evidence, not a claim that all licenses or every byte of the emitted JavaScript have been legally reviewed.
