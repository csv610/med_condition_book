# Medical Conditions: A Comprehensive Reference

A comprehensive medical reference book covering **400+ medical conditions**, written in LaTeX and compiled to a professionally typeset PDF. Intended for healthcare professionals, students, and anyone seeking reliable medical information.

## Overview

This book presents medical conditions drawn from [MedlinePlus](https://medlineplus.gov/), the U.S. National Library of Medicine's authoritative health information service, supplemented by peer-reviewed literature and standard medical textbooks.

Condition chapters generally cover these nine topics. The description may appear as an opening overview or as a labeled section:

1. **Description** – Overview of the condition and its clinical significance
2. **Symptoms** – Common signs and presentations
3. **Causes** – Etiology and contributing risk factors
4. **Diagnosis** – How the condition is identified and evaluated
5. **Treatment** – Therapeutic options and management strategies
6. **Prevention** – Measures to reduce risk or recurrence
7. **When To Seek Medical Attention** – Red flags warranting clinical evaluation
8. **Related Conditions** – Associated or differential diagnoses
9. **References** – MedlinePlus links and peer-reviewed citations

This consistent structure enables rapid comparison across conditions and efficient lookup of specific information. Conditions are listed alphabetically by their most common medical name, with related and variant names cross-referenced where applicable.

## Contents

- **400+ conditions** spanning all major organ systems and medical specialties
- **Organ Index appendix** – conditions grouped by the primary organ or body system they affect
- Conditions include common disorders (diabetes, hypertension, asthma, cancer) and rare diseases (Gaucher disease, Friedreich ataxia, Chagas disease, and more)
- Pediatric, adult, and geriatric conditions; infectious, genetic, autoimmune, oncologic, psychiatric, and trauma-related topics

## Requirements

- A LaTeX distribution with `pdflatex` (e.g. [TeX Live](https://tug.org/texlive/), [MiKTeX](https://miktex.org/), [MacTeX](https://tug.org/mactex/))
- Standard packages: `tgpagella`, `geometry`, `graphicx`, `xcolor`, `microtype`, `tocloft`, `hyperref`, `enumitem`

## Building the PDF

```bash
pdflatex med_conditions.tex
pdflatex med_conditions.tex   # run twice for table of contents and cross-references
```

The output `med_conditions.pdf` is a typeset book with front matter, table of contents, and an appendix.

## Repository Structure

```
.
├── med_conditions.tex          # Main LaTeX source file
├── appendix_organ_index.tex    # Organ index appendix
├── chapters/                   # One .tex file per condition
│   ├── condition_acne.tex
│   ├── condition_asthma.tex
│   └── ...
├── medline_conditions.txt      # Source condition list (MedlinePlus)
├── generate_conditions.py      # Generator script for condition chapters
├── build_organ_index.py        # Script to build the organ index appendix
└── fix_related_conditions.py   # Helper script for related-condition cleanup
```

## License

Copyright (c) 2026 Chaman Singh Verma. All rights reserved.

This book is for educational and reference purposes only. It is **not** a substitute for professional medical advice. Medicine evolves continuously; readers should consult qualified healthcare providers for all clinical decisions.

## Author

**Chaman Singh Verma** — MedTopics Publishing
