# Audit report — `apps` (appendices except E)

## 1. Coverage
- **Read fully:** Appendix A, B, C (all arithmetic and self-test answers rechecked), D (text and all 30 ECG images), F, G, H.
- **Appendix I:** the source list, subject index and version tables were read or displayed and checked by script, with part of the long lines truncated in display (chapter source lines). Chapter titles, part assignment and version-table part column match the Part headings (62/62). Version numbers and review dates were not verifiable.
- **Script checks:** glossary (A) and index (I) chapter/section references were checked by searching for the term in the referenced Part text. Only rows where the term was missing were reviewed by hand. A reference that mentions a term only in passing would not be flagged. Broad ranges (e.g. 6–11) were left as written.
- **Not checked:** the external links and source lists in Appendix I were not opened.
- There are no other front-matter files in `textbook/`.

## 2. Claims checked against opened sources
About 150 claims/values, mainly in B, C, D, F, G:
- MDA ALS handbook April 2024 (pages for local vital-sign tables, drug calculations, ECG/pacing, competencies, drug cards pp. 283–313, p. 235 MICU).
- RCH vital signs table (every row), MedlinePlus vital signs, WHO "Bleeding after birth" 2025, ACS field triage 2021 and TBI guideline, European trauma bleeding guideline, GINA 2026, NICE QS10, SSC 2026, CPS neonatal glucose, ACOG/EMS hypertension model, PUMA guideline (SK-014 matches).

## 3. Fixes
| Where | Before → after | Basis |
|---|---|---|
| B, PPH row | The warning signs listed only HR/BP/shock index → also atonic uterus, heavy flow, large clots or constant trickle | WHO 2025 provider guide, PDF p. 44 (already cited) |
| G, SK-054 | "הזזה דחופה" (Urgent Move) used for Emergency Moves → "הזזת חירום" | Part 1 §2.8, Appendix A |
| A and I, thyroid, hypothalamus, adrenal, pituitary | ch. 14 → 12 | Part headings and text |
| A and I, asystole | 31/33 → 29/33 | Part 6 text |
| A and I, VF; AED | 29/31/33 → 29/33; 31/33 → 33 (AED changed only where a row exists) | Part 6 text |
| A and I, FVC | 11/24 → 34/55 | Part text |
| A and I, needlestick, occupational exposure, PEP | 2.1 → 2.2 | §2.2 |
| A and I, POCUS | 18 → 31/32/46/48 | Part text |
| A and I, MetHb, COHb | 38/41 → 11/41 | Part text |
| A and I, AVPU; MIST; near miss; closed loop | 17/34 → 16/34; 4/19 → 4; 1.5/5.6 → 1.5; 1.6/4.7 → 1.6/4.4 | Part text |
| A, droperidol | 23.4/42.3 → 23.4/42.8 | §42.8 |

## 4. Unresolved
- **B, not verified** (source refuses automated access or was not opened): AHA 2025 neonatal SpO2 targets, initial O2 and epinephrine timing; post-ROSC adult and paediatric targets; PALS diastolic targets; LVAD paragraph; ACC/AHA ACS §4.1; NAEMSP pregnancy; BTF adult and paediatric values; CDC carbon monoxide; ADA 2027 glucose levels. Need a manual check against the cited pages.
- **C:** NSW 3 mL/kg and ABA 2 mL/kg burn starting rates not opened.
- **D:** AHA 2025 cardioversion energies and polymorphic VT, ACC/AHA 2025 tables and the UK hyperkalaemia guidance not verified. D26 also shows about 1 mm elevation in V1/aVL that the answer does not mention (minor, not changed).
- **G:** the SMC 30/20 figure was only checked for consistency with Part 11.
- **A/I, not changed:** some broad ranges include chapters that do not name the term (e.g. 6–11); ch. 61 is listed for OSCE and after-action review although the exact term was not found there; a few other section references lack the exact term but may cover it under different wording.
- **H:** chapter 44 objectives still carry curriculum depth codes such as "(C/C, …)" (cosmetic).
