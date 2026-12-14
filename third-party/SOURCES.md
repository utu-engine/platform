# Third-party source availability

UTU Engine is proprietary freeware. Third-party components retain their own licenses and copyright notices. Nothing in the UTU Engine EULA restricts rights independently granted by those licenses.

## UTU Engine 1.1.0 — released materials

The Linux AMD64 and ARM64 image and Helm chart 1.1.0 are published. See the [immutable release artifact record](releases/1.1.0.json), [ELK.js release source notice](elkjs/0.12.2/SOURCE-NOTICE.md), [exact ELK source record](../LICENSES/ELKJS-0.12.2-SOURCE-RECORD.json), [Ubuntu runtime source record](ubuntu/26.04/README.md) including the GCC 16 supplement, and [Psycopg sources](psycopg/3.3.6/README.md). The official PostgreSQL image is separately pulled, not redistributed as a UTU-derived image. Earlier candidate references below are historical.

## Release-specific materials

For the exact release you received, consult [GitHub Releases](https://github.com/utu-engine/platform/releases), the notices supplied with the image, and the [third-party notices](../THIRD-PARTY-NOTICES.md). Version-specific source archives and checksums will be listed here when the corresponding release is qualified. A candidate source list is not a complete corresponding-source offer, nor proof that a component is shipped in a particular release.

If a required third-party source, build material or notice is missing, please contact **support@utu-engine.com** with the UTU Engine version, immutable OCI image digest and component name. Do not include credentials or private diagnostic data. Applicable upstream source-access rights are not contingent on acceptance of additional proprietary terms.

## ELK.js 0.12.2 — candidate source references

A [public upstream source reference archive](https://github.com/utu-engine/platform/releases/download/third-party-elkjs-0.12.2-sources/utu-elkjs-0.12.2-upstream-source-reference.tar.gz) and its [SHA-256 checksum](https://github.com/utu-engine/platform/releases/download/third-party-elkjs-0.12.2-sources/utu-elkjs-0.12.2-upstream-source-reference.tar.gz.sha256) are available without access to the private application repository. The archive contains unmodified upstream source materials and licenses; the prebuilt generated `lib` directory is intentionally excluded. This is a source-only reference package, not a UTU Engine product release or a complete corresponding-source offer.


The following original upstream source archives were retrieved during preparation of an upcoming release. The two Guava 31.1-jre entries are historical reference inputs only; the independently reproduced candidate resolves both Guava and Guava GWT at 33.3.0-jre, supplied by the resolved source supplement below. These original references are historical; for the shipped worker use the release-specific source record above.

| Component | Version | Upstream source |
| --- | --- | --- |
| ELK.js | 0.12.2 | [Pinned source and build scripts](https://github.com/kieler/elkjs/archive/4ef2a1def157aab8a5ba6ae0807f888c982f8f7d.tar.gz) |
| Java Eclipse ELK | 0.12.2 | [Pinned source](https://github.com/eclipse-elk/elk/archive/cd287dc28adc79628ebaaee93d4e47b9e54f4622.tar.gz) |
| EMF Common | 2.12.4 | [Source JAR](https://repo.maven.apache.org/maven2/com/genmymodel/emf/gwt/emf-common/2.12.4/emf-common-2.12.4-sources.jar) |
| EMF Ecore | 2.12.4 | [Source JAR](https://repo.maven.apache.org/maven2/com/genmymodel/emf/gwt/emf-ecore/2.12.4/emf-ecore-2.12.4-sources.jar) |
| Guava GWT | 31.1-jre | [Source JAR](https://repo.maven.apache.org/maven2/com/google/guava/guava-gwt/31.1-jre/guava-gwt-31.1-jre-sources.jar) |
| Guava | 31.1-jre | [Source JAR](https://repo.maven.apache.org/maven2/com/google/guava/guava/31.1-jre/guava-31.1-jre-sources.jar) |
| GWT User | 2.13.0 | [Source JAR](https://repo.maven.apache.org/maven2/org/gwtproject/gwt-user/2.13.0/gwt-user-2.13.0-sources.jar) |
| Xtext Xbase Lib | 2.36.0 | [Source JAR](https://repo.maven.apache.org/maven2/org/eclipse/xtext/org.eclipse.xtext.xbase.lib/2.36.0/org.eclipse.xtext.xbase.lib-2.36.0-sources.jar) |
| Xtend Lib | 2.36.0 | [Source JAR](https://repo.maven.apache.org/maven2/org/eclipse/xtend/org.eclipse.xtend.lib/2.36.0/org.eclipse.xtend.lib-2.36.0-sources.jar) |
| Xtext Xbase GWT | 2.36.0 | [Source JAR](https://repo.maven.apache.org/maven2/org/eclipse/xtext/org.eclipse.xtext.xbase.lib.gwt/2.36.0/org.eclipse.xtext.xbase.lib.gwt-2.36.0-sources.jar) |
| Xtend GWT | 2.36.0 | [Source JAR](https://repo.maven.apache.org/maven2/org/eclipse/xtend/org.eclipse.xtend.lib.gwt/2.36.0/org.eclipse.xtend.lib.gwt-2.36.0-sources.jar) |
| Babel helpers | 7.29.7 | [Package source](https://registry.npmjs.org/@babel/helpers/-/helpers-7.29.7.tgz) |
| Browserify | 14.5.0 | [Package source](https://registry.npmjs.org/browserify/-/browserify-14.5.0.tgz) |

The [component source checksum manifest](elkjs/0.12.2/component-sources.json) records the exact source archive URLs, byte lengths and SHA-256 digests verified during candidate preparation.

See [ELK.js source notice](elkjs/0.12.2/SOURCE-NOTICE.md), [upstream notices](elkjs/0.12.2/UPSTREAM-LICENSE-EVIDENCE.md) and the full license texts in [LICENSES](../LICENSES/). EMF Common/Ecore sources contain EPL-1.0 notices; some Ecore files also carry Apache Software License 1.1 notices. Preserve the original file-specific notices and terms. Guava, GWT, Xtext/Xtend and generated JavaScript may contain additional component-specific terms. The original upstream worker's historical MELK snapshot provenance remains unresolved. The replacement candidate instead uses immutable MELK 0.12.0 and independently matched output bytes; the reproduced worker is the one shipped in 1.1.0.

## Operating system and database components

The actual OS packages depend on the exact image and architecture. For source and licensing inquiries, provide the image digest using the contact above. Ubuntu packages use their individual upstream terms; the relevant source package and version must match the binary. [Ubuntu source package archive](https://launchpad.net/ubuntu/+source) and [Psycopg upstream](https://github.com/psycopg/psycopg) are starting points, not substitutes for applicable distribution obligations. A separately distributed PostgreSQL derivative requires its own image-specific notice and source record.

No proprietary UTU Engine application source is hosted here.

### PostgreSQL 18.7 Alpine candidate

See [the candidate PostgreSQL source references](postgresql/18.7-alpine/SOURCE-REFERENCES.md) for pinned PostgreSQL, gosu, Go and Alpine package revisions. This is a reference for an image under qualification, not a published image or a complete corresponding-source offer.

### ELK.js reproducible build candidate

See the [candidate build qualification and source transformation](elkjs/0.12.2/reproducible-candidate/README.md). This is not a completed corresponding-source offer or approval to distribute the candidate.

The [reproducible candidate source archive](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-reproducible-candidate-sources) is published. See the [resolved dependency correction](elkjs/0.12.2/reproducible-candidate/RESOLVED-DEPENDENCIES.md) before relying on the candidate sources. These materials are associated with release 1.1.0 above.

The [resolved ELK.js source supplement](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-resolved-source-supplement) includes the matching Guava 33.3.0-jre and generator 0.12.0 sources. It supplements, rather than replaces, the previous source archive.

The [GWT runtime source supplement](https://github.com/utu-engine/platform/releases/tag/third-party-elkjs-0.12.2-gwt-runtime-sources) supplies compiler intrinsic/runtime Java sources identified from the candidate worker's symbol map.

[PostgreSQL 18.7 Alpine candidate source archive set](https://github.com/utu-engine/platform/releases/tag/third-party-postgresql-18.7-alpine-source-reference) is published. The [archive manifest](postgresql/18.7-alpine/source-archive-manifest.json) records five source-only archives with exact SHA-256 and lengths; no image has been published.

[Ubuntu 26.04 internal runtime candidate source inventory](ubuntu/26.04/README.md) records 87 source-package versions, identical on both inspected architectures. The 1.1.0 source inventory includes the exact GCC 16 supplement.

[Ubuntu 26.04 runtime candidate source archives](https://github.com/utu-engine/platform/releases/tag/third-party-ubuntu-26.04-runtime-candidate-sources) are published; four archives, 87 exact source-package versions, verified against authenticated Ubuntu source indexes. See [archive manifest](ubuntu/26.04/source-archive-manifest.json).

[Psycopg 3.3.6 exact source distribution](psycopg/3.3.6/README.md) and original wheel license metadata are published against the production lock SHA-256. Final LGPL packaging/replacement and release review remain required.
