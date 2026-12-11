# PostgreSQL 18.7 Alpine — candidate source references

This is a source reference for a proposed PostgreSQL derivative. It is not an announcement that this image is distributed, a product release, or a complete corresponding-source offer. The existing product release and database defaults are unchanged.

## PostgreSQL and gosu

- PostgreSQL 18.7: [source archive](https://ftp.postgresql.org/pub/source/v18.7/postgresql-18.7.tar.bz2), SHA-256 `441dfae4280cae3e0425e5f876f80559fb0731c140f1aae22b3e5a54d0411bfd`; PostgreSQL License.
- gosu 1.20: [pinned upstream source](https://github.com/tianon/gosu/tree/29b939aa5bd4dc588af765b8248f6e39150d2565).
- Go 1.27.5: [upstream source](https://github.com/golang/go/tree/go1.27.5).
- [github.com/moby/sys/user v0.4.1](https://github.com/moby/sys/tree/user/v0.4.1/user).
- [golang.org/x/sys v0.1.0](https://github.com/golang/sys/tree/v0.1.0).

## Alpine source recipes

The table records 43 distinct installed origin/version/aports revision triples from the candidate AMD64 and ARM64 images. The source collection retrieved recipe directories and checked available declared distfiles against each pinned APKBUILD SHA-512 list. The original license notices in each source apply. The references do not establish complete corresponding-source or legal approval.

| Origin | Version | Architecture | Exact aports revision |
| --- | --- | --- | --- |
| alpine-base | 3.25.0-r0 | amd64, arm64 | [9ab452d70bdd](https://github.com/alpinelinux/aports/tree/9ab452d70bdd82da9bb573e02c95d5ef0ba45892) |
| alpine-baselayout | 3.8.0-r0 | amd64, arm64 | [5b1304f9d08f](https://github.com/alpinelinux/aports/tree/5b1304f9d08f9bd7f8780f7d0cf47f99518b6a65) |
| alpine-keys | 2.6-r0 | amd64, arm64 | [b9f23becced4](https://github.com/alpinelinux/aports/tree/b9f23becced4d7b3ccc0fa0f28530243ccd314a0) |
| apk-tools | 3.0.11-r0 | amd64, arm64 | [2352a603e541](https://github.com/alpinelinux/aports/tree/2352a603e541c6c9f08c6099c8c101178779fb7d) |
| bash | 5.3.9-r2 | amd64, arm64 | [052899da729d](https://github.com/alpinelinux/aports/tree/052899da729dfcd14a202ddd63e5d5cc5e2fb533) |
| brotli | 1.2.1-r0 | amd64 | [0555dfaca900](https://github.com/alpinelinux/aports/tree/0555dfaca900c89acfda49a7dd7decc547dcd6a6) |
| brotli | 1.2.1-r0 | arm64 | [e3aa9d35acbc](https://github.com/alpinelinux/aports/tree/e3aa9d35acbcb4c1f595629ed44299f586ccca59) |
| busybox | 1.38.0-r9 | amd64, arm64 | [670c4c332e98](https://github.com/alpinelinux/aports/tree/670c4c332e98ff2e88db95867c088c82161d1cf5) |
| c-ares | 1.34.9-r0 | amd64, arm64 | [863067b6a039](https://github.com/alpinelinux/aports/tree/863067b6a03960f8a8c52f4b8f668f71601ea706) |
| ca-certificates | 20261020-r0 | amd64, arm64 | [1c5642bff0a8](https://github.com/alpinelinux/aports/tree/1c5642bff0a86736a8ae3a78f13977867add64ff) |
| curl | 8.23.0-r0 | amd64, arm64 | [b92ab102bb2a](https://github.com/alpinelinux/aports/tree/b92ab102bb2a752ea3f69911889ebd462b801121) |
| cyrus-sasl | 2.1.28-r9 | amd64, arm64 | [fac808c0fddf](https://github.com/alpinelinux/aports/tree/fac808c0fddf93e8980ec1f55972e6f69b78ba6f) |
| e2fsprogs | 1.47.4-r0 | amd64, arm64 | [8683a6972cb2](https://github.com/alpinelinux/aports/tree/8683a6972cb245fbbdb535dad6435a9930bb9374) |
| gcc | 15.2.0-r9 | amd64, arm64 | [21530a8b7b00](https://github.com/alpinelinux/aports/tree/21530a8b7b00b34c648a6b3744d461f32203a885) |
| gdbm | 1.26-r0 | amd64, arm64 | [1ea03990396d](https://github.com/alpinelinux/aports/tree/1ea03990396db618edfcc8a9a0bc6b72662bac8f) |
| icu | 78.3-r0 | amd64, arm64 | [272562d96b1c](https://github.com/alpinelinux/aports/tree/272562d96b1c5b44645b90b79985b1e9530fa1e3) |
| keyutils | 1.6.3-r4 | amd64, arm64 | [8bac74716d06](https://github.com/alpinelinux/aports/tree/8bac74716d06c84627ab02d101fd9d2bafd0a34c) |
| krb5 | 1.22.3-r0 | amd64, arm64 | [24f3be722639](https://github.com/alpinelinux/aports/tree/24f3be722639c1361bc59a3bbb23b21bab92e216) |
| krb5-conf | 1.0-r2 | amd64, arm64 | [1e61e67f5ea9](https://github.com/alpinelinux/aports/tree/1e61e67f5ea9737205367af45a06991fb26075b0) |
| libedit | 20260512.3.1-r0 | amd64, arm64 | [64eafb25d375](https://github.com/alpinelinux/aports/tree/64eafb25d375638d91df992d3603256ff8df52e2) |
| libffi | 3.8.2-r1 | amd64, arm64 | [aa6e8637fb04](https://github.com/alpinelinux/aports/tree/aa6e8637fb04989a94a2584544a9a161b17d42a0) |
| libidn2 | 2.3.8-r0 | amd64, arm64 | [8240e09aa2fd](https://github.com/alpinelinux/aports/tree/8240e09aa2fdd8f9979b2016be082273965aff0c) |
| libpsl | 0.21.5-r3 | amd64, arm64 | [6bd45b53fb31](https://github.com/alpinelinux/aports/tree/6bd45b53fb316dc01bda59f5feaf1e127eb64f22) |
| libunistring | 1.4.2-r0 | amd64, arm64 | [30d9f1934038](https://github.com/alpinelinux/aports/tree/30d9f19340385b2cd16eaf1cc6a9a8b30c4afe1c) |
| liburing | 2.15-r0 | amd64, arm64 | [7344d017446e](https://github.com/alpinelinux/aports/tree/7344d017446e17dc6925a188d5ccfedf8f4f4edd) |
| libverto | 0.3.2-r2 | amd64, arm64 | [84a227baf001](https://github.com/alpinelinux/aports/tree/84a227baf001b6e0208e3352b294e4d7a40e93de) |
| libxml2 | 2.13.9-r5 | amd64, arm64 | [28cefc597a15](https://github.com/alpinelinux/aports/tree/28cefc597a1524f6bfd57ad73c234ce901f09834) |
| libxslt | 1.1.43-r4 | amd64, arm64 | [945919ce17a3](https://github.com/alpinelinux/aports/tree/945919ce17a363f8a2f2a70458dfa286cbed8d15) |
| llvm22 | 22.1.8-r1 | amd64, arm64 | [97f094c48f12](https://github.com/alpinelinux/aports/tree/97f094c48f12c1ae9e84ba396ff19ab7beec4068) |
| lz4 | 1.10.0-r1 | amd64, arm64 | [1f16962f3423](https://github.com/alpinelinux/aports/tree/1f16962f34234a77fab0f4651459c4381b4a0cd6) |
| musl | 1.2.6-r7 | amd64, arm64 | [68e3a21a1aa6](https://github.com/alpinelinux/aports/tree/68e3a21a1aa6cc7d2b493f6dcf2e3489d85bccac) |
| ncurses | 6.6_p20261114-r0 | amd64, arm64 | [ab3642382454](https://github.com/alpinelinux/aports/tree/ab3642382454a22a21319ef99ee271d18233b069) |
| nghttp2 | 1.71.0-r0 | amd64, arm64 | [f1de02360edd](https://github.com/alpinelinux/aports/tree/f1de02360edd4c640f0661262a930f4cad6c2c2f) |
| nss_wrapper | 1.1.12-r1 | amd64, arm64 | [44ce39a09110](https://github.com/alpinelinux/aports/tree/44ce39a091100c59a3bd90df6c0312d302be3171) |
| openldap | 2.6.15-r0 | amd64, arm64 | [6ad358ae099e](https://github.com/alpinelinux/aports/tree/6ad358ae099e92d5c59fb8463b6b5e0ae58fd70f) |
| openssl | 3.5.10-r0 | amd64, arm64 | [50ad5d792191](https://github.com/alpinelinux/aports/tree/50ad5d792191f346db948d0ca6614c561e3d3b4b) |
| pax-utils | 1.3.11-r0 | amd64, arm64 | [b52be3442ea6](https://github.com/alpinelinux/aports/tree/b52be3442ea62ff9338745ccac4792fd4c57ab46) |
| readline | 8.3.3-r1 | amd64, arm64 | [a854c03acdac](https://github.com/alpinelinux/aports/tree/a854c03acdac188901fb012f7acbee70a36e8041) |
| tzdata | 2026f-r0 | amd64, arm64 | [99b2eee03e73](https://github.com/alpinelinux/aports/tree/99b2eee03e7395355bbab078555618a88b3c47b9) |
| util-linux | 2.42.4-r3 | amd64, arm64 | [087ea48145e2](https://github.com/alpinelinux/aports/tree/087ea48145e24307010ba91f403c5ff8f402568c) |
| xz | 5.8.5-r0 | amd64, arm64 | [9d880e4d52b4](https://github.com/alpinelinux/aports/tree/9d880e4d52b41141cc81ecd3e4ad39d7eb607923) |
| zlib | 1.4-r0 | amd64, arm64 | [b2950bb0ed4b](https://github.com/alpinelinux/aports/tree/b2950bb0ed4be3c96c018350a4d1848316bf211c) |
| zstd | 1.6.0-r1 | amd64, arm64 | [feb6f46f38c5](https://github.com/alpinelinux/aports/tree/feb6f46f38c5a25cb9b9cebb594733e9edea6be1) |

[Machine-readable source reference index](aports-source-index.json). Alpine source archive mirror: https://distfiles.alpinelinux.org/distfiles/v3.25/.

A release-specific image digest, complete source package and build materials, notices and distribution approval must be recorded before a derivative is offered for download. For source access requests, see [Third-party source availability](../../SOURCES.md). No proprietary application source is included here.

## Published source-only archive set

[Source reference release](https://github.com/utu-engine/platform/releases/tag/third-party-postgresql-18.7-alpine-source-reference). All 43 distinct pinned recipe revisions and the declared SHA-512-checked distfiles were collected and published. The separate upstream build archive includes PostgreSQL 18.7, pinned gosu/Go sources, verified Go modules and the derivative build recipe. This is not a database image release or final distribution approval.

| Archive | Bytes | SHA-256 |
| --- | ---: | --- |
| [utu-postgresql-18.7-alpine-sources-0.tar.gz](https://github.com/utu-engine/platform/releases/download/third-party-postgresql-18.7-alpine-source-reference/utu-postgresql-18.7-alpine-sources-0.tar.gz) | 196043686 | `d1a25ad05ead0609a88829f40265492b07215e229c3a46ca6e5b157d3b425543` |
| [utu-postgresql-18.7-alpine-sources-1.tar.gz](https://github.com/utu-engine/platform/releases/download/third-party-postgresql-18.7-alpine-source-reference/utu-postgresql-18.7-alpine-sources-1.tar.gz) | 118491668 | `8c28c738ef61ed9d3a8453c2a199203d047a41acae94517c3c1a4fa0c6c498b7` |
| [utu-postgresql-18.7-alpine-sources-2.tar.gz](https://github.com/utu-engine/platform/releases/download/third-party-postgresql-18.7-alpine-source-reference/utu-postgresql-18.7-alpine-sources-2.tar.gz) | 25926559 | `52d1a361af3288b254acd36ba7f58f569cbda798b47834fcb3923b3f59d3b47f` |
| [utu-postgresql-18.7-alpine-sources-3.tar.gz](https://github.com/utu-engine/platform/releases/download/third-party-postgresql-18.7-alpine-source-reference/utu-postgresql-18.7-alpine-sources-3.tar.gz) | 150005551 | `4b23836f39e53db227f0de444633f90f7d7780e3ff24b9ca59328c317335679b` |
| [utu-postgresql-18.7-upstream-build-sources.tar.gz](https://github.com/utu-engine/platform/releases/download/third-party-postgresql-18.7-alpine-source-reference/utu-postgresql-18.7-upstream-build-sources.tar.gz) | 59908028 | `f97c7224e1c27d576096e7c1d78a0ecea37ca3875ca5448acfbf23a563941e6e` |

[Machine-readable archive manifest](source-archive-manifest.json).
