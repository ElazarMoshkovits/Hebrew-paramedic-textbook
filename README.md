# ספר לימוד לפרמדיקים | Hebrew Paramedic Textbook

**Draft 0.07 — Israeli EMS educational edition — December 28, 2026**

An open educational textbook in Hebrew for paramedic students, with U.S. national EMS education standards retained as the academic curriculum and an independent Israeli ALS clinical learning context. Draft 0.07 uses general Israeli EMS and ALS terminology throughout the teaching narrative, based on the April 2024 reference edition of the [ALS professional handbook](https://www.mdais.org/media/5033/als-2024.pdf). Exact source authorship is recorded in the bibliography and [reference registry](docs/references.md). The 62 chapters, 455 numbered sections, nine appendices, 87 medication cards, 166 chapter illustrations and 30 synthetic calibrated ECG exercises retain their educational content and clinical source context. Operational application depends on the protocols, equipment, authorization and medical oversight applicable to the actual service.

## Sources and credibility

All information in this book must come from recognized, free-to-read sources written or issued by physicians, other healthcare providers or trusted professional, academic and government bodies, and must be cited so readers can trace it back. Every future addition and revision follows the [source policy](docs/source-policy.md). The [December 27 audit](docs/audit-2026-12-27.md) and [medical follow-up](docs/audit-follow-up-0.07.md) document the claims checked, corrections and outstanding questions. The legacy bibliography still needs a complete review against the policy.

## Read and download

- [Download the illustrated Israeli ALS edition (draft 0.07)](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.07/Paramedic_Textbook_HE_Draft_0.07_Israeli_EMS.pdf)
- [Release notes and verification information](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/tag/v0.07)
- [Previous draft 0.06 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.06/Paramedic_Textbook_HE_Draft_0.06_Israeli_EMS.pdf)
- [Previous draft 0.05 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.05/Paramedic_Textbook_HE_Draft_0.05_Israeli_EMS.pdf)
- [Previous draft 0.04 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.04/Paramedic_Textbook_HE_Draft_0.04_Israeli_ALS.pdf)
- [Previous draft 0.03 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.03/Paramedic_Textbook_HE_Draft_0.03_Israeli_ALS.pdf)
- [Previous draft 0.02 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.02/Paramedic_Textbook_HE_Draft_0.02.pdf)
- [Previous draft 0.01 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.01/Paramedic_Textbook_HE_Refined_Explanations.pdf)
- [Hebrew table of contents](supporting/Table_of_Contents_HE.md)
- [Editable textbook and appendices](textbook/)
- [Hebrew–English medical glossary](supporting/Medical_Glossary_HE_EN.md)

This is an independent educational development draft. Israel-specific clinical teaching is based on the cited reference edition. Qualified medical and pharmacy review, current service protocols and circulars, applicable legislation, and personal clinical authorization govern clinical practice. Practical competencies require supervised training and assessment. The text does not establish institutional accreditation or licensure.

## Project files

| Path | Contents |
|---|---|
| [`textbook/`](textbook/) | Canonical editable Markdown manuscript, appendices and calibrated ECG illustrations |
| [`assets/illustrations/`](assets/illustrations/) | Approved chapter figures, captions and source/license records |
| [`supporting/`](supporting/) | Table of contents and glossary |
| [`docs/`](docs/) | Public reference registry, curriculum crosswalks, verification summary and exact release manifest |
| [`tools/`](tools/) | Reproducible typesetting, PDF export, ECG calibration and verification scripts |

The approved PDF is distributed as a release asset so future PDF editions can be downloaded by version while source changes are reviewed in Git.

## Curriculum and verification

The [curriculum traceability matrix](docs/curriculum-traceability.tsv) maps 1,062 baseline education, scope, institutional and historical requirement identities to the reader; [24 supplemental MUCC criteria](docs/mucc-traceability.tsv) are tracked separately. See the [reference registry](docs/references.md), [verification summary and professional review requirements](docs/verification.md), and [exact draft manifest](docs/draft-0.07-manifest.json). The [draft 0.07 change register](docs/draft-0.07-changes.tsv) records 142 entries from the latest medical review. The [link inventory](docs/draft-0.07-links.tsv) distinguishes confirmed responses from access limitations. The [draft 0.04 section, medication and illustration review coverage](docs/draft-0.04-review-coverage.tsv) records the preceding medical review. The [Israeli ALS protocol traceability matrix](docs/mda-als-2024-traceability.tsv) maps 130 source topics to reader sections, including two source topics lacking instructional content in the supplied PDF. See the [independent curriculum and local source audit](docs/draft-0.07-curriculum-review.md).

## Contributing and building

Contributions may be proposed through GitHub issues and pull requests. See [contribution guidance](CONTRIBUTING.md) for clinical evidence, bilingual terminology, curriculum traceability and illustration attribution. The [build guide](docs/build.md) provides the PDF regeneration and verification commands.

## License

- Original textbook content, documentation and original illustrations are available under [Creative Commons Attribution-ShareAlike 4.0 International](LICENSE).
- Build and verification software in `tools/` is available under the [MIT License](LICENSES/MIT.txt).
- Individual third-party image components retain their respective licenses and attribution. See [illustration credits](assets/illustrations/ATTRIBUTION.md) and the [machine-readable catalog](assets/illustrations/catalog.json). The source material remains subject to its original terms. The MDA manual is referenced by official page links and retains its own copyright. Original educational explanations and original project artwork are published under the project license.

Project attribution: **Hebrew Paramedic Textbook — ElazarMoshkovits and contributors**. See the cited original authors for third-party materials.
