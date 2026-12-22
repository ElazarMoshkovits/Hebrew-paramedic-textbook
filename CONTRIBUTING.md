# Contributing

The textbook is intended to improve through review and collaborative development. Clinical and editorial proposals are welcome.

## Propose a change

1. Open an issue identifying the part, chapter, numbered section or figure ID and describing the proposed improvement.
2. Edit the relevant Markdown file in `textbook/` on a branch. Preserve the Hebrew right-to-left presentation, English bilingual medical terms, numbered section identifiers and educational level. If a section identifier must change, update its contents, glossary/index, and curriculum references in the same pull request.
3. Cite current authoritative clinical or educational sources with precise section, table, figure or page references. For medication doses and procedures, specify applicability and relevant local protocol dependencies. Separate written educational coverage from supervised performance requirements.
4. For artwork, update the image, caption, hash and attribution in `assets/illustrations/catalog.json` and `ATTRIBUTION.md`. Retain the license, original creator, source and modifications. ECG changes require checking the linked interpretation exercise and physical grid calibration.
5. For a pull request with substantive clinical changes, request independent qualified clinical review. Verify navigation, equations, dose and unit expressions and regenerated artwork if the PDF changes. Review the [verification summary](docs/verification.md).

All examples should use fictional or appropriately authorized, de-identified cases. Reference copyrighted sources by citation. Submit original educational explanations, and include the attribution and licensing required for any third-party material.

Project content contributions are licensed CC BY-SA 4.0 and build-script contributions MIT. Preserve each third-party component's existing license. By contributing you confirm you have the rights needed to share your contribution under the applicable license.
