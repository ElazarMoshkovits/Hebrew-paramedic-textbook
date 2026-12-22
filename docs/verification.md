# Draft 0.03 verification and open professional review requirements

December 22, 2026. Draft 0.03 is the Israeli ALS educational edition of the Hebrew paramedic textbook. The clinical adaptation uses the [Magen David Adom ALS professional handbook, April 2024](https://www.mdais.org/media/5033/als-2024.pdf), supplied as a 325-page PDF (SHA-256 `174a041e312d027bf641141d86a474b47e91fbb10fc9fe3b0ad7b87ce150a6a1`).

## Medical and editorial review

All 62 chapters and 455 numbered sections were reviewed for local relevance. The independent educational source review covered 308 localized section revisions, all nine appendices, and 19 new Israeli clinical case explanations. Bilingual clinical terms, condition-specific local treatment, clinical authorization, consultation and documentation, local equipment, destination selection and scope are identified throughout. Independent nonauthor review examined added medical content against the supplied manual, including visual flowcharts and authorization symbols. Clinical and editorial findings were corrected and exact revised texts reviewed before integration. All 161 original chapter illustrations were reviewed; two original teaching illustrations were added and one original triage illustration replaced. Relevant captions were corrected. The 30 ECG exercise images retain their physical grid calibration and separate educational interpretation.

The [verified change register](draft-0.03-changes.tsv) identifies source-backed changes and exact revision hashes. The [reference registry](references.md) records the source edition, source access and earlier international references. Medication education retains non-MDA examples as identified international comparisons and adds nine local medication cards. The local clinical statements have dated page-specific citations.

## Curriculum and source coverage

The [curriculum audit](draft-0.03-curriculum-review.md) reconciles all 1,062 baseline requirements, the 24 additional MUCC criteria, 62 chapters, 455 sections and 421 indexed learning objectives. The original curriculum records and supervised competency statuses remain intact. The [MDA ALS traceability matrix](mda-als-2024-traceability.tsv) maps 130 topics: 128 have available instructional content and source-linked reader coverage, spanning 303 instructional pages. PDF pp321–322 lack usable instructional content for the two listed equipment topics.

## PDF checks

The final export is 1,653 pages, containing 905,385 words of editable manuscript, 163 chapter illustrations, and 30 calibrated ECG exercises. The [exact release manifest](draft-0.03-manifest.json) records the 213 manuscript and illustration identities and the PDF SHA-256 `d11d922140f408a8e444e9719acb82968fb7c656a8161d8e3c49ff3267d10b59`.

### Structural, navigation and artwork checks

| Check | Final result |
|---|---:|
| Physical pages | 1,653 |
| Exact chapter and appendix text regions | 71 with zero detected alphanumeric or critical-symbol deficits |
| Named destinations | 972/972 |
| Outline entries | 809/809 |
| Printed contents and figure-index numbers checked by publication verifier | 730/730 |
| Independently matched front navigation rows | 700/700 |
| Internal link annotations (including footers) | 8,898 valid |
| External link annotations | 10,800 valid |
| Embedded chapter and ECG images, exact pixels | 193/193 |
| Artwork source/license and author/title records | 64/64 |
| ECG physical grid calibration | 30/30, 1 mm grid |
| Distinct MDA source-link URLs | 241/241 |
| MDA source-citation occurrences within correct reader regions | 1,478/1,478 |

The publication verifier detected no out-of-range named destinations, broken internal navigation, text replacement characters, critical-symbol loss, page-bound violations, missing images, unexpected raster images or empty text pages. The separate global reviewer examined all link annotations and figure locations, including credited author/title labels and source/licensing links. The manual's page-specific links are present in the correct reader regions. Their locators reconcile to the supplied source edition. The source registry records external guideline access limitations.

### Visual and RTL numerical verification

The first integrated PDF was quarantined after independent source reconciliation found duplicated local adaptations in two chapters. Both chapters were rebuilt against the frozen prior-edition manuscript and independently accepted again, while 60 unaffected chapter candidates retained their accepted text. The corrected second export was independently examined in its entirety. The audit inspected all 1,653 overview pages, 781 detailed page selections (some overlap), and the 11 wide pages at higher resolution; the source-linked passages, captions, tables, chapter openings, figure index and source credits were examined.

Independent physical numerical review identified ambiguous number/unit or age/threshold associations in six passages. The source-equivalent clarifications in §§32.8, 35.2, 49.2, 58.3, Appendix D D26 and Appendix E E-68 were reviewed and approved before the final export. The third export retained the pagination of the corrected second export. Exact independent raster comparison confirmed 1,629 of 1,653 complete pages were pixel-identical (including footers, at 550-pixel portrait and 1,320-pixel landscape widths), including all 11 landscape pages. All 24 changed page interiors were freshly reviewed, with high-resolution inspections of the six corrected numerical passages. A further independent physical audit found a fentanyl route association ambiguity in Appendix E E-33. The fourth and final export clarifies the separate IV/IM and IN dose and repeat instructions and the MDA pain-pathway versus ACS dose-reduction criteria. All 1,652 unaffected pages were independently confirmed pixel-identical to the reviewed third export; page 1,566 was independently reviewed at high resolution. The figure index fits within the 17-page front matter. Valid sparse chapter-end pages contain chapter references or illustrations.

The independent final numerical audit reconciled 7,638 whole-book expression occurrences, with 7,624 directly matched in logical text extraction. All 14 extraction residuals match the previously verified baseline including expression, region and occurrence count. The 68 earlier physical numerical-expression groups were independently rechecked. The directed final audit located all 595 revised numerical source blocks on 418 pages, encompassing 3,794 expression groups. Of these, 3,639 matched automated physical checks and 155 conservative flags were adjudicated by rendered-page inspection and exact reference-render equivalence. All 20 low-confidence localization windows attained complete token coverage across adjacent pages.

The whole-book conservative same-line physical matcher reported 1,800 residuals, including 1,704 shared baseline residuals and 96 increased residuals across 87 groups. The independent Hebrew-unit check reported 172 residual occurrences, 142 shared baseline residuals and 30 increased occurrences across 27 groups. Every increase maps to a directed source-block visual check. These heuristic residuals include line wraps, intervening directionally mixed text and extraction behavior. All 102 unaffected previously adjudicated pages were confirmed exact pixel-identical at 180 dpi from the third to final export. Page 1,566 was freshly inspected. The final audit identified no unresolved material numerical association, lost text, clipped figure, or navigation defect. All source/clinical scope issues that require professional adjudication remain documented below.

## Source discrepancies and issues requiring professional clarification

The following differences in the 2024 publication, and between the publication and the international educational material, are explicitly identified in the reader. The required action is to confirm the applicable current local clinical instruction through qualified medical oversight.

| Issue | Source pages | Reader context |
|---|---|---|
| Pediatric post-arrest EtCO₂ target differs between the flowchart (35–45 mmHg) and explanatory text (35–40 mmHg). | [39–40](https://www.mdais.org/media/5033/als-2024.pdf#page=39) | Chapter 33, Chapter 53, Appendix B |
| Double sequential external defibrillation timing is printed with an unusual millisecond value. Confirm device compatibility and actual procedure. | [31](https://www.mdais.org/media/5033/als-2024.pdf#page=31) | Chapter 33; the timing ambiguity is not used as an operational instruction |
| Generic IO aspiration wording, infant-specific NIO aspiration step and age-specific flushing volumes require device-specific training and current instructions. | [263–265](https://www.mdais.org/media/5033/als-2024.pdf#page=263) | Chapter 22 |
| Adult endotracheal epinephrine dilution differs between the arrest diagrams and drug card. | [30](https://www.mdais.org/media/5033/als-2024.pdf#page=30), [32](https://www.mdais.org/media/5033/als-2024.pdf#page=32), [281](https://www.mdais.org/media/5033/als-2024.pdf#page=281) | Chapter 33 and Appendix E |
| Pediatric amiodarone repeat timing and infusion duration need reconciliation. The pediatric algorithm uses broader WPW and known iodine-sensitivity wording than the adult rhythm guidance; applicability and allergy terminology require confirmation. | [103–106](https://www.mdais.org/media/5033/als-2024.pdf#page=103) | Chapters 29, 53 and Appendix E |
| Pediatric bradycardia epinephrine endotracheal dose and drug card IV/IO maximum are route-specific, and require verification when interpreting the limits. | [107](https://www.mdais.org/media/5033/als-2024.pdf#page=107), [282](https://www.mdais.org/media/5033/als-2024.pdf#page=282) | Chapters 29, 33, 53 and Appendix E |
| Pediatric dextrose concentration and recheck timing vary by clinical pathway (arrest, seizure, altered consciousness); neonatal cycle and age context require confirmation. | [37–42](https://www.mdais.org/media/5033/als-2024.pdf#page=37), [109–111](https://www.mdais.org/media/5033/als-2024.pdf#page=109), [296](https://www.mdais.org/media/5033/als-2024.pdf#page=296) | Chapters 33–35, 52–53 and Appendix E |
| Pediatric asthma ipratropium dose weight bands leave the exact 20 kg boundary unstated. | [100](https://www.mdais.org/media/5033/als-2024.pdf#page=100) | Chapter 27 |
| Pediatric tachycardia age bands overlap at stated cutoff ages. | [103](https://www.mdais.org/media/5033/als-2024.pdf#page=103) | Chapter 29 |
| Pediatric freeze-dried plasma (FDP) volume and repeat wording differ in the trauma and procedure sections; the product mixing medium needs verification against the approved product and instructions. | [119–120](https://www.mdais.org/media/5033/als-2024.pdf#page=119), [268–269](https://www.mdais.org/media/5033/als-2024.pdf#page=268) | Chapters 22, 38, 45, 53 and Appendix E / clinical preparation context |
| Calcium gluconate administration time for crush-related hyperkalemia differs between the crush protocol and medication card. | [126](https://www.mdais.org/media/5033/als-2024.pdf#page=126), [317](https://www.mdais.org/media/5033/als-2024.pdf#page=317) | Chapters 35, 43, 50 and Appendix E |
| Chemical burn irrigation exception uses terminology that requires product-specific hazard confirmation. | [133](https://www.mdais.org/media/5033/als-2024.pdf#page=133) | Chapter 50 |
| Pain documentation quality indicator uses different GCS eligibility boundaries in the overview and detailed criteria. | [230](https://www.mdais.org/media/5033/als-2024.pdf#page=230), [234](https://www.mdais.org/media/5033/als-2024.pdf#page=234) | Chapters 1, 5 and 18; assessment documentation |
| Percutaneous occupational exposure wound-care instructions differ from WHO/ILO HealthWISE wording. Immediate assessment and urgent reporting are emphasized, and current occupational health instructions require confirmation. | [198](https://www.mdais.org/media/5033/als-2024.pdf#page=198) | Chapter 2 |
| Israeli emergency bandage and electric suction topics are listed but lack usable source lesson content. | [319](https://www.mdais.org/media/5033/als-2024.pdf#page=319), [321–322](https://www.mdais.org/media/5033/als-2024.pdf#page=321) | Existing educational skills, Chapter 25 and trauma hemorrhage care; current exact device-specific procedure verification pending |

## Remaining professional review requirements

The draft is an educational source reconciliation and internal medical/editorial review. Qualified external validation is pending before use as a clinical training authority, operational protocol or accredited professional publication.

- MDA medical director and specialty clinicians, with a qualified clinical pharmacist, should confirm current local updates, dose/route/concentration/interval/maximum, age and weight thresholds, contraindications, consultation requirements, local device use, transport pathways, medication stock and the source ambiguities above.
- A qualified Israeli paramedic educator should validate clinical and skill-station teaching, Hebrew and bilingual terminology, cases, questions, answers and the application of local versus international sources.
- Applicable Israeli law, consent/refusal, patient privacy and reporting, team-level scope, local authorization, jurisdictional transfer and other institution-specific legal provisions require current qualified validation.
- Supervised clinical and field experience, performance of hands-on practical skills, institutional approval and accreditation must be established through qualified programs.
- Full-text review of the November 2026 ISPAD pediatric hypoglycemia update and December 2026 NASEMSO prehospital transfusion guideline remains pending as documented in [international source access](references.md#newly-released-guideline-access). The cited local source edition was available in full except the two device lesson pages noted above.
- Material changes to accepted medical text, dose examples, algorithms, references and artwork require renewed nonauthor review. All artwork/third-party credits and source links are maintained in the [catalog](../assets/illustrations/catalog.json) and [attribution file](../assets/illustrations/ATTRIBUTION.md).

The earlier [draft 0.02 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.02/docs/verification.md) is preserved by release tag.
