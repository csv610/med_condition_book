# Medical Conditions Source Audit

Date: 2026-08-12

This is a source-only review. The rendered book was not used. No chapter source files were changed.

## Overall result

The source is not ready to publish as a medical reference. The chapter layout is present, but there are repeated source errors, several important medical claims that need correction, and many sentences that are too technical for a simple-language book.

The review covered all 470 chapter files with automated checks. A focused medical review was also done for emergency care, newborn care, respiratory illness, skin treatment, infant reflux, and type 2 diabetes. This report does not claim that every medical statement in all 470 chapters has been manually verified.

## Highest-priority findings

### 1. Infant fever age is wrong

File: [condition_common_infant_and_newborn_problems.tex](chapters/condition_common_infant_and_newborn_problems.tex:49)

The chapter says urgent evaluation is needed for a fever in infants under 2 months. Current CDC guidance uses infants under 3 months. This could delay care for a 2-month-old infant and must be corrected.

Source: [CDC acute bronchitis guidance](https://www.cdc.gov/acute-bronchitis/about/index.html)

### 2. Infant reflux treatment is too broad

File: [condition_common_infant_and_newborn_problems.tex](chapters/condition_common_infant_and_newborn_problems.tex:36)

The chapter presents omeprazole as a treatment for severe reflux without explaining that most infant reflux does not need medicine. Current NIH guidance says acid-reducing medicine is considered only when symptoms continue after feeding changes and the infant has problems such as esophagitis, feeding, sleep, or growth. The wording should say that medicine is used only under a clinician's direction.

Source: [NIDDK treatment guidance for infant reflux](https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-infants/treatment)

### 3. Actinic-keratosis treatment list includes an outdated medicine

File: [condition_actinic_keratosis.tex](chapters/condition_actinic_keratosis.tex:36)

Ingenol mebutate is listed as a current treatment. The European Medicines Agency says its marketing authorisation was withdrawn and that its risk-benefit balance was not favourable because of concern about skin tumours. It should not be presented as a routine current option without a strong jurisdiction and safety warning; removing it is the safer wording.

Source: [European Medicines Agency Picato record](https://www.ema.europa.eu/en/medicines/human/EPAR/picato)

### 4. Type 2 diabetes screening age is outdated

File: [condition_diabetes_type_2.tex](chapters/condition_diabetes_type_2.tex:28)

The chapter says routine screening begins at age 45. Current ADA and CDC guidance says screening should begin at age 35 for adults who do not have other risk factors. The chapter also says metformin is first-line for everyone; current ADA guidance calls for person-specific treatment and recommends heart- and kidney-protective medicines in some people whether or not they use metformin.

Sources: [ADA 2026 diagnosis and classification standards](https://diabetesjournals.org/care/article/49/Supplement_1/S27/163926/2-Diagnosis-and-Classification-of-Diabetes), [ADA 2026 treatment standards](https://diabetesjournals.org/care/article/49/Supplement_1/S183/163934/9-Pharmacologic-Approaches-to-Glycemic-Treatment), [CDC screening guidance](https://www.cdc.gov/diabetes/data-research/research/diabetes-screening-eligible.html)

### 5. Source contains literal Unicode escape text

Thirteen chapters contain 26 literal strings such as `\\u00b0`, `\\u00e9`, and `\\u00e4`. These are not normal LaTeX Unicode characters and should be replaced with real UTF-8 characters or safe LaTeX commands.

Affected files include:

- `condition_acute_bronchitis.tex`
- `condition_acute_flaccid_myelitis.tex`
- `condition_acute_myeloid_leukemia.tex`
- `condition_finger_injuries_and_disorders.tex`
- `condition_flu.tex`
- `condition_foodborne_illness.tex`
- `condition_friedreich_ataxia.tex`
- `condition_frostbite.tex`
- `condition_gastroenteritis.tex`
- `condition_gastroesophageal_reflux_disease.tex`
- `condition_guillain_barre_syndrome.tex`
- `condition_leukemia.tex`
- `condition_rheumatoid_arthritis.tex`

## Repository-wide structural findings

- All 470 chapter files are included once in `medical_conditions.tex`.
- All 470 chapters contain the nine expected section headings.
- Every chapter has three reference entries, including a MedlinePlus entry.
- Seventy-one chapters have a related-condition entry beginning with `And`, such as [acute bronchitis](chapters/condition_acute_bronchitis.tex:61) and [acne](chapters/condition_acne.tex:58). These are fragments left in the text and should be rewritten as normal list items.
- Thirty-four chapters have a related-condition item with an unmatched opening parenthesis. Examples include [argyria](chapters/condition_argyria.tex:64), [autoimmune diseases](chapters/condition_autoimmune_diseases.tex:65), and [COVID-19](chapters/condition_covid_19_coronavirus_disease_2019.tex:71).
- Two different files have the same chapter title, Chronic Obstructive Pulmonary Disease: `condition_copd.tex` and `condition_chronic_obstructive_pulmonary_disease.tex`. Both are included at [medical_conditions.tex:286](medical_conditions.tex:286) and [medical_conditions.tex:309](medical_conditions.tex:309). This is a duplicate topic and needs a single owner.
- Twelve chapters have fewer than 70 source lines, including [childbirth problems](chapters/condition_childbirth_problems.tex:1), which has only 53 lines. Short length is not proof of poor content, but these chapters need a closer completeness check.
- Forty-two chapters have no web link in their references. The citations may still be useful, but readers cannot directly open the main source.
- The copyright page contains a dummy ISBN: [medical_conditions.tex:63](medical_conditions.tex:63). It must be replaced or removed before publication.

## Plain-language findings

The book is meant for students and general readers, but many chapters use specialist terms without explaining them. Automated checks found:

- 2,681 source lines longer than 180 characters and 1,345 longer than 250 characters. These should be split into short sentences.
- 22 chapters use direct second-person wording such as “you” or “your,” while most chapters use third-person wording. Choose one style and use it consistently.
- 399 chapters contain possible acronym-heavy wording. The acronyms need checking; each one should be written out on first use.
- Common terms such as “etiology,” “pathophysiology,” “polyradiculoneuropathy,” “hemodynamic,” and “prophylaxis” should be replaced with plain words or explained.
- [Acne](chapters/condition_acne.tex:5) contains awkward wording: “pilosebaceous units hair follicles” and “comedones blackheads and whiteheads.” These need punctuation and simpler wording.
- [Pelvic inflammatory disease](chapters/condition_pelvic_inflammatory_disease.tex:68) contains fragments such as “Related:” and “may involve can cause.” These are not readable sentences.
- [Common infant and newborn problems](chapters/condition_common_infant_and_newborn_problems.tex:49) places a long emergency list in a paragraph instead of short bullets, making urgent information harder to scan.

## Other medical review notes

- [Acute bronchitis](chapters/condition_acute_bronchitis.tex:11) treats fever above 100.4°F as a sign of influenza or pneumonia. Current CDC guidance uses abnormal vital signs and lung findings to decide when pneumonia needs evaluation; fever alone should not be described as proving influenza or pneumonia. The chapter correctly says routine antibiotics are not recommended, but its advice should be aligned with current CDC wording. Source: [CDC outpatient antibiotic guidance](https://www.cdc.gov/antibiotic-use/hcp/clinical-care/adult-outpatient.html).
- [Argyria](chapters/condition_argyria.tex:64) has both a broken list and an overly confident statement that the condition is not linked to important systemic toxicity. The chapter should distinguish permanent skin color change from possible effects of silver exposure and avoid making a broad safety claim without a clear source. FDA warnings confirm that silver exposure can permanently turn skin and eye tissue gray or blue-gray. Source: [FDA silver-product warning](https://www.fda.gov/news-events/press-announcements/fda-issues-warning-letters-firms-marketing-unapproved-eye-products).
- Treatment advice across the chapters often names drugs without age limits, contraindications, pregnancy cautions, kidney or liver limits, or a clear “use only as directed” warning. This is especially important in chapters on children, pregnancy, mental health, infections, and chronic disease.
- The three-reference pattern gives every chapter the appearance of completeness, but it does not show that each treatment claim is supported. Current guidelines should be added where treatment changes quickly.

## Recommended correction order

1. Fix the four high-priority medical findings above.
2. Repair all 34 broken related-condition lists and all 71 `And` fragments.
3. Remove the duplicate COPD chapter and confirm the intended content before deleting or merging anything.
4. Replace the 26 Unicode escape strings and the dummy ISBN.
5. Rewrite emergency, child, pregnancy, drug, and prevention advice using current official guidance.
6. Rewrite long and technical sentences in plain language, expanding each acronym at first use.
7. Recheck every chapter's references after corrections.

## Limits of this audit

This report uses automated source checks for all 470 chapters and detailed manual checking of selected high-risk chapters. It is not a substitute for a clinician-led line-by-line fact check of every medical claim. The source files were not edited during the audit.
