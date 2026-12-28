# Contributing

The textbook is intended to improve through review and collaborative development. Clinical and editorial proposals are welcome.

## Sources

Every contribution must follow the [source policy](docs/source-policy.md): only recognized, free-to-read, professionally authored and traceable sources. Content without such a source is not accepted.

## Propose a change

1. Open an issue identifying the part, chapter, numbered section or figure ID and describing the proposed improvement.
2. Edit the relevant Markdown file in `textbook/` on a branch. Preserve the Hebrew right-to-left presentation, English bilingual medical terms, numbered section identifiers and educational level. If a section identifier must change, update its contents, glossary/index, and curriculum references in the same pull request.
3. Cite current sources accepted by the [source policy](docs/source-policy.md) with precise section, table, figure or page references and direct links. For medication doses and procedures, identify the applicable MDA ALS protocol and edition, exact printed page, indication, route, dose, concentration, repeat interval, maximum, contraindications and physician-approval requirements. Identify differences from other current guideline sources and document ambiguity or change notices. Update the [Israeli ALS protocol traceability matrix](docs/mda-als-2024-traceability.tsv) as applicable. Separate written educational coverage from supervised performance requirements.
4. For artwork, update the image, caption, hash and attribution in `assets/illustrations/catalog.json` and `ATTRIBUTION.md`. Retain the license, original creator, source and modifications. ECG changes require checking the linked interpretation exercise and physical grid calibration.
5. For a pull request with substantive clinical changes, request independent qualified clinical review. Verify navigation, equations, dose and unit expressions and regenerated artwork if the PDF changes. Review the [verification summary](docs/verification.md).

All examples should use fictional or appropriately authorized, de-identified cases. Reference copyrighted sources by citation. Use original explanations and avoid incorporating the MDA manual’s proprietary figures, diagrams or verbatim text. Submit original educational explanations, and include the attribution and licensing required for any third-party material.

Project content contributions are licensed CC BY-SA 4.0 and build-script contributions MIT. Preserve each third-party component's existing license. By contributing you confirm you have the rights needed to share your contribution under the applicable license.
