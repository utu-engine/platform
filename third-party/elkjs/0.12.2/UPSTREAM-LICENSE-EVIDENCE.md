# ELK.js 0.12.2 — upstream license evidence (candidate)

These unmodified upstream project notices are preserved as evidence and included with the candidate. Project-level licenses do not establish the precise contents of the generated worker. In particular, upstream lists may contain dependencies not shipped by UTU.

| File | Pinned upstream source | Git blob |
|---|---|---|
| ECLIPSE-ELK-0.12.2-NOTICE.md | [source](https://github.com/eclipse-elk/elk/blob/cd287dc28adc79628ebaaee93d4e47b9e54f4622/NOTICE.md) | `ca2a52e4e3ebf9e25835a81046f3c01a2bc14c9f` |
| ECLIPSE-ELK-0.12.2-EPL-2.0.md | [source](https://github.com/eclipse-elk/elk/blob/cd287dc28adc79628ebaaee93d4e47b9e54f4622/LICENSE.md) | `9d21324202c7acfdfe06fda0bf7ceb3b408d15e7` |
| GUAVA-31.1-COPYING.txt | [source](https://github.com/google/guava/blob/0a17f4a429323589396c38d8ce75ca058faa6c64/COPYING) | `d645695673349e3947e8e5ae42332d0ac3164cd7` |
| GWT-2.13.0-APACHE-2.0.txt | [source](https://github.com/gwtproject/gwt/blob/b7117c157bbb3bcfcc022433e307722a8e12fb33/user/src/com/google/gwt/core/COPYING) | `d9a10c0d8e868ebf8da0b3dc95bb0be634c34bfe` |
| XTEXT-2.36.0-EPL-2.0.txt | [source](https://github.com/eclipse-xtext/xtext/blob/6c3118540d0d646b604079b1f4e9dd89fe4a9bd9/LICENSE) | `e23ece2c852415800ac224b74ede6c5849f6f88d` |
| XTEXT-2.36.0-NOTICE.md | [source](https://github.com/eclipse-xtext/xtext/blob/6c3118540d0d646b604079b1f4e9dd89fe4a9bd9/NOTICE.md) | `7d46a98235ea5bd0252940942ac5e9dc29ca3b71` |

The upstream ELK.js release explicitly identifies ELK 0.12.2. Its build declares GWT 2.13.0, Guava 31.1-jre, EMF/GWT 2.12.4, Xtext/Xtend 2.36.0, and MELK 0.13.0-SNAPSHOT. The upstream unminified generated worker contains identifiers for com.google.gwt, com.google.common, and org.eclipse.emf. This is not a complete class-to-source mapping, nor a complete SBOM. Remaining: retrieve and review exact EMF/GWT source JARs and notices; establish relevant generated code/source mapping and snapshot provenance; review embedded code and preserve applicable notices; verify packaged final OCI artifacts. Production distribution remains pending.

## Source archive review (11 December 2026)

Source JARs for EMF Common/Ecore, Guava/GWT and Xtext/Xtend and the Babel/Browserify package archives have now been retrieved. EMF Java headers contain EPL-1.0 notices; Ecore `RegEx.java` and `DataValue.java` also carry Apache-1.1 terms. The original notices remain in the upstream source archives. See the [source reference list](../../SOURCES.md) and the additional full license texts. Exact historical generator snapshot and generated-source mapping remain unresolved; this record does not authorize distribution.
