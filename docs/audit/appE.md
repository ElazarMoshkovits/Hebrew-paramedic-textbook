# Audit: Appendix E (drug cards)

File: `textbook/Appendix_E_Drug_Cards.md`

## 1. Coverage

- Read in full: the whole file (introduction, E-01 to E-70, E-C01 to E-C17, source key).
- Verified against sources: mainly international and comparative statements, contraindications, adverse effects and pharmacology. Local MDA doses were not rechecked (already compared, per task).
- Not verified: see section 4. The E-C chronic cards were read only for plausibility, not checked against any source.

## 2. Claims checked against opened sources

About 100 statements. Sources opened in this run:

- MDA ALS 2024 handbook: pp. 80, 83 (also viewed as images), 283, 297, 299, 303, 304, 306, 309, 312, 313, 318.
- DailyMed labels: diltiazem, magnesium sulfate, methylene blue, droperidol, heparin, tramadol, metoprolol, sugammadex, methylprednisolone, furosemide, diphenhydramine, glucagon, Narcan, promethazine, DuoDote, Nitrostat, etomidate, succinylcholine, hydralazine (tablets).
- ACOG EMS models (BP, postpartum haemorrhage), WHO PPH card (July 2026), CPS (status epilepticus, newborn hypoglycaemia), AES 2016 (Figure 1), ASAM, GINA 2026 (including Box 9-6), WAO 2026 (text, Figure 3), ASCIA (page and flowchart), EMA metamizole, UKKA 2026, Endocrine Society, NICE QS10, RCUK 2025 ALS, Joint TXA statement (abstract and PMC page), PBTC 2025.

E-46: the stroke consultation condition is supported (handbook p. 80, text and telephone icon). The thresholds, targets and contraindications agree with p. 83 and p. 304. No change.

## 3. Fixes

| Section | Before -> after | Source, locator |
|---|---|---|
| E-04 | RCUK 2025 cited with no link -> link added | RCUK 2025 Adult ALS, Bradycardia |
| E-12 | Label contraindications missing -> added severe anaemia, possible raised intracranial pressure, hypersensitivity, acute circulatory failure or shock | Nitrostat label §4.2-4.5 ([23-30]) |
| E-21 | "Contraindicated in premature infants and neonates" -> also nursing mothers | Diphenhydramine label, Contraindications ([23-12]) |
| E-39 | "IV bolus and undiluted IV prohibited" -> IA, SC and IV above 1 mg/mL prohibited; IV only diluted, infused over 20-40 minutes in a large vein, not hand or wrist | Promethazine label, Contraindications, Preparation and Administration ([23-21]) |
| E-47 | Adverse effects uncited -> label cited; "reflex" removed | DailyMed hydralazine tablets, Adverse reactions |
| E-48 | Nifedipine-magnesium interaction not in the cited model -> label cited | DailyMed magnesium sulfate §5.4 |
| E-50 | PubMed abstract only; PBTC paediatric dose uncited -> free full text and PBTC link | PMC12363306; PBTC 2025 §7 |
| E-62 | "Frequency varies between products" -> product information lists it as rare or very rare, in some cases unknown | EMA 2024 |
| E-64 | Seizure threshold attributed also to the US label -> attributed to handbook p. 297 only | Droperidol label; handbook p. 297 |
| E-70 | Anuria contraindication missing -> added | Furosemide injection label §4 |

## 4. Unresolved

Sites that refuse automated access (403 now or in the earlier link check), so these statements were not checked and were not changed:

- cpr.heart.org (AHA): comparative text of E-01, E-02, E-03, E-04 (first sentence), E-05 to E-09, E-44, E-53, E-54 (except DuoDote), E-55, E-56, and the AHA parts of E-31, E-59, E-61.
- ahajournals.org (ACS 2025): E-11; E-12 dose and PDE5 time windows.
- mass.gov protocols: E-13, E-17 (Massachusetts part), E-24, E-33 to E-38.
- tandfonline.com (E-30), Kentucky protocols (E-40), diabetesjournals.org (E-23).

Other:

- E-C01 to E-C17: the "action/use" and "assessment and monitoring" statements have no citation at all, contrary to `docs/source-policy.md`. Each card needs a source, or the statements should be removed.
- E-57 (action through GABA, no analgesia), E-58 (action and limitations), E-63 (nitrate mechanism), E-14 and E-15 (physiology bullets): no card-level source for these statements.
- E-59: the cited NAEMSP PubMed link may be abstract only; not opened.
- Source key [23-25] to [23-28] are not used by any card in this appendix; not checked.
- The newly linked sources (RCUK, hydralazine label, PBTC in this appendix) need entries in `docs/references.md` and the change register, which are outside this range.
