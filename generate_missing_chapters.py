#!/usr/bin/env python3
"""Generate missing condition chapters for the Medical Conditions reference book."""

import re
import string
from pathlib import Path

CHAPTERS_DIR = Path(__file__).parent / "chapters"


def slugify(text):
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s-]+', '_', text)
    return text.strip('_')


def bullets(items):
    return "\n".join(f"  \\item {it}" for it in items)


def chapter(cond):
    label = slugify(cond["title"])
    lines = []
    lines.append(f"\\chapter{{{cond['title']}}}")
    lines.append(f"\\label{{ch:{label}}}")
    lines.append("")
    lines.append("\\condsection{Description}")
    lines.append(cond["description"])
    lines.append("")
    lines.append("\\condsection{Symptoms}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["symptoms"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{Causes}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["causes"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{Diagnosis}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["diagnosis"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{Treatment}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["treatment"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{Prevention}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["prevention"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{When To Seek Medical Attention}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["when_to_seek"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{Related Conditions}")
    lines.append("\\begin{itemize}")
    lines.append(bullets(cond["related"]))
    lines.append("\\end{itemize}")
    lines.append("")
    lines.append("\\condsection{References}")
    lines.append("\\begin{enumerate}")
    for i, ref in enumerate(cond["references"], 1):
        lines.append(f"  \\item {ref}")
    lines.append("\\end{enumerate}")
    lines.append("")
    lines.append("\\clearpage")
    return "\n".join(lines) + "\n"


CONDITIONS = []


def c(title, description, symptoms, causes, diagnosis, treatment, prevention, when_to_seek, related, references):
    CONDITIONS.append({
        "title": title,
        "description": description,
        "symptoms": symptoms,
        "causes": causes,
        "diagnosis": diagnosis,
        "treatment": treatment,
        "prevention": prevention,
        "when_to_seek": when_to_seek,
        "related": related,
        "references": references,
    })


c(
    "Lymphoma",
    "Lymphoma is a heterogeneous group of cancers of the lymphatic system arising from B lymphocytes, T lymphocytes, or natural killer cells. It is broadly classified as Hodgkin lymphoma, characterized by the presence of Reed-Sternberg cells, and the much more common non-Hodgkin lymphoma, which comprises more than 60 distinct subtypes. Lymphoma typically presents with painless lymphadenopathy and may involve any organ of the body.",
    [
        "Painless, rubbery lymph node enlargement in the neck, axilla, or groin, often persisting or enlarging over weeks to months.",
        "B symptoms: unexplained fever greater than 38\\textdegree{}C, drenching night sweats, and unintentional weight loss of more than 10\\% of body weight over six months.",
        "Pruritus, fatigue, and malaise are common, particularly in Hodgkin lymphoma.",
        "Symptoms related to mass effect or organ involvement, including cough, dyspnea, abdominal pain, early satiety, or bone pain.",
        "Immunosuppression-related subtypes may present with extranodal disease affecting the skin, gastrointestinal tract, or central nervous system.",
    ],
    [
        "The exact cause is unknown in most cases, but lymphomas arise from genetic alterations that drive uncontrolled proliferation of lymphoid cells.",
        "Risk factors include immunosuppression (HIV/AIDS, solid organ or stem cell transplantation), autoimmune diseases such as Sj\\\"ogren syndrome and rheumatoid arthritis, and prior infection with Epstein-Barr virus, human T-lymphotropic virus type 1, or Helicobacter pylori.",
        "Increasing age, male sex, family history, and occupational exposure to certain chemicals or pesticides are associated with higher risk.",
    ],
    [
        "Diagnosis requires tissue biopsy of an affected lymph node or extranodal site with histologic and immunohistochemical analysis.",
        "Staging involves CT, PET-CT, or bone marrow biopsy to determine the extent of disease using the Lugano classification.",
        "Laboratory evaluation includes complete blood count, lactate dehydrogenase, inflammatory markers, and serologic testing for HIV, hepatitis B, and hepatitis C.",
        "Molecular and cytogenetic testing identifies disease subtype and guides targeted therapy selection.",
    ],
    [
        "Hodgkin lymphoma is highly curable with ABVD chemotherapy with or without involved-site radiation therapy.",
        "Non-Hodgkin lymphoma treatment depends on subtype and stage and may include immunochemotherapy such as R-CHOP, radiation, targeted agents, and cellular therapies including CAR T-cell therapy.",
        "Indolent subtypes may be managed with observation, single-agent therapy, or radioimmunotherapy until progression.",
        "Aggressive subtypes require prompt multi-agent therapy, sometimes followed by high-dose chemotherapy with autologous stem cell transplantation in relapsed disease.",
        "Immunotherapies including checkpoint inhibitors such as nivolumab and pembrolizumab are used in relapsed or refractory Hodgkin lymphoma.",
    ],
    [
        "There is no known way to prevent most lymphomas.",
        "Prevention of HIV infection, hepatitis B and C, and H. pylori infection may reduce risk of lymphoma subtypes linked to these infections.",
        "Prompt treatment of autoimmune conditions and avoidance of known occupational carcinogens may modestly lower risk.",
    ],
    [
        "Any persistent or enlarging painless lymph node, especially when associated with unexplained fever, night sweats, or weight loss, warrants medical evaluation.",
        "Prompt referral is required when B symptoms are present or when lymphadenopathy is accompanied by symptoms of organ compression such as dyspnea, jaundice, or bowel obstruction.",
    ],
    [
        "Leukemia",
        "Multiple myeloma",
        "Sarcoidosis",
        "Infectious mononucleosis",
        "Systemic lupus erythematosus",
        "Cat scratch disease",
        "HIV/AIDS",
    ],
    [
        "MedlinePlus. Lymphoma. U.S. National Library of Medicine. Available at: https://medlineplus.gov/lymphoma.html",
        "Swerdlow SH, et al. The 2016 revision of the WHO classification of lymphoid neoplasms. \\textit{Blood}. 2016.",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Hodgkin and non-Hodgkin lymphomas. 2025.",
    ],
)


c(
    "Kidney Cancer",
    "Kidney cancer, most commonly renal cell carcinoma, arises from the epithelial cells of the renal tubules. It accounts for roughly 3\\% of adult cancers and is twice as common in men as in women. Because early tumors are often asymptomatic, an increasing proportion of kidney cancers are detected incidentally on abdominal imaging performed for unrelated reasons.",
    [
        "Early-stage disease is frequently asymptomatic and discovered incidentally on cross-sectional imaging.",
        "Hematuria, either microscopic or gross, is the most characteristic symptom.",
        "A palpable flank or abdominal mass, flank pain, and unexplained weight loss, fever, or fatigue suggest advanced disease.",
        "Paraneoplastic syndromes may cause hypertension, polycythemia, hypercalcemia, or elevated liver enzymes.",
        "Symptoms of metastatic disease include bone pain, cough, dyspnea, or neurologic deficits.",
    ],
    [
        "Risk factors include tobacco smoking, obesity, hypertension, and chronic kidney disease requiring dialysis.",
        "Occupational exposure to trichloroethylene, asbestos, cadmium, or petroleum products is associated with increased risk.",
        "Hereditary syndromes, including von Hippel-Lindau disease, hereditary papillary renal cell carcinoma, Birt-Hogg-Dub\\'e syndrome, and tuberous sclerosis, account for a small percentage of cases.",
        "Long-term use of certain analgesics has been linked to an increased risk of renal cell carcinoma.",
    ],
    [
        "Most kidney cancers are found incidentally on ultrasound, CT, or MRI performed for other indications.",
        "Contrast-enhanced CT or MRI characterizes the mass, assesses renal vein or inferior vena cava involvement, and evaluates for metastatic disease.",
        "Renal biopsy is reserved for selected cases, such as small masses, atypical findings, or suspected lymphoma or metastatic disease to the kidney.",
        "Staging uses the TNM system and tumor grade; a chest CT and bone scan may be obtained when metastatic disease is suspected.",
    ],
    [
        "Localized disease is treated with partial or radical nephrectomy; partial nephrectomy is preferred for small tumors to preserve renal function.",
        "Active surveillance with serial imaging is an option for small renal masses in elderly or comorbid patients.",
        "Ablative techniques, including radiofrequency ablation and cryoablation, are alternatives for selected small tumors.",
        "Advanced or metastatic disease is managed with targeted therapies, including tyrosine kinase inhibitors and mammalian target of rapamycin inhibitors, and with immune checkpoint inhibitors.",
        "Cytoreductive nephrectomy and metastasectomy may benefit carefully selected patients with limited metastatic disease.",
    ],
    [
        "Avoidance of tobacco, maintenance of a healthy weight, and control of hypertension reduce risk.",
        "There is no established screening test for the general population; high-risk groups may undergo surveillance imaging.",
    ],
    [
        "Visible blood in the urine, unexplained flank pain, or a palpable abdominal mass require prompt evaluation.",
        "Unintentional weight loss, persistent fever, or symptoms of metastatic disease should be investigated.",
    ],
    [
        "Bladder cancer",
        "Adrenal gland cancer",
        "Ureter and renal pelvis cancer",
        "Polycystic kidney disease",
        "von Hippel-Lindau disease",
    ],
    [
        "MedlinePlus. Kidney Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/kidneycancer.html",
        "Ljungberg B, et al. EAU guidelines on renal cell carcinoma. \\textit{Eur Urol}. 2022.",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Kidney cancer. 2025.",
    ],
)


c(
    "Ovarian Cancer",
    "Ovarian cancer is a malignant neoplasm arising from the ovaries, most commonly from the surface epithelium (epithelial ovarian cancer). It is the fifth leading cause of cancer death among women and is frequently diagnosed at an advanced stage because early symptoms are vague and nonspecific. Germ cell and sex cord-stromal tumors are rarer and typically affect younger women.",
    [
        "Early-stage disease is often asymptomatic, making early detection difficult.",
        "Persistent bloating, pelvic or abdominal pain, early satiety, and urinary frequency or urgency are the most commonly reported symptoms.",
        "Symptoms such as fatigue, back pain, constipation, and unexplained weight loss or gain may accompany advanced disease.",
        "Advanced disease may present with ascites, pleural effusion, and abdominal distention from peritoneal spread.",
    ],
    [
        "Risk increases with age, with most cases diagnosed after menopause.",
        "A family history of ovarian, breast, or other BRCA-associated cancers and inherited mutations in BRCA1 or BRCA2 are major risk factors.",
        "Nulliparity, early menarche, late menopause, and endometriosis are associated with higher risk.",
        "Oral contraceptive use, multiple pregnancies, breastfeeding, and tubal ligation or salpingo-oophorectomy reduce risk.",
    ],
    [
        "Pelvic examination may reveal an adnexal mass; ultrasound, particularly transvaginal, characterizes ovarian masses.",
        "Serum CA-125 is used as an adjunct but is neither sensitive nor specific enough for screening.",
        "CT or MRI of the abdomen and pelvis assesses disease extent and guides surgical planning.",
        "Definitive diagnosis requires pathologic examination of tissue, most often obtained at the time of surgical staging.",
        "Genetic testing for BRCA and other hereditary cancer syndromes is recommended for affected women and relevant relatives.",
    ],
    [
        "Treatment is based on surgical cytoreduction (debulking) followed by platinum- and taxane-based chemotherapy.",
        "Maintenance therapy with poly(ADP-ribose) polymerase inhibitors is used for BRCA-mutated and homologous recombination-deficient tumors.",
        "Targeted therapy with bevacizumab may be combined with chemotherapy in advanced disease.",
        "Recurrent disease is managed with further chemotherapy, targeted agents, and clinical trials.",
    ],
    [
        "There is no effective screening test for the general population.",
        "Risk-reducing bilateral salpingo-oophorectomy is recommended for women with BRCA1/BRCA2 mutations after childbearing is complete.",
        "Oral contraceptive use is associated with a significant reduction in ovarian cancer risk.",
    ],
    [
        "Persistent abdominal bloating, pelvic pain, or changes in bowel or bladder habits lasting more than a few weeks warrant evaluation, particularly in women over 50 or those with a family history.",
        "Any new pelvic mass, especially in a postmenopausal woman, requires gynecologic assessment.",
    ],
    [
        "Breast cancer",
        "Endometrial cancer",
        "Fallopian tube cancer",
        "Primary peritoneal cancer",
        "Colorectal cancer",
        "Endometriosis",
    ],
    [
        "MedlinePlus. Ovarian Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/ovariancancer.html",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Ovarian cancer. 2025.",
        "Lheureux S, et al. Epithelial ovarian cancer. \\textit{Lancet}. 2019.",
    ],
)


c(
    "Uterine Cancer",
    "Uterine cancer most commonly arises from the endometrium (endometrial cancer) and, less frequently, from the myometrium (uterine sarcoma). Endometrial cancer is the most common gynecologic malignancy in developed countries and is typically diagnosed at an early stage because it causes abnormal vaginal bleeding. The majority of cases are estrogen-driven type I endometrioid tumors with a favorable prognosis.",
    [
        "Abnormal uterine bleeding, including postmenopausal bleeding, intermenstrual bleeding, or heavy or prolonged menses, is the hallmark symptom.",
        "Watery or blood-tinged vaginal discharge may occur.",
        "Pelvic pain, pressure, or a pelvic mass suggests more advanced disease.",
        "Unintentional weight loss, fatigue, and symptoms of metastasis may accompany advanced or recurrent disease.",
    ],
    [
        "Endometrial cancer is driven by unopposed estrogen exposure from obesity, anovulation, late menopause, early menarche, or estrogen therapy without progestin.",
        "Risk factors include increasing age, nulliparity, polycystic ovary syndrome, diabetes, and tamoxifen use.",
        "Lynch syndrome (hereditary nonpolyposis colorectal cancer) substantially increases the risk of endometrial cancer.",
        "Uterine sarcomas are associated with prior pelvic radiation and, in some cases, tamoxifen exposure.",
    ],
    [
        "Transvaginal ultrasound measures endometrial thickness and identifies focal lesions.",
        "Endometrial biopsy is the definitive diagnostic procedure and can be performed in the outpatient setting.",
        "Hysteroscopy with dilation and curettage may be required when biopsy is nondiagnostic or polyps are suspected.",
        "Imaging with MRI or CT and histologic grading inform staging; definitive staging is surgical.",
        "Molecular classification, including mismatch repair and p53 status, increasingly guides prognosis and therapy.",
    ],
    [
        "Total hysterectomy with bilateral salpingo-oophorectomy is the cornerstone of treatment.",
        "Lymph node assessment may be performed as part of surgical staging.",
        "Adjuvant radiation therapy is used for high-risk or advanced-stage disease to reduce local recurrence.",
        "Advanced or recurrent disease is treated with chemotherapy (carboplatin and paclitaxel), hormonal therapy, and immunotherapy based on molecular profile.",
    ],
    [
        "Maintaining a healthy weight reduces estrogen-driven risk.",
        "Prompt evaluation of abnormal uterine bleeding permits earlier diagnosis.",
        "Hormone replacement therapy should include a progestin in women with an intact uterus.",
        "Screening and prophylactic surgery are considered for women with Lynch syndrome.",
    ],
    [
        "Any vaginal bleeding after menopause requires gynecologic evaluation.",
        "Heavy, prolonged, or intermenstrual bleeding, particularly in older or obese women, warrants investigation.",
    ],
    [
        "Ovarian cancer",
        "Cervical cancer",
        "Uterine fibroids",
        "Endometriosis",
        "Endometrial hyperplasia",
    ],
    [
        "MedlinePlus. Uterine Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/uterinecancer.html",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Uterine neoplasms. 2025.",
        "Colombo N, et al. ESMO-ESGO-ESTRO consensus conference on endometrial cancer. \\textit{Ann Oncol}. 2016.",
    ],
)


c(
    "Pancreatic Cancer",
    "Pancreatic cancer is a highly aggressive malignancy, with pancreatic ductal adenocarcinoma accounting for more than 90\\% of cases. It is the fourth leading cause of cancer-related death in the United States and is characterized by late presentation, early metastasis, and poor response to conventional therapy. Only a minority of patients are candidates for potentially curative surgical resection at diagnosis.",
    [
        "Painless obstructive jaundice with dark urine and pale stools is a common presentation for head-of-pancreas tumors.",
        "Abdominal or back pain, often dull and radiating to the back, occurs in many patients and may worsen after meals or when lying flat.",
        "Unexplained weight loss, anorexia, and fatigue are frequent and may precede other symptoms.",
        "New-onset diabetes, worsening glycemic control, and acute pancreatitis in older adults may be early manifestations.",
        "Steatorrhea and malabsorption result from exocrine pancreatic insufficiency.",
    ],
    [
        "Cigarette smoking, obesity, chronic pancreatitis, and type 2 diabetes are established risk factors.",
        "Family history and hereditary syndromes, including BRCA2 mutations, familial atypical multiple mole melanoma, and Peutz-Jeghers syndrome, increase risk.",
        "Increasing age, male sex, and heavy alcohol use are associated with higher risk.",
        "Occupational exposure to certain chemicals and chronic Helicobacter pylori infection may contribute.",
    ],
    [
        "Contrast-enhanced CT with a dedicated pancreatic protocol is the primary diagnostic and staging modality.",
        "Endoscopic ultrasound with fine-needle aspiration provides tissue diagnosis and assesses resectability.",
        "MRI, MRCP, and PET-CT are used selectively to clarify vascular involvement or metastatic disease.",
        "Serum CA 19-9 is a useful tumor marker for monitoring, but is not sufficiently specific for diagnosis.",
        "Staging laparoscopy and laparotomy may be required to establish resectability.",
    ],
    [
        "Surgical resection with pancreaticoduodenectomy (Whipple procedure) or distal pancreatectomy offers the only chance of cure for resectable disease.",
        "Adjuvant chemotherapy with modified FOLFIRINOX or gemcitabine-based regimens improves survival after resection.",
        "Borderline resectable and locally advanced tumors are treated with neoadjuvant chemotherapy, often with radiation, before reassessment for surgery.",
        "Metastatic disease is managed with systemic chemotherapy, including FOLFIRINOX or gemcitabine-nab-paclitaxel, and supportive care.",
        "Palliative measures include biliary stenting, celiac plexus blockade for pain, and pancreatic enzyme replacement.",
    ],
    [
        "Avoidance of tobacco and heavy alcohol use, maintenance of a healthy weight, and control of diabetes may reduce risk.",
        "There is no effective screening test for the general population; high-risk individuals with hereditary syndromes may be offered surveillance with endoscopic ultrasound or MRI.",
    ],
    [
        "Jaundice, new-onset diabetes in an older adult, unexplained weight loss, or persistent abdominal pain radiating to the back warrant prompt evaluation.",
        "Any individual with a family history of pancreatic cancer and new symptoms should be assessed by a specialist.",
    ],
    [
        "Gallbladder cancer",
        "Bile duct cancer",
        "Chronic pancreatitis",
        "Peptic ulcer disease",
        "Choledocholithiasis",
        "Gastric cancer",
    ],
    [
        "MedlinePlus. Pancreatic Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/pancreaticcancer.html",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Pancreatic adenocarcinoma. 2025.",
        "Mizrahi JD, et al. Pancreatic cancer. \\textit{Lancet}. 2020.",
    ],
)


c(
    "Liver Cancer",
    "Liver cancer is dominated by hepatocellular carcinoma, which accounts for approximately 80\\% of primary liver cancers. It arises most often in the setting of chronic liver disease and cirrhosis, particularly from chronic hepatitis B or C, alcohol-related liver disease, and nonalcoholic fatty liver disease. Liver cancer is among the leading causes of cancer-related death worldwide, with a rising incidence in many countries.",
    [
        "Early hepatocellular carcinoma is often asymptomatic and detected during surveillance imaging of patients with cirrhosis.",
        "Symptoms include right upper quadrant pain, abdominal swelling from ascites, unintentional weight loss, anorexia, and fatigue.",
        "Decompensation of previously stable cirrhosis, including new jaundice, ascites, or encephalopathy, may herald tumor development.",
        "Paraneoplastic features such as hypoglycemia, hypercalcemia, and erythrocytosis occur in some patients.",
        "Metastatic disease may cause bone pain, dyspnea, or jaundice from biliary obstruction.",
    ],
    [
        "Chronic hepatitis B and C infection are the most important risk factors worldwide.",
        "Cirrhosis of any cause, including alcohol-related liver disease, nonalcoholic steatohepatitis, and hemochromatosis, is a major risk factor.",
        "Aflatoxin-contaminated food, tobacco smoking, type 2 diabetes, and obesity contribute to risk.",
        "Male sex and increasing age are associated with higher incidence.",
    ],
    [
        "Ultrasound, CT, or MRI identifies focal liver lesions; dynamic contrast-enhanced imaging shows characteristic arterial enhancement with washout.",
        "A definite diagnosis can be made by imaging alone in high-risk patients with typical features, avoiding the need for biopsy.",
        "Serum alpha-fetoprotein is used as an adjunct in diagnosis and for monitoring response to therapy.",
        "Liver biopsy is reserved for atypical lesions or when histology is needed for clinical trials.",
        "Staging incorporates tumor burden, vascular invasion, and liver function (Child-Pugh class).",
    ],
    [
        "Surgical resection is the treatment of choice for solitary tumors in patients with preserved liver function and no portal hypertension.",
        "Liver transplantation is curative for patients meeting Milan criteria with cirrhosis and a single tumor up to 5 cm or up to three tumors each up to 3 cm.",
        "Ablative therapies including radiofrequency and microwave ablation are effective for early-stage tumors not amenable to surgery.",
        "Transarterial chemoembolization and selective internal radiation therapy are used for intermediate-stage disease.",
        "Systemic therapy with atezolizumab plus bevacizumab, or tyrosine kinase inhibitors such as sorafenib and lenvatinib, is used for advanced disease.",
    ],
    [
        "Hepatitis B vaccination prevents hepatitis B-related liver cancer.",
        "Antiviral therapy for chronic hepatitis B and direct-acting antiviral cure of hepatitis C reduce the risk of hepatocellular carcinoma.",
        "Treatment of alcohol use disorder, weight reduction, and management of metabolic liver disease lower risk.",
        "Surveillance with abdominal ultrasound every six months is recommended for patients with cirrhosis and other high-risk groups.",
    ],
    [
        "New abdominal pain, jaundice, ascites, or unexplained weight loss in a patient with chronic liver disease or cirrhosis requires evaluation.",
        "Routine surveillance in high-risk patients should not be deferred, as early detection markedly improves survival.",
    ],
    [
        "Cirrhosis",
        "Hepatitis B",
        "Hepatitis C",
        "Bile duct cancer",
        "Fatty liver disease",
        "Hemochromatosis",
    ],
    [
        "MedlinePlus. Liver Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/livercancer.html",
        "Villanueva A. Hepatocellular carcinoma. \\textit{N Engl J Med}. 2019.",
        "European Association for the Study of the Liver. EASL clinical practice guidelines: Management of hepatocellular carcinoma. \\textit{J Hepatol}. 2018.",
    ],
)


c(
    "Stomach Cancer",
    "Stomach cancer, or gastric cancer, is a malignant tumor arising from the mucosa of the stomach, with adenocarcinoma accounting for more than 90\\% of cases. Although its incidence has declined markedly in Western countries, it remains a leading cause of cancer death worldwide, particularly in East Asia, Eastern Europe, and Latin America. Chronic Helicobacter pylori infection is the dominant risk factor.",
    [
        "Early gastric cancer is frequently asymptomatic or produces only vague dyspepsia.",
        "Dyspepsia, early satiety, anorexia, and unintentional weight loss are common presenting symptoms.",
        "Iron deficiency anemia from chronic occult bleeding is a frequent finding.",
        "Dysphagia suggests proximal or cardia tumors; vomiting and gastric outlet obstruction occur with antral tumors.",
        "A palpable epigastric mass, ascites, and supraclavicular (Virchow) or periumbilical (Sister Mary Joseph) lymphadenopathy indicate advanced disease.",
    ],
    [
        "Chronic Helicobacter pylori infection is the strongest risk factor, accounting for the majority of distal gastric cancers.",
        "Dietary factors include high intake of salted, smoked, and pickled foods and low intake of fresh fruits and vegetables.",
        "Tobacco smoking, heavy alcohol use, obesity, and prior partial gastrectomy increase risk.",
        "Hereditary diffuse gastric cancer due to CDH1 mutations and Lynch syndrome are rare genetic predispositions.",
        "Pernicious anemia, chronic atrophic gastritis, and gastric intestinal metaplasia are premalignant conditions.",
    ],
    [
        "Upper endoscopy with multiple biopsies is the diagnostic standard; chromoendoscopy and narrow-band imaging enhance lesion detection.",
        "Endoscopic ultrasound assesses depth of invasion and perigastric lymph nodes.",
        "Contrast-enhanced CT of chest, abdomen, and pelvis stages the disease and detects metastasis.",
        "Positron emission tomography and diagnostic laparoscopy are used selectively to exclude peritoneal disease.",
        "HER2, PD-L1, and microsatellite instability testing guide systemic therapy selection.",
    ],
    [
        "Endoscopic mucosal resection or submucosal dissection is curative for selected early-stage lesions.",
        "Surgical resection with gastrectomy and D2 lymphadenectomy is the cornerstone of curative treatment.",
        "Perioperative chemotherapy or chemoradiation improves survival for locally advanced disease.",
        "Metastatic disease is treated with systemic chemotherapy, HER2-targeted therapy with trastuzumab, and immunotherapy with checkpoint inhibitors.",
        "Palliative surgery or stenting relieves obstruction, and nutritional support is important throughout treatment.",
    ],
    [
        "Eradication of Helicobacter pylori infection reduces the risk of gastric cancer.",
        "A diet rich in fresh fruits and vegetables with limited salt, smoked, and pickled foods lowers risk.",
        "Avoidance of tobacco and heavy alcohol use is recommended.",
        "Screening programs in high-incidence regions such as Japan enable detection of early, curable disease.",
    ],
    [
        "Persistent dyspepsia, weight loss, early satiety, dysphagia, or iron deficiency anemia, especially in older adults or those with risk factors, warrants endoscopy.",
        "New symptoms in patients with known atrophic gastritis or a family history of gastric cancer should prompt evaluation.",
    ],
    [
        "Peptic ulcer disease",
        "Gastritis",
        "Gastroesophageal reflux disease",
        "Gastric lymphoma",
        "Esophageal cancer",
        "Pancreatic cancer",
    ],
    [
        "MedlinePlus. Stomach Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/stomachcancer.html",
        "Smyth EC, et al. Gastric cancer. \\textit{Lancet}. 2020.",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Gastric cancer. 2025.",
    ],
)


c(
    "Testicular Cancer",
    "Testicular cancer is a malignant germ cell tumor of the testis and is the most common cancer in men aged 15 to 35 years. It is classified as seminoma or nonseminoma and is notable for its excellent prognosis, with cure rates exceeding 95\\% even in advanced disease. Prompt diagnosis and modern multimodality treatment have transformed this once-fatal disease into one of the most curable cancers.",
    [
        "A painless, firm testicular mass or diffuse testicular enlargement is the most common presentation.",
        "A dull ache or heaviness in the scrotum or lower abdomen may occur.",
        "Acute pain suggests hemorrhage into the tumor or coexisting epididymitis.",
        "Gynecomastia may result from human chorionic gonadotropin secretion by the tumor.",
        "Back pain, cough, dyspnea, or supraclavicular lymphadenopathy indicate metastatic spread.",
    ],
    [
        "Cryptorchidism (undescended testis), even after orchiopexy, is the principal risk factor.",
        "A family history of testicular cancer and a personal history of contralateral disease increase risk.",
        "Germ cell neoplasia in situ, intratubular germ cell neoplasia, and testicular atrophy are precursor or risk conditions.",
        "Age is a key factor, with the highest incidence in young adult men.",
    ],
    [
        "Scrotal ultrasound distinguishes intratesticular from extratesticular masses and is the first-line imaging study.",
        "Serum tumor markers, including alpha-fetoprotein, human chorionic gonadotropin, and lactate dehydrogenase, aid diagnosis and monitoring.",
        "Radical inguinal orchiectomy provides histologic diagnosis and is the primary treatment step.",
        "CT of the chest, abdomen, and pelvis stages retroperitoneal and thoracic disease.",
        "Tumor markers, histology, and stage define the International Germ Cell Cancer Collaborative Group risk classification.",
    ],
    [
        "Radical inguinal orchiectomy is performed for all patients.",
        "Stage I seminoma is managed with surveillance, single-agent carboplatin, or radiotherapy.",
        "Metastatic disease is treated with platinum-based chemotherapy, primarily BEP (bleomycin, etoposide, cisplatin), with or without retroperitoneal lymph node dissection.",
        "Residual retroperitoneal masses after chemotherapy may require surgical resection.",
        "Salvage chemotherapy and high-dose therapy with autologous stem cell transplantation are used for relapsed disease.",
    ],
    [
        "Early orchiopexy for cryptorchidism, ideally before puberty, reduces the risk of testicular cancer.",
        "Self-examination is widely promoted, though its benefit on survival is unproven.",
        "No dietary or lifestyle measures are established for primary prevention.",
    ],
    [
        "Any new testicular mass, enlargement, or change in consistency requires prompt urologic evaluation.",
        "Acute scrotal pain, breast enlargement, or symptoms of metastasis such as back pain or cough should be investigated without delay.",
    ],
    [
        "Epididymitis",
        "Hydrocele",
        "Testicular torsion",
        "Inguinal hernia",
        "Spermatoceles",
        "Lymphoma",
    ],
    [
        "MedlinePlus. Testicular Cancer. U.S. National Library of Medicine. Available at: https://medlineplus.gov/testicularcancer.html",
        "Gilligan T, et al. Testicular cancer. \\textit{Lancet}. 2022.",
        "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Testicular cancer. 2025.",
    ],
)


c(
    "Multiple Myeloma",
    "Multiple myeloma is a hematologic malignancy characterized by the clonal proliferation of plasma cells in the bone marrow, producing a monoclonal immunoglobulin and causing end-organ damage. It is the second most common hematologic malignancy and predominantly affects older adults, with a median age at diagnosis of approximately 70 years. The clinical syndrome of hypercalcemia, renal failure, anemia, and bone lesions (CRAB) defines symptomatic disease.",
    [
        "Bone pain, particularly in the back and ribs, is the most common symptom and may be exacerbated by movement.",
        "Fatigue and pallor from anemia are frequent.",
        "Recurrent infections result from humoral immunodeficiency and neutropenia.",
        "Renal insufficiency, hypercalcemia, and their symptoms such as confusion, polyuria, and weakness may occur.",
        "Pathologic fractures, spinal cord compression, and peripheral neuropathy are serious complications.",
    ],
    [
        "Monoclonal gammopathy of undetermined significance (MGUS) is the precursor lesion of multiple myeloma.",
        "Risk increases with age, male sex, and a family history of the disease.",
        "Obesity and exposure to radiation or certain occupational chemicals are possible risk factors.",
        "The disease is characterized by recurrent cytogenetic abnormalities involving chromosomes 13, 14, and 17 and translocations of the immunoglobulin heavy chain locus.",
    ],
    [
        "Serum protein electrophoresis with immunofixation detects and types the monoclonal protein.",
        "Serum free light chain ratio, urine protein studies, and quantitative immunoglobulins are obtained.",
        "Bone marrow aspiration and biopsy demonstrate clonal plasma cells; fluorescence in situ hybridization assesses cytogenetic risk.",
        "Skeletal survey, low-dose whole-body CT, or PET-CT identifies lytic bone lesions.",
        "The diagnosis requires clonal plasma cells with end-organ damage (CRAB) or the presence of myeloma-defining biomarkers such as involved to uninvolved free light chain ratio of 100 or more.",
    ],
    [
        "Treatment is determined by transplant eligibility and cytogenetic risk.",
        "Induction therapy combines a proteasome inhibitor, an immunomodulatory drug, and dexamethasone, typically bortezomib, lenalidomide, and dexamethasone.",
        "Eligible patients receive high-dose melphalan with autologous stem cell transplantation followed by lenalidomide maintenance.",
        "Ineligible patients receive continuous combination therapy including bortezomib, lenalidomide, or daratumumab.",
        "Novel agents include daratumumab, carfilzomib, pomalidomide, and bispecific antibodies, with supportive bisphosphonate therapy and infection prophylaxis.",
    ],
    [
        "There is no established way to prevent multiple myeloma.",
        "Patients with MGUS are monitored, and progression risk is stratified by the size and type of the monoclonal protein and free light chain ratio.",
    ],
    [
        "Bone pain, unexplained fatigue, weight loss, recurrent infections, or kidney dysfunction in older adults warrant evaluation.",
        "Symptoms of spinal cord compression, including back pain with leg weakness, numbness, or bowel or bladder dysfunction, require urgent care.",
    ],
    [
        "Lymphoma",
        "Leukemia",
        "MGUS",
        "Waldenstr\\\"om macroglobulinemia",
        "Metastatic bone disease",
        "Primary amyloidosis",
    ],
    [
        "MedlinePlus. Multiple Myeloma. U.S. National Library of Medicine. Available at: https://medlineplus.gov/multiplemyeloma.html",
        "Rajkumar SV. Multiple myeloma: 2022 update on diagnosis, risk-stratification, and management. \\textit{Am J Hematol}. 2022.",
        "Kumar SK, et al. Multiple myeloma. \\textit{Nat Rev Dis Primers}. 2017.",
    ],
)


c(
    "Hepatitis",
    "Hepatitis is inflammation of the liver that may be acute or chronic and is caused by viral infection, alcohol, toxins, drugs, or autoimmune processes. Viral hepatitis types A, B, C, D, and E are the most common causes, with hepatitis B and C responsible for the majority of chronic infections, cirrhosis, and hepatocellular carcinoma worldwide. Clinical severity ranges from asymptomatic infection to fulminant liver failure.",
    [
        "Acute hepatitis may be asymptomatic or cause fatigue, malaise, anorexia, nausea, vomiting, and right upper quadrant pain.",
        "Jaundice, dark urine, and pale stools reflect impaired bilirubin handling.",
        "Chronic infection is often asymptomatic for years before complications such as cirrhosis and hepatocellular carcinoma develop.",
        "Extrahepatic manifestations, including arthralgias, rash, and cryoglobulinemia, occur in hepatitis B and C.",
    ],
    [
        "Hepatitis A and E are transmitted by the fecal-oral route through contaminated food or water.",
        "Hepatitis B is transmitted by blood, sexual contact, and mother-to-child transmission; hepatitis C is transmitted primarily by blood exposure.",
        "Alcohol, nonalcoholic fatty liver disease, certain medications, and toxins cause noninfectious hepatitis.",
        "Autoimmune hepatitis results from immune-mediated injury to hepatocytes and is more common in women.",
        "Chronic hepatitis B or C, alcohol, and metabolic disease are the leading causes of cirrhosis and hepatocellular carcinoma.",
    ],
    [
        "Liver function tests, including alanine aminotransferase, aspartate aminotransferase, bilirubin, and alkaline phosphatase, are the initial evaluation.",
        "Serologic testing identifies viral cause: hepatitis A IgM and IgG, hepatitis B surface antigen and antibody, hepatitis C antibody with confirmatory RNA, and hepatitis D and E testing as indicated.",
        "Coagulation studies and albumin assess synthetic function in acute or advanced disease.",
        "Liver ultrasound, elastography, and biopsy characterize fibrosis and cirrhosis.",
        "Serologic and molecular testing distinguish acute from chronic infection and guide antiviral therapy.",
    ],
    [
        "Acute hepatitis A and E are generally self-limited and managed with supportive care.",
        "Chronic hepatitis B is treated with oral nucleos(t)ide analogues such as tenofovir or entecavir.",
        "Chronic hepatitis C is cured with short-course direct-acting antiviral therapy.",
        "Corticosteroids and immunomodulators are used for autoimmune hepatitis; alcohol cessation is essential in alcohol-related hepatitis.",
        "Advanced cirrhosis and hepatocellular carcinoma require specialized management, including consideration of liver transplantation.",
    ],
    [
        "Vaccination prevents hepatitis A and B; hepatitis B vaccine is recommended for all infants and at-risk adults.",
        "Hepatitis C has no vaccine, but risk is reduced by avoiding sharing injection equipment and using infection control precautions.",
        "Screening of pregnant women, blood donors, and at-risk populations enables early treatment and prevention of transmission.",
        "Limiting alcohol, achieving a healthy weight, and safe food and water practices reduce risk of noninfectious and foodborne hepatitis.",
    ],
    [
        "Jaundice, persistent fatigue, abdominal pain, or signs of liver failure such as confusion or bleeding require prompt evaluation.",
        "Anyone exposed to blood, needles, or sexual contact with an infected person should seek testing and post-exposure prophylaxis.",
    ],
    [
        "Hepatitis B",
        "Hepatitis C",
        "Cirrhosis",
        "Liver cancer",
        "Fatty liver disease",
        "Autoimmune hepatitis",
        "Alcoholic liver disease",
    ],
    [
        "MedlinePlus. Hepatitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hepatitis.html",
        "World Health Organization. Global hepatitis report. 2024.",
        "European Association for the Study of the Liver. EASL clinical practice guidelines on hepatitis B and C. 2017.",
    ],
)


c(
    "Hepatitis B",
    "Hepatitis B is a vaccine-preventable viral infection caused by the hepatitis B virus that can lead to acute hepatitis, chronic infection, cirrhosis, and hepatocellular carcinoma. Approximately 250 million people worldwide have chronic hepatitis B. Although acute infection resolves in most adults, infection acquired at birth or in early childhood frequently becomes chronic and carries a lifetime risk of liver cancer.",
    [
        "Acute infection causes fatigue, anorexia, nausea, jaundice, dark urine, and right upper quadrant pain, and may be asymptomatic.",
        "Chronic infection is usually asymptomatic for decades despite ongoing viral replication.",
        "Complications of cirrhosis include ascites, variceal bleeding, encephalopathy, and jaundice.",
        "Hepatocellular carcinoma may develop even in the absence of cirrhosis.",
    ],
    [
        "Hepatitis B is transmitted through blood, semen, and other body fluids by sexual contact, sharing needles, needlestick injuries, and mother-to-child transmission at birth.",
        "Infection at birth or in early childhood is the strongest predictor of chronic carriage.",
        "Immunosuppression, HIV coinfection, and coexisting liver disease accelerate progression.",
    ],
    [
        "Hepatitis B surface antigen confirms active infection; surface antibody indicates immunity.",
        "Hepatitis B e antigen and viral DNA quantify infectivity and guide treatment decisions.",
        "Liver function tests, alpha-fetoprotein, ultrasound, elastography, and liver biopsy assess disease activity and fibrosis.",
        "Screening is recommended for all pregnant women, blood donors, and high-risk groups.",
    ],
    [
        "Acute hepatitis B is managed supportively; antiviral therapy is reserved for severe or fulminant cases.",
        "Chronic hepatitis B is treated with oral nucleos(t)ide analogues, including tenofovir and entecavir, when viral replication and liver injury are present.",
        "Pegylated interferon is an alternative for selected patients.",
        "Long-term viral suppression reduces but does not eliminate the risk of hepatocellular carcinoma.",
        "Liver transplantation is considered for decompensated cirrhosis and early-stage liver cancer.",
    ],
    [
        "Universal infant hepatitis B vaccination and catch-up vaccination of at-risk adults are the cornerstone of prevention.",
        "Screening of pregnant women with immunoprophylaxis of newborns of infected mothers prevents mother-to-child transmission.",
        "Hepatitis B immune globulin and vaccination are given for post-exposure prophylaxis.",
        "Harm reduction measures, including needle exchange and safe sex practices, reduce transmission.",
    ],
    [
        "Jaundice, prolonged fatigue, abdominal pain, or signs of liver failure require urgent evaluation.",
        "Individuals exposed to blood or sexual contact with an infected person should seek post-exposure prophylaxis within 24 hours.",
    ],
    [
        "Hepatitis",
        "Hepatitis C",
        "Cirrhosis",
        "Liver cancer",
        "Fatty liver disease",
        "HIV/AIDS",
    ],
    [
        "MedlinePlus. Hepatitis B. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hepatitisb.html",
        "Terrault NA, et al. Update on prevention, diagnosis, and treatment of chronic hepatitis B: AASLD guideline. \\textit{Hepatology}. 2018.",
        "World Health Organization. Guidelines for the prevention, care and treatment of persons with chronic hepatitis B infection. 2024.",
    ],
)


c(
    "Hepatitis C",
    "Hepatitis C is a bloodborne viral infection caused by the hepatitis C virus that predominantly causes chronic liver disease. Approximately 50 to 100 million people worldwide are chronically infected. Chronic infection progresses to cirrhosis in a substantial proportion of patients over decades and is a leading indication for liver transplantation. Unlike hepatitis B, hepatitis C is now curable with direct-acting antiviral therapy in the vast majority of patients.",
    [
        "Acute infection is usually asymptomatic; when symptoms occur, they include fatigue, nausea, jaundice, and right upper quadrant discomfort.",
        "Chronic infection is often asymptomatic until advanced fibrosis or cirrhosis develops.",
        "Extrahepatic manifestations include cryoglobulinemic vasculitis, glomerulonephritis, porphyria cutanea tarda, and lymphoma.",
        "Advanced disease causes ascites, variceal hemorrhage, encephalopathy, and hepatocellular carcinoma.",
    ],
    [
        "Hepatitis C is transmitted primarily through blood exposure, including injection drug use, blood transfusion before 1992, needlestick injuries, and inadequately sterilized medical equipment.",
        "Mother-to-child transmission occurs in a small percentage of pregnancies.",
        "Sexual transmission is uncommon but occurs, particularly in men who have sex with men or with HIV coinfection.",
        "Risk factors include a history of incarceration, tattoos, and hemodialysis.",
    ],
    [
        "Screening begins with hepatitis C antibody testing; a positive result is confirmed with hepatitis C RNA by polymerase chain reaction.",
        "Genotype and resistance testing may be performed before therapy.",
        "Liver function tests, platelet count, fibrosis assessment by elastography or biopsy, and ultrasound are used to stage disease.",
        "One-time screening is recommended for all adults and during each pregnancy.",
    ],
    [
        "Direct-acting antiviral regimens, including sofosbuvir-based and glecaprevir-pibrentasvir combinations, cure more than 95\\% of infections with 8 to 12 weeks of oral therapy.",
        "Treatment is recommended for essentially all patients with chronic infection, regardless of fibrosis stage.",
        "Patients with cirrhosis require surveillance for hepatocellular carcinoma and varices after cure.",
        "Liver transplantation is indicated for decompensated cirrhosis.",
    ],
    [
        "No vaccine exists; prevention relies on harm reduction and infection control.",
        "Avoidance of shared injection equipment, safe tattooing and piercing practices, and universal precautions reduce transmission.",
        "Screening and treatment of infected individuals interrupt onward transmission.",
        "Screening of blood products and organ donors has virtually eliminated transfusion-related transmission.",
    ],
    [
        "Persons with risk factors should be tested even without symptoms, because early treatment prevents progression.",
        "Jaundice, ascites, gastrointestinal bleeding, or confusion in a patient with hepatitis C requires urgent evaluation.",
    ],
    [
        "Hepatitis",
        "Hepatitis B",
        "Cirrhosis",
        "Liver cancer",
        "Cryoglobulinemia",
        "Alcoholic liver disease",
    ],
    [
        "MedlinePlus. Hepatitis C. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hepatitisc.html",
        "AASLD-IDSA. HCV guidance: Recommendations for testing, managing, and treating hepatitis C. 2023.",
        "European Association for the Study of the Liver. EASL recommendations on treatment of hepatitis C. 2020.",
    ],
)


c(
    "High Cholesterol",
    "High cholesterol, or hyperlipidemia, refers to elevated levels of lipids in the blood, particularly low-density lipoprotein cholesterol, and is a major modifiable risk factor for atherosclerotic cardiovascular disease. Dyslipidemia contributes to the formation of atherosclerotic plaques in coronary, cerebral, and peripheral arteries, leading to myocardial infarction, stroke, and peripheral artery disease. It is often asymptomatic and detected through routine blood testing.",
    [
        "Hyperlipidemia itself causes no symptoms, which is why it is frequently called a silent condition.",
        "Advanced disease may manifest as chest pain or angina, dyspnea on exertion, transient ischemic attack, claudication, or stroke.",
        "Xanthelasma, tendon xanthomas, and a corneal arcus may signal severe familial hypercholesterolemia.",
        "Acute pancreatitis can complicate severe hypertriglyceridemia.",
    ],
    [
        "Elevated LDL cholesterol, triglycerides, and lipoproteins result from genetic predisposition and lifestyle factors.",
        "Diets high in saturated fat, trans fat, and refined carbohydrates raise LDL and triglyceride levels.",
        "Obesity, physical inactivity, tobacco smoking, and excess alcohol intake worsen lipid profiles.",
        "Diabetes, hypothyroidism, nephrotic syndrome, cholestatic liver disease, and certain medications cause secondary dyslipidemia.",
        "Familial hypercholesterolemia is an inherited disorder causing markedly elevated LDL from birth.",
    ],
    [
        "A fasting lipid panel measures total cholesterol, LDL, HDL, and triglycerides.",
        "The 10-year atherosclerotic cardiovascular disease risk score integrates lipids with age, blood pressure, smoking, and diabetes to guide treatment.",
        "Screening is recommended for adults every four to six years, and earlier or more frequently for those with risk factors.",
        "Secondary causes are excluded by testing thyroid function, glucose, and liver and kidney function as indicated.",
        "Genetic testing and Lp(a) measurement may be performed in high-risk or familial cases.",
    ],
    [
        "Lifestyle modification is the foundation and includes a heart-healthy diet, regular aerobic exercise, weight loss, and smoking cessation.",
        "Statins are first-line pharmacologic therapy and reduce cardiovascular events in proportion to LDL reduction.",
        "Ezetimibe, PCSK9 inhibitors, and bempedoic acid are added when statins are insufficient or not tolerated.",
        "Fibrates, omega-3 fatty acids, and icosapent ethyl are used for severe hypertriglyceridemia.",
        "The intensity of treatment is guided by baseline risk and the presence of clinical atherosclerotic disease.",
    ],
    [
        "A diet rich in fruits, vegetables, whole grains, and unsaturated fats with limited saturated fat, trans fat, and added sugar is recommended.",
        "At least 150 minutes per week of moderate-intensity aerobic activity lowers LDL and raises HDL.",
        "Maintaining a healthy weight and avoiding tobacco reduce cardiovascular risk.",
        "Screening and early treatment of familial hypercholesterolemia in children prevent premature cardiovascular disease.",
    ],
    [
        "Adults should have cholesterol checked at least every four to six years, beginning by age 20.",
        "Patients with known cardiovascular disease, diabetes, or familial hypercholesterolemia require medical treatment and follow-up regardless of symptoms.",
        "Chest pain, dyspnea, or symptoms of stroke should be evaluated urgently.",
    ],
    [
        "Coronary artery disease",
        "Myocardial infarction",
        "Stroke",
        "Peripheral artery disease",
        "Type 2 diabetes",
        "Obesity",
        "Hypothyroidism",
    ],
    [
        "MedlinePlus. High Cholesterol. U.S. National Library of Medicine. Available at: https://medlineplus.gov/highcholesterol.html",
        "Grundy SM, et al. 2018 AHA/ACC guideline on the management of blood cholesterol. \\textit{Circulation}. 2019.",
        "Mach F, et al. 2019 ESC/EAS guidelines for the management of dyslipidaemias. \\textit{Eur Heart J}. 2020.",
    ],
)


c(
    "Urinary Tract Infection",
    "A urinary tract infection (UTI) is an infection of any part of the urinary system, most commonly the bladder (cystitis) and urethra, and less commonly the ureters and kidneys (pyelonephritis). UTIs are among the most frequent bacterial infections, affecting women far more often than men. The vast majority are caused by Escherichia coli. Uncomplicated cystitis is readily treatable, whereas pyelonephritis and infections in men, children, or pregnant women require more aggressive management.",
    [
        "Lower UTI (cystitis) causes urinary frequency, urgency, dysuria, suprapubic discomfort, and hematuria.",
        "Cloudy, malodorous urine and nocturia are common.",
        "Upper UTI (pyelonephritis) causes fever, chills, flank pain, nausea, and vomiting, with or without lower urinary symptoms.",
        "Elderly and immunocompromised patients may present with confusion, lethargy, or sepsis without localizing symptoms.",
        "Recurrent infections affect a substantial proportion of women.",
    ],
    [
        "Bacterial ascent from the perineum, most often by uropathogenic Escherichia coli, causes infection.",
        "Female anatomy, sexual activity, use of spermicides, and menopause increase susceptibility.",
        "Urinary obstruction, vesicoureteral reflux, neurogenic bladder, catheters, and diabetes predispose to infection.",
        "Structural abnormalities and stasis in men, including prostatic hypertrophy, promote infection.",
    ],
    [
        "A clean-catch urinalysis demonstrating pyuria and bacteriuria supports the diagnosis in symptomatic patients.",
        "Urine culture identifies the pathogen and antimicrobial susceptibilities; it is indicated for complicated, recurrent, or treatment-resistant infections and in men and pregnant women.",
        "Imaging with ultrasound or CT is reserved for complicated or recurrent cases or suspected obstruction.",
        "Clinical features alone are sufficient to treat uncomplicated cystitis in healthy nonpregnant women.",
    ],
    [
        "Uncomplicated cystitis in women is treated with a short course of nitrofurantoin, trimethoprim-sulfamethoxazole, or fosfomycin.",
        "Pyelonephritis and complicated infections require broader-spectrum antibiotics, sometimes intravenously, and a longer duration.",
        "Fluconazole is used for candiduria; asymptomatic bacteriuria is generally not treated except in pregnancy and before urologic procedures.",
        "Recurrent infections may be managed with behavioral measures, prophylactic or postcoital antibiotics, and vaginal estrogen in postmenopausal women.",
        "Cranberry products and increased fluid intake may modestly reduce recurrence in some patients.",
    ],
    [
        "Urinating after intercourse, adequate hydration, and avoiding delaying urination reduce risk.",
        "Hygiene practices such as wiping front to back limit perineal contamination.",
        "Vaginal estrogen and postcoital or continuous prophylactic antibiotics reduce recurrence in selected women.",
        "Avoidance of unnecessary urinary catheters and prompt removal reduce hospital-acquired infection.",
    ],
    [
        "Fever, chills, flank pain, or vomiting suggests pyelonephritis and warrants prompt treatment.",
        "UTIs in men, children, and pregnant women require medical evaluation.",
        "Failure to improve within 48 hours of treatment or recurrent infections warrant reassessment.",
        "Signs of sepsis, including confusion, hypotension, or rapid breathing, require urgent care.",
    ],
    [
        "Kidney stones",
        "Pyelonephritis",
        "Interstitial cystitis",
        "Sexually transmitted infections",
        "Benign prostatic hyperplasia",
        "Bladder diseases",
    ],
    [
        "MedlinePlus. Urinary Tract Infections. U.S. National Library of Medicine. Available at: https://medlineplus.gov/urinarytractinfections.html",
        "Nicolle LE, et al. Clinical practice guideline for the management of asymptomatic bacteriuria. \\textit{Clin Infect Dis}. 2019.",
        "Gupta K, et al. International clinical practice guidelines for the treatment of acute uncomplicated cystitis and pyelonephritis in women. \\textit{Clin Infect Dis}. 2011.",
    ],
)


c(
    "Insomnia",
    "Insomnia is a sleep disorder characterized by difficulty initiating or maintaining sleep, or early morning awakening, despite adequate opportunity for sleep, accompanied by daytime impairment. It is the most common sleep complaint, affecting about one-third of adults, with chronic insomnia affecting roughly 10\\%. Insomnia may be primary or comorbid with medical, psychiatric, and substance use disorders and has significant consequences for health, safety, and quality of life.",
    [
        "Difficulty falling asleep, staying asleep, or waking too early, occurring at least three nights per week for at least three months in chronic insomnia.",
        "Daytime fatigue, low energy, impaired concentration, memory problems, and irritability.",
        "Mood disturbances, including anxiety and depression, and reduced motivation.",
        "Impaired work or academic performance and increased risk of accidents.",
        "Excessive worry about sleep and its consequences perpetuates the disorder.",
    ],
    [
        "Predisposing factors include female sex, older age, and a family history of insomnia.",
        "Precipitating stressors such as illness, pain, work shifts, bereavement, and travel often trigger acute insomnia.",
        "Medical conditions including chronic pain, heart failure, respiratory disease, and hyperthyroidism cause sleep disruption.",
        "Psychiatric disorders, particularly anxiety and depression, are strongly associated.",
        "Caffeine, nicotine, alcohol, and certain medications interfere with sleep architecture.",
        "Perpetuating factors include maladaptive sleep habits, napping, and worry about sleep.",
    ],
    [
        "Diagnosis is clinical and based on a detailed sleep history and the presence of daytime impairment.",
        "Sleep diaries kept over two weeks document sleep patterns, schedules, and napping.",
        "Questionnaires such as the Pittsburgh Sleep Quality Index and Epworth Sleepiness Scale quantify severity and daytime sleepiness.",
        "Polysomnography is reserved for suspected sleep apnea, periodic limb movements, or treatment-resistant insomnia.",
        "Screening for depression, anxiety, substance use, and medical comorbidity is essential.",
    ],
    [
        "Cognitive behavioral therapy for insomnia (CBT-I) is the first-line treatment and includes stimulus control, sleep restriction, cognitive restructuring, and sleep hygiene education.",
        "Pharmacotherapy with short-term sedative-hypnotics, including melatonin receptor agonists, orexin receptor antagonists, and select benzodiazepine receptor agonists, is used as an adjunct.",
        "Sleep hygiene measures include regular sleep schedule, a cool dark quiet environment, and avoidance of caffeine and alcohol before bed.",
        "Treatment of underlying medical and psychiatric conditions and optimization of medications improve sleep.",
        "Bright light therapy and chronotherapy may help circadian-related insomnia.",
    ],
    [
        "Maintaining a consistent sleep-wake schedule, even on weekends, prevents disruption of circadian rhythm.",
        "Limiting caffeine and alcohol, especially in the evening, and avoiding heavy meals before bed reduce sleep interference.",
        "Regular daytime exercise and exposure to natural light promote better sleep.",
        "Avoiding prolonged daytime naps and using the bedroom only for sleep and intimacy strengthen sleep cues.",
        "Minimizing screen time and stressful activities in the hour before bed aids sleep onset.",
    ],
    [
        "Persistent difficulty sleeping with daytime impairment lasting more than a few weeks warrants evaluation.",
        "Loud snoring, witnessed apneas, or excessive daytime sleepiness raise the possibility of sleep apnea and require testing.",
        "Insomnia accompanied by depressed mood, anxiety, or thoughts of self-harm requires prompt mental health assessment.",
    ],
    [
        "Sleep apnea",
        "Restless legs syndrome",
        "Depression",
        "Anxiety disorders",
        "Chronic pain",
        "Narcolepsy",
        "Circadian rhythm disorders",
    ],
    [
        "MedlinePlus. Insomnia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/insomnia.html",
        "Riemann D, et al. European guideline for the diagnosis and treatment of insomnia. \\textit{J Sleep Res}. 2017.",
        "Qaseem A, et al. Management of chronic insomnia disorder in adults. \\textit{Ann Intern Med}. 2016.",
    ],
)


c(
    "Meningitis",
    "Meningitis is inflammation of the meninges, the membranes surrounding the brain and spinal cord, most commonly caused by infection. Bacterial meningitis is a medical emergency with substantial mortality and long-term neurologic sequelae; viral meningitis is generally self-limited and much more common. The classic triad of fever, neck stiffness, and altered mental status is present in only a minority of adults, making a low threshold for evaluation essential.",
    [
        "Fever, severe headache, and neck stiffness are the classic symptoms.",
        "Photophobia, nausea, vomiting, and altered mental status, ranging from confusion to coma, are common.",
        "Infants may present with poor feeding, irritability, lethargy, a bulging fontanelle, and hypothermia or fever.",
        "A nonblanching petechial or purpuric rash suggests meningococcal infection.",
        "Focal neurologic deficits and seizures indicate meningoencephalitis or complications.",
    ],
    [
        "Bacterial pathogens include Streptococcus pneumoniae, Neisseria meningitidis, Haemophilus influenzae type b, and Listeria monocytogenes in at-risk groups.",
        "Viral causes include enteroviruses, herpes simplex virus, and varicella-zoster virus.",
        "Transmission is respiratory for most bacteria; some pathogens colonize the nasopharynx and invade the bloodstream.",
        "Risk factors include extreme age, asplenia, complement deficiency, cochlear implants, crowding, and immunosuppression.",
        "Fungal and tuberculous meningitis occur in immunocompromised patients and endemic areas.",
    ],
    [
        "Lumbar puncture with cerebrospinal fluid analysis is the definitive test; cell count, protein, glucose, Gram stain, and culture are essential.",
        "Cerebrospinal fluid in bacterial meningitis typically shows a neutrophilic pleocytosis with low glucose and elevated protein.",
        "Blood cultures should be obtained before antibiotics, but therapy must not be delayed.",
        "CT of the head is performed before lumbar puncture when there is concern for mass lesion, papilledema, or focal deficit.",
        "Molecular testing, including polymerase chain reaction, identifies viral and bacterial pathogens.",
    ],
    [
        "Empiric broad-spectrum antibiotics with a third-generation cephalosporin plus vancomycin are started immediately; ampicillin is added for at-risk adults.",
        "Dexamethasone given with or before antibiotics reduces mortality and hearing loss in pneumococcal meningitis.",
        "Antiviral therapy with acyclovir is added when herpes simplex encephalitis is suspected.",
        "Supportive care includes fluids, antipyretics, and management of seizures, raised intracranial pressure, and complications.",
        "Household and close contacts of patients with meningococcal meningitis receive chemoprophylaxis.",
    ],
    [
        "Vaccination prevents meningococcal, pneumococcal, and Haemophilus influenzae type b disease.",
        "Meningococcal conjugate vaccine is recommended for adolescents, college students, and at-risk groups.",
        "Prophylactic antibiotics for close contacts of meningococcal cases prevent secondary cases.",
        "Prompt treatment of otitis media and sinusitis and addressing risk factors such as asplenia reduce risk.",
    ],
    [
        "Fever with severe headache and neck stiffness, altered consciousness, or a nonblanching rash is a medical emergency requiring immediate evaluation.",
        "Young infants with poor feeding, lethargy, or irritability and fever warrant urgent assessment.",
    ],
    [
        "Encephalitis",
        "Brain abscess",
        "Subarachnoid hemorrhage",
        "Migraine",
        "Sepsis",
        "Meningococcal disease",
    ],
    [
        "MedlinePlus. Meningitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/meningitis.html",
        "van de Beek D, et al. Community-acquired bacterial meningitis. \\textit{Lancet}. 2021.",
        "Tunkel AR, et al. 2017 update of the Infectious Diseases Society of America's practice guidelines for the management of bacterial meningitis. \\textit{Clin Infect Dis}. 2017.",
    ],
)


c(
    "Shingles",
    "Shingles, or herpes zoster, is a painful vesicular rash caused by reactivation of varicella-zoster virus, the same virus that causes chickenpox. After primary chickenpox infection, the virus remains latent in dorsal root ganglia and reactivates decades later, often in the setting of declining cell-mediated immunity. The rash typically involves a single dermatome, and postherpetic neuralgia is the most common and feared complication.",
    [
        "Localized prodromal pain, burning, or tingling in a dermatome precedes the rash by days.",
        "A unilateral vesicular rash on an erythematous base evolves to pustules and crusts over one to two weeks.",
        "Pain, dysesthesia, and hypersensitivity are characteristic and may be severe.",
        "The rash usually heals within two to four weeks, with potential scarring and pigment change.",
        "Postherpetic neuralgia, defined as pain persisting beyond three months, occurs in up to one-third of older patients.",
    ],
    [
        "Reactivation of latent varicella-zoster virus is the cause of shingles.",
        "Risk increases with age, particularly after 50 years, and with conditions impairing cell-mediated immunity.",
        "Immunosuppression from HIV, malignancy, transplantation, chemotherapy, and corticosteroid use predispose to reactivation.",
        "Psychological stress and physical trauma may trigger outbreaks.",
        "A prior episode does not guarantee protection; recurrences occur, especially in immunocompromised patients.",
    ],
    [
        "Diagnosis is clinical when a unilateral dermatomal vesicular rash is present.",
        "Polymerase chain reaction of vesicle fluid or a Tzanck smear confirms the diagnosis in atypical presentations.",
        "Serologic testing for varicella-zoster virus antibodies is rarely needed.",
        "Consideration of zoster sine herpete, dermatomal pain without rash, is important in atypical pain syndromes.",
    ],
    [
        "Oral antivirals, including acyclovir, valacyclovir, and famciclovir, are most effective when started within 72 hours of rash onset.",
        "Analgesia with nonsteroidal anti-inflammatory drugs, acetaminophen, and neuropathic agents such as gabapentin and pregabalin controls pain.",
        "Corticosteroids may reduce acute pain but do not prevent postherpetic neuralgia.",
        "Postherpetic neuralgia is managed with tricyclic antidepressants, gabapentinoids, lidocaine patches, and capsaicin.",
        "Prompt treatment, particularly in older patients, reduces the duration and severity of symptoms.",
    ],
    [
        "The recombinant zoster vaccine (Shingrix) is recommended for adults aged 50 and older and for immunocompromised adults 19 and older, given as two doses.",
        "Vaccination substantially reduces the incidence of shingles and postherpetic neuralgia.",
        "Varicella vaccination in children reduces the lifetime reservoir of latent virus.",
    ],
    [
        "A painful or burning rash, especially in a dermatomal pattern, should be evaluated within 72 hours to optimize antiviral benefit.",
        "Rash involving the eye or nose tip (herpes zoster ophthalmicus) requires urgent ophthalmologic referral to prevent corneal damage.",
        "Disseminated rash, severe immunosuppression, or suspected bacterial superinfection warrants urgent evaluation.",
    ],
    [
        "Chickenpox",
        "Genital herpes",
        "Cold sores",
        "Cellulitis",
        "Postherpetic neuralgia",
        "Contact dermatitis",
    ],
    [
        "MedlinePlus. Shingles. U.S. National Library of Medicine. Available at: https://medlineplus.gov/shingles.html",
        "Dooling KL, et al. Prevention of herpes zoster: Recommendations of the Advisory Committee on Immunization Practices. \\textit{MMWR}. 2018.",
        "Cohen JI. Herpes zoster. \\textit{N Engl J Med}. 2013.",
    ],
)


c(
    "Mononucleosis",
    "Infectious mononucleosis is an acute viral illness most commonly caused by Epstein-Barr virus and characterized by fever, pharyngitis, and lymphadenopathy. It predominantly affects adolescents and young adults and is transmitted through saliva, earning the name the kissing disease. The illness is generally self-limited but can cause significant morbidity, including splenic enlargement with a risk of rupture.",
    [
        "Fever, exudative pharyngitis, and tender cervical lymphadenopathy form the classic triad.",
        "Fatigue and malaise are prominent and may persist for weeks to months.",
        "Splenomegaly occurs in about half of patients; hepatomegaly and jaundice are less common.",
        "Palatal petechiae and periorbital or palpebral edema may be present.",
        "A nonspecific maculopapular rash may occur, particularly if aminopenicillins are administered.",
    ],
    [
        "Epstein-Barr virus is transmitted through contact with infected saliva, including kissing and sharing utensils or drinking vessels.",
        "Primary infection in early childhood is usually asymptomatic or mild.",
        "Adolescents and young adults are most likely to develop classic symptomatic mononucleosis.",
        "The virus establishes lifelong latency in B lymphocytes and can reactivate, particularly in immunosuppressed patients.",
    ],
    [
        "A positive heterophile antibody test (Monospot) supports the diagnosis but may be negative early in the illness.",
        "Epstein-Barr virus-specific serology, including viral capsid antigen IgM and IgG, is used when heterophile testing is negative.",
        "Lymphocytosis with atypical lymphocytes on the complete blood count is characteristic.",
        "Liver enzyme elevations are common and usually mild.",
        "Imaging is not routinely required unless splenic rupture is suspected.",
    ],
    [
        "Treatment is supportive, consisting of rest, hydration, antipyretics, and analgesics.",
        "Corticosteroids are reserved for complicated disease, including airway obstruction, severe thrombocytopenia, or hemolytic anemia.",
        "Avoidance of contact sports and heavy lifting is recommended for at least three to four weeks because of splenic rupture risk.",
        "Antiviral agents have no proven clinical benefit.",
    ],
    [
        "There is no vaccine or specific preventive measure beyond avoiding saliva exchange with infected individuals.",
        "Meticulous hand hygiene and avoiding sharing utensils reduce transmission.",
    ],
    [
        "Persistent fever, severe pain, difficulty breathing, or abdominal pain, especially in the left upper quadrant, warrants urgent evaluation.",
        "Symptoms lasting beyond three months or accompanied by significant weight loss or neurologic symptoms require further assessment.",
    ],
    [
        "Strep throat",
        "Tonsillitis",
        "Cytomegalovirus infection",
        "HIV/AIDS",
        "Lymphoma",
        "Cat scratch disease",
        "Viral hepatitis",
    ],
    [
        "MedlinePlus. Infectious Mononucleosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/infectiousmononucleosis.html",
        "Candy B, et al. Effectiveness of interventions for infectious mononucleosis. \\textit{BMJ}. 2002.",
        "Luzuriaga K, Sullivan JL. Infectious mononucleosis. \\textit{N Engl J Med}. 2010.",
    ],
)


c(
    "Syphilis",
    "Syphilis is a sexually transmitted infection caused by the spirochete Treponema pallidum, characterized by a relapsing, progressive course and the capacity to cause severe multisystem disease if untreated. Its incidence has risen substantially in recent decades. Syphilis is highly treatable with penicillin, but untreated infection progresses through primary, secondary, latent, and tertiary stages, and congenital syphilis remains a preventable cause of fetal and neonatal morbidity.",
    [
        "Primary syphilis presents with a painless chancre at the site of inoculation three to 90 days after exposure, with regional lymphadenopathy.",
        "Secondary syphilis causes a widespread nonpruritic rash, classically involving the palms and soles, mucocutaneous lesions, fever, and lymphadenopathy.",
        "Latent syphilis is asymptomatic but detectable by serology.",
        "Tertiary syphilis causes gummatous, cardiovascular, and neurosyphilitic manifestations, including tabes dorsalis and general paresis.",
        "Congenital infection causes stillbirth, and in surviving infants, rash, hepatosplenomegaly, rhinitis, and late stigmata.",
    ],
    [
        "Syphilis is transmitted sexually through contact with infectious primary or secondary lesions.",
        "Mother-to-child transmission occurs transplacentally, predominantly during pregnancy.",
        "Bloodborne transmission via transfusion is rare because of donor screening.",
        "Coinfection with HIV is common, and untreated syphilis enhances HIV transmission.",
        "Men who have sex with men account for a large proportion of cases in many countries.",
    ],
    [
        "Dark-field microscopy of primary and secondary lesion exudate demonstrates motile treponemes.",
        "Serologic diagnosis uses nontreponemal tests (RPR, VDRL) for screening and treponemal tests (FTA-ABS, TP-PA, enzyme immunoassay) for confirmation.",
        "Neurosyphilis is diagnosed with cerebrospinal fluid analysis when neurologic, ocular, or auditory symptoms are present.",
        "All patients should be tested for HIV and other sexually transmitted infections.",
        "Pregnant women are screened routinely, with repeat testing for high-risk pregnancies.",
    ],
    [
        "Benzathine penicillin G is the treatment of choice in all stages and is the only effective treatment for pregnant patients and congenital syphilis.",
        "Doxycycline or tetracycline is used in penicillin-allergic, nonpregnant patients.",
        "Neurosyphilis is treated with aqueous crystalline penicillin G for 10 to 14 days.",
        "The Jarisch-Herxheimer reaction, fever, and worsening symptoms after treatment, is common and self-limited.",
        "Serologic follow-up is required to confirm response, and sexual partners are treated empirically.",
    ],
    [
        "Consistent and correct condom use reduces transmission.",
        "Screening of pregnant women and high-risk populations, with prompt treatment, prevents congenital and acquired disease.",
        "Partner notification and treatment interrupt chains of transmission.",
        "Pre-exposure prophylaxis for HIV is an opportunity for enhanced STI screening and treatment.",
    ],
    [
        "Genital ulcers, widespread rash including palms and soles, or a history of sexual contact with an infected partner warrant testing.",
        "Any pregnant woman with suspected infection should be evaluated and treated promptly.",
        "Neurologic, ocular, or auditory symptoms in patients with prior syphilis require assessment for neurosyphilis.",
    ],
    [
        "Genital herpes",
        "HIV/AIDS",
        "Gonorrhea",
        "Chlamydia infections",
        "Chancroid",
        "Lymphogranuloma venereum",
    ],
    [
        "MedlinePlus. Syphilis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/syphilis.html",
        "Workowski KA, et al. Sexually transmitted infections treatment guidelines. \\textit{MMWR}. 2021.",
        "Ghanem KG, et al. The modern epidemic of syphilis. \\textit{N Engl J Med}. 2020.",
    ],
)


c(
    "Hemophilia",
    "Hemophilia is an inherited bleeding disorder caused by deficiency of clotting factor VIII (hemophilia A) or factor IX (hemophilia B). It is an X-linked recessive condition that almost exclusively affects males, with a prevalence of about one in 5,000 to 10,000 male births. The severity of bleeding correlates with residual factor activity. Modern treatment with factor replacement and other hemostatic agents has dramatically improved outcomes, though inhibitor development and joint disease remain challenges.",
    [
        "Spontaneous bleeding into joints (hemarthrosis) and muscles is characteristic of severe disease.",
        "Prolonged bleeding after trauma, dental procedures, or surgery is common.",
        "Easy bruising and deep soft tissue hematomas occur.",
        "Intracranial hemorrhage is a life-threatening complication, particularly in children.",
        "Recurrent hemarthrosis leads to chronic hemophilic arthropathy, pain, and disability.",
    ],
    [
        "Hemophilia results from mutations in the F8 or F9 gene, causing deficient or dysfunctional factor VIII or IX.",
        "The condition is inherited in an X-linked recessive pattern, with females as carriers.",
        "Approximately one-third of cases arise from new mutations with no family history.",
        "Severity depends on residual factor activity: severe below 1\\%, moderate 1 to 5\\%, and mild above 5\\%.",
        "Acquired hemophilia due to autoantibodies against factor VIII occurs rarely in older adults.",
    ],
    [
        "Prolonged activated partial thromboplastin time with normal prothrombin time and platelet count prompts factor-specific testing.",
        "Factor VIII and factor IX activity assays establish the diagnosis and severity.",
        "Genetic testing identifies the causative mutation and informs carrier and prenatal testing.",
        "Newborn screening and testing of symptomatic boys with a family history enable early diagnosis.",
        "Inhibitor assays detect neutralizing antibodies that complicate treatment.",
    ],
    [
        "Factor VIII or IX concentrates are the mainstay, given on demand or as continuous prophylaxis to prevent bleeds.",
        "Prophylactic replacement starting in early childhood prevents joint damage and is the standard of care.",
        "Extended half-life products reduce infusion frequency.",
        "Emicizumab, a bispecific antibody that mimics factor VIII, is an effective subcutaneous prophylactic for hemophilia A, including with inhibitors.",
        "Inhibitors are managed with bypassing agents, immune tolerance induction, or emicizumab.",
        "Physiotherapy, joint protection, and avoidance of antiplatelet agents and nonsteroidal anti-inflammatory drugs reduce bleeding.",
    ],
    [
        "Prenatal and carrier genetic testing enables informed reproductive choices.",
        "Prophylactic factor replacement prevents spontaneous bleeding and arthropathy.",
        "Avoidance of high-risk activities and early treatment of bleeds reduce complications.",
        "Comprehensive care through specialized hemophilia treatment centers improves outcomes.",
    ],
    [
        "New or unexplained bleeding, joint swelling or pain, head injury with vomiting or altered consciousness, or any significant trauma requires urgent evaluation and treatment.",
        "Persons with hemophilia should carry identification and inform healthcare providers before any procedure.",
    ],
    [
        "von Willebrand disease",
        "Bleeding disorders",
        "Factor VII deficiency",
        "Hemophilic arthropathy",
        "Other inherited coagulation disorders",
    ],
    [
        "MedlinePlus. Hemophilia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hemophilia.html",
        "Srivastava A, et al. WFH guidelines for the management of hemophilia. \\textit{Haemophilia}. 2020.",
        "Mannucci PM, Franchini M. Progress in the field of hemophilia B. \\textit{J Thromb Haemost}. 2021.",
    ],
)


c(
    "Chronic Fatigue Syndrome",
    "Chronic fatigue syndrome, also known as myalgic encephalomyelitis, is a complex, disabling illness characterized by persistent and profound fatigue that is not relieved by rest and is worsened by physical or mental exertion. It affects an estimated 0.5 to 2.5 million people in the United States and predominantly affects women. The cause is incompletely understood, and diagnosis relies on recognition of the characteristic symptom pattern in the absence of alternative explanations.",
    [
        "Severe, persistent fatigue lasting at least six months that substantially impairs daily function.",
        "Post-exertional malaise, a worsening of symptoms after minimal physical, mental, or emotional exertion.",
        "Unrefreshing sleep and sleep disturbance.",
        "Cognitive impairment, including difficulties with memory, concentration, and word finding, sometimes called brain fog.",
        "Orthostatic intolerance, dizziness, and autonomic symptoms, along with muscle and joint pain, headache, and sore throat.",
    ],
    [
        "The exact cause is unknown and likely multifactorial.",
        "Infections, including Epstein-Barr virus, cytomegalovirus, and COVID-19, can trigger the syndrome.",
        "Dysregulation of the immune system, autonomic nervous system, and energy metabolism are implicated.",
        "Genetic predisposition and psychological stress may contribute.",
        "It often follows an acute illness and may persist indefinitely.",
    ],
    [
        "Diagnosis is clinical, based on consensus criteria that require persistent fatigue, post-exertional malaise, and unrefreshing sleep.",
        "A thorough history and physical examination exclude alternative medical, psychiatric, and substance-related causes.",
        "Basic laboratory evaluation includes complete blood count, comprehensive metabolic panel, thyroid function, and inflammatory markers.",
        "No biomarker or confirmatory test exists; excessive testing is discouraged.",
        "Assessment of function, mood, and sleep quality informs management.",
    ],
    [
        "There is no cure; treatment focuses on symptom management and improving function.",
        "Graded exercise therapy and cognitive behavioral therapy have been used, though their role is debated and pacing is widely recommended.",
        "Pacing, the balancing of activity and rest to avoid post-exertional malaise, is a cornerstone of self-management.",
        "Medications address specific symptoms, including pain, sleep disturbance, orthostatic intolerance, and depression.",
        "Management is best delivered through multidisciplinary teams with regular follow-up.",
    ],
    [
        "There is no known way to prevent chronic fatigue syndrome.",
        "Early recognition and appropriate management may reduce disability.",
        "Prevention of precipitating infections and stress reduction are of uncertain benefit.",
    ],
    [
        "Profound fatigue lasting more than six months with impaired function warrants evaluation.",
        "New or worsening neurologic symptoms, unintentional weight loss, or signs of an underlying medical disorder require prompt assessment.",
    ],
    [
        "Fibromyalgia",
        "Depression",
        "Anxiety disorders",
        "Anemia",
        "Hypothyroidism",
        "Sleep apnea",
        "Post-COVID condition",
    ],
    [
        "MedlinePlus. Chronic Fatigue Syndrome. U.S. National Library of Medicine. Available at: https://medlineplus.gov/chronicfatiguesyndrome.html",
        "Institute of Medicine. Beyond Myalgic Encephalomyelitis/Chronic Fatigue Syndrome: Redefining an Illness. \\textit{National Academies Press}. 2015.",
        "National Institute for Health and Care Excellence. Myalgic encephalomyelitis/chronic fatigue syndrome: diagnosis and management. NICE guideline. 2021.",
    ],
)


c(
    "Scabies",
    "Scabies is a highly contagious parasitic skin infestation caused by the mite Sarcoptes scabiei var. hominis, which burrows into the stratum corneum and provokes intense pruritus. It is a major public health problem worldwide, affecting people of all socioeconomic groups, and spreads rapidly in crowded conditions. Prompt recognition and treatment of the patient and all close contacts prevent ongoing transmission.",
    [
        "Intense pruritus, worse at night, is the hallmark symptom.",
        "Characteristic burrows appear as thin, serpiginous, grayish lines, often with a vesicle at the leading end.",
        "Lesions preferentially involve the interdigital web spaces, wrists, axillae, waist, genitals, and breasts.",
        "Secondary bacterial infection from scratching causes impetigo and pustules.",
        "Crusted (Norwegian) scabies in immunocompromised patients presents with thick, hyperkeratotic scales containing millions of mites.",
    ],
    [
        "Scabies is transmitted by close skin-to-skin contact, including sexual contact, and less commonly through sharing clothing or bedding.",
        "The mite completes its life cycle within the skin, and the host immune response drives the delayed pruritus.",
        "Risk is increased in crowded settings such as nursing homes, prisons, schools, and refugee camps.",
        "Immunosuppression, including HIV, and older age predispose to crusted scabies.",
    ],
    [
        "Diagnosis is usually clinical based on history and examination of characteristic lesions.",
        "Skin scrapings examined by microscopy can identify mites, eggs, or fecal pellets (scybala).",
        "Dermoscopy shows the characteristic triangular burrow sign.",
        "A high index of suspicion is needed in persistent pruritus with contact history even when lesions are subtle.",
    ],
    [
        "Permethrin 5\\% cream applied to the entire body from the neck down and left for eight to 14 hours is first-line treatment.",
        "Oral ivermectin is an effective alternative, particularly for crusted scabies or institutional outbreaks.",
        "Lindane is reserved for patients who cannot tolerate other agents because of neurotoxicity.",
        "Pruritus may persist for weeks after successful treatment and is managed with antihistamines and emollients.",
        "All close contacts and household members should be treated simultaneously, and clothing and bedding washed in hot water.",
    ],
    [
        "Avoiding close contact with infected individuals and treating contacts prevents spread.",
        "Prompt treatment of index cases and prophylaxis of contacts in institutional settings controls outbreaks.",
        "Laundering clothing, bedding, and towels used in the prior 72 hours in hot water and drying on high heat kills mites.",
    ],
    [
        "Persistent or worsening itch, signs of secondary bacterial infection such as pustules or cellulitis, or suspected crusted scabies warrant medical evaluation.",
        "Multiple affected household members or an institutional outbreak requires coordinated treatment.",
    ],
    [
        "Body lice",
        "Head lice",
        "Eczema",
        "Contact dermatitis",
        "Insect bites",
        "Impetigo",
    ],
    [
        "MedlinePlus. Scabies. U.S. National Library of Medicine. Available at: https://medlineplus.gov/scabies.html",
        "Salavastru CM, et al. European guideline for the management of scabies. \\textit{J Eur Acad Dermatol Venereol}. 2017.",
        "World Health Organization. Scabies control. 2020.",
    ],
)


c(
    "Tinnitus",
    "Tinnitus is the perception of sound in the absence of an external acoustic source, described as ringing, buzzing, hissing, or roaring. It affects approximately 10 to 15\\% of adults and is strongly associated with hearing loss, advancing age, and noise exposure. Although usually benign, tinnitus can cause substantial distress, sleep disturbance, and impaired concentration, and in rare cases signals an underlying vascular or neurologic condition.",
    [
        "Perception of sound without an external source, which may be unilateral, bilateral, or central.",
        "Sound quality varies, including ringing, buzzing, hissing, roaring, or clicking.",
        "Pulsatile tinnitus, synchronous with the heartbeat, may indicate a vascular cause.",
        "Associated symptoms include hearing loss, dizziness, vertigo, and aural fullness.",
        "Sleep disturbance, anxiety, depression, and difficulty concentrating are common consequences.",
    ],
    [
        "Age-related hearing loss (presbycusis) and noise-induced hearing loss are the most common causes.",
        "Causes include cerumen impaction, middle ear disease, otosclerosis, and Méni\\`ere disease.",
        "Ototoxic medications, including high-dose aspirin, aminoglycosides, loop diuretics, and certain chemotherapies, can cause tinnitus.",
        "Head and neck injury, temporomandibular joint disorders, and hypertension may contribute.",
        "Rare causes include vestibular schwannoma, vascular lesions, and intracranial pathology.",
    ],
    [
        "Diagnosis is based on history, with characterization of the sound, laterality, timing, and associated symptoms.",
        "Otoscopy excludes cerumen impaction, middle ear disease, and masses.",
        "Audiometry identifies hearing loss, and tympanometry and imaging may be indicated.",
        "Pulsatile tinnitus warrants vascular imaging with MRI or angiography to exclude serious causes.",
        "Laboratory tests are guided by suspected causes such as anemia, thyroid disease, or syphilis.",
    ],
    [
        "Treatment addresses the underlying cause where possible, including cerumen removal, medication adjustment, and treatment of otosclerosis or vascular lesions.",
        "Sound therapy, including masking devices and white noise, reduces the contrast between tinnitus and silence.",
        "Cognitive behavioral therapy and tinnitus retraining therapy reduce distress and improve quality of life.",
        "Hearing aids are helpful when tinnitus is associated with hearing loss.",
        "Avoidance of triggers, including loud noise and excessive caffeine or alcohol, and management of stress and sleep are recommended.",
    ],
    [
        "Protection from loud noise with earplugs or earmuffs prevents noise-induced hearing loss and associated tinnitus.",
        "Use of personal audio devices at safe volumes and limitation of exposure duration reduce risk.",
        "Avoidance of ototoxic medications and control of blood pressure may prevent some cases.",
    ],
    [
        "Sudden-onset, unilateral, or pulsatile tinnitus, tinnitus accompanied by hearing loss, vertigo, or neurologic symptoms, warrants evaluation.",
        "Tinnitus that is distressing or interferes with sleep and daily function should be assessed.",
    ],
    [
        "Hearing loss",
        "Méni\\`ere disease",
        "Acoustic neuroma",
        "Otosclerosis",
        "Ear disorders",
        "Dizziness and vertigo",
    ],
    [
        "MedlinePlus. Tinnitus. U.S. National Library of Medicine. Available at: https://medlineplus.gov/tinnitus.html",
        "Baguley D, et al. Tinnitus. \\textit{Lancet}. 2013.",
        "Tunkel DE, et al. Clinical practice guideline: Tinnitus. \\textit{Otolaryngol Head Neck Surg}. 2014.",
    ],
)


c(
    "Vitiligo",
    "Vitiligo is an acquired, chronic depigmentation disorder caused by autoimmune destruction of melanocytes, resulting in well-demarcated white macules and patches. It affects approximately 0.5 to 2\\% of the world's population without gender preference and can occur at any age. Vitiligo is cosmetically and psychologically distressing, and although it is not harmful physically, it substantially impairs quality of life, particularly in individuals with darker skin.",
    [
        "Well-demarcated, depigmented white macules and patches that enlarge over time.",
        "Lesions are most common on the face, hands, axillae, and genitalia and may be symmetric or segmental.",
        "Hair within affected areas may depigment (leukotrichia).",
        "The Koebner phenomenon, the appearance of lesions at sites of trauma, is characteristic.",
        "Associated autoimmune conditions, including thyroid disease, alopecia areata, and pernicious anemia, may coexist.",
    ],
    [
        "Vitiligo results from autoimmune destruction of melanocytes, with genetic susceptibility.",
        "A family history of vitiligo or other autoimmune diseases increases risk.",
        "Triggering events, including skin trauma, sunburn, and emotional stress, may precipitate or worsen disease.",
        "Several gene variants in immune and melanocyte pathways have been identified.",
        "Non-segmental vitiligo is the most common form; segmental vitiligo follows a dermatomal distribution.",
    ],
    [
        "Diagnosis is clinical based on the characteristic depigmented patches.",
        "Wood lamp examination enhances the borders of lesions, especially in fair skin.",
        "Skin biopsy with immunohistochemistry shows absence of melanocytes in established lesions.",
        "Screening for associated autoimmune disease, particularly thyroid dysfunction, is recommended.",
    ],
    [
        "No treatment reliably restores all pigment, but repigmentation is achievable in many patients.",
        "Topical corticosteroids and calcineurin inhibitors are first-line for localized disease.",
        "Narrowband ultraviolet B phototherapy is the most effective treatment for generalized vitiligo.",
        "Excimer laser, topical Janus kinase inhibitors, and surgical grafting are options for recalcitrant or segmental disease.",
        "Cosmetic camouflage, sun protection, and psychological support are important adjuncts.",
    ],
    [
        "There is no proven way to prevent vitiligo.",
        "Avoidance of skin trauma and use of sunscreen on affected areas prevent koebnerization and sunburn.",
        "Early treatment of new lesions may improve repigmentation outcomes.",
    ],
    [
        "Rapidly progressive or extensive depigmentation, lesions in cosmetically sensitive areas, or associated symptoms of thyroid or other autoimmune disease warrant evaluation.",
        "Any new depigmented patch should be assessed to exclude other causes such as pityriasis versicolor or leprosy in endemic areas.",
    ],
    [
        "Alopecia areata",
        "Hypothyroidism",
        "Pityriasis versicolor",
        "Pityriasis alba",
        "Halo nevus",
        "Addison disease",
    ],
    [
        "MedlinePlus. Vitiligo. U.S. National Library of Medicine. Available at: https://medlineplus.gov/vitiligo.html",
        "Ezzedine K, et al. Vitiligo. \\textit{Lancet}. 2015.",
        "Taieb A, et al. Guidelines for the management of vitiligo. \\textit{Br J Dermatol}. 2013.",
    ],
)


c(
    "Goiter",
    "A goiter is an enlargement of the thyroid gland. It may be diffuse or nodular, toxic or nontoxic, and result from iodine deficiency, autoimmune thyroid disease, or other causes. Goiters affect a substantial proportion of the world's population, with iodine deficiency remaining the most common cause globally, while Hashimoto thyroiditis and Graves disease predominate in iodine-sufficient regions. Most goiters are benign, but evaluation must exclude malignancy and functional consequences.",
    [
        "An asymptomatic, slowly enlarging anterior neck mass is the most common presentation.",
        "Large goiters cause compressive symptoms, including dysphagia, hoarseness, stridor, and a choking sensation.",
        "Retrosternal extension may cause thoracic inlet obstruction and dyspnea.",
        "Symptoms of thyroid dysfunction may accompany toxic goiters, including weight loss, palpitations, tremor, heat intolerance, or, conversely, weight gain and fatigue.",
        "Rapid growth, firmness, or fixation to surrounding structures raises concern for malignancy.",
    ],
    [
        "Iodine deficiency is the leading cause worldwide.",
        "Autoimmune thyroiditis (Hashimoto disease) and Graves disease are common causes in iodine-sufficient regions.",
        "Genetic factors and female sex predispose to goiter formation.",
        "Multinodular goiter becomes more common with age.",
        "Goitrogens, such as certain foods and drugs including lithium and amiodarone, may contribute.",
    ],
    [
        "Physical examination characterizes the size, texture, nodularity, and extension of the goiter.",
        "Thyroid function tests, including TSH, free T4, and free T3, assess functional status.",
        "Thyroid peroxidase and thyroglobulin antibodies identify autoimmune disease.",
        "Ultrasound evaluates nodularity and guides fine-needle aspiration of suspicious nodules.",
        "CT or MRI is used for large or substernal goiters, and cytology classifies nodules by Bethesda criteria.",
    ],
    [
        "Treatment depends on functional status, size, symptoms, and risk of malignancy.",
        "Toxic goiters are treated with antithyroid drugs, radioactive iodine, or surgery.",
        "Levothyroxine is used when hypothyroidism coexists and may slow growth in iodine-deficient goiters.",
        "Iodine supplementation corrects deficiency-related goiter, though existing goiters may regress incompletely.",
        "Surgery is indicated for compressive symptoms, suspected malignancy, and large substernal extension.",
    ],
    [
        "Adequate iodine intake, through iodized salt or dietary sources, prevents deficiency-related goiter.",
        "There is no effective prevention for autoimmune and sporadic goiters.",
        "Screening of high-risk populations in iodine-deficient regions reduces endemic goiter.",
    ],
    [
        "Rapid goiter growth, new hoarseness, dysphagia, stridor, or a firm fixed mass requires prompt evaluation.",
        "Symptoms of hyperthyroidism or hypothyroidism, or new compressive symptoms, warrant assessment.",
    ],
    [
        "Hypothyroidism",
        "Hyperthyroidism",
        "Thyroid nodules",
        "Thyroid cancer",
        "Hashimoto thyroiditis",
        "Graves disease",
    ],
    [
        "MedlinePlus. Goiter. U.S. National Library of Medicine. Available at: https://medlineplus.gov/goiter.html",
        "Bahn RS, et al. Hyperthyroidism and other causes of thyrotoxicosis: Management guidelines. \\textit{Endocrine Pract}. 2011.",
        "Haugen BR, et al. 2015 American Thyroid Association management guidelines for adult patients with thyroid nodules and differentiated thyroid cancer. \\textit{Thyroid}. 2016.",
    ],
)


c(
    "Restless Legs Syndrome",
    "Restless legs syndrome, also known as Willis-Ekbom disease, is a sensorimotor disorder characterized by an irresistible urge to move the legs, typically accompanied by unpleasant sensations that occur or worsen at rest and are relieved by movement. It is one of the most common neurologic movement disorders, affecting up to 5 to 10\\% of adults, and is frequently associated with significant sleep disruption and impaired quality of life.",
    [
        "An urge to move the legs, usually accompanied by uncomfortable sensations described as creeping, crawling, pulling, or aching.",
        "Symptoms occur or worsen at rest, particularly in the evening or at night.",
        "Movement, such as walking or stretching, provides partial or complete relief.",
        "Symptoms follow a circadian pattern, worsening in the evening and night.",
        "Sleep disruption, daytime fatigue, and impaired concentration are common consequences.",
    ],
    [
        "Primary restless legs syndrome has a strong genetic component and a family history is common.",
        "Iron deficiency, even without anemia, is an important treatable cause.",
        "Pregnancy, especially in the third trimester, is frequently associated.",
        "Chronic kidney disease and end-stage renal disease are associated with a high prevalence.",
        "Peripheral neuropathy, Parkinson disease, and medications including antidepressants and antihistamines may exacerbate symptoms.",
    ],
    [
        "Diagnosis is clinical and requires the urge to move with dysesthesia, worsening at rest, relief by movement, and evening worsening.",
        "A thorough medication review excludes aggravating drugs.",
        "Laboratory evaluation includes ferritin, complete blood count, and assessment of renal function.",
        "Polysomnography or suggested immobilization testing may confirm periodic limb movements of sleep when indicated.",
        "Symptoms must not be solely explained by cramps, positional discomfort, or other conditions.",
    ],
    [
        "Nonpharmacologic measures, including moderate exercise, avoiding caffeine and alcohol, and mental alerting activities, are first-line.",
        "Treatment of iron deficiency with oral or intravenous iron, guided by ferritin levels, is essential.",
        "Dopamine agonists such as pramipexole and ropinirole are effective but carry a risk of augmentation.",
        "Alpha-2-delta ligands, including gabapentin and pregabalin, are increasingly preferred because of a lower augmentation risk.",
        "Opioids and anticonvulsants are reserved for severe refractory cases under specialist care.",
    ],
    [
        "Correction of iron deficiency, avoidance of aggravating medications, and moderation of caffeine and alcohol may prevent or reduce symptoms.",
        "There is no known prevention for primary restless legs syndrome.",
    ],
    [
        "Symptoms that interfere with sleep or daily function warrant evaluation and treatment.",
        "Worsening symptoms, new medication-related onset, or restless legs during pregnancy should be discussed with a clinician.",
    ],
    [
        "Insomnia",
        "Periodic limb movement disorder",
        "Peripheral neuropathy",
        "Iron deficiency anemia",
        "Parkinson's disease",
        "Dystonia",
    ],
    [
        "MedlinePlus. Restless Legs Syndrome. U.S. National Library of Medicine. Available at: https://medlineplus.gov/restlesslegssyndrome.html",
        "Allen RP, et al. Restless legs syndrome/Willis-Ekbom disease diagnostic criteria. \\textit{Sleep Med}. 2014.",
        "Silber MH, et al. The management of restless legs syndrome. \\textit{Mayo Clin Proc}. 2021.",
    ],
)


c(
    "Measles",
    "Measles is a highly contagious viral illness caused by the measles virus, a paramyxovirus, characterized by fever, cough, coryza, conjunctivitis, and a maculopapular rash. It is one of the most infectious diseases known, with an attack rate exceeding 90\\% in susceptible contacts. Despite the availability of a highly effective vaccine, measles outbreaks continue to occur in communities with low vaccination coverage, and severe complications including pneumonia and encephalitis remain significant causes of childhood mortality.",
    [
        "Prodromal fever, cough, coryza, and conjunctivitis (the three Cs) occur two to four days before the rash.",
        "Koplik spots, small white lesions on the buccal mucosa, are pathognomonic.",
        "A maculopapular rash begins at the hairline and spreads downward, lasting about a week.",
        "Complications include otitis media, pneumonia, diarrhea, and neurologic disease.",
        "Subacute sclerosing panencephalitis is a rare, fatal late complication years after infection.",
    ],
    [
        "Measles is transmitted by respiratory droplets and aerosolized virus, with a high secondary attack rate.",
        "The virus is infectious from four days before to four days after rash onset.",
        "Susceptibility is universal in unvaccinated individuals, with severe disease more common in infants, pregnant women, and immunocompromised patients.",
        "Vitamin A deficiency increases the risk of severe disease and mortality.",
    ],
    [
        "Diagnosis is clinical in typical cases and confirmed by measles IgM serology or measles RNA by polymerase chain reaction.",
        "Nucleic acid testing of throat swabs, nasal swabs, or urine is used for confirmation and outbreak investigation.",
        "Reporting of suspected cases to public health authorities is mandatory.",
    ],
    [
        "Treatment is supportive, including hydration, antipyretics, and respiratory support when needed.",
        "Vitamin A supplementation is recommended for children with measles, particularly those with deficiency or severe disease.",
        "Antibiotics are used for secondary bacterial complications such as pneumonia and otitis media.",
        "Ribavirin is used experimentally for severe disease in immunocompromised patients.",
    ],
    [
        "Measles-mumps-rubella (MMR) vaccine, given in two doses, is highly effective and the cornerstone of prevention.",
        "Routine childhood vaccination schedules should be followed, and catch-up vaccination provided to adolescents and adults.",
        "Post-exposure prophylaxis with MMR vaccine or immune globulin is given to susceptible contacts within 72 hours.",
        "Exclusion of infected individuals and isolation precautions control transmission in healthcare and community settings.",
    ],
    [
        "Fever with rash in a person who may have been exposed, particularly in a vaccinated community setting, warrants isolation and evaluation.",
        "Respiratory distress, altered consciousness, or severe dehydration require urgent care.",
    ],
    [
        "Rubella",
        "Mumps",
        "Chickenpox",
        "Roseola",
        "Fifth disease",
        "Kawasaki disease",
    ],
    [
        "MedlinePlus. Measles. U.S. National Library of Medicine. Available at: https://medlineplus.gov/measles.html",
        "Moss WJ. Measles. \\textit{Lancet}. 2017.",
        "Centers for Disease Control and Prevention. Measles (rubeola) clinical overview. 2023.",
    ],
)


c(
    "Mumps",
    "Mumps is an acute viral illness caused by the mumps virus, a paramyxovirus, characterized by swelling of the parotid and other salivary glands. Before vaccination, it was a common childhood infection, and although vaccine coverage has dramatically reduced incidence, outbreaks continue, particularly among young adults in close-contact settings. Most infections are self-limited, but complications including orchitis, meningitis, and sensorineural deafness can occur.",
    [
        "Prodromal fever, headache, malaise, and anorexia precede parotid swelling.",
        "Unilateral or bilateral parotitis causing pain and swelling, often worsened by chewing or acidic foods, is the hallmark.",
        "Submaxillary and sublingual gland involvement and facial edema may occur.",
        "Complications include orchitis in postpubertal males, oophoritis, meningitis, pancreatitis, and hearing loss.",
        "Infection may be asymptomatic or cause only nonspecific respiratory symptoms.",
    ],
    [
        "Mumps is transmitted by respiratory droplets and direct contact with infected saliva.",
        "It is highly contagious and spreads through coughing, sneezing, and shared utensils.",
        "Transmission occurs from a few days before to several days after parotid swelling.",
        "The disease is most common in unvaccinated children and in close-contact settings such as colleges and military barracks.",
    ],
    [
        "Diagnosis is usually clinical based on characteristic parotid swelling.",
        "Mumps IgM antibody and mumps virus RNA by reverse transcriptase polymerase chain reaction confirm infection.",
        "Detection is most reliable on specimens collected within the first few days of illness.",
        "Reporting to public health authorities is required.",
    ],
    [
        "Treatment is supportive, with hydration, soft diet, antipyretics, and analgesics.",
        "Orchitis is managed with rest, scrotal support, and analgesia.",
        "Meningitis is usually self-limited; hospitalization is reserved for complications.",
        "There is no specific antiviral therapy.",
    ],
    [
        "Two doses of the MMR vaccine provide excellent protection and are the primary preventive measure.",
        "Routine childhood immunization and catch-up vaccination for unvaccinated adolescents and adults are recommended.",
        "Isolation of infected individuals for five days after parotid swelling reduces transmission.",
    ],
    [
        "Swelling of the jaw, painful testicular swelling, fever with headache and neck stiffness, or hearing loss warrants evaluation.",
        "Susceptible individuals in outbreak settings should seek vaccination.",
    ],
    [
        "Measles",
        "Rubella",
        "Tonsillitis",
        "Salivary gland stones",
        "Viral meningitis",
        "Parotitis",
    ],
    [
        "MedlinePlus. Mumps. U.S. National Library of Medicine. Available at: https://medlineplus.gov/mumps.html",
        "Rubin S, et al. Recent mumps outbreaks in vaccinated populations: Time to reevaluate the clinical usefulness of the mumps component of the MMR vaccine. \\textit{Pediatrics}. 2012.",
        "Centers for Disease Control and Prevention. Mumps clinical overview. 2023.",
    ],
)


c(
    "Rubella",
    "Rubella, also known as German measles, is a mild, generally self-limited viral infection caused by the rubella virus. Its public health importance stems almost entirely from its teratogenic potential: maternal infection during the first trimester can cause congenital rubella syndrome, characterized by deafness, cataracts, cardiac defects, and other malformations. Widespread vaccination has eliminated rubella in many countries, but the disease persists where coverage is incomplete.",
    [
        "A low-grade fever, lymphadenopathy, particularly of the suboccipital and postauricular nodes, and a fine maculopapular rash beginning on the face and spreading downward.",
        "Arthralgia and arthritis, especially in adult women, are common.",
        "Prodromal symptoms are often mild or absent in children.",
        "Congenital rubella syndrome in infants causes sensorineural deafness, cataracts, congenital heart disease, and developmental delay.",
    ],
    [
        "Rubella is transmitted by respiratory droplets from infected individuals.",
        "The virus is shed from about one week before to one to two weeks after the rash.",
        "Susceptible pregnant women are at highest risk, with fetal infection most severe before 16 weeks of gestation.",
        "Outbreaks occur in under-vaccinated populations.",
    ],
    [
        "Diagnosis is confirmed by rubella-specific IgM antibodies or a four-fold rise in IgG between acute and convalescent sera.",
        "Viral RNA detection by reverse transcriptase polymerase chain reaction confirms infection and is used in congenital cases.",
        "Suspected rubella, especially in pregnancy, requires urgent laboratory confirmation and reporting.",
    ],
    [
        "Treatment is supportive, with antipyretics and analgesics; the illness resolves spontaneously in one to three weeks.",
        "Congenital rubella syndrome requires multidisciplinary care, including audiology, ophthalmology, cardiology, and developmental services.",
        "No specific antiviral therapy exists.",
    ],
    [
        "MMR vaccination, two doses, is highly effective and the principal preventive measure.",
        "All women of childbearing age should be immune; vaccination before pregnancy is recommended.",
        "Infected individuals should isolate until seven days after rash onset.",
        "Screening for immunity in pregnancy and during antenatal care identifies susceptible women.",
    ],
    [
        "Rash with fever in a pregnant woman or in someone exposed to a pregnant woman warrants urgent evaluation.",
        "Congenital anomalies or hearing impairment in an infant should prompt consideration of congenital rubella syndrome.",
    ],
    [
        "Measles",
        "Mumps",
        "Fifth disease",
        "Roseola",
        "Scarlet fever",
        "Dengue",
    ],
    [
        "MedlinePlus. Rubella. U.S. National Library of Medicine. Available at: https://medlineplus.gov/rubella.html",
        "Lambert N, et al. Rubella. \\textit{Lancet}. 2015.",
        "Centers for Disease Control and Prevention. Rubella clinical overview. 2023.",
    ],
)


c(
    "Pertussis",
    "Pertussis, or whooping cough, is a highly contagious respiratory infection caused by Bordetella pertussis. It is characterized by paroxysmal coughing that can persist for weeks to months and is most dangerous in young infants, in whom it causes apnea, pneumonia, and significant mortality. Despite universal childhood vaccination, pertussis remains endemic and periodically epidemic, with waning immunity contributing to disease in adolescents and adults.",
    [
        "The catarrhal stage resembles a common cold, with coryza, mild cough, and low-grade fever for one to two weeks.",
        "The paroxysmal stage is marked by severe paroxysms of cough followed by an inspiratory whoop, post-tussive vomiting, and cyanosis.",
        "Prolonged cough lasting weeks to months characterizes the convalescent stage.",
        "Infants may present with apnea or cyanosis rather than a classic whoop.",
        "Adolescents and vaccinated adults often have an atypical, prolonged cough without whooping.",
    ],
    [
        "Bordetella pertussis is transmitted by respiratory droplets and is highly contagious.",
        "Transmission occurs during the catarrhal stage, before the cough becomes characteristic.",
        "Immunity wanes after vaccination or natural infection, allowing reinfection in older individuals.",
        "Unvaccinated and partially vaccinated infants are at highest risk of severe disease.",
    ],
    [
        "Clinical suspicion is confirmed by nasopharyngeal polymerase chain reaction, which is most sensitive in the first three weeks.",
        "Culture, though less sensitive, provides isolate confirmation and antimicrobial susceptibility.",
        "Serologic testing for pertussis toxin antibodies is useful later in the illness.",
        "Lymphocytosis on complete blood count supports the diagnosis in infants.",
    ],
    [
        "Macrolide antibiotics, including azithromycin, clarithromycin, and erythromycin, are effective in the catarrhal and early paroxysmal stages.",
        "Trimethoprim-sulfamethoxazole is an alternative for patients with macrolide intolerance.",
        "Antibiotic prophylaxis is given to close contacts, including household members and pregnant women.",
        "Supportive care includes hydration, suctioning, and hospital admission for infants with apnea or cyanosis.",
        "Cough is often refractory to antitussives and may persist after infection clears.",
    ],
    [
        "The DTaP vaccine series for infants and children, with a Tdap booster at adolescence, is the cornerstone of prevention.",
        "Tdap vaccination is recommended during each pregnancy to protect the newborn through transplacental antibody transfer.",
        "Prompt treatment of cases and post-exposure prophylaxis of contacts reduce spread.",
        "Cocooning, vaccinating close contacts of newborns, provides additional protection.",
    ],
    [
        "Prolonged or paroxysmal cough, cough with whoop or post-tussive vomiting, or apnea in an infant warrants evaluation and testing.",
        "Infants younger than three months with suspected pertussis, or any patient with cyanosis or respiratory distress, require urgent care.",
    ],
    [
        "Common cold",
        "Bronchitis",
        "Croup",
        "Tuberculosis",
        "Viral pneumonia",
        "Cystic fibrosis",
    ],
    [
        "MedlinePlus. Pertussis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/pertussis.html",
        "Kilgore PE, et al. Pertussis: Microbiology, disease, treatment, and prevention. \\textit{Clin Microbiol Rev}. 2016.",
        "Liang JL, et al. Prevention of pertussis, tetanus, and diphtheria with vaccines: ACIP recommendations. \\textit{MMWR}. 2018.",
    ],
)


c(
    "Tetanus",
    "Tetanus is a life-threatening infection caused by the neurotoxin of Clostridium tetani, an anaerobic spore-forming bacterium found in soil and the gastrointestinal tract of animals. The toxin blocks inhibitory neurotransmitter release, causing generalized muscle spasm and rigidity. Tetanus is preventable by vaccination, and disease in industrialized countries occurs almost exclusively in unvaccinated or under-vaccinated individuals.",
    [
        "Trismus (lockjaw), rigidity, and spasms of the masseter and facial muscles occur first.",
        "Generalized muscle rigidity and painful spasms progress, and risus sardonicus, the sustained grin, develops.",
        "Opisthotonos, arching of the back, and respiratory muscle spasm causing airway compromise are life-threatening.",
        "Autonomic instability with hypertension, tachycardia, and arrhythmia complicates severe disease.",
        "Fever, sweating, and difficulty swallowing may be present.",
    ],
    [
        "Clostridium tetani spores enter through wounds, including puncture wounds, burns, and contaminated injuries.",
        "Spores germinate in anaerobic conditions and release tetanospasmin toxin.",
        "The toxin travels along motor nerves and blocks release of inhibitory neurotransmitters at the spinal cord and brainstem.",
        "Risk is increased by deep, contaminated wounds, devitalized tissue, and lack of prior immunization.",
        "Neonatal tetanus follows contamination of the umbilical stump in unvaccinated mothers.",
    ],
    [
        "Diagnosis is clinical; there are no confirmatory laboratory tests of practical use.",
        "Wound cultures are rarely helpful but may support the diagnosis.",
        "Assessment of immunization status is essential for management.",
        "Differential diagnoses include strychnine poisoning, hypocalcemia, and dystonic reactions.",
    ],
    [
        "Human tetanus immune globulin neutralizes circulating toxin and is given immediately.",
        "The wound is cleaned and debrided, and antibiotics, most commonly metronidazole or penicillin, are administered.",
        "Active immunization with tetanus toxoid is given concurrently, at a different site, to establish immunity.",
        "Severe disease requires intensive care with sedation, neuromuscular blockade, and mechanical ventilation.",
        "Benzodiazepines, magnesium sulfate, and management of autonomic instability are used in supportive care.",
    ],
    [
        "Primary vaccination with DTaP in childhood and Tdap or Td boosters every 10 years provide near-complete protection.",
        "Wound prophylaxis, including tetanus toxoid and tetanus immune globulin, is guided by wound type and immunization history.",
        "Vaccination during pregnancy prevents neonatal tetanus.",
        "Prompt and thorough wound care reduces the risk of infection.",
    ],
    [
        "Muscle spasms, jaw stiffness, or rigidity after a wound, particularly a puncture or contaminated wound, requires urgent medical care.",
        "Any wound in an unvaccinated or under-vaccinated person warrants assessment for prophylaxis.",
    ],
    [
        "Botulism",
        "Diphtheria",
        "Meningitis",
        "Dystonia",
        "Strychnine poisoning",
        "Seizure disorders",
    ],
    [
        "MedlinePlus. Tetanus. U.S. National Library of Medicine. Available at: https://medlineplus.gov/tetanus.html",
        "Thwaites CL, Loan HT. Eradication of tetanus. \\textit{Br Med Bull}. 2015.",
        "Liang JL, et al. Prevention of pertussis, tetanus, and diphtheria with vaccines: ACIP recommendations. \\textit{MMWR}. 2018.",
    ],
)


c(
    "Polio",
    "Polio, or poliomyelitis, is a highly infectious viral disease caused by the poliovirus, which can cause acute flaccid paralysis and, in severe cases, death from respiratory failure. Wild poliovirus transmission has been eliminated from most of the world through vaccination, but the disease remains endemic in a few countries and continues to threaten communities with low immunization coverage. Post-polio syndrome causes new muscle weakness years after recovery from acute infection.",
    [
        "Most infections are asymptomatic or cause a mild, self-limited illness with fever, malaise, sore throat, and headache.",
        "Nonparalytic poliomyelitis causes aseptic meningitis with neck stiffness and back pain.",
        "Paralytic polio causes asymmetric acute flaccid paralysis, most often of the lower limbs, with preserved sensation.",
        "Bulbar involvement affects cranial nerves, causing dysphagia, dysphonia, and respiratory failure.",
        "Post-polio syndrome causes new weakness, fatigue, and pain decades after the acute illness.",
    ],
    [
        "Poliovirus is transmitted by the fecal-oral route and, less commonly, through contaminated food and water.",
        "The virus replicates in the pharynx and gut and spreads to the central nervous system in a small proportion of infected persons.",
        "Risk of paralysis increases with age, pregnancy, and immunosuppression.",
        "Inadequate sanitation and low vaccination coverage perpetuate transmission.",
    ],
    [
        "Diagnosis is suggested by acute flaccid paralysis without sensory loss in a febrile illness.",
        "Stool and throat swab specimens are tested for poliovirus by culture and polymerase chain reaction.",
        "Cerebrospinal fluid shows lymphocytic pleocytosis.",
        "Acute flaccid paralysis is a notifiable condition and triggers immediate public health investigation.",
    ],
    [
        "There is no cure; treatment is supportive and rehabilitative.",
        "Paralyzed patients require orthopedic, physiotherapy, and respiratory support as needed.",
        "Bulbar and respiratory paralysis may require mechanical ventilation.",
        "Post-polio syndrome is managed with pacing, energy conservation, and symptomatic treatment.",
    ],
    [
        "Inactivated polio vaccine (IPV) provides safe and effective protection and is the standard of care in countries that have eliminated wild virus.",
        "Oral polio vaccine (OPV) is used in eradication campaigns because of its ease of administration and intestinal immunity.",
        "Completion of the childhood vaccination series and boosters for at-risk travelers are recommended.",
        "Surveillance of acute flaccid paralysis and high vaccination coverage are essential for global eradication.",
    ],
    [
        "Sudden weakness or paralysis, particularly in a child, warrants urgent medical evaluation and notification of public health authorities.",
        "Travelers to endemic areas should confirm vaccination status before departure.",
    ],
    [
        "Acute flaccid myelitis",
        "Guillain-Barr\\'e syndrome",
        "Botulism",
        "Meningitis",
        "Transverse myelitis",
        "Tick paralysis",
    ],
    [
        "MedlinePlus. Polio. U.S. National Library of Medicine. Available at: https://medlineplus.gov/polio.html",
        "World Health Organization. Poliomyelitis. 2024.",
        "Centers for Disease Control and Prevention. Poliomyelitis: Epidemiology and prevention of vaccine-preventable diseases. 2023.",
    ],
)


c(
    "Hernia",
    "A hernia is the protrusion of an organ or tissue through a defect in the wall of the cavity that normally contains it. Inguinal, femoral, umbilical, incisional, and hiatal hernias are the most common types. Hernias are extremely common, with inguinal hernias alone affecting an estimated 25\\% of men over their lifetime. Most hernias are asymptomatic or cause only mild discomfort, but incarceration and strangulation are serious complications requiring urgent surgery.",
    [
        "A bulge or swelling that appears with straining, coughing, or standing and may reduce when lying down.",
        "Dull aching or a sense of heaviness at the site, often worse with exertion.",
        "Inguinal or femoral hernias cause a groin bulge; umbilical hernias cause a periumbilical bulge.",
        "Hiatal hernias cause heartburn, regurgitation, chest discomfort, and dysphagia.",
        "An incarcerated hernia is irreducible; a strangulated hernia causes severe pain, nausea, vomiting, and signs of bowel obstruction.",
    ],
    [
        "Hernias result from a combination of increased intra-abdominal pressure and weakness of the abdominal wall.",
        "Contributing factors include heavy lifting, chronic cough, constipation, straining, obesity, and pregnancy.",
        "Inguinal hernias are more common in men and are frequently congenital.",
        "Incisional hernias follow prior abdominal surgery, and hiatal hernias are associated with age and obesity.",
        "Connective tissue disorders and a family history increase susceptibility.",
    ],
    [
        "Diagnosis is primarily clinical, with palpation of the bulge and assessment of cough impulse.",
        "Ultrasound is useful for subtle or obscure hernias, particularly femoral hernias in women.",
        "CT or MRI clarifies the anatomy in complex, recurrent, or incarcerated hernias.",
        "Hiatal hernias are diagnosed by endoscopy, barium swallow, or high-resolution manometry.",
    ],
    [
        "Asymptomatic hernias may be managed with watchful waiting, with repair offered if symptoms develop.",
        "Surgical repair, open or laparoscopic, is the definitive treatment; mesh repairs reduce recurrence.",
        "Emergency surgery is required for incarcerated or strangulated hernias.",
        "Hiatal hernias are managed with proton pump inhibitors, lifestyle measures, and, if refractory, surgical fundoplication.",
        "Trusses and supports provide temporary symptom relief but do not cure hernias.",
    ],
    [
        "Avoidance of heavy lifting and straining, prevention of constipation, and management of chronic cough reduce risk.",
        "Maintaining a healthy weight and appropriate technique during lifting lower intra-abdominal pressure.",
        "There is no proven strategy for preventing congenital and incisional hernias.",
    ],
    [
        "Severe or worsening pain, a tender irreducible bulge, nausea, vomiting, or signs of bowel obstruction require emergency evaluation.",
        "New or enlarging bulges, particularly with pain, warrant assessment.",
    ],
    [
        "Appendicitis",
        "Testicular cancer",
        "Hydrocele",
        "Varicocele",
        "Gastroesophageal reflux disease",
        "Diverticular disease",
    ],
    [
        "MedlinePlus. Hernia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hernia.html",
        "Simons MP, et al. International guidelines for groin hernia management. \\textit{Hernia}. 2018.",
        "Lockhart K, et al. Mesh versus non-mesh for inguinal hernia repair. \\textit{Cochrane Database Syst Rev}. 2018.",
    ],
)


c(
    "Strep Throat",
    "Strep throat is an acute bacterial pharyngitis caused by group A Streptococcus (Streptococcus pyogenes). It primarily affects children and adolescents and is characterized by sudden-onset sore throat, fever, and cervical lymphadenopathy. Beyond symptomatic relief, treatment matters because of the risk of suppurative complications and the immune-mediated sequelae of rheumatic fever and poststreptococcal glomerulonephritis.",
    [
        "Sudden-onset sore throat and odynophagia with fever.",
        "Tonsillar exudate, swollen and tender anterior cervical lymph nodes, and palatal petechiae are characteristic.",
        "Headache, nausea, vomiting, and abdominal pain may occur, particularly in children.",
        "Absence of cough, coryza, and other viral features supports a bacterial cause.",
        "Complications include peritonsillar abscess, scarlet fever, rheumatic fever, and poststreptococcal glomerulonephritis.",
    ],
    [
        "Group A Streptococcus is transmitted by respiratory droplets and direct contact.",
        "Crowded settings such as schools and households facilitate spread.",
        "The bacterium adheres to pharyngeal epithelium and triggers an inflammatory response.",
        "Rheumatic fever follows untreated infection through molecular mimicry between streptococcal and host antigens.",
    ],
    [
        "Clinical scoring systems, such as the Centor criteria, estimate the probability of group A Streptococcus.",
        "Rapid antigen detection testing provides point-of-care diagnosis with high specificity.",
        "Throat culture is the reference standard and confirms negative rapid tests in high-risk situations.",
        "Testing is not recommended for routine sore throats in adults without clinical features of streptococcal infection.",
    ],
    [
        "Antibiotics, including penicillin or amoxicillin for 10 days, are the mainstay of treatment.",
        "Azithromycin or cephalosporins are alternatives for penicillin-allergic patients.",
        "Analgesics, including acetaminophen and ibuprofen, control pain and fever.",
        "Prompt treatment reduces symptom duration, suppurative complications, transmission, and the risk of rheumatic fever.",
    ],
    [
        "Hand hygiene and avoidance of sharing utensils and cups reduce transmission.",
        "Prompt treatment of index cases limits household spread.",
        "There is no vaccine against group A Streptococcus.",
    ],
    [
        "Sore throat with fever lasting more than 48 hours, severe pain, or difficulty swallowing or breathing warrants evaluation.",
        "Asymmetric tonsillar swelling with drooling or trismus suggests peritonsillar abscess and requires urgent care.",
    ],
    [
        "Tonsillitis",
        "Mononucleosis",
        "Common cold",
        "Influenza",
        "Scarlet fever",
        "Rheumatic fever",
    ],
    [
        "MedlinePlus. Strep Throat. U.S. National Library of Medicine. Available at: https://medlineplus.gov/strepthroat.html",
        "Shulman ST, et al. Clinical practice guideline for the diagnosis and management of group A streptococcal pharyngitis. \\textit{Clin Infect Dis}. 2012.",
        "Spinks A, et al. Antibiotics for sore throat. \\textit{Cochrane Database Syst Rev}. 2021.",
    ],
)


c(
    "Menopause",
    "Menopause is the permanent cessation of menstrual cycles, defined retrospectively after 12 months of amenorrhea, resulting from the age-related depletion of ovarian follicles and declining estrogen production. The menopausal transition, perimenopause, typically begins in the late 40s and is accompanied by vasomotor symptoms, sleep disturbance, and genitourinary changes. Menopause is a natural life stage, but its symptoms and long-term health consequences merit management.",
    [
        "Vasomotor symptoms, including hot flashes and night sweats, are the hallmark and occur in up to 80\\% of women.",
        "Menstrual irregularity, including changes in cycle length and flow, characterizes the transition.",
        "Sleep disturbance, mood changes, irritability, and impaired concentration are common.",
        "Genitourinary symptoms include vaginal dryness, dyspareunia, and urinary frequency or urgency.",
        "Long-term changes include bone loss, increased cardiovascular risk, and changes in skin and hair.",
    ],
    [
        "Menopause results from the natural depletion of ovarian follicles with age.",
        "It can also be induced by bilateral oophorectomy, chemotherapy, radiation, or ovarian insufficiency.",
        "Smoking and certain medical conditions are associated with earlier menopause.",
        "Symptoms reflect declining estrogen and progesterone, and fluctuating gonadotropins.",
    ],
    [
        "Diagnosis is clinical in women over 45 with typical symptoms and amenorrhea; no laboratory testing is required in typical cases.",
        "Follicle-stimulating hormone levels may be used in atypical or premature cases, but are not needed routinely.",
        "Evaluation should exclude pregnancy, thyroid disease, and other causes of amenorrhea or bleeding.",
        "Assessment of cardiovascular risk, bone health, and cervical and breast screening is part of comprehensive care.",
    ],
    [
        "Hormone therapy with estrogen, with or without progestin, is the most effective treatment for vasomotor symptoms and genitourinary syndrome.",
        "The lowest effective dose for the shortest duration is used, with individualized risk-benefit assessment.",
        "Nonhormonal options for vasomotor symptoms include selective serotonin reuptake inhibitors and gabapentin.",
        "Vaginal estrogen and lubricants treat genitourinary symptoms.",
        "Lifestyle measures, including layered clothing, cooling strategies, exercise, and stress reduction, help manage symptoms.",
        "Calcium, vitamin D, weight-bearing exercise, and fracture-risk screening address bone health.",
    ],
    [
        "A healthy lifestyle with balanced nutrition, regular exercise, and avoidance of smoking and excess alcohol reduces long-term risk.",
        "Adequate calcium and vitamin D intake supports bone health.",
        "Cardiovascular risk factors, including blood pressure and lipids, should be monitored and managed.",
    ],
    [
        "Vaginal bleeding after menopause requires gynecologic evaluation.",
        "Severe or distressing vasomotor symptoms, depressive symptoms, or new cardiovascular symptoms warrant assessment and discussion of treatment options.",
    ],
    [
        "Premenstrual syndrome",
        "Premature ovarian insufficiency",
        "Hypothyroidism",
        "Depression",
        "Osteoporosis",
        "Vulvovaginal atrophy",
    ],
    [
        "MedlinePlus. Menopause. U.S. National Library of Medicine. Available at: https://medlineplus.gov/menopause.html",
        "The 2022 hormone therapy position statement of The North American Menopause Society. \\textit{Menopause}. 2022.",
        "National Institute for Health and Care Excellence. Menopause: Diagnosis and management. NICE guideline. 2019.",
    ],
)


c(
    "Scoliosis",
    "Scoliosis is a three-dimensional deformity of the spine characterized by a lateral curvature of more than 10 degrees, often accompanied by vertebral rotation. Idiopathic scoliosis is the most common form and arises in otherwise healthy children and adolescents, while congenital, neuromuscular, and degenerative forms occur in specific populations. Most scoliosis is mild and requires observation, but progressive curves can cause deformity, pain, and, rarely, cardiopulmonary compromise.",
    [
        "An asymmetry of the shoulders, waist, or hips is often the first sign noted by parents or screening.",
        "One shoulder blade may be more prominent, and one hip higher than the other.",
        "Trunk shift and a rib prominence on forward bending indicate rotational deformity.",
        "Back pain is uncommon in adolescent idiopathic scoliosis but more frequent in adult and degenerative curves.",
        "Large curves may cause fatigue, respiratory limitation, and, rarely, cardiopulmonary compromise.",
    ],
    [
        "The cause of idiopathic scoliosis is unknown, with genetic and hormonal factors implicated.",
        "A family history of scoliosis is common.",
        "Neuromuscular conditions, including cerebral palsy, muscular dystrophy, and spinal cord disorders, cause scoliosis.",
        "Congenital vertebral anomalies cause early-onset curves.",
        "Age-related disc and facet degeneration causes de novo scoliosis in adults.",
    ],
    [
        "The Adams forward bend test detects rib and lumbar prominences and is used in school screening.",
        "Standing posteroanterior radiographs measure the Cobb angle, which defines severity and guides management.",
        "Skeletal maturity is assessed by the Risser grade and chronologic age.",
        "MRI is indicated for atypical features, including rapid progression, pain, or neurologic findings.",
        "Referral to a specialist is appropriate for curves exceeding 20 degrees or those with concerning features.",
    ],
    [
        "Observation with periodic examination and radiographs is appropriate for small curves in skeletally immature patients.",
        "Bracing is effective in preventing progression of curves of 25 to 45 degrees in growing children.",
        "Physiotherapy and scoliosis-specific exercise programs may reduce progression and improve posture.",
        "Surgery, typically posterior spinal fusion with instrumentation, is reserved for large or progressive curves.",
        "Adult scoliosis is managed with pain control, physiotherapy, and surgery for refractory pain or progression.",
    ],
    [
        "There is no known way to prevent idiopathic scoliosis.",
        "Early detection through screening permits timely bracing and reduces the need for surgery.",
        "Optimizing bone health in older adults may limit progression of degenerative scoliosis.",
    ],
    [
        "A new spinal curvature, asymmetry, or back pain in a child or adolescent warrants evaluation.",
        "Rapid curve progression, neurologic symptoms, or respiratory symptoms require prompt specialist assessment.",
    ],
    [
        "Kyphosis",
        "Back pain",
        "Spinal stenosis",
        "Cerebral palsy",
        "Muscular dystrophy",
        "Osteoporosis",
    ],
    [
        "MedlinePlus. Scoliosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/scoliosis.html",
        "Weinstein SL, et al. Effects of bracing in adolescents with idiopathic scoliosis. \\textit{N Engl J Med}. 2013.",
        "Negrini S, et al. 2016 SOSORT guidelines: Orthopaedic and rehabilitation treatment of idiopathic scoliosis during growth. \\textit{Scoliosis Spinal Disord}. 2018.",
    ],
)


c(
    "Panic Disorder",
    "Panic disorder is an anxiety disorder characterized by recurrent, unexpected panic attacks and persistent worry about their recurrence or their consequences. Panic attacks are abrupt surges of intense fear or discomfort accompanied by physical symptoms, and panic disorder is distinguished from occasional attacks by the associated behavioral change, including avoidance. It affects about 2 to 3\\% of adults and is frequently comorbid with agoraphobia, depression, and substance use disorders.",
    [
        "Recurrent unexpected panic attacks with palpitations, sweating, trembling, dyspnea, chest pain, nausea, and dizziness.",
        "Feelings of impending doom, depersonalization, or derealization during attacks.",
        "Persistent concern about additional attacks or their implications, such as loss of control or cardiac events.",
        "Behavioral avoidance of situations where panic might occur, potentially progressing to agoraphobia.",
        "Attacks reach peak intensity within minutes and resolve, usually within 20 to 30 minutes.",
    ],
    [
        "Genetic and temperamental factors, including anxiety sensitivity and neuroticism, predispose to panic disorder.",
        "Stressful life events, childhood adversity, and recent losses frequently precipitate the first attacks.",
        "Misinterpretation of bodily sensations as catastrophic fuels the attack and its recurrence.",
        "Comorbid medical conditions, including hyperthyroidism, cardiac disease, and stimulant use, can mimic or trigger panic.",
    ],
    [
        "Diagnosis requires recurrent unexpected panic attacks with persistent concern or maladaptive change in behavior for at least one month.",
        "A thorough medical evaluation excludes cardiac, endocrine, respiratory, and substance-related causes of symptoms.",
        "Screening for agoraphobia, depression, and substance use disorders is essential.",
        "Structured interviews and self-report scales quantify severity.",
    ],
    [
        "Cognitive behavioral therapy, including interoceptive exposure and cognitive restructuring, is a first-line, highly effective treatment.",
        "Selective serotonin reuptake inhibitors and serotonin-norepinephrine reuptake inhibitors are first-line pharmacotherapy.",
        "Benzodiazepines are used short-term or as-needed but carry dependence and tolerance risk.",
        "Breathing retraining, relaxation techniques, and psychoeducation about the physiology of panic reduce distress.",
        "Combined pharmacotherapy and psychotherapy is more effective than either alone for severe cases.",
    ],
    [
        "There is no known way to prevent panic disorder.",
        "Early recognition and treatment of first attacks may prevent progression and avoidant behavior.",
        "Reducing caffeine and stimulant intake and managing stress may reduce attack frequency.",
    ],
    [
        "Chest pain, palpitations, dyspnea, or fainting that could indicate a medical emergency should be evaluated medically before assuming panic.",
        "Persistent panic attacks, significant avoidance, or suicidal thoughts warrant prompt mental health assessment.",
    ],
    [
        "Anxiety disorders",
        "Depression",
        "Agoraphobia",
        "PTSD",
        "Obsessive-compulsive disorder",
        "Hyperthyroidism",
    ],
    [
        "MedlinePlus. Panic Disorder. U.S. National Library of Medicine. Available at: https://medlineplus.gov/panicdisorder.html",
        "Stein MB, Craske MG. Treating anxiety in 2017: Optimizing care. \\textit{JAMA}. 2017.",
        "National Institute for Health and Care Excellence. Generalised anxiety disorder and panic disorder in adults: Management. NICE guideline. 2011.",
    ],
)


c(
    "Obsessive-Compulsive Disorder",
    "Obsessive-compulsive disorder (OCD) is a chronic psychiatric condition characterized by obsessions, which are recurrent and intrusive thoughts, images, or urges, and compulsions, which are repetitive behaviors or mental acts performed to reduce the associated anxiety. It affects approximately 2 to 3\\% of the population and typically begins in adolescence or early adulthood. Although often disabling, OCD is highly treatable with exposure-based psychotherapy and serotonin reuptake inhibitors.",
    [
        "Intrusive, unwanted obsessions, including contamination, harm, symmetry, and unacceptable thoughts themes.",
        "Compulsions such as washing, checking, ordering, counting, and repeating, performed to neutralize obsessions.",
        "Obsessions and compulsions are time-consuming, typically more than one hour daily, and cause marked distress.",
        "Avoidance of triggering situations and reassurance seeking are common.",
        "Functional impairment in work, school, and relationships and comorbid depression and anxiety are frequent.",
    ],
    [
        "The cause involves genetic susceptibility and neurobiologic abnormalities in cortico-striato-thalamo-cortical circuits.",
        "Family history of OCD and tic disorders increases risk.",
        "Streptococcal infection is associated with pediatric acute-onset neuropsychiatric syndrome in some children.",
        "Stress, trauma, and pregnancy may trigger or worsen symptoms.",
    ],
    [
        "Diagnosis is clinical, based on the presence of obsessions and compulsions that are time-consuming and cause distress or impairment.",
        "Standardized instruments such as the Yale-Brown Obsessive Compulsive Scale quantify severity.",
        "Screening for tic disorders, depression, anxiety, and psychosis is essential.",
        "A detailed history distinguishes OCD from normal rituals and obsessive personality traits.",
    ],
    [
        "Cognitive behavioral therapy with exposure and response prevention is the first-line psychological treatment.",
        "Serotonin reuptake inhibitors, including fluoxetine, sertraline, and fluvoxamine, are first-line pharmacotherapy, often at higher doses than used for depression.",
        "Clomipramine, a tricyclic, is effective but less well tolerated.",
        "Combined therapy is superior for moderate to severe illness.",
        "Treatment-resistant OCD may benefit from augmentation with antipsychotics, and from deep brain stimulation or repetitive transcranial magnetic stimulation in severe refractory cases.",
    ],
    [
        "There is no known way to prevent OCD.",
        "Early detection and treatment reduce chronicity and disability.",
        "Parental psychoeducation and treatment of pediatric acute-onset cases may alter course.",
    ],
    [
        "Intrusive thoughts or compulsive behaviors that are distressing, time-consuming, or impairing warrant evaluation.",
        "Suicidal thoughts, severe depression, or dangerous compulsions require urgent mental health assessment.",
    ],
    [
        "Anxiety disorders",
        "Depression",
        "Tic disorders",
        "Body dysmorphic disorder",
        "Hoarding disorder",
        "Panic disorder",
    ],
    [
        "MedlinePlus. Obsessive-Compulsive Disorder. U.S. National Library of Medicine. Available at: https://medlineplus.gov/obsessivecompulsivedisorder.html",
        "Stein DJ, et al. Obsessive-compulsive disorder. \\textit{Nat Rev Dis Primers}. 2019.",
        "National Institute for Health and Care Excellence. Obsessive-compulsive disorder and body dysmorphic disorder: Treatment. NICE guideline. 2005.",
    ],
)


c(
    "Post-Traumatic Stress Disorder",
    "Post-traumatic stress disorder (PTSD) is a psychiatric disorder that may develop after exposure to a traumatic event, including actual or threatened death, serious injury, or sexual violence. It is characterized by intrusive re-experiencing, avoidance, negative alterations in cognition and mood, and hyperarousal persisting for more than one month. PTSD affects a substantial minority of trauma survivors and is associated with significant comorbidity and functional impairment.",
    [
        "Intrusive memories, nightmares, and flashbacks of the traumatic event.",
        "Avoidance of trauma-related thoughts, feelings, places, and people.",
        "Negative cognitions, guilt, shame, anhedonia, and emotional numbing.",
        "Hyperarousal with irritability, anger, hypervigilance, exaggerated startle, and sleep disturbance.",
        "Symptoms persist beyond one month and cause clinically significant distress or impairment.",
    ],
    [
        "Exposure to trauma, including combat, assault, accidents, natural disasters, and childhood abuse, is the essential trigger.",
        "Risk is increased by trauma severity, interpersonal violence, prior trauma, and childhood adversity.",
        "Lack of social support, female sex, and a family or personal history of psychiatric illness increase risk.",
        "Neurobiologic alterations in fear processing, the HPA axis, and the locus coeruleus-norepinephrine system are implicated.",
    ],
    [
        "Diagnosis is clinical, based on the Diagnostic and Statistical Manual criteria requiring exposure to trauma and symptoms in each of four clusters for more than one month.",
        "Standardized screening instruments, including the Primary Care PTSD Screen, identify probable cases.",
        "Clinician-administered scales, such as the Clinician-Administered PTSD Scale, confirm the diagnosis.",
        "Screening for depression, substance use, suicidality, and traumatic brain injury is essential.",
    ],
    [
        "Trauma-focused psychotherapies, including prolonged exposure, cognitive processing therapy, and eye movement desensitization and reprocessing, are first-line treatments.",
        "Selective serotonin reuptake inhibitors, including sertraline and paroxetine, and the SNRI venlafaxine are first-line pharmacotherapy.",
        "Prazosin may reduce trauma-related nightmares.",
        "Treatment of comorbid depression, insomnia, and substance use is essential.",
        "Early psychological interventions after trauma, including psychological first aid, reduce subsequent PTSD.",
    ],
    [
        "Post-trauma support, including immediate psychological first aid, social support, and screening, may reduce incidence.",
        "There is no method to prevent PTSD in all survivors.",
        "Resilience factors, including social connection and coping skills, mitigate risk.",
    ],
    [
        "Persistent re-experiencing, avoidance, or hyperarousal after trauma, or any suicidal thoughts, warrant prompt mental health assessment.",
        "Symptoms causing significant distress or functional impairment should be evaluated and treated.",
    ],
    [
        "Acute stress disorder",
        "Anxiety disorders",
        "Depression",
        "Panic disorder",
        "Substance use disorders",
        "Dissociative disorders",
    ],
    [
        "MedlinePlus. Post-Traumatic Stress Disorder. U.S. National Library of Medicine. Available at: https://medlineplus.gov/posttraumaticstressdisorder.html",
        "American Psychiatric Association. Diagnostic and Statistical Manual of Mental Disorders, 5th edition, Text Revision. 2022.",
        "Shalev A, et al. Post-traumatic stress disorder. \\textit{N Engl J Med}. 2017.",
    ],
)


c(
    "Myocarditis",
    "Myocarditis is an inflammatory disease of the myocardium, most commonly caused by viral infection, that can present with a broad spectrum of severity, from subclinical inflammation to fulminant heart failure and sudden death. It predominantly affects younger patients, and the most important long-term consequence is progression to dilated cardiomyopathy. Diagnosis requires a high index of suspicion, and management combines supportive care with treatment of the underlying cause.",
    [
        "Chest pain, often pleuritic or mimicking myocardial infarction, is common.",
        "Dyspnea, fatigue, and palpitations reflect impaired ventricular function and arrhythmias.",
        "Fever, myalgias, and a preceding viral respiratory or gastrointestinal illness are frequently present.",
        "Advanced disease causes heart failure, with edema, orthopnea, and low cardiac output.",
        "Cardiac arrhythmias, including atrioventricular block and ventricular tachycardia, may be life-threatening.",
    ],
    [
        "Viral infections, including coxsackievirus, adenovirus, parvovirus B19, influenza, and SARS-CoV-2, are the most common causes.",
        "Autoimmune diseases, including systemic lupus erythematosus and sarcoidosis, cause myocarditis.",
        "Cardiotoxic drugs, including certain chemotherapies and immune checkpoint inhibitors, can cause myocarditis.",
        "Giant cell myocarditis and hypersensitivity reactions are rarer causes.",
        "Postpartum and peripartum cardiomyopathy syndromes involve an inflammatory component.",
    ],
    [
        "Electrocardiography shows nonspecific ST-T changes, conduction abnormalities, or rhythm disturbances.",
        "Cardiac troponin is elevated in most acute cases.",
        "Cardiac MRI with T2-weighted imaging and late gadolinium enhancement is the key noninvasive test.",
        "Endomyocardial biopsy is the reference standard but is reserved for selected cases.",
        "Echocardiography assesses ventricular function, and viral or autoimmune serologies identify cause where relevant.",
    ],
    [
        "Treatment is predominantly supportive, with bed rest and avoidance of exertion during the acute phase.",
        "Heart failure is managed with diuretics, ACE inhibitors or ARBs, beta-blockers, and aldosterone antagonists.",
        "Antiarrhythmic therapy and temporary pacing are used for arrhythmias and conduction block.",
        "Immunosuppression is used for giant cell myocarditis, autoimmune causes, and some acute lymphocytic cases.",
        "Mechanical circulatory support and transplantation are reserved for refractory fulminant disease.",
    ],
    [
        "Vaccination against influenza and COVID-19 reduces infection-related myocarditis risk.",
        "Prompt treatment of infectious causes and avoidance of cardiotoxic agents where possible reduce risk.",
        "There is no specific prevention for viral myocarditis.",
    ],
    [
        "Chest pain, dyspnea, or palpitations, particularly after a viral illness or in a young person, warrant urgent evaluation.",
        "Signs of heart failure, syncope, or suspected arrhythmia require immediate assessment.",
    ],
    [
        "Pericarditis",
        "Myocardial infarction",
        "Dilated cardiomyopathy",
        "Endocarditis",
        "Heart failure",
        "COVID-19 complications",
    ],
    [
        "MedlinePlus. Myocarditis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/myocarditis.html",
        "Tschöpe C, et al. Myocarditis and inflammatory cardiomyopathy. \\textit{Nat Rev Dis Primers}. 2021.",
        "Ammirati E, et al. Management of acute myocarditis and chronic inflammatory cardiomyopathy. \\textit{Circ Heart Fail}. 2020.",
    ],
)


c(
    "Pericarditis",
    "Pericarditis is inflammation of the pericardium, the fibroserous sac surrounding the heart. It is the most common pericardial disease and has multiple causes, with viral or idiopathic cases predominating. The classic presentation is sharp, positional chest pain relieved by sitting forward, accompanied by a pericardial friction rub. Pericarditis is usually self-limited, but complications include pericardial effusion, cardiac tamponade, and chronic constrictive pericarditis.",
    [
        "Sharp, pleuritic chest pain that is retrosternal or left-sided, worsened by inspiration, coughing, and lying flat, and relieved by sitting forward.",
        "A pericardial friction rub, best heard with the patient leaning forward, is pathognomonic.",
        "Low-grade fever, malaise, and dyspnea are common.",
        "Pericardial effusion may cause dyspnea, and tamponade causes hypotension, tachycardia, and pulsus paradoxus.",
        "Chronic constrictive pericarditis causes signs of right heart failure, including edema and ascites.",
    ],
    [
        "Viral infections are the most common cause; idiopathic cases are often presumed viral.",
        "Bacterial, tuberculous, and fungal causes occur, particularly in immunocompromised or endemic settings.",
        "Acute myocardial infarction, cardiac surgery, and radiation therapy can cause pericarditis.",
        "Autoimmune diseases, including systemic lupus erythematosus, rheumatoid arthritis, and scleroderma, are associated.",
        "Uremia, malignancy, and certain medications, including some antibiotics and antineoplastics, cause pericarditis.",
    ],
    [
        "Diagnosis requires at least two of: typical chest pain, a pericardial friction rub, characteristic electrocardiographic changes, and a new or worsening pericardial effusion.",
        "The electrocardiogram typically shows diffuse ST-segment elevation with PR depression in the acute phase.",
        "Elevated inflammatory markers, including C-reactive protein, support the diagnosis.",
        "Echocardiography assesses pericardial effusion and hemodynamic significance.",
        "Cardiac MRI and pericardiocentesis are used for recurrent, complex, or purulent disease.",
    ],
    [
        "High-dose nonsteroidal anti-inflammatory drugs, including ibuprofen or aspirin, are first-line therapy.",
        "Colchicine is added to reduce recurrence.",
        "Corticosteroids are reserved for refractory, recurrent, or autoimmune disease because of their association with higher recurrence.",
        "Pericardiocentesis is performed for tamponade or suspected purulent or malignant effusion.",
        "Constrictive disease is treated with pericardial surgery when medical therapy fails.",
    ],
    [
        "Prompt treatment of causative infections and vaccination against influenza and COVID-19 reduce risk.",
        "There is no specific prevention for idiopathic pericarditis.",
        "Adequate treatment of myocardial infarction and careful management of anticoagulation reduce procedural causes.",
    ],
    [
        "Chest pain with shortness of breath, syncope, or signs of tamponade, including hypotension and distended neck veins, requires emergency evaluation.",
        "Fever, recurrent pain, or new symptoms during treatment warrant reassessment.",
    ],
    [
        "Myocarditis",
        "Myocardial infarction",
        "Pulmonary embolism",
        "Endocarditis",
        "Pleurisy",
        "Cardiac tamponade",
    ],
    [
        "MedlinePlus. Pericarditis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/pericarditis.html",
        "Adler Y, et al. 2015 ESC guidelines for the diagnosis and management of pericardial diseases. \\textit{Eur Heart J}. 2015.",
        "Chiabrando JG, et al. Management of acute and recurrent pericarditis. \\textit{J Am Coll Cardiol}. 2020.",
    ],
)


c(
    "Heart Valve Disease",
    "Heart valve disease encompasses disorders of the mitral, aortic, tricuspid, and pulmonary valves that impair their function, resulting in stenosis or regurgitation. Valvular heart disease is common, particularly in older adults, where calcific aortic stenosis and mitral regurgitation predominate, while rheumatic heart disease remains prevalent in developing countries. The condition is progressive and, if severe and untreated, is associated with significant morbidity and mortality, but surgical and transcatheter interventions are highly effective.",
    [
        "Aortic stenosis causes exertional dyspnea, angina, and syncope; severe disease is associated with sudden death.",
        "Mitral regurgitation causes fatigue, dyspnea, palpitations, and, in acute cases, pulmonary edema.",
        "Heart failure symptoms, including orthopnea, paroxysmal nocturnal dyspnea, and edema, occur with advanced disease.",
        "A heart murmur, detected on examination, is often the first finding.",
        "Embolic events, including stroke, occur with infective endocarditis and mitral stenosis.",
    ],
    [
        "Calcific degeneration of the aortic valve with age is the most common cause in developed countries.",
        "Mitral valve prolapse is common and usually benign.",
        "Rheumatic heart disease, following group A streptococcal infection, is the leading cause in developing countries.",
        "Congenital bicuspid aortic valve predisposes to early stenosis.",
        "Infective endocarditis, myocardial infarction, and connective tissue disorders can cause regurgitant lesions.",
    ],
    [
        "Echocardiography, including Doppler assessment, is the primary diagnostic modality and quantifies severity.",
        "Transesophageal echocardiography is used when image quality is limited or endocarditis is suspected.",
        "Cardiac catheterization and CT angiography assess coronary disease and valve anatomy for intervention planning.",
        "Electrocardiography and chest radiography provide supportive information.",
        "Serial imaging and symptom assessment track progression and guide timing of intervention.",
    ],
    [
        "Medical therapy manages symptoms and risk factors, including blood pressure control, diuretics for heart failure, and anticoagulation for atrial fibrillation or mechanical valves.",
        "Aortic stenosis is treated with surgical aortic valve replacement or transcatheter aortic valve replacement.",
        "Mitral and tricuspid disease may be treated with surgical repair or replacement, and transcatheter edge-to-edge repair for selected mitral regurgitation.",
        "Prophylactic antibiotics are no longer routinely recommended except for patients at highest risk of infective endocarditis.",
        "Timing of intervention is guided by symptom status and severity criteria.",
    ],
    [
        "Prevention of rheumatic fever through treatment of streptococcal infection and prophylaxis in endemic areas prevents rheumatic heart disease.",
        "Good oral hygiene and dental care reduce the risk of infective endocarditis.",
        "Control of hypertension and atherosclerosis slows progression of degenerative valve disease.",
    ],
    [
        "Exertional chest pain, dyspnea, or syncope, particularly with a known murmur, warrants prompt evaluation.",
        "Fever with a new or changing murmur suggests endocarditis and requires urgent assessment.",
    ],
    [
        "Aortic stenosis",
        "Mitral regurgitation",
        "Mitral valve prolapse",
        "Infective endocarditis",
        "Rheumatic fever",
        "Atrial fibrillation",
    ],
    [
        "MedlinePlus. Heart Valve Diseases. U.S. National Library of Medicine. Available at: https://medlineplus.gov/heartvalvediseases.html",
        "Otto CM, et al. 2020 ACC/AHA guideline for the management of patients with valvular heart disease. \\textit{Circulation}. 2021.",
        "Vahanian A, et al. 2021 ESC/EACTS guidelines for the management of valvular heart disease. \\textit{Eur Heart J}. 2022.",
    ],
)


c(
    "Nausea and Vomiting",
    "Nausea and vomiting are common, nonspecific symptoms reflecting stimulation of the vomiting center by a wide range of triggers, including gastrointestinal disorders, medications, toxins, infections, metabolic disturbances, and central nervous system disease. They are among the most frequent reasons for medical consultation. Most episodes are acute and self-limited, but persistent vomiting can cause dehydration, electrolyte imbalance, and aspiration, and the underlying cause must be identified.",
    [
        "Nausea is an unpleasant sensation of the urge to vomit; vomiting is the forceful expulsion of gastric contents.",
        "Associated symptoms depend on the cause and include abdominal pain, diarrhea, fever, headache, and vertigo.",
        "Signs of dehydration include dry mouth, reduced urine output, dizziness, and lethargy.",
        "Bilious or blood-tinged vomit suggests significant gastrointestinal pathology.",
        "Chronic nausea and vomiting cause weight loss, nutritional deficiency, and impaired quality of life.",
    ],
    [
        "Gastrointestinal causes include gastroenteritis, gastritis, peptic ulcer disease, pancreatitis, cholecystitis, bowel obstruction, and food poisoning.",
        "Medications, chemotherapy, and anesthesia are frequent iatrogenic causes.",
        "Central causes include migraine, vestibular disorders, raised intracranial pressure, and motion sickness.",
        "Metabolic causes include pregnancy, diabetic ketoacidosis, uremia, and adrenal insufficiency.",
        "Psychogenic vomiting and eating disorders are important in chronic cases.",
    ],
    [
        "A detailed history of timing, associated symptoms, medications, and pregnancy status guides evaluation.",
        "Physical examination assesses hydration, abdominal signs, and neurologic findings.",
        "Laboratory testing, including electrolytes, glucose, renal function, liver enzymes, and pregnancy testing, is guided by the presentation.",
        "Imaging, including abdominal radiography, ultrasound, or CT, is indicated for suspected obstruction or surgical causes.",
        "Endoscopy is used for chronic symptoms or suspected structural disease.",
    ],
    [
        "Mild cases are managed with oral rehydration, small frequent meals, and avoidance of triggers.",
        "Intravenous fluids correct dehydration and electrolyte abnormalities in severe cases.",
        "Antiemetics, including ondansetron, metoclopramide, and prochlorperazine, provide symptomatic relief.",
        "Treatment addresses the underlying cause, including antibiotics for infections and surgery for obstruction.",
        "Chronic nausea and vomiting may benefit from specialized management, including nutritional and psychological support.",
    ],
    [
        "Hand hygiene, safe food handling, and water sanitation reduce infectious causes.",
        "Avoidance of alcohol, toxins, and known emetogenic triggers prevents some episodes.",
        "Prophylactic antiemetics are used for chemotherapy, motion sickness, and postoperative nausea.",
    ],
    [
        "Vomiting lasting more than 48 hours, inability to keep down fluids, signs of severe dehydration, blood in vomit, severe abdominal pain, or altered consciousness warrant medical evaluation.",
        "Vomiting in infants, pregnant women, or patients with diabetes or immunosuppression requires prompt assessment.",
    ],
    [
        "Gastroenteritis",
        "Peptic ulcer disease",
        "Pancreatitis",
        "Migraine",
        "Motion sickness",
        "Appendicitis",
        "Gastroparesis",
    ],
    [
        "MedlinePlus. Nausea and Vomiting. U.S. National Library of Medicine. Available at: https://medlineplus.gov/nauseaandvomiting.html",
        "Scorza K, et al. Evaluation of nausea and vomiting. \\textit{Am Fam Physician}. 2007.",
        "Flake ZA, et al. Practical selection of antiemetics. \\textit{Am Fam Physician}. 2014.",
    ],
)


c(
    "Motion Sickness",
    "Motion sickness is a normal physiologic response to conflicting sensory information about self-motion, occurring when visual, vestibular, and proprioceptive inputs do not agree. It arises during travel by car, boat, air, or rail and in virtual reality environments. Symptoms range from mild malaise to severe nausea and vomiting, and susceptibility varies widely among individuals. The condition is self-limited once the motion stops but can be disabling during travel.",
    [
        "Nausea, pallor, sweating, and increased salivation are the earliest symptoms.",
        "Dizziness, fatigue, and headache progress as the conflict persists.",
        "Vomiting occurs with more severe or prolonged exposure.",
        "Symptoms may persist for hours after the motion ends, with residual fatigue and malaise.",
        "Some individuals develop anticipatory nausea before travel.",
    ],
    [
        "Sensory conflict between the vestibular system, vision, and proprioception is the underlying mechanism.",
        "Reading in a moving vehicle, sitting facing backward, and turbulent motion increase conflict.",
        "Susceptibility is higher in children, women, and those with migraine or vestibular disorders.",
        "Genetic factors and prior experience influence individual susceptibility.",
    ],
    [
        "Diagnosis is clinical, based on symptoms in the context of motion exposure.",
        "No laboratory testing is required.",
        "Recurrent or severe symptoms in other contexts warrant evaluation for vestibular or migraine disorders.",
    ],
    [
        "Behavioral strategies include choosing seats with the least motion, fixing the gaze on a stable horizon, and avoiding reading.",
        "Antihistamines, including dimenhydrinate and meclizine, are effective when taken before travel.",
        "Scopolamine patches are highly effective for longer trips and severe susceptibility.",
        "Ginger and acupressure bands are used by some patients with modest evidence of benefit.",
        "Medications are less effective once symptoms are established, so prophylaxis is essential.",
    ],
    [
        "Positioning in the vehicle, including the front seat of a car and midship on a boat, reduces symptoms.",
        "Ventilation, avoiding heavy meals and alcohol before travel, and focusing on the horizon help prevent symptoms.",
        "Prophylactic medications taken 30 to 60 minutes before travel are the most reliable preventive measure.",
        "Gradual habituation through repeated controlled exposure reduces sensitivity in some individuals.",
    ],
    [
        "Severe vomiting, signs of dehydration, or symptoms that do not resolve after the motion stops warrant medical evaluation.",
        "Dizziness or imbalance occurring without motion exposure should be assessed for other causes.",
    ],
    [
        "Dizziness and vertigo",
        "Migraine",
        "Vestibular neuritis",
        "Méni\\`ere disease",
        "Nausea and vomiting",
        "Balance problems",
    ],
    [
        "MedlinePlus. Motion Sickness. U.S. National Library of Medicine. Available at: https://medlineplus.gov/motionsickness.html",
        "Zhang LL, et al. Motion sickness: Current knowledge and recent advances. \\textit{CNS Neurosci Ther}. 2016.",
        "Brainard A, Gresham C. Prevention and treatment of motion sickness. \\textit{Am Fam Physician}. 2014.",
    ],
)


c(
    "Vasculitis",
    "Vasculitis is a heterogeneous group of disorders characterized by inflammation of blood vessel walls, leading to vessel damage, thrombosis, and end-organ ischemia or infarction. Vasculitides are classified by vessel size and cause, and range from self-limited hypersensitivity reactions to life-threatening systemic diseases such as granulomatosis with polyangiitis and polyarteritis nodosa. Prompt recognition and immunosuppressive therapy are essential to prevent irreversible organ damage.",
    [
        "Symptoms reflect the affected vascular territory and may include constitutional symptoms of fever, weight loss, and malaise.",
        "Skin findings include palpable purpura, livedo reticularis, nodules, and ulcers.",
        "Nerve involvement causes mononeuritis multiplex with weakness and sensory loss.",
        "Kidney involvement causes hematuria, proteinuria, hypertension, and renal failure.",
        "Lung involvement causes cough, hemoptysis, and pulmonary hemorrhage; brain and heart involvement cause stroke and myocardial infarction.",
    ],
    [
        "The cause is unknown in most primary vasculitides and is believed to involve autoimmune-mediated inflammation.",
        "Infection-associated vasculitis follows hepatitis B, hepatitis C, and certain bacterial infections.",
        "Drug-induced vasculitis is associated with several medications, including antibiotics and antithyroid drugs.",
        "Secondary vasculitis occurs in autoimmune diseases, including lupus, rheumatoid arthritis, and antiphospholipid syndrome.",
        "Genetic and environmental factors influence susceptibility.",
    ],
    [
        "Diagnosis requires a high index of suspicion and is confirmed by biopsy of affected tissue, including skin, kidney, nerve, or lung.",
        "Laboratory findings include elevated inflammatory markers, anemia, and, in small-vessel ANCA-associated disease, antineutrophil cytoplasmic antibodies.",
        "Urinalysis and renal function tests detect renal involvement.",
        "Imaging, including CT, MRI, angiography, and PET, characterizes vessel and organ involvement.",
        "Hepatitis B and C serologies and autoimmune serologies are obtained to identify secondary causes.",
    ],
    [
        "Treatment depends on severity, vessel size, and organ involvement.",
        "Glucocorticoids are the mainstay of induction therapy.",
        "Cyclophosphamide or rituximab is added for organ- or life-threatening disease.",
        "Maintenance therapy with rituximab, azathioprine, or methotrexate prevents relapse.",
        "Antiviral therapy is used for hepatitis B- and C-associated vasculitis, and discontinuation of culprit drugs for drug-induced disease.",
    ],
    [
        "Treatment of causative infections, including hepatitis B and C, prevents associated vasculitis.",
        "There is no known prevention for primary vasculitis.",
        "Avoidance of triggering drugs in susceptible individuals reduces drug-induced disease.",
    ],
    [
        "Unexplained fever, weight loss, purpuric rash, hematuria, or mononeuritis multiplex warrant evaluation.",
        "Hemoptysis, rapidly progressive renal failure, or signs of stroke or myocardial infarction in a young patient require urgent assessment.",
    ],
    [
        "Granulomatosis with polyangiitis",
        "Giant cell arteritis",
        "Systemic lupus erythematosus",
        "Rheumatoid arthritis",
        "Polyarteritis nodosa",
        "Henoch-Schönlein purpura",
    ],
    [
        "MedlinePlus. Vasculitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/vasculitis.html",
        "Jennette JC, et al. 2012 revised International Chapel Hill Consensus Conference nomenclature of vasculitides. \\textit{Arthritis Rheum}. 2013.",
        "Rovin BH, et al. KDIGO 2021 clinical practice guideline for the management of glomerular diseases. \\textit{Kidney Int}. 2021.",
    ],
)


c(
    "Candidiasis",
    "Candidiasis is a fungal infection caused by Candida species, most commonly Candida albicans, a commensal of the skin, mucous membranes, and gastrointestinal tract. It causes a spectrum of disease from superficial mucosal infection, including oral thrush and vaginal candidiasis, to invasive candidiasis and candidemia in immunocompromised and hospitalized patients. Superficial candidiasis is extremely common, while invasive disease is a serious cause of nosocomial infection.",
    [
        "Oral thrush causes white, curdlike plaques on the tongue and buccal mucosa that scrape off, leaving erythematous mucosa.",
        "Vaginal candidiasis causes pruritus, burning, and a thick, white discharge.",
        "Cutaneous candidiasis causes erythematous, macerated plaques in skin folds.",
        "Angular cheilitis causes cracking and erythema at the corners of the mouth.",
        "Invasive disease causes fever and symptoms related to organ involvement, including endocarditis, osteomyelitis, and candidemia.",
    ],
    [
        "Candida overgrowth occurs with antibiotic use, which reduces competing bacteria.",
        "Diabetes mellitus, particularly poorly controlled, predisposes to mucosal and invasive candidiasis.",
        "Immunosuppression from HIV, chemotherapy, transplantation, and corticosteroids increases risk.",
        "Indwelling catheters, parenteral nutrition, and prolonged hospitalization cause candidemia.",
        "Pregnancy and oral contraceptive use increase the risk of vaginal candidiasis.",
    ],
    [
        "Superficial candidiasis is diagnosed clinically; potassium hydroxide microscopy of scrapings or discharge demonstrates yeast and pseudohyphae.",
        "Vaginal candidiasis may be confirmed by microscopy and culture when recurrent or atypical.",
        "Culture of blood, tissue, or sterile fluid confirms invasive disease.",
        "Imaging and serologic tests, including beta-D-glucan, assist in diagnosing deep infection.",
        "Susceptibility testing is performed for resistant or refractory strains.",
    ],
    [
        "Topical antifungals, including nystatin and clotrimazole, treat oral and cutaneous disease.",
        "Fluconazole and other azoles treat vaginal, mucosal, and many invasive infections.",
        "Echinocandins, including caspofungin and micafungin, are first-line for candidemia.",
        "Removal or replacement of central venous catheters is essential in candidemia.",
        "Treatment of predisposing factors, including glycemic control and reduction of immunosuppression, is critical.",
    ],
    [
        "Meticulous oral and skin hygiene and management of dentures reduce oral and cutaneous disease.",
        "Glycemic control in diabetes reduces risk.",
        "Judicious use of antibiotics and catheters prevents overgrowth and candidemia.",
        "Antifungal prophylaxis is used in selected high-risk patients, including transplant recipients and intensive care patients.",
        "There is no vaccine against Candida.",
    ],
    [
        "Persistent oral or vaginal symptoms, recurrent episodes, or symptoms in an immunocompromised or diabetic patient warrant evaluation.",
        "Fever in a hospitalized patient with a central venous catheter or persistent candidiasis not responding to therapy requires assessment for invasive disease.",
    ],
    [
        "Thrush",
        "Vaginal yeast infection",
        "Diaper rash",
        "Fungal infections",
        "Infective endocarditis",
        "Diabetes complications",
    ],
    [
        "MedlinePlus. Candidiasis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/candidiasis.html",
        "Pappas PG, et al. Clinical practice guideline for the management of candidiasis. \\textit{Clin Infect Dis}. 2016.",
        "Sobel JD. Vulvovaginal candidosis. \\textit{Lancet}. 2007.",
    ],
)


c(
    "Premenstrual Syndrome",
    "Premenstrual syndrome (PMS) is a recurrent condition of physical, emotional, and behavioral symptoms that occur during the luteal phase of the menstrual cycle and resolve with the onset of menstruation. It affects up to 75\\% of women to some degree, with a small minority experiencing the severe form known as premenstrual dysphoric disorder. Although the cause is incompletely understood, symptoms are linked to cyclic hormonal fluctuations and central neurotransmitter changes.",
    [
        "Mood symptoms include irritability, anxiety, depressed mood, and mood swings.",
        "Physical symptoms include breast tenderness, bloating, abdominal cramps, headache, and fatigue.",
        "Behavioral symptoms include food cravings, sleep disturbance, and reduced concentration.",
        "Symptoms occur in the week before menstruation and resolve within a few days of onset of menses.",
        "Premenstrual dysphoric disorder is a severe form causing marked functional impairment.",
    ],
    [
        "The cause involves sensitivity of the brain to normal cyclic changes in estrogen and progesterone.",
        "Alterations in serotonin, gamma-aminobutyric acid, and the renin-angiotensin-aldosterone system are implicated.",
        "Genetic factors and a personal or family history of mood disorders increase risk.",
        "Stress, smoking, and dietary factors may worsen symptoms.",
    ],
    [
        "Diagnosis is clinical and requires prospective symptom tracking, ideally with a two-cycle diary.",
        "Symptoms must be confined to the luteal phase and resolve after menses begins.",
        "The diagnosis of premenstrual dysphoric disorder requires specific mood symptoms causing impairment.",
        "Alternative causes of symptoms, including thyroid disease, anemia, depression, and menopause transition, are excluded.",
    ],
    [
        "Lifestyle measures, including regular exercise, a balanced diet, reduced caffeine, salt, and alcohol, and adequate sleep, improve symptoms.",
        "Selective serotonin reuptake inhibitors are first-line pharmacotherapy for severe PMS and premenstrual dysphoric disorder.",
        "Combined oral contraceptives, particularly with drospirenone, may reduce symptoms.",
        "Diuretics manage bloating, and nonsteroidal anti-inflammatory drugs treat pain.",
        "Cognitive behavioral therapy and stress management are effective adjuncts.",
        "GnRH agonists are used for refractory cases under specialist supervision.",
    ],
    [
        "A healthy lifestyle with regular exercise, balanced nutrition, and stress management reduces symptom severity.",
        "There is no known way to prevent PMS.",
        "Early recognition of the cyclical pattern allows planned interventions in the luteal phase.",
    ],
    [
        "Symptoms that are severe, functionally impairing, or accompanied by depressed mood or suicidal thoughts warrant evaluation.",
        "Symptoms that do not resolve with menstruation or occur outside the luteal phase require reassessment.",
    ],
    [
        "Premenstrual dysphoric disorder",
        "Depression",
        "Anxiety disorders",
        "Menopause",
        "Endometriosis",
        "Dysmenorrhea",
    ],
    [
        "MedlinePlus. Premenstrual Syndrome. U.S. National Library of Medicine. Available at: https://medlineplus.gov/premenstrualsyndrome.html",
        "Yonkers KA, et al. The management of premenstrual syndrome and premenstrual dysphoric disorder. \\textit{J Clin Psychiatry}. 2008.",
        "American College of Obstetricians and Gynecologists. Premenstrual syndrome. ACOG Practice Bulletin. 2022.",
    ],
)

def main():
    print(f"Generating {len(CONDITIONS)} missing condition chapters...")
    for cond in CONDITIONS:
        slug = slugify(cond["title"])
        filepath = CHAPTERS_DIR / f"condition_{slug}.tex"
        content = chapter(cond)
        filepath.write_text(content)
        print(f"  Created: {filepath.name}")
    print("Done.")


if __name__ == "__main__":
    main()
