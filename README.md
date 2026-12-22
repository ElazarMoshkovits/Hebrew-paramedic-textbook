# ספר לימוד לפרמדיקים | Hebrew Paramedic Textbook

**Draft 0.02 — December 22, 2026**

An open educational textbook in Hebrew for paramedic students, based on the U.S. national EMS education standards and scope-of-practice model. Medical terminology is presented in Hebrew and English. Draft 0.02 includes 11 parts, 62 chapters, 455 numbered sections, nine appendices, 161 chapter illustrations and 30 synthetic ECG exercises. It adds 5,075 words of revised teaching material, updates 39 sections, improves four illustrations and adds eight.

## Read and download

- [Download the 1,577-page illustrated PDF (draft 0.02)](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.02/Paramedic_Textbook_HE_Draft_0.02.pdf)
- [Release notes and verification information](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/tag/v0.02)
- [Previous draft 0.01 PDF](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/releases/download/v0.01/Paramedic_Textbook_HE_Refined_Explanations.pdf)
- [Hebrew table of contents](supporting/Table_of_Contents_HE.md)
- [Editable textbook and appendices](textbook/)
- [Hebrew–English medical glossary](supporting/Medical_Glossary_HE_EN.md)

This is an educational development draft. Clinical protocols, doses, procedures and reference values require qualified professional review and applicable local authorization before use in clinical practice. Practical competencies require supervised training and assessment. The text does not establish institutional accreditation or licensure.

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

The [curriculum traceability matrix](docs/curriculum-traceability.tsv) maps 1,062 baseline education, scope, institutional and historical requirement identities to the reader; [24 supplemental MUCC criteria](docs/mucc-traceability.tsv) are tracked separately. See the [reference registry](docs/references.md), [verification summary and professional review requirements](docs/verification.md), and [exact draft manifest](docs/draft-0.02-manifest.json). The [draft 0.02 change register](docs/draft-0.02-changes.tsv) records verified source changes, evidence and revision hashes. See the [independent curriculum audit](docs/draft-0.02-curriculum-review.md) and [revision-specific requirement mappings](docs/draft-0.02-curriculum-changes.tsv).

## Contributing and building

Contributions may be proposed through GitHub issues and pull requests. See [contribution guidance](CONTRIBUTING.md) for clinical evidence, bilingual terminology, curriculum traceability and illustration attribution. The [build guide](docs/build.md) provides the PDF regeneration and verification commands.

## License

- Original textbook content, documentation and original illustrations are available under [Creative Commons Attribution-ShareAlike 4.0 International](LICENSE).
- Build and verification software in `tools/` is available under the [MIT License](LICENSES/MIT.txt).
- Individual third-party image components retain their respective licenses and attribution. See [illustration credits](assets/illustrations/ATTRIBUTION.md) and the [machine-readable catalog](assets/illustrations/catalog.json). The source material remains subject to its original terms.

Project attribution: **Hebrew Paramedic Textbook — ElazarMoshkovits and contributors**. See the cited original authors for third-party materials.
