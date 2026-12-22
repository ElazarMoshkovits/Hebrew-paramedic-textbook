# Draft 0.04 verification and open professional review requirements

December 22, 2026. Draft 0.04 is the independently reviewed refinement of the Israeli ALS educational edition of the Hebrew paramedic textbook. The specified local clinical source remains the [Magen David Adom ALS professional handbook, April 2024](https://www.mdais.org/media/5033/als-2024.pdf), supplied as a 325-page PDF (SHA-256 `174a041e312d027bf641141d86a474b47e91fbb10fc9fe3b0ad7b87ce150a6a1`). The prior accepted draft 0.03 serves as the exact baseline. The source registry records source access and edition limits.

## Medical, editorial and illustration review

Three specialist authors reviewed all 62 chapters and 455 numbered sections (63 revised), all nine appendices and all 87 drug cards (18 revised). Independent nonauthor reviewers examined the changed statements against the actual manual, including decision flowcharts, consultation symbols, age and weight branches, drug concentration, route, timing, limits, device landmarks, transport and reassessment. Review findings were corrected at the candidate level and independently accepted by exact SHA-256 before integration. A supplementary lead source reconciliation and curriculum audit checked relationships among the changed locations. Retained source material was reviewed for relevance, carried forward from the previously accepted revision and checked for continuity. The review is medical-source and educational verification performed by AI agents. Qualified external professional validation remains open.

All 163 chapter illustrations from the previous edition were examined. The new edition contains 166 chapter figures (three original additions, two redesigned original figures) and preserves all previous third-party source and licensing records and all 30 calibrated synthetic ECG exercises. The [catalog](../assets/illustrations/catalog.json) identifies the exact artwork; the [credits](../assets/illustrations/ATTRIBUTION.md) identify sources and licenses. The original diagrams illustrate the cardiac cycle, shock mechanisms, CPR compression/recoil, hemostasis drug targets and local chest landmarks. MDA facts are cited in the text and credits, and original project artwork uses its own design.

The [verified change register](draft-0.04-changes.tsv) records source-linked changes, earlier and accepted SHA-256 values and nonauthor review status. The [review coverage ledger](draft-0.04-review-coverage.tsv) records each chapter section, figure, medication card and appendix disposition, including independently reviewed corrections made after physical PDF review. The [reference registry](references.md) records the dated MDA edition and clinical references, including any limits on newly released international material.

## Curriculum and local protocol source coverage

The [curriculum audit](draft-0.04-curriculum-review.md) reconciles 1,062 baseline educational requirements, 24 supplemental MUCC criteria, 62 chapters, 455 sections and 421 chapter learning objectives. Appendix G retains all practical skill and institutional criteria and their supervised or local validation statuses. The [MDA ALS traceability matrix](mda-als-2024-traceability.tsv) resolves all 130 source topics and retains linked coverage of all 128 topics with instructional content (303 pages). PDF pp321–322 lack usable instructional content for the two equipment topics. Exact current MDA device guidance remains subject to qualified local review.

## Final PDF checks

The final corrected export contains 1,666 pages, 912,294 words of editable manuscript (6,909 more than draft 0.03), 166 chapter illustrations and 30 calibrated ECG exercises. The [release manifest](draft-0.04-manifest.json) binds the 20 manuscript files, 196 images and exact released PDF to SHA-256 `f26c5adcd90cd5eee494a60221624ac751d7da7de68cc5d1b7ce8fa8c1f13c44`.

| Check | Final result |
|---|---:|
| Physical pages | 1,666 |
| Exact chapter and appendix text regions with zero alphanumeric or critical-symbol deficit | 71/71 |
| Named destinations | 975/975 |
| Outline entries (including titles and destination pages) | 809/809 |
| Printed contents and figure-index page-number matches by publication verifier | 733/733 |
| Independently matched front navigation rows | 703/703 |
| Internal link annotations | 8,958 valid |
| External link annotations | 11,206 valid |
| Explicit web citations matched within reader regions | 4,736/4,736 |
| Distinct MDA source URLs | 245/245 |
| MDA source citation occurrences in correct reader regions | 1,579/1,579 |
| Chapter and ECG image pixel identities | 196/196 |
| Artwork author, title, source and license credit records | 64/64 |
| Physical ECG grid calibration | 30/30, 1 mm grid |
| Printed page numbers and footer navigation (cover exempt) | 1,665/1,665 |

The publication verifier and independent global audit report zero missing or out-of-range destinations, invalid links, lost critical symbols, replacement characters, empty pages, bounds violations, missing images, extra rasters or duplicate illustration identities. The PDF is set to right-to-left viewer direction. Link validity within the exported PDF and source-linked clinical teaching were checked; continuing external page availability is subject to the source registry.

### Full visual and numerical inspection

The first draft 0.04 export was compared page-by-page to the exact accepted draft 0.03 PDF. Of 1,666 pages, 1,027 page interiors matched a previously accepted page raster, including after pagination shifted, and 552 complete pages matched. The reviewers individually inspected all 639 changed page interiors and all 11 landscape pages, with high-resolution review of the new figures, amended clinical passages, numerical contexts, tables, footnotes and credits. Every printed page number and footer link was verified. The three clinical RTL ambiguities (oxygen saturation target in §26.1, fentanyl calculation in §62.4, and salbutamol route-specific doses in drug card E-16) and two appendix locator changes (A and I) were corrected in the manuscript and independently accepted by exact source hashes before re-export.

The second and final export retained all 1,666 pages. Independent exact raster comparison of entire pages at 550-pixel portrait and 1,320-pixel landscape widths confirms that 1,654 pages are identical to the independently reviewed first export, at the same page number. The 12 changed pages (464–465, 1486–1491, 1525–1526, 1573 and 1656) were individually inspected. High-resolution examination confirmed the corrected Hebrew number/unit and source-page associations and the chapter/appendix navigation. All 11 landscape pages remained identical, and all 1,665 numbered page footers were reverified.

The independent whole-book numerical audit reconciled 7,701 expected expression occurrences and matched 7,687 directly in logical PDF text extraction. The 14 extraction residuals have exactly the earlier approved baseline keys and occurrence counts. The directed final audit covered 161 source blocks on 120 pages (2,008 numerical-expression groups, 150 conservative flags adjudicated), including the rechecked 68 previously approved physical groups. For the 151 directed blocks carried forward from R1, exact full-page raster, raw text and physical glyph-line equivalence was confirmed. Ten directed blocks on the changed R2 pages were freshly inspected, covering 118 groups and seven conservative flags. All 12 low-confidence localization windows attained full combined token coverage.

The conservative whole-book physical same-line audit found 1,820 residual occurrences (1,799 shared with the prior release and 21 increases linked to 18 directly reviewed source-block groups; one prior occurrence resolved). The separate Hebrew-unit matcher had 169 residual occurrences, all shared with the approved baseline, with three resolved and no increases. Line wraps and mixed writing directions explain the conservative matcher residuals; each increased group is linked to independently reviewed rendered evidence. All 12 changed pages were separately examined at high resolution. The final independent checks identified no remaining material numerical formatting, visual, illustration, navigation or text-completeness defects.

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
| Pediatric freeze-dried plasma (FDP) volume and repeat wording differ in the trauma and procedure sections. Page 269 lists a 200 mL distilled-water kit and refers to saline in the mixing step. Verify the exact approved product and reconstitution instructions. | [119–120](https://www.mdais.org/media/5033/als-2024.pdf#page=119), [268–269](https://www.mdais.org/media/5033/als-2024.pdf#page=268) | Chapters 22, 38, 45, 53 and Appendix E / clinical preparation context |
| Calcium gluconate administration time differs (1–2 minutes in crush protocol versus 5 minutes in the card). Hyperkalemia is listed as an indication and renal failure, heart failure and digitalis use as contraindications. Qualified local reconciliation is required. | [126](https://www.mdais.org/media/5033/als-2024.pdf#page=126), [317](https://www.mdais.org/media/5033/als-2024.pdf#page=317) | Chapters 35, 43, 50 and Appendices D/E |
| Chemical burn irrigation exception uses terminology that requires product-specific hazard confirmation. | [133](https://www.mdais.org/media/5033/als-2024.pdf#page=133) | Chapter 50 |
| Pain documentation quality indicator uses different GCS eligibility boundaries in the overview and detailed criteria. | [230](https://www.mdais.org/media/5033/als-2024.pdf#page=230), [234](https://www.mdais.org/media/5033/als-2024.pdf#page=234) | Chapters 1, 5 and 18; assessment documentation |
| Percutaneous occupational exposure wound-care instructions differ from WHO/ILO HealthWISE wording. Immediate assessment and urgent reporting are emphasized, and current occupational health instructions require confirmation. | [198](https://www.mdais.org/media/5033/als-2024.pdf#page=198) | Chapter 2 |
| Pediatric oral glucose gel bands overlap at exactly six years. The same source's arrest versus pulse-present glucose concentration rules apply to different contexts. | [37–38](https://www.mdais.org/media/5033/als-2024.pdf#page=37), [109–111](https://www.mdais.org/media/5033/als-2024.pdf#page=109) | Chapters 34, 53 and Appendix E |
| Traumatic cardiac arrest diagram and detailed text differ for slow organized PEA with penetrating trauma; the exact 15-minute transport boundary is unstated. | [130–131](https://www.mdais.org/media/5033/als-2024.pdf#page=130) | Chapter 51 |
| Needle decompression device wording distinguishes older than age 14 and younger children, without explicitly identifying exact age 14. Verify approved device, age and sizing. | [260](https://www.mdais.org/media/5033/als-2024.pdf#page=260) | Chapter 46 |
| Israeli emergency bandage and electric suction topics are listed but lack usable source lesson content. | [319](https://www.mdais.org/media/5033/als-2024.pdf#page=319), [321–322](https://www.mdais.org/media/5033/als-2024.pdf#page=321) | Existing educational skills, Chapter 25 and trauma hemorrhage care; current exact device-specific procedure verification pending |

## Remaining professional review requirements

The draft is an educational source reconciliation and internal medical/editorial review. Qualified external validation is pending before use as a clinical training authority, operational protocol or accredited professional publication.

- MDA medical director and specialty clinicians, with a qualified clinical pharmacist, should confirm current local updates, dose/route/concentration/interval/maximum, age and weight thresholds, contraindications, consultation requirements, local device use, transport pathways, medication stock and the source ambiguities above.
- A qualified Israeli paramedic educator should validate clinical and skill-station teaching, Hebrew and bilingual terminology, cases, questions, answers and the application of local versus international sources.
- Applicable Israeli law, consent/refusal, patient privacy and reporting, team-level scope, local authorization, jurisdictional transfer and other institution-specific legal provisions require current qualified validation.
- Supervised clinical and field experience, performance of hands-on practical skills, institutional approval and accreditation must be established through qualified programs.
- Full-text review of the November 2026 ISPAD pediatric hypoglycemia update and December 2026 NASEMSO prehospital transfusion guideline remains pending as documented in [international source access](references.md#newly-released-guideline-access). The cited local source edition was available in full except the two device lesson pages noted above.
- Material changes to accepted medical text, dose examples, algorithms, references and artwork require renewed nonauthor review. All artwork/third-party credits and source links are maintained in the [catalog](../assets/illustrations/catalog.json) and [attribution file](../assets/illustrations/ATTRIBUTION.md).

The earlier [draft 0.03 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.03/docs/verification.md) and [draft 0.02 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.02/docs/verification.md) are preserved by release tag.
