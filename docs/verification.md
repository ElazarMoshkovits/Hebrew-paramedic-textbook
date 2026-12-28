# Draft 0.07 verification and outstanding clinical review

December 28, 2026. The baseline is [draft 0.06](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/tree/v0.06), commit `e14c87e`. The [medical follow-up](audit-follow-up-0.07.md) documents checks against the December 27 audit. The [change register](draft-0.07-changes.tsv) identifies 142 revisions and the [reference registry](references.md) records the new citations and reader locations.

## Clinical and curriculum review

Independent reviewers compared the clinical revisions with primary sources and cross-checked the changes in the chapters, appendices, exercises and drug cards. They reviewed the equipment examples, drug protocols, obstetric trauma, neonatal care, anaphylaxis and cardiovascular material. They corrected the PALS source locator and distinguished the neonatal airway and gastric suction guidance across the cited protocols. The [link inventory](draft-0.07-links.tsv) distinguishes new access checks from inherited results.

All 1,062 curriculum identities, 24 additional MUCC criteria, 421 learning objectives, and 121 skills and institutional entries were reconciled. The [curriculum review](draft-0.07-curriculum-review.md) records the two local equipment lessons for which the source still lacks instructions.

## Release PDF

The [manifest](draft-0.07-manifest.json) covers 20 manuscript files and 196 images. The release check verified the 216 source hashes and PDF hash.

- File `Paramedic_Textbook_HE_Draft_0.07_Israeli_EMS.pdf`
- 1,678 pages, 60,067,712 bytes, 1,667 portrait pages and 11 landscape pages
- SHA-256 `5dfe2181e545226d7bdfd4419a131113a4a8302755473169a6cc9c6654c24c04`

| Check | Result |
|---|---|
| Text and geometry | All 71 regions passed. No missing source alphanumeric characters, critical symbol deficits, replacement glyphs or text outside the page bounds. All 1,677 numbered pages and footer links passed. |
| Navigation | All 976 named destinations, 810 outline entries, 9,023 internal links and 13,033 external link annotations passed structural checks. The print verifier matched 733 page references. The independent check matched 703 front contents entries to their destinations. |
| Source references | All 4,875 explicit manuscript URL occurrences were represented in their reader regions, including 1,612 Israeli reference citations and 245 distinct local targets. These are PDF annotation checks. External access results are in the link inventory. |
| Artwork | All 166 chapter illustrations and 30 ECG plates matched the catalog pixels. All figure anchors, 64 third-party credit checks and 30 ECG measurements passed. |
| Visual review | Compared all pages to draft 0.06. Reviewers inspected 236 changed page bodies and the landscape pages. The final neonatal revisions changed pp. 1201, 1202 and 1210. All three were independently checked in full, and the other 1,675 complete pages matched the reviewed export exactly. |

## Right-to-left numerical verification

The whole-book inventory contained 7,807 expressions. Logical extraction matched 7,792, with the same 15 residuals reconciled in draft 0.06. Strict same-line checks matched 5,972 expressions and 2,881 of 3,057 Hebrew number-unit pairs. Line breaks, bidirectional text and alternate glyph encodings affect those counts. Reviewers reconciled changes in the residuals with the baseline and rendered passages.

The directed assessment covered 104 changed blocks on 90 pages and 1,028 groups. Reviewers examined all 46 flagged groups and the three low-confidence windows spanning page breaks. They also checked numerical associations in 71 supplementary passages. No unresolved numerical rendering error was found in the reviewed material. The final link geometry check matched 3,523 numeral tokens and 391 left-to-right ranges across 244 numbered Israeli source targets.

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
| Nitrate timing and the diastolic threshold need clarification. The text preserves the uncertainty over the 3–5 minute period and the difference between a decline above 20% and one of at least 20%. | [60–61](https://www.mdais.org/media/5033/als-2024.pdf#page=60), [75](https://www.mdais.org/media/5033/als-2024.pdf#page=75), [288](https://www.mdais.org/media/5033/als-2024.pdf#page=288), [307](https://www.mdais.org/media/5033/als-2024.pdf#page=307) | §§27.4 and 31.1, E-12 and E-63 |
| Application of the general trauma destination rule alongside air evacuation criteria requires local direction. | [129](https://www.mdais.org/media/5033/als-2024.pdf#page=129), [211–212](https://www.mdais.org/media/5033/als-2024.pdf#page=211) | §§44.4 and 44.6 |
| Confirm how to apply the GCS below 9 finding when assessing herniation and deciding on ventilation. | [119](https://www.mdais.org/media/5033/als-2024.pdf#page=119), [129](https://www.mdais.org/media/5033/als-2024.pdf#page=129) | §47.3 and the BTF 2023 guidance |
| Pediatric traumatic arrest time criteria are source-specific. Confirm the decision authority, local termination criteria and the application of the published transport and resuscitation intervals. | [130–131](https://www.mdais.org/media/5033/als-2024.pdf#page=130), [AAP 2026](https://publications.aap.org/pediatrics/article-split/158/6/e2026079371/211357/Prehospital-Trauma-Compendium-Prehospital) | §51.4 |

## Remaining professional review requirements

- Confirm the applicable Massachusetts order before using the comparative examples. The two official files disagree about the EMT albuterol repeat ceiling and pediatric subcutaneous morphine. The dextrose repeat ceiling requires clarification. [Massachusetts 2026.2](https://www.mass.gov/lists/emergency-medical-services-statewide-treatment-protocols)
- Validate the alternate neonatal airway and gastric decompression pathways with the neonatal service and the equipment for each station with the local training lead. The two new examples fill a teaching gap using separate professional sources. The local publication’s missing lessons remain documented in the crosswalk.

- Confirm the current tracheostomy algorithms before use. The [NTSP adult material](https://tracheostomy.org.uk/ntsp-algorithms-and-bedheads) has a scheduled review date of January 1, 2027. The pediatric materials have earlier review dates.
- The [18 original audit reports](audit-2026-12-27.md) contain additional items beyond the focused checks in the [0.06 report](audit-follow-up-2026-12-28.md) and [0.07 follow-up](audit-follow-up-0.07.md). Remaining work includes inaccessible or abstract-only publications, the California jury instructions, selected specialist and device sources and legacy claims that have yet to be compared with their citations. The 2026 ISPAD HHS section was available for review. The separate pediatric hypoglycemia update remains pending.

- The [source policy](source-policy.md) review is incomplete for the legacy text and bibliographies. Check each citation for free full-text access, professional authorship and traceability, and replace or remove content that does not meet it.

The draft is an educational source reconciliation and internal medical/editorial review. Qualified external validation is pending before use as a clinical training authority, operational protocol or accredited professional publication.

- Qualified Israeli EMS medical directors and specialty clinicians, with a qualified clinical pharmacist, should confirm current local updates, dose/route/concentration/interval/maximum, age and weight thresholds, contraindications, consultation requirements, local device use, transport pathways, medication stock and the source ambiguities above.
- A qualified Israeli paramedic educator should validate clinical and skill-station teaching, Hebrew and bilingual terminology, cases, questions, answers and the application of local versus international sources.
- Applicable Israeli law, consent/refusal, patient privacy and reporting, team-level scope, local authorization, jurisdictional transfer and other institution-specific legal provisions require current qualified validation.
- Supervised clinical and field experience, performance of hands-on practical skills, institutional approval and accreditation must be established through qualified programs.
- Full-text review of the November 2026 ISPAD pediatric hypoglycemia update and December 2026 NASEMSO prehospital transfusion guideline remains pending as documented in [international source access](references.md#newly-released-guideline-access). The cited local source edition was available in full except the two device lesson pages noted above.
- Material changes to accepted medical text, dose examples, algorithms, references and artwork require renewed nonauthor review. All artwork/third-party credits and source links are maintained in the [catalog](../assets/illustrations/catalog.json) and [attribution file](../assets/illustrations/ATTRIBUTION.md).

The [draft 0.06 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.06/docs/verification.md), [draft 0.04 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.04/docs/verification.md), [draft 0.03 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.03/docs/verification.md) and [draft 0.02 verification report](https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook/blob/v0.02/docs/verification.md) are preserved by release tag.
- A [December 27, 2026 audit](audit-2026-12-27.md) read the whole book and fixed errors found. It did not verify every statement; see its open items.
