#!/usr/bin/env python3
"""Generate a fourth batch of missing condition chapters for the Medical Conditions reference book."""

import re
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
    "Miscarriage",
    "Miscarriage, also called spontaneous abortion, is the loss of a pregnancy before 20 weeks of gestation. It is the most common complication of early pregnancy, affecting 10 to 20\\% of recognized pregnancies, and most losses occur in the first trimester. The majority of early miscarriages result from chromosomal abnormalities in the embryo and are not preventable. Recurrent miscarriage, defined as two or more consecutive losses, affects about 1 to 2\\% of couples and warrants investigation.",
    [
        "Vaginal bleeding, ranging from spotting to heavy bleeding, is the most common symptom.",
        "Cramping and lower abdominal or back pain accompany bleeding.",
        "Passage of tissue or fluid from the vagina occurs in complete miscarriage.",
        "Loss of pregnancy symptoms, such as breast tenderness and nausea, may occur.",
        "Molar pregnancy can cause vaginal bleeding with a larger-than-expected uterus and, rarely, severe nausea and preeclampsia before 20 weeks.",
    ],
    [
        "Chromosomal abnormalities of the embryo account for about half of early miscarriages.",
        "Maternal age over 35, and especially over 40, increases the risk substantially.",
        "Uterine abnormalities, including septate uterus and fibroids, and cervical insufficiency predispose to loss.",
        "Endocrine disorders, including poorly controlled diabetes, thyroid disease, and polycystic ovary syndrome, are associated.",
        "Autoimmune disease, particularly antiphospholipid syndrome, and thrombophilias cause recurrent loss.",
        "Infection, smoking, alcohol, and illicit drug use increase the risk, while moderate caffeine intake has a small effect.",
    ],
    [
        "Ultrasound is the primary diagnostic test, confirming the presence and size of the embryo or fetus and fetal cardiac activity.",
        "Serial beta-human chorionic gonadotropin measurements assess pregnancy viability when ultrasound is inconclusive.",
        "The diagnosis of missed miscarriage is made when an embryo without cardiac activity is seen beyond a certain crown-rump length.",
        "Products of conception from surgical or medical evacuation can be sent for genetic testing.",
        "Evaluation of recurrent miscarriage includes karyotyping of both parents, testing for antiphospholipid antibodies, and uterine imaging.",
    ],
    [
        "Expectant management, allowing the miscarriage to complete naturally, is an option for early losses.",
        "Medical management with misoprostol, with or without mifepristone, induces expulsion of the pregnancy.",
        "Surgical management with suction curettage is used for heavy bleeding, infection, or when medical management is incomplete.",
        "Rh D immunoglobulin is given to Rh-negative women with a negative antibody screen.",
        "Pain is managed with analgesics and nonsteroidal anti-inflammatory drugs.",
        "Grief support and follow-up, including planning of future pregnancy, are integral parts of care.",
    ],
    [
        "Most early miscarriages cannot be prevented, and bed rest does not reduce the risk.",
        "Avoidance of smoking, alcohol, and illicit drugs reduces the risk.",
        "Preconception optimization of maternal health, including diabetes control and folic acid supplementation, is recommended.",
        "Treatment of antiphospholipid syndrome with aspirin and heparin improves outcomes in affected women.",
        "Surgical correction of uterine anomalies may reduce recurrent loss in selected cases.",
    ],
    [
        "Any bleeding in pregnancy, especially with cramping, warrants evaluation.",
        "Heavy bleeding, severe pain, fever, or foul-smelling discharge requires urgent care.",
        "Persistent bleeding after a miscarriage, or symptoms of infection, needs prompt assessment.",
    ],
    [
        "Ectopic pregnancy",
        "Gestational diabetes",
        "Preeclampsia",
        "Birth defects",
        "Uterine fibroids",
        "Uterine cancer",
    ],
    [
        "MedlinePlus. Miscarriage. U.S. National Library of Medicine. Available at: https://medlineplus.gov/miscarriage.html",
        "American College of Obstetricians and Gynecologists. Early pregnancy loss. ACOG Practice Bulletin. 2018.",
        "Coomarasamy A, et al. Recurrent miscarriage: Evidence to accelerate action. \\textit{Lancet}. 2021.",
    ],
)


c(
    "Preeclampsia",
    "Preeclampsia is a pregnancy-specific disorder characterized by new-onset hypertension and proteinuria, or other signs of end-organ dysfunction, usually after 20 weeks of gestation. It affects 2 to 8\\% of pregnancies and is a leading cause of maternal and fetal morbidity and mortality worldwide. Preeclampsia can progress to eclampsia, with seizures, and to the HELLP syndrome, and it is a major cause of preterm birth. Delivery of the placenta remains the definitive treatment.",
    [
        "New-onset hypertension, systolic blood pressure of 140 mmHg or higher or diastolic of 90 mmHg or higher, after 20 weeks of gestation.",
        "Proteinuria, or other evidence of end-organ involvement, including thrombocytopenia, renal insufficiency, impaired liver function, pulmonary edema, or visual and cerebral symptoms.",
        "Swelling of the face, hands, and feet, and rapid weight gain may occur.",
        "Headache, often persistent and unrelieved by analgesia, and visual disturbances, including blurred vision and scotomata, are warning signs.",
        "Eclampsia is the occurrence of seizures in a woman with preeclampsia.",
        "HELLP syndrome causes hemolysis, elevated liver enzymes, and low platelets.",
    ],
    [
        "The cause is abnormal placentation with inadequate remodeling of the maternal spiral arteries, leading to placental ischemia.",
        "Endothelial dysfunction and imbalance of proangiogenic and antiangiogenic factors, including sFlt-1 and PlGF, are central.",
        "Risk factors include first pregnancy, previous preeclampsia, multiple gestation, and a family history.",
        "Chronic hypertension, preexisting renal disease, autoimmune disease, and diabetes increase the risk.",
        "Obesity, advanced maternal age, and assisted reproduction are additional risk factors.",
        "Preeclampsia can occur before 20 weeks in molar pregnancy and some other conditions.",
    ],
    [
        "Diagnosis requires new-onset hypertension after 20 weeks with proteinuria or evidence of end-organ dysfunction.",
        "Blood pressure is measured with a validated cuff after the patient has been seated with the arm at heart level.",
        "Urine protein is assessed with a protein-to-creatinine ratio or 24-hour urine collection.",
        "Blood testing evaluates platelets, creatinine, liver enzymes, and sometimes lactate dehydrogenase.",
        "Fetal assessment includes ultrasound for growth and amniotic fluid, fetal heart rate monitoring, and Doppler studies.",
        "The diagnosis of superimposed preeclampsia is made when hypertension with end-organ dysfunction develops in a woman with chronic hypertension.",
    ],
    [
        "Management depends on gestational age and severity, and delivery remains the definitive treatment.",
        "Antihypertensive therapy, including labetalol, nifedipine, and methyldopa, controls blood pressure to reduce maternal risk.",
        "Magnesium sulfate prevents and treats eclamptic seizures.",
        "Corticosteroids are given to mature the fetal lungs when delivery before 37 weeks is anticipated.",
        "Delivery is recommended at 37 weeks or later for term preeclampsia, and earlier for severe features, with expectant management for selected preterm cases under careful surveillance.",
        "Postpartum monitoring continues, as preeclampsia can develop or worsen after delivery.",
    ],
    [
        "Low-dose aspirin is recommended for women at high risk of preeclampsia, begun before 16 weeks.",
        "Calcium supplementation is given to women with low dietary calcium intake.",
        "Screening for risk factors at the first prenatal visit identifies women who benefit from aspirin.",
        "Optimization of preexisting hypertension, diabetes, and weight before pregnancy reduces risk.",
        "There is no reliable way to prevent preeclampsia in low-risk women.",
    ],
    [
        "Severe headache, visual disturbances, upper abdominal pain, shortness of breath, or rapid weight gain and swelling require urgent evaluation.",
        "A seizure, loss of consciousness, or stroke-like symptoms in pregnancy is an emergency.",
        "Reduced fetal movement or other concerns about the baby warrant assessment.",
    ],
    [
        "Gestational diabetes",
        "Miscarriage",
        "Hypertension",
        "Chronic kidney disease",
        "Eclampsia",
        "HELLP syndrome",
    ],
    [
        "MedlinePlus. Preeclampsia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/preeclampsia.html",
        "American College of Obstetricians and Gynecologists. Gestational hypertension and preeclampsia. ACOG Practice Bulletin. 2020.",
        "Magee LA, et al. The 2021 International Society for the Study of Hypertension in Pregnancy classification, diagnosis and management recommendations. \\textit{Pregnancy Hypertens}. 2022.",
    ],
)


c(
    "Gestational Diabetes",
    "Gestational diabetes is carbohydrate intolerance that is first recognized during pregnancy, typically between 24 and 28 weeks of gestation. It affects 6 to 9\\% of pregnancies in the United States, and the prevalence is rising with the increase in maternal obesity and age. Untreated gestational diabetes increases the risk of macrosomia, birth injury, preeclampsia, and cesarean delivery, and both mother and child face a higher future risk of type 2 diabetes and obesity.",
    [
        "Most women with gestational diabetes have no symptoms.",
        "Increased thirst, frequent urination, and fatigue may occur but are common in normal pregnancy.",
        "Excessive fetal growth (macrosomia) is detected on ultrasound.",
        "Complications include preeclampsia, preterm birth, and an increased rate of cesarean delivery.",
        "Newborns may have hypoglycemia, jaundice, and respiratory distress, and rarely birth injury such as shoulder dystocia.",
    ],
    [
        "Gestational diabetes results from the insulin resistance of pregnancy combined with inadequate pancreatic beta-cell response.",
        "Placental hormones, including human placental lactogen and growth hormone, promote insulin resistance in late pregnancy.",
        "Risk factors include overweight or obesity, advanced maternal age, a family history of diabetes, and prior gestational diabetes.",
        "Polycystic ovary syndrome, previous delivery of a large baby, and certain ethnic backgrounds increase the risk.",
        "A prior baby weighing over 9 pounds and a history of unexplained stillbirth are associated.",
    ],
    [
        "Universal screening is performed between 24 and 28 weeks of gestation.",
        "The two-step approach uses a 50-gram glucose challenge test followed by a 100-gram oral glucose tolerance test for those who screen positive.",
        "The one-step approach uses a single 75-gram oral glucose tolerance test.",
        "Diagnosis is based on fasting and post-load glucose thresholds specific to each approach.",
        "Women with diabetes risk factors, or a history of gestational diabetes, may be screened earlier in pregnancy.",
    ],
    [
        "Medical nutrition therapy and physical activity are the foundation of management.",
        "Blood glucose monitoring, fasting and one or two hours after meals, guides treatment.",
        "Targets are generally a fasting glucose below 95 mg/dL and one-hour postprandial below 140 mg/dL.",
        "Insulin is the first-line medication when lifestyle measures do not achieve targets.",
        "Metformin and glyburide are oral alternatives used in selected cases.",
        "Fetal monitoring, including ultrasound for growth, is performed to detect macrosomia and polyhydramnios.",
        "Blood glucose is retested after delivery, and long-term screening for type 2 diabetes is recommended.",
    ],
    [
        "Achieving a healthy weight before pregnancy and adequate physical activity reduce the risk.",
        "Early prenatal care and screening allow early diagnosis.",
        "There is no reliable way to prevent gestational diabetes in all women.",
        "Women with a history of gestational diabetes should be screened regularly for type 2 diabetes.",
    ],
    [
        "Symptoms of very high blood glucose, including excessive thirst, frequent urination, and blurred vision, warrant evaluation.",
        "Reduced fetal movement or signs of preeclampsia, including headache, visual changes, and swelling, require prompt assessment.",
        "Scheduled postpartum glucose testing is essential for long-term health.",
    ],
    [
        "Diabetes",
        "Diabetes in children and teens",
        "Diabetes and pregnancy",
        "Diabetes complications",
        "Preeclampsia",
        "Obesity",
    ],
    [
        "MedlinePlus. Gestational Diabetes. U.S. National Library of Medicine. Available at: https://medlineplus.gov/gestationaldiabetes.html",
        "American Diabetes Association. Standards of care in diabetes: Management of diabetes in pregnancy. \\textit{Diabetes Care}. 2025.",
        "McIntyre HD, et al. Gestational diabetes mellitus. \\textit{Nat Rev Dis Primers}. 2019.",
    ],
)


c(
    "Dysmenorrhea",
    "Dysmenorrhea is painful menstruation, classified as primary when there is no pelvic pathology and secondary when it is caused by an underlying disorder. It is one of the most common gynecologic complaints, affecting 45 to 95\\% of menstruating women, and a leading cause of school and work absenteeism. Primary dysmenorrhea is caused by prostaglandin-mediated uterine contractions, typically begins in adolescence within a few years of menarche, and usually improves with age and after childbirth.",
    [
        "Cramping, colicky lower abdominal pain that begins with or just before menstruation and lasts one to three days.",
        "Pain may radiate to the lower back and thighs.",
        "Nausea, vomiting, diarrhea, headache, fatigue, and dizziness are common associated symptoms.",
        "Secondary dysmenorrhea causes pain that may begin before menses, last through the cycle, and worsen over time.",
        "Severe pain that is unresponsive to simple analgesics, or that starts later in life, suggests secondary causes.",
    ],
    [
        "Primary dysmenorrhea results from prostaglandin-induced uterine contractions and vasoconstriction, reducing uterine blood flow.",
        "Higher levels of endometrial prostaglandin F2-alpha are found in women with severe pain.",
        "Secondary dysmenorrhea is caused by endometriosis, uterine fibroids, adenomyosis, pelvic inflammatory disease, and intrauterine devices.",
        "A structural abnormality, including a cervical stenosis, may contribute.",
        "Psychological and social factors, including stress, influence pain perception.",
    ],
    [
        "Diagnosis is clinical in primary dysmenorrhea with typical cramping pain and a normal pelvic examination.",
        "A history of the timing, character, and progression of pain is essential.",
        "Pelvic examination and, when indicated, transvaginal ultrasound identify secondary causes.",
        "Laparoscopy is the definitive test for endometriosis.",
        "Magnetic resonance imaging and hysteroscopy are used for adenomyosis and structural lesions.",
    ],
    [
        "Nonsteroidal anti-inflammatory drugs, begun at the onset of pain or menses, are first-line treatment.",
        "Combined oral contraceptives, including extended-regimen preparations, reduce menstrual prostaglandin production.",
        "Continuous use of hormonal contraception can reduce the frequency of withdrawal bleeding.",
        "Progestin-releasing intrauterine devices reduce pain and bleeding.",
        "Heat therapy, exercise, and relaxation techniques provide adjunctive relief.",
        "Treatment of secondary causes, including surgical excision of endometriosis and myomectomy for fibroids, is essential.",
    ],
    [
        "There is no known way to prevent primary dysmenorrhea.",
        "Regular exercise may reduce menstrual pain.",
        "Smoking cessation is associated with less severe symptoms.",
        "Early use of effective treatment prevents pain from dominating the menstrual cycle.",
    ],
    [
        "Pain that is severe, progressive, or unresponsive to over-the-counter treatment warrants evaluation.",
        "Menstrual pain beginning after age 25, or associated with heavy bleeding, irregular cycles, or infertility, requires assessment.",
        "Fever, severe pelvic pain, or abnormal discharge may indicate infection and requires prompt care.",
    ],
    [
        "Endometriosis",
        "Uterine fibroids",
        "Premenstrual syndrome",
        "Pelvic inflammatory disease",
        "Adenomyosis",
        "Menorrhagia",
    ],
    [
        "MedlinePlus. Menstrual Cramps. U.S. National Library of Medicine. Available at: https://medlineplus.gov/menstrualcramps.html",
        "Ferries-Rowe E, et al. Primary dysmenorrhea: Diagnosis and therapy. \\textit{Obstet Gynecol}. 2020.",
        "Bernardi M, et al. Dysmenorrhea and related disorders. \\textit{F1000Res}. 2017.",
    ],
)


c(
    "Menorrhagia",
    "Menorrhagia, or heavy menstrual bleeding, is menstrual blood loss of more than 80 mL per cycle, or bleeding that interferes with physical, social, and emotional quality of life. It is one of the most common reasons for gynecologic consultation, affecting about 1 in 5 women, and is a leading cause of iron deficiency anemia. Menorrhagia may be caused by structural lesions, hormonal imbalance, bleeding disorders, or systemic disease, and treatment depends on the underlying cause and the woman's reproductive goals.",
    [
        "Menstrual bleeding that soaks through pads or tampons hourly for several consecutive hours.",
        "Bleeding that lasts more than seven days.",
        "Passage of large clots, and the need for double protection.",
        "Anemia from blood loss causes fatigue, weakness, shortness of breath, and pallor.",
        "Menorrhagia is frequently associated with dysmenorrhea and with bleeding between periods.",
    ],
    [
        "Uterine fibroids, particularly submucosal fibroids, are a common cause.",
        "Adenomyosis, polyps, and endometrial hyperplasia or cancer cause heavy bleeding.",
        "Hormonal imbalance, including anovulation in perimenopause and in polycystic ovary syndrome, causes estrogen-progestin excess.",
        "Bleeding disorders, including von Willebrand disease and platelet disorders, are identified in a substantial minority of women.",
        "Anticoagulant and antiplatelet medications, and intrauterine devices, contribute.",
        "Thyroid disease, pelvic inflammatory disease, and pregnancy complications are additional causes.",
    ],
    [
        "Diagnosis begins with a detailed menstrual history and physical examination.",
        "A complete blood count screens for anemia and thrombocytopenia.",
        "A pregnancy test is performed in reproductive-age women.",
        "Transvaginal ultrasound identifies fibroids, polyps, and adenomyosis.",
        "Endometrial biopsy is indicated in women over 45, or younger women with risk factors for endometrial cancer.",
        "Saline infusion sonography and hysteroscopy characterize the uterine cavity, and coagulation testing is considered in selected cases.",
    ],
    [
        "Nonhormonal options include tranexamic acid and nonsteroidal anti-inflammatory drugs, which reduce blood loss.",
        "The levonorgestrel intrauterine system is the most effective medical therapy and is first-line for many women.",
        "Combined oral contraceptives, progestins, and antifibrinolytics are alternatives.",
        "Gonadotropin-releasing hormone agonists provide temporary control, especially before surgery.",
        "Surgical options include endometrial ablation, myomectomy for fibroids, and hysterectomy for refractory or malignant disease.",
        "Iron supplementation and dietary advice treat anemia.",
    ],
    [
        "There is no reliable way to prevent menorrhagia.",
        "Regular gynecologic examination and treatment of fibroids and polyps may reduce symptoms.",
        "Maintaining a healthy weight and treating thyroid disease may improve hormonal regulation.",
        "Screening for bleeding disorders in women with menorrhagia from menarche is recommended.",
    ],
    [
        "Bleeding that is very heavy, soaks through protection hourly, or is associated with dizziness or fainting warrants urgent care.",
        "Heavy bleeding with fever, pain, or in pregnancy requires prompt evaluation.",
        "Bleeding between periods, or after menopause, requires assessment.",
    ],
    [
        "Dysmenorrhea",
        "Uterine fibroids",
        "Endometriosis",
        "Anemia",
        "Polycystic ovary syndrome",
        "Uterine cancer",
    ],
    [
        "MedlinePlus. Heavy Menstrual Bleeding. U.S. National Library of Medicine. Available at: https://medlineplus.gov/menstrualdisorders.html",
        "American College of Obstetricians and Gynecologists. Management of acute abnormal uterine bleeding in nonpregnant reproductive-aged women. ACOG Committee Opinion. 2013.",
        "Munro MG, et al. FIGO classification system for abnormal uterine bleeding. \\textit{Int J Gynaecol Obstet}. 2011.",
    ],
)


c(
    "Amenorrhea",
    "Amenorrhea is the absence of menstruation, classified as primary when menarche has not occurred by age 15, or by age 13 with no secondary sexual characteristics, and secondary when menstruation ceases for three or more months in a woman who previously menstruated. The most common cause of secondary amenorrhea is pregnancy, followed by hypothalamic and polycystic ovary-related causes. Amenorrhea is a symptom of an underlying disorder, and evaluation focuses on its identification.",
    [
        "Primary amenorrhea is the absence of menses by age 15 with normal secondary sexual characteristics, or by age 13 with none.",
        "Secondary amenorrhea is the cessation of menses for three or more cycles or six months in a previously menstruating woman.",
        "Associated symptoms reflect the cause and include hot flashes, breast changes, hirsutism, weight changes, and galactorrhea.",
        "Headache, visual changes, or other neurologic symptoms suggest a pituitary or hypothalamic lesion.",
        "Amenorrhea is accompanied by infertility in many causes.",
    ],
    [
        "Pregnancy is the most common cause of secondary amenorrhea.",
        "Hypothalamic causes include stress, excessive exercise, weight loss, eating disorders, and chronic illness.",
        "Polycystic ovary syndrome causes chronic anovulation and amenorrhea or oligomenorrhea.",
        "Pituitary and ovarian causes include hyperprolactinemia, thyroid disease, premature ovarian insufficiency, and pituitary tumors.",
        "Primary amenorrhea can result from gonadal dysgenesis, including Turner syndrome, and from Mullerian anomalies such as congenital absence of the uterus.",
        "Medications, including hormonal contraception and some psychotropics, cause amenorrhea.",
    ],
    [
        "A pregnancy test is performed in all reproductive-age women with secondary amenorrhea.",
        "Measurement of prolactin, thyroid-stimulating hormone, follicle-stimulating hormone, and other hormones characterizes the cause.",
        "History of weight, exercise, stress, medications, and breast symptoms is essential.",
        "Imaging with MRI is indicated when a pituitary or hypothalamic lesion is suspected.",
        "Ultrasound and karyotyping are used in primary amenorrhea to identify uterine and chromosomal abnormalities.",
        "Estrogen levels and progestin withdrawal testing assess endogenous estrogen and outflow tract patency.",
    ],
    [
        "Treatment is directed at the underlying cause and the woman's goals.",
        "Hypothalamic amenorrhea is treated with nutritional rehabilitation, reduction of excessive exercise, and stress management.",
        "Polycystic ovary syndrome is managed with lifestyle measures and, when needed, hormonal contraception or progestins.",
        "Premature ovarian insufficiency is managed with hormone therapy and consideration of fertility options.",
        "Hyperprolactinemia is treated with dopamine agonists, and thyroid disease with appropriate therapy.",
        "Pituitary and other structural lesions may require surgery or radiation.",
        "Calcium and vitamin D supplementation, and bone density assessment, address estrogen-deficiency bone loss.",
    ],
    [
        "There is no reliable way to prevent primary or secondary amenorrhea.",
        "Maintaining a healthy weight and balanced nutrition, and avoiding disordered exercise, reduce hypothalamic causes.",
        "Prompt evaluation of secondary amenorrhea prevents long-term complications, including osteoporosis.",
        "Regular gynecologic care and early recognition of underlying disorders are recommended.",
    ],
    [
        "Absence of menarche by age 15, or by age 13 without breast development, warrants evaluation.",
        "Three or more months without menses, or a positive pregnancy test in the setting of amenorrhea, requires assessment.",
        "Headache, visual disturbance, galactorrhea, or symptoms of pituitary disease warrant prompt evaluation.",
    ],
    [
        "Polycystic ovary syndrome",
        "Menorrhagia",
        "Dysmenorrhea",
        "Premenstrual syndrome",
        "Thyroid disease",
        "Turner syndrome",
    ],
    [
        "MedlinePlus. Amenorrhea. U.S. National Library of Medicine. Available at: https://medlineplus.gov/amenorrhea.html",
        "Practice Committee of the American Society for Reproductive Medicine. Current evaluation of amenorrhea. \\textit{Fertil Steril}. 2008.",
        "Gordon CM, et al. Functional hypothalamic amenorrhea: An Endocrine Society clinical practice guideline. \\textit{J Clin Endocrinol Metab}. 2017.",
    ],
)


c(
    "Bronchiolitis",
    "Bronchiolitis is a common viral infection of the lower respiratory tract in infants and young children, characterized by inflammation and obstruction of the small airways. It most often affects children under two years of age, with a peak between two and six months, and is the most common cause of hospitalization in infancy in developed countries. Respiratory syncytial virus is the leading cause. Most cases are self-limited and managed with supportive care at home.",
    [
        "Initial symptoms include a runny nose, nasal congestion, cough, and sometimes low-grade fever.",
        "Cough becomes prominent and may be accompanied by wheezing and rapid breathing.",
        "Difficulty feeding, reduced appetite, and irritability occur, especially in young infants.",
        "Signs of respiratory distress include nasal flaring, chest retractions, and grunting.",
        "In severe disease, infants may have apneas, cyanosis, and lethargy.",
    ],
    [
        "Respiratory syncytial virus is the most common cause and is responsible for the majority of cases.",
        "Other causes include rhinovirus, human metapneumovirus, parainfluenza, influenza, and adenovirus.",
        "Transmission occurs by respiratory droplets and contact with contaminated surfaces.",
        "Risk factors for severe disease include prematurity, chronic lung disease, congenital heart disease, and immunodeficiency.",
        "Age under three months, low birth weight, and crowded living conditions increase severity.",
        "Exposure to tobacco smoke increases the risk of infection and severe disease.",
    ],
    [
        "Diagnosis is clinical in typical cases, based on the age, symptoms, and examination findings.",
        "A nasal swab for respiratory syncytial virus and other respiratory viruses is not always required but may guide care.",
        "Pulse oximetry assesses oxygenation, and chest imaging is not routinely indicated.",
        "Rapid breathing, retractions, and hypoxia indicate severe disease.",
        "Testing for other causes is considered when complications or atypical features are present.",
    ],
    [
        "Supportive care with adequate hydration and nasal suctioning is the mainstay of treatment.",
        "Bronchodilators, such as albuterol, are not routinely recommended and are used only if there is a documented response.",
        "Corticosteroids are not indicated in typical bronchiolitis.",
        "Supplemental oxygen is given for hypoxia, and children with respiratory distress or feeding difficulties may require hospital care.",
        "Severe cases may need high-flow nasal cannula, continuous positive airway pressure, or, rarely, intubation and ventilation.",
        "Antiviral therapy with ribavirin is reserved for selected high-risk or severe cases.",
    ],
    [
        "Hand hygiene and avoiding contact with infected individuals reduce transmission.",
        "Breastfeeding, avoidance of tobacco smoke, and limiting exposure in early infancy reduce risk.",
        "Palivizumab, a monoclonal antibody against respiratory syncytial virus, is given to high-risk infants during the season.",
        "Nirsevimab provides passive immunity for all infants through a single dose in their first season.",
        "No vaccine against respiratory syncytial virus is recommended for infants, although maternal vaccines are under study.",
    ],
    [
        "Difficulty breathing, rapid or labored breathing, nasal flaring, or chest retractions warrant urgent care.",
        "An infant who cannot feed, is very sleepy, has a fever, or shows signs of dehydration requires evaluation.",
        "Apnea, cyanosis, or a baby that seems severely unwell requires emergency care.",
    ],
    [
        "Acute bronchitis",
        "Croup",
        "Pneumonia",
        "Common cold",
        "Asthma",
        "Whooping cough",
    ],
    [
        "MedlinePlus. Bronchiolitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/bronchiolitis.html",
        "Ralston SL, et al. Clinical practice guideline: The diagnosis, management, and prevention of bronchiolitis. \\textit{Pediatrics}. 2014.",
        "Meissner HC. Viral bronchiolitis in children. \\textit{N Engl J Med}. 2016.",
    ],
)


c(
    "Roseola",
    "Roseola, also called roseola infantum or sixth disease, is a common viral illness of early childhood caused by human herpesvirus 6 and, less often, human herpesvirus 7. It typically affects children between six months and two years of age and is characterized by a high fever for three to five days followed by a rash that appears as the fever breaks. The disease is generally mild and self-limited, though febrile seizures can complicate the fever phase.",
    [
        "A sudden high fever, often above 103\\textdegree F, lasting three to five days.",
        "The fever falls abruptly, and a pink, macular or maculopapular rash appears on the trunk and spreads to the arms and legs.",
        "The rash is not itchy, lasts a few hours to two days, and fades without scaling.",
        "The child often appears relatively well despite the high fever.",
        "Irritability, mild runny nose, cough, and swelling of the eyelids may occur.",
        "Febrile seizures, typically benign and brief, can occur during the fever phase.",
    ],
    [
        "Human herpesvirus 6 is the most common cause, with human herpesvirus 7 responsible for a minority of cases.",
        "Transmission occurs through respiratory secretions and saliva of infected, often asymptomatic, contacts.",
        "The virus is shed in saliva and remains latent in the body after primary infection.",
        "Most infants acquire the infection from family members during the first two years of life.",
        "The incubation period is usually 5 to 15 days.",
    ],
    [
        "Diagnosis is clinical, based on the classic pattern of high fever followed by a rash that appears as the fever resolves.",
        "No laboratory testing is routinely needed.",
        "Blood testing may show lymphopenia or atypical lymphocytes during the acute phase.",
        "A positive human herpesvirus 6 test confirms the diagnosis but is rarely required.",
        "The rash phase, when the child is otherwise well, helps distinguish roseola from other childhood rashes.",
    ],
    [
        "Treatment is supportive, with acetaminophen or ibuprofen for fever and discomfort.",
        "Adequate hydration and rest are encouraged.",
        "Antiviral therapy is not indicated in immunocompetent children.",
        "Febrile seizures are managed with standard first-aid and, rarely, emergency care.",
        "Reassurance that the illness is benign and self-limited is central to management.",
    ],
    [
        "There is no vaccine against human herpesvirus 6.",
        "Hand hygiene and avoiding contact with infected individuals reduce spread.",
        "Because most adults carry the virus asymptomatically, complete prevention is not possible.",
    ],
    [
        "A high fever that persists beyond a few days, or that is accompanied by poor feeding, lethargy, or irritability, warrants evaluation.",
        "A seizure, especially a prolonged one, or difficulty breathing requires emergency care.",
        "A rash that is painful, blistering, or associated with significant illness requires assessment.",
    ],
    [
        "Fever",
        "Febrile seizure",
        "Measles",
        "Rubella",
        "Fifth disease",
        "Hand, foot and mouth disease",
    ],
    [
        "MedlinePlus. Roseola. U.S. National Library of Medicine. Available at: https://medlineplus.gov/roseola.html",
        "Stone RC, et al. Human herpesvirus 6 and 7. \\textit{Dermatol Online J}. 2014.",
        "Tebruegge M, Pantazidou A. Roseola infantum. \\textit{N Engl J Med}. 2016.",
    ],
)


c(
    "Hand, Foot and Mouth Disease",
    "Hand, foot and mouth disease is a common, mild viral illness of infants and young children caused by enteroviruses, most often coxsackievirus A16 and, in some outbreaks, enterovirus A71. It is characterized by fever, painful mouth sores, and a rash of the hands and feet, and it is highly contagious. The disease is usually self-limited, and complications are rare, although enterovirus A71 infection can occasionally cause severe neurologic disease.",
    [
        "Fever, often low-grade, and a mild sore throat are early symptoms.",
        "Painful blisters and ulcers in the mouth, on the tongue, gums, and inside the cheeks, which may interfere with eating and drinking.",
        "A rash of small, flat red spots, sometimes with blisters, appears on the palms, soles, and occasionally the buttocks.",
        "The rash may also occur on the knees and elbows, and blisters do not usually itch.",
        "Reduced appetite, irritability, and fussiness are common in young children.",
        "In rare severe cases, especially with enterovirus A71, neurologic symptoms such as headache, stiff neck, and weakness occur.",
    ],
    [
        "Coxsackievirus A16 causes most cases in the United States.",
        "Enterovirus A71 can cause outbreaks and is associated with more severe neurologic complications.",
        "Other enteroviruses, including coxsackievirus A6, cause atypical presentations with widespread blisters.",
        "Transmission occurs through respiratory droplets, saliva, blister fluid, and feces.",
        "The virus spreads readily in childcare settings and households, and the incubation period is three to six days.",
        "The disease is most common in children under five, though adults can be affected.",
    ],
    [
        "Diagnosis is clinical, based on the typical fever, mouth sores, and rash.",
        "Laboratory testing is not usually needed.",
        "Viral culture or polymerase chain reaction of throat swabs, blister fluid, or stool can confirm the diagnosis in outbreaks or severe cases.",
        "The rash and mouth lesions help distinguish hand, foot and mouth disease from other childhood exanthems.",
    ],
    [
        "Treatment is supportive, with fluids, soft foods, and pain relief with acetaminophen or ibuprofen.",
        "Avoidance of acidic or spicy foods reduces mouth pain.",
        "Oral topical anesthetics may be used in older children.",
        "There is no specific antiviral treatment.",
        "Dehydration from poor oral intake may require medical evaluation and, rarely, intravenous fluids.",
        "Severe cases with neurologic features require hospital care and close monitoring.",
    ],
    [
        "Frequent hand washing, especially after diaper changes, reduces spread.",
        "Cleaning of contaminated surfaces and toys is recommended.",
        "Children should stay home while febrile or while blisters are open and draining.",
        "There is no vaccine against the common causes of hand, foot and mouth disease.",
    ],
    [
        "A child who cannot drink, shows signs of dehydration, or has severe mouth pain warrants evaluation.",
        "A high fever, lethargy, stiff neck, rapid breathing, or weakness requires prompt or emergency care.",
        "Pregnant women exposed to the disease should seek advice from their obstetric provider.",
    ],
    [
        "Roseola",
        "Common cold",
        "Herpangina",
        "Fever",
        "Dehydration",
        "Stomatitis",
    ],
    [
        "MedlinePlus. Hand, Foot and Mouth Disease. U.S. National Library of Medicine. Available at: https://medlineplus.gov/handfootmouthdisease.html",
        "Centers for Disease Control and Prevention. Hand, foot, and mouth disease (HFMD): Clinical overview. Available at: https://www.cdc.gov/hand-foot-mouth/",
        "Ooi MH, et al. Clinical features, diagnosis, and management of enterovirus 71. \\textit{Lancet Neurol}. 2010.",
    ],
)


c(
    "Molluscum Contagiosum",
    "Molluscum contagiosum is a common, contagious viral infection of the skin caused by the molluscum contagiosum virus, a member of the poxvirus family. It is characterized by small, firm, dome-shaped, pearly papules with a central dimple, and it most often affects children, sexually active adults, and immunocompromised individuals. The lesions are usually self-limited and resolve within months to two years without scarring, though they can persist and spread in immunocompromised hosts.",
    [
        "Small, firm, dome-shaped papules, 2 to 5 mm in diameter, with a pearly or flesh-colored appearance and a central dimple.",
        "Lesions may be single or grouped and occur on the face, trunk, arms, and legs in children.",
        "In adults, lesions are often on the genitals, lower abdomen, and thighs, reflecting transmission by skin-to-skin contact.",
        "Mild itching and, occasionally, surrounding inflammation or dermatitis occur.",
        "Scratching can spread the virus to other sites (auto-inoculation).",
        "In immunocompromised individuals, lesions can be numerous, large, and persistent.",
    ],
    [
        "Molluscum contagiosum virus is the cause, and humans are the only host.",
        "Transmission occurs through direct skin-to-skin contact, including sexual contact, and through fomites such as towels and shared equipment.",
        "Auto-inoculation spreads lesions to other body sites.",
        "Children, sexually active adults, and immunocompromised persons are at highest risk.",
        "The incubation period ranges from two weeks to six months.",
    ],
    [
        "Diagnosis is clinical, based on the characteristic appearance of the papules with central umbilication.",
        "No laboratory testing is usually needed.",
        "Dermoscopy reveals the central pore and can help confirm the diagnosis.",
        "In atypical or immunocompromised cases, biopsy or polymerase chain reaction testing may be used.",
    ],
    [
        "Lesions usually resolve spontaneously within six to eighteen months, and observation may be appropriate.",
        "Topical therapies include salicylic acid, cantharidin, and topical retinoids.",
        "Cryotherapy, curettage, and laser therapy physically remove lesions.",
        "These destructive treatments can be painful and are avoided in young children when possible.",
        "In immunocompromised patients, lesions often require repeated treatment, and antiretroviral therapy in HIV improves resolution.",
        "Treatment of coexisting dermatitis and prevention of auto-inoculation are important.",
    ],
    [
        "Frequent hand washing and avoiding sharing towels and personal items reduce spread.",
        "Avoiding direct skin contact with lesions, including sexual contact while lesions are present, is recommended.",
        "Covering lesions with clothing or a bandage may reduce spread to others.",
        "There is no vaccine against molluscum contagiosum.",
    ],
    [
        "Lesions that are numerous, painful, infected, or that persist beyond two years warrant evaluation.",
        "Persons with immunocompromise, or those with lesions affecting the eye, should seek assessment.",
        "Redness, swelling, pus, or fever suggesting secondary infection requires care.",
    ],
    [
        "Common warts",
        "Genital warts",
        "Chickenpox",
        "Herpes simplex",
        "Folliculitis",
        "HIV",
    ],
    [
        "MedlinePlus. Molluscum Contagiosum. U.S. National Library of Medicine. Available at: https://medlineplus.gov/molluscumcontagiosum.html",
        "Nguyen HP, et al. Treatment of molluscum contagiosum. \\textit{Am J Clin Dermatol}. 2014.",
        "van der Wouden JC, et al. Interventions for cutaneous molluscum contagiosum. \\textit{Cochrane Database Syst Rev}. 2017.",
    ],
)


c(
    "Enuresis",
    "Enuresis is the repeated voiding of urine into the bed or clothing, occurring at least twice a week for at least three consecutive months, in a child who is at an age when continence is expected, usually five years or older. It is classified as primary, when a child has never achieved dryness, and secondary, when it follows a period of at least six months of dryness. Nocturnal enuresis, or bedwetting, is the most common form and affects about 5 to 10\\% of seven-year-olds. Most children outgrow it, and the condition is not caused by laziness or emotional problems.",
    [
        "Involuntary voiding during sleep (nocturnal enuresis) is the most common presentation.",
        "Diurnal enuresis involves daytime urinary leakage, which may indicate a voiding disorder or an underlying medical condition.",
        "Bedwetting that is frequent and persistent, and that affects the child's or family's quality of life.",
        "Secondary enuresis can be associated with emotional stress, a new life event, or an underlying illness.",
        "Warning symptoms, including painful urination, excessive thirst, poor stream, constipation, or new neurologic symptoms, suggest an organic cause.",
    ],
    [
        "Primary nocturnal enuresis is multifactorial, with genetic predisposition, delayed bladder maturation, and reduced nighttime antidiuretic hormone secretion.",
        "A family history of bedwetting is common.",
        "Deep sleep and a small functional bladder capacity contribute.",
        "Constipation is a common and treatable association.",
        "Secondary enuresis may be triggered by stress, abuse, family disruption, or a new sibling.",
        "Organic causes include urinary tract infection, diabetes, diabetes insipidus, obstructive uropathy, and, rarely, neurologic disease.",
    ],
    [
        "Diagnosis is clinical, based on the history, a urinalysis, and a physical examination.",
        "A urine dipstick or urinalysis screens for infection, diabetes, and kidney disease.",
        "Assessment for constipation, encopresis, and behavioral and emotional factors is important.",
        "A voiding diary documenting urine output and wetting patterns guides management.",
        "Urodynamic studies and imaging are reserved for children with daytime symptoms, structural abnormalities, or neurologic signs.",
    ],
    [
        "Behavioral interventions include a regular voiding schedule, adequate daytime fluids, and avoidance of caffeine.",
        "A reward system and a moisture alarm, which awakens the child when wetting begins, are effective first-line treatments.",
        "Desmopressin, an antidiuretic hormone analogue, reduces nighttime urine production and is effective in the short term.",
        "Treatment of constipation, with laxatives and diet, often improves enuresis.",
        "Imipramine and anticholinergic medications are alternatives under specialist guidance.",
        "Reassurance, positive reinforcement, and avoidance of punishment are essential.",
    ],
    [
        "Most cases of primary enuresis cannot be prevented.",
        "Ensuring regular daytime voiding and adequate, early fluid intake may reduce nighttime wetting.",
        "Avoiding caffeine and treating constipation reduce associated symptoms.",
        "Early, nonjudgmental management prevents the low self-esteem associated with bedwetting.",
    ],
    [
        "Enuresis that persists, causes distress, or is not responding to first-line treatment warrants evaluation.",
        "Bedwetting with painful urination, excessive thirst, weight loss, or a poor stream requires assessment.",
        "New daytime wetting, or bedwetting that recurs after a long dry period, should be evaluated.",
    ],
    [
        "Urinary tract infection",
        "Diabetes",
        "Constipation",
        "Sleep disorders",
        "ADHD",
        "Kidney disease",
    ],
    [
        "MedlinePlus. Bedwetting. U.S. National Library of Medicine. Available at: https://medlineplus.gov/bedwetting.html",
        "Nevéus T, et al. Evaluation and treatment of enuresis: An international evidence-based update. \\textit{Acta Paediatr}. 2010.",
        "American Academy of Pediatrics. Clinical practice guideline for evaluation and management of primary nocturnal enuresis. 2019.",
    ],
)


c(
    "Allergic Rhinitis",
    "Allergic rhinitis, commonly called hay fever, is an immunoglobulin E-mediated inflammatory response of the nasal mucosa to inhaled allergens, characterized by sneezing, rhinorrhea, nasal congestion, and itching. It is one of the most common chronic conditions, affecting 10 to 30\\% of adults and up to 40\\% of children. It is classified as seasonal, when caused by outdoor allergens such as pollen, or perennial, when caused by indoor allergens such as dust mites, animal dander, and mold. Allergic rhinitis significantly impairs quality of life and is strongly associated with asthma and conjunctivitis.",
    [
        "Sneezing, rhinorrhea, and nasal congestion are the hallmark symptoms.",
        "Nasal, ocular, and palatal itching are common.",
        "Watery, itchy, red eyes (allergic conjunctivitis) frequently accompany nasal symptoms.",
        "Postnasal drip, cough, and throat clearing occur.",
        "Reduced sense of smell, fatigue, and impaired sleep and concentration are common.",
        "Some individuals develop sinus pain, headache, and pressure from congestion.",
    ],
    [
        "Inhaled allergens trigger the immune response, including tree, grass, and weed pollen in seasonal disease.",
        "Perennial triggers include dust mites, pet dander, cockroach debris, and molds.",
        "A genetic predisposition and family history of allergic disease increase the risk.",
        "Occupational exposures, including laboratory animals and wood dust, can cause rhinitis.",
        "The presence of other atopic diseases, including asthma and eczema, is associated.",
    ],
    [
        "Diagnosis is clinical, based on the history of symptoms and their timing and triggers.",
        "Examination may reveal a pale, boggy nasal mucosa, clear discharge, and allergic shiners.",
        "Skin prick testing or allergen-specific serum immunoglobulin E testing identifies sensitization.",
        "A trial of intranasal corticosteroids can support the diagnosis by response.",
        "Allergic rhinitis is distinguished from nonallergic rhinitis and other causes of nasal congestion.",
    ],
    [
        "Allergen avoidance is the first step, including pollen avoidance and measures to reduce dust mites and pet dander.",
        "Intranasal corticosteroids are the most effective medical therapy and are first-line.",
        "Second-generation oral antihistamines relieve sneezing and itching.",
        "Leukotriene receptor antagonists and intranasal antihistamines are additional options.",
        "Oral and intranasal decongestants are used short term.",
        "Allergen immunotherapy, by subcutaneous injection or sublingual tablet, provides disease-modifying treatment for selected patients.",
        "Saline nasal irrigation reduces congestion and clears allergens.",
    ],
    [
        "Reducing exposure to pollen, including closing windows and showering after outdoor activity, helps seasonal disease.",
        "Encasing mattresses and pillows, washing bedding in hot water, and controlling humidity reduce dust mites.",
        "Minimizing contact with pets and using high-efficiency particulate air filters reduce indoor allergens.",
        "There is no reliable way to prevent the development of allergic rhinitis.",
        "Early treatment of symptoms prevents complications, including sinusitis and asthma exacerbations.",
    ],
    [
        "Symptoms that are severe, persistent, or that interfere with sleep, school, or work warrant evaluation.",
        "Difficulty breathing, wheezing, or chest tightness requires prompt care.",
        "Headache, facial pain, or fever suggesting sinus infection requires assessment.",
    ],
    [
        "Asthma",
        "Allergic conjunctivitis",
        "Sinusitis",
        "Nasal polyps",
        "Eczema",
        "Common cold",
    ],
    [
        "MedlinePlus. Allergic Rhinitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/allergicrhinitis.html",
        "Seidman MD, et al. Clinical practice guideline: Allergic rhinitis. \\textit{Otolaryngol Head Neck Surg}. 2015.",
        "Wheatley LM, Togias A. Clinical practice: Allergic rhinitis. \\textit{N Engl J Med}. 2015.",
    ],
)


c(
    "Heat Stroke and Heat Exhaustion",
    "Heat stroke and heat exhaustion are heat-related illnesses caused by exposure to high environmental temperature and inadequate cooling. Heat exhaustion, characterized by heavy sweating, weakness, and dizziness, is less severe and reversible with cooling and rehydration. Heat stroke, the most severe form, is defined by hyperthermia, a core temperature above 40\\textdegree C (104\\textdegree F), and central nervous system dysfunction, and it is a life-threatening medical emergency. Classic heat stroke occurs in the very young, the elderly, and the chronically ill, while exertional heat stroke occurs in athletes and workers during intense activity.",
    [
        "Heat exhaustion causes heavy sweating, weakness, fatigue, dizziness, headache, nausea, and vomiting.",
        "The skin is cool and clammy, and muscle cramps may occur.",
        "Heat stroke causes a core temperature above 40\\textdegree C, hot dry skin, and altered mental status, including confusion, agitation, or seizures.",
        "Exertional heat stroke may present with sweating persisting, rather than hot dry skin.",
        "Loss of consciousness, seizures, and, without treatment, multiorgan failure and death can occur.",
        "Rhabdomyolysis, acute kidney injury, and coagulopathy are complications of severe heat stroke.",
    ],
    [
        "High environmental temperature and humidity exceed the body's ability to dissipate heat.",
        "Strenuous physical activity in hot conditions causes exertional heat illness.",
        "Dehydration reduces the capacity to sweat and cool.",
        "The very young, the elderly, and people with chronic illness, including heart disease, are at higher risk.",
        "Certain medications, including diuretics, anticholinergics, and some psychotropics, impair thermoregulation.",
        "Obesity, alcohol, and lack of acclimatization increase susceptibility.",
    ],
    [
        "Diagnosis is clinical, based on exposure history, core temperature, and mental status.",
        "Heat stroke requires a core temperature above 40\\textdegree C with central nervous system dysfunction.",
        "Laboratory testing evaluates renal function, electrolytes, muscle enzymes, and coagulation.",
        "Blood cultures and other tests are performed if infection is suspected.",
        "Heat stroke is distinguished from other causes of hyperthermia and altered mental status, including infection, drug toxicity, and thyroid storm.",
    ],
    [
        "Heat exhaustion is treated with rest in a cool place, removal of excess clothing, and oral rehydration.",
        "Heat stroke is a medical emergency requiring immediate active cooling and rapid transport to hospital.",
        "Active cooling includes cold water immersion, ice packs to the neck, axillae, and groin, and evaporative cooling.",
        "Intravenous fluids are given to restore hydration and support circulation.",
        "Cooling is continued until the core temperature falls below 39\\textdegree C.",
        "Complications, including rhabdomyolysis, acute kidney injury, and coagulopathy, are managed in an intensive care setting.",
    ],
    [
        "Avoiding strenuous activity during the hottest part of the day and taking frequent rest breaks in the shade reduce risk.",
        "Adequate hydration before, during, and after activity in the heat is essential.",
        "Acclimatization to heat over one to two weeks reduces susceptibility.",
        "Dressing in light, loose clothing and using fans or air conditioning help cool the body.",
        "Never leaving children or vulnerable adults in parked cars, even briefly, is critical.",
        "Monitoring of vulnerable individuals during heat waves, with scheduled cooling and hydration, is recommended.",
    ],
    [
        "Any heat exposure with altered mental status, a temperature above 104\\textdegree F, or collapse is a medical emergency.",
        "Symptoms that do not improve with rest, cooling, and rehydration within about an hour warrant evaluation.",
        "Inability to take fluids, vomiting, or signs of dehydration require assessment.",
    ],
    [
        "Dehydration",
        "Heat cramps",
        "Sunburn",
        "Hyperthermia",
        "Fever",
        "Stroke",
    ],
    [
        "MedlinePlus. Heat Exhaustion and Heat Stroke. U.S. National Library of Medicine. Available at: https://medlineplus.gov/heatillness.html",
        "Bouchama A, et al. Classic and exertional heatstroke. \\textit{Nat Rev Dis Primers}. 2022.",
        "Centers for Disease Control and Prevention. Extreme heat and heat-related illness: Clinical guidance. 2024.",
    ],
)


c(
    "Diabetic Ketoacidosis",
    "Diabetic ketoacidosis is an acute, life-threatening complication of diabetes characterized by hyperglycemia, metabolic acidosis, and ketosis. It occurs most often in type 1 diabetes, either at initial presentation or during periods of illness, missed insulin, or stress, and it can also occur in type 2 diabetes under severe stress. Diabetic ketoacidosis results from absolute or relative insulin deficiency and counterregulatory hormone excess, which drive lipolysis and the production of ketoacids. Prompt recognition and treatment are essential to reduce morbidity and mortality.",
    [
        "Polyuria, polydipsia, and weight loss are common early symptoms.",
        "Nausea, vomiting, and abdominal pain occur frequently.",
        "Deep, rapid breathing (Kussmaul respirations) and a fruity breath odor reflect metabolic acidosis.",
        "Altered mental status, from drowsiness and confusion to coma, indicates severe disease.",
        "Dehydration causes dry mouth, sunken eyes, and low blood pressure.",
        "Hypokalemia and other electrolyte abnormalities can cause cardiac arrhythmias.",
    ],
    [
        "Insulin deficiency, absolute in type 1 diabetes or relative during severe stress in type 2 diabetes, is the fundamental cause.",
        "Counterregulatory hormones, including glucagon, cortisol, and catecholamines, promote gluconeogenesis and lipolysis.",
        "Missed or inadequate insulin doses are the most common precipitant in established diabetes.",
        "Infection, including pneumonia and urinary tract infection, is a frequent trigger.",
        "Acute illness, surgery, trauma, myocardial infarction, and stroke can precipitate ketoacidosis.",
        "New-onset type 1 diabetes often presents with diabetic ketoacidosis.",
    ],
    [
        "Diagnosis requires hyperglycemia, typically a blood glucose above 250 mg/dL, metabolic acidosis with a pH below 7.3, and ketosis.",
        "Blood glucose and point-of-care ketone measurements are performed urgently.",
        "Arterial or venous blood gas analysis confirms metabolic acidosis.",
        "Serum electrolytes, particularly potassium, and renal function are measured.",
        "Testing for the precipitating cause, including infection, is performed.",
        "Anion gap metabolic acidosis, elevated osmolarity, and leukocytosis are common findings.",
    ],
    [
        "Diabetic ketoacidosis is treated in hospital, often in an intensive care setting.",
        "Intravenous fluids restore intravascular volume and correct dehydration.",
        "Insulin, given by continuous intravenous infusion, corrects hyperglycemia and suppresses ketogenesis.",
        "Potassium replacement is essential and is guided by serial potassium measurements.",
        "The precipitating cause, including infection, is identified and treated.",
        "Bicarbonate is rarely indicated and only for severe acidosis.",
        "Transition to subcutaneous insulin occurs once the acidosis resolves, and education is provided to prevent recurrence.",
    ],
    [
        "Patient education about sick-day management, including never stopping insulin and testing glucose and ketones during illness, reduces episodes.",
        "Scheduled monitoring and prompt adjustment of insulin doses prevent many cases.",
        "Recognition and early treatment of infection and other precipitating illnesses are important.",
        "Insulin pump users need contingency plans for pump failure.",
        "Continuous glucose monitoring and structured education reduce ketoacidosis risk.",
    ],
    [
        "A person with diabetes who develops persistent vomiting, abdominal pain, or difficulty breathing requires urgent care.",
        "Any suspicion of diabetic ketoacidosis, including very high blood glucose with ketones and feeling unwell, warrants emergency evaluation.",
        "People with known diabetes should test for ketones when unwell, especially with fever, vomiting, or high glucose.",
    ],
    [
        "Diabetes",
        "Diabetes type 1",
        "Diabetes complications",
        "Hypoglycemia",
        "Sepsis",
        "Hyperosmolar hyperglycemic state",
    ],
    [
        "MedlinePlus. Diabetic Ketoacidosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/diabeticketoacidosis.html",
        "American Diabetes Association. Standards of care in diabetes: Diabetes-related complications and diabetes in the hospital. \\textit{Diabetes Care}. 2025.",
        "Dhatariya KK, et al. Diabetic ketoacidosis. \\textit{Nat Rev Dis Primers}. 2020.",
    ],
)


c(
    "Pressure Ulcer",
    "A pressure ulcer, also called a bedsore or decubitus ulcer, is a localized injury to the skin and underlying tissue caused by prolonged pressure, usually over a bony prominence. It occurs most often in older, immobile, or chronically ill individuals and is a significant cause of morbidity, pain, and prolonged hospitalization. Pressure ulcers are staged from stage 1, nonblanchable erythema, to stage 4, full-thickness tissue loss, and may also be unstageable or deep tissue injury. They are largely preventable with risk assessment and appropriate repositioning and skin care.",
    [
        "Stage 1 ulcers present as nonblanchable erythema over a bony prominence in intact skin.",
        "Stage 2 ulcers are partial-thickness loss with a shallow open wound or intact or ruptured blister.",
        "Stage 3 ulcers involve full-thickness loss with visible subcutaneous fat, and stage 4 ulcers expose bone, tendon, or muscle.",
        "Unstageable ulcers are covered by slough or eschar, obscuring the depth.",
        "Pain, which may be severe, and local tenderness occur, though sensation may be reduced in some patients.",
        "Infection causes purulent discharge, odor, increased warmth, and, in severe cases, fever and sepsis.",
    ],
    [
        "Prolonged pressure over bony prominences, including the sacrum, heels, hips, and elbows, is the primary cause.",
        "Immobility from illness, surgery, or neurologic disease increases risk.",
        "Shear and friction forces contribute to tissue injury.",
        "Moisture from incontinence and perspiration macerates the skin.",
        "Malnutrition, underweight, and dehydration impair tissue healing and resistance.",
        "Advanced age, diabetes, vascular disease, and immunosuppression increase susceptibility.",
    ],
    [
        "Diagnosis is clinical, based on inspection of the skin over pressure-prone areas.",
        "Risk assessment using validated tools, including the Braden scale, identifies at-risk patients.",
        "Pressure ulcers are staged at initial assessment and with each dressing change.",
        "Assessment of pain, infection, and nutritional status is part of the evaluation.",
        "Imaging, including ultrasound or magnetic resonance imaging, is used when deep tissue injury or osteomyelitis is suspected.",
        "Wound culture is performed when infection is suspected.",
    ],
    [
        "Pressure redistribution with regular repositioning, every two hours in bed, and specialized support surfaces, including pressure-relieving mattresses and cushions, is central.",
        "Skin care includes keeping the skin clean, dry, and moisturized, and protecting it from incontinence.",
        "Cleansing and appropriate dressings, including hydrocolloids and foams, promote healing.",
        "Debridement of necrotic tissue, by sharp, enzymatic, or autolytic methods, is performed as appropriate.",
        "Infection is treated with topical or systemic antibiotics guided by culture.",
        "Optimizing nutrition, with protein and calorie supplementation, supports healing.",
        "Pain management and treatment of underlying conditions are essential.",
    ],
    [
        "Routine risk assessment and skin inspection identify at-risk individuals early.",
        "Regular repositioning and use of pressure-relieving surfaces are the most effective preventive measures.",
        "Maintaining skin hygiene and moisture balance prevents breakdown.",
        "Adequate nutrition and hydration support tissue integrity.",
        "Early mobilization and physical activity reduce pressure-related injury.",
        "Education of patients and caregivers about repositioning and skin care is essential.",
    ],
    [
        "Any nonblanching erythema or skin break over a bony prominence in an at-risk person warrants evaluation.",
        "Wounds with signs of infection, including purulence, odor, increasing pain, or fever, require prompt care.",
        "An enlarging or nonhealing wound, or exposure of bone, requires specialist assessment.",
    ],
    [
        "Diabetic foot ulcers",
        "Peripheral neuropathy",
        "Sepsis",
        "Malnutrition",
        "Osteomyelitis",
        "Burns",
    ],
    [
        "MedlinePlus. Bedsores. U.S. National Library of Medicine. Available at: https://medlineplus.gov/bedsores.html",
        "European Pressure Ulcer Advisory Panel, National Pressure Injury Advisory Panel, and Pan Pacific Pressure Injury Alliance. Prevention and treatment of pressure ulcers/injuries: Clinical practice guideline. 2019.",
        "Chou R, et al. Pressure ulcer risk assessment and prevention: Comparative effectiveness review. \\textit{Ann Intern Med}. 2013.",
    ],
)


c(
    "Contact Dermatitis",
    "Contact dermatitis is an inflammatory skin reaction caused by direct contact with an irritant or allergen. Irritant contact dermatitis, the most common form, results from damage to the skin barrier by substances such as soaps, solvents, and acids, while allergic contact dermatitis is a delayed-type hypersensitivity reaction to an allergen, including poison ivy, nickel, and fragrances. The condition is common across all ages and occupations, and treatment centers on identifying and avoiding the offending substance.",
    [
        "Itching, redness, swelling, and a burning or stinging sensation in the affected area.",
        "Blisters and weeping, oozing lesions occur in acute allergic contact dermatitis.",
        "Dry, scaling, and thickened skin develop in chronic or repeated exposure.",
        "The rash is confined to the area of contact, although allergens can be transferred to other sites.",
        "Allergic contact dermatitis typically appears 12 to 72 hours after exposure, while irritant reactions are usually immediate.",
        "Linear streaks of blisters are characteristic of poison ivy and other plant allergens.",
    ],
    [
        "Irritants include soaps, detergents, solvents, acids, alkalis, and friction, which damage the skin barrier directly.",
        "Common allergens include urushiol in poison ivy, oak, and sumac, and nickel in jewelry and clothing fasteners.",
        "Fragrances, preservatives, hair dyes, and rubber accelerators are frequent allergens.",
        "Occupational exposures, including chemicals and wet work, cause chronic hand dermatitis.",
        "Repeated exposure to an allergen can induce sensitization over time.",
        "Genetic factors, including filaggrin mutations, increase susceptibility to irritant dermatitis.",
    ],
    [
        "Diagnosis is clinical, based on the history of exposure and the distribution of the rash.",
        "A detailed history of products, plants, medications, and occupation is essential.",
        "Patch testing identifies specific allergens in allergic contact dermatitis.",
        "A skin biopsy may be performed when the diagnosis is uncertain.",
        "Contact dermatitis is distinguished from atopic dermatitis, seborrheic dermatitis, and other eczemas.",
    ],
    [
        "Avoidance of the identified irritant or allergen is the cornerstone of treatment.",
        "Topical corticosteroids reduce inflammation and itching.",
        "Cool compresses and oral antihistamines provide symptomatic relief.",
        "Severe or widespread reactions may require systemic corticosteroids.",
        "Emollients and barrier creams protect the skin and restore the barrier.",
        "Treatment of secondary infection, if present, is important.",
    ],
    [
        "Avoidance of known irritants and allergens prevents recurrence.",
        "Protective gloves and clothing reduce occupational and household exposure.",
        "Prompt washing of skin after exposure to plants such as poison ivy can prevent or limit the reaction.",
        "Using fragrance-free and hypoallergenic products reduces risk in susceptible individuals.",
        "There is no reliable way to prevent the development of contact allergy.",
    ],
    [
        "A rash that is severe, widespread, painful, or blistering warrants evaluation.",
        "Signs of secondary infection, including increasing pain, pus, or fever, require care.",
        "Facial, genital, or eye involvement, or a reaction that spreads rapidly, warrants prompt assessment.",
    ],
    [
        "Atopic dermatitis",
        "Seborrheic dermatitis",
        "Eczema",
        "Dermatitis",
        "Allergy",
        "Cellulitis",
    ],
    [
        "MedlinePlus. Contact Dermatitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/contactdermatitis.html",
        "Nosbaum A, et al. Allergic and irritant contact dermatitis. \\textit{BMJ}. 2023.",
        "Mowad CM, et al. Allergic contact dermatitis: A review. \\textit{JAMA}. 2016.",
    ],
)


c(
    "Tension Headache",
    "Tension headache is the most common type of primary headache, characterized by a bilateral, pressing or tightening, nonpulsatile pain of mild to moderate intensity that is not aggravated by routine physical activity. It affects a large majority of people at some time, with a lifetime prevalence of 30 to 78\\%, and is more common in women. Tension headaches may be episodic or chronic, and although they are not dangerous, they can impair quality of life and are often confused with migraine.",
    [
        "Bilateral, pressing or tightening, nonpulsatile head pain, often described as a band around the head.",
        "Pain is mild to moderate in intensity and not worsened by routine physical activity.",
        "There is no nausea or vomiting, although photophobia or phonophobia may occur in chronic forms.",
        "Episodic tension headache lasts 30 minutes to seven days, while chronic tension headache occurs on 15 or more days per month.",
        "Scalp, neck, and shoulder muscle tenderness is common.",
    ],
    [
        "The cause is not fully understood; muscle tension and altered pain processing are implicated.",
        "Stress, anxiety, and depression are associated with tension-type headache.",
        "Poor posture and prolonged positioning, including desk work and smartphone use, contribute.",
        "Sleep deprivation, fatigue, and skipping meals are triggers.",
        "Dehydration, caffeine, alcohol, and bright or flickering light can trigger attacks.",
        "Clenching of the jaw and bruxism may be associated.",
    ],
    [
        "Diagnosis is clinical, based on the International Classification of Headache Disorders criteria.",
        "A careful headache history, including frequency, duration, character, and triggers, is essential.",
        "Neurologic examination is normal in tension-type headache.",
        "Neuroimaging is not routinely indicated but is considered when red flags are present.",
        "Red flags include sudden severe headache, focal neurologic deficits, fever, and a change in headache pattern.",
    ],
    [
        "Over-the-counter analgesics, including acetaminophen, aspirin, and nonsteroidal anti-inflammatory drugs, are first-line for episodic attacks.",
        "Medication overuse, defined as use on 10 or more days per month, must be avoided.",
        "Stress reduction, relaxation techniques, and regular exercise reduce frequency.",
        "Physiotherapy and treatment of neck and shoulder tension may help.",
        "Chronic tension-type headache may respond to amitriptyline and other preventive medications.",
        "Behavioral therapy, including cognitive behavioral therapy, is effective in chronic forms.",
    ],
    [
        "Regular sleep, meals, and hydration reduce trigger exposure.",
        "Stress management, including mindfulness and relaxation training, lowers frequency.",
        "Limiting screen time and maintaining good posture may reduce neck tension.",
        "Avoiding analgesic overuse prevents medication-overuse headache.",
        "Regular exercise is associated with fewer and less severe attacks.",
    ],
    [
        "A sudden, severe, or thunderclap headache warrants emergency evaluation.",
        "Headache with fever, stiff neck, confusion, or focal neurologic symptoms requires urgent assessment.",
        "Headaches that are new, worsening, or occurring with a change in pattern, especially after age 50, warrant evaluation.",
    ],
    [
        "Migraine",
        "Cluster headache",
        "Headache",
        "Bruxism",
        "Cervical spondylosis",
        "Medication-overuse headache",
    ],
    [
        "MedlinePlus. Tension Headache. U.S. National Library of Medicine. Available at: https://medlineplus.gov/tensionheadache.html",
        "Headache Classification Committee of the International Headache Society. The International Classification of Headache Disorders, 3rd edition. \\textit{Cephalalgia}. 2018.",
        "Bendtsen L, et al. Guidelines for the management of tension-type headache. \\textit{Headache}. 2010.",
    ],
)


c(
    "Septic Arthritis",
    "Septic arthritis, also called infectious arthritis, is an infection of a joint caused by bacteria, fungi, or, rarely, viruses, most commonly affecting a single large joint such as the knee, hip, or shoulder. It is a medical emergency because rapid destruction of articular cartilage can occur within days, leading to permanent joint damage, disability, and, if untreated, sepsis and death. Staphylococcus aureus is the most common cause, and the infection usually reaches the joint through the bloodstream.",
    [
        "Acute onset of severe joint pain, swelling, warmth, and redness.",
        "Marked limitation of movement and inability to bear weight on the affected joint.",
        "Fever, chills, and malaise are common.",
        "The joint is held in a position of comfort, and movement is painful.",
        "Monoarticular involvement is typical, although polyarticular disease occurs in the immunocompromised and those with chronic arthritis.",
        "Neonates and infants may present with fever, irritability, and a pseudoparalysis of the limb.",
    ],
    [
        "Bacteremia with seeding of the joint is the most common route of infection.",
        "Staphylococcus aureus, including methicillin-resistant strains, is the most common organism.",
        "Streptococci and Neisseria gonorrhoeae are important causes, with gonococcal arthritis more common in sexually active young adults.",
        "Direct inoculation occurs through penetrating trauma, surgery, or injection.",
        "Contiguous spread from adjacent osteomyelitis or cellulitis is less common.",
        "Risk factors include preexisting joint disease, rheumatoid arthritis, prosthetic joints, diabetes, and immunosuppression.",
        "Intravenous drug use is associated with infection of the sternoclavicular and sacroiliac joints.",
    ],
    [
        "Diagnosis requires joint aspiration, with synovial fluid analysis for cell count, Gram stain, and culture.",
        "Synovial fluid typically shows an elevated white blood cell count, often above 50,000 per cubic millimeter with a neutrophil predominance.",
        "Blood cultures are obtained and are positive in a substantial proportion of cases.",
        "Imaging includes plain radiographs, which may be normal early, and ultrasound or magnetic resonance imaging for effusion and adjacent infection.",
        "Inflammatory markers, including C-reactive protein and erythrocyte sedimentation rate, are elevated.",
        "Polymerase chain reaction testing of synovial fluid is used in selected cases, including suspected gonococcal infection.",
    ],
    [
        "Septic arthritis requires urgent treatment with drainage of the joint and intravenous antibiotics.",
        "Joint drainage is achieved by needle aspiration, arthroscopic lavage, or open surgical drainage.",
        "Empiric antibiotics cover Staphylococcus and Streptococcus, with adjustment once culture results return.",
        "Antibiotic therapy is continued for two to four weeks or longer depending on the organism and response.",
        "Analgesics and joint rest are provided, followed by gradual mobilization and physical therapy.",
        "The underlying cause of bacteremia, including endocarditis, is identified and treated.",
    ],
    [
        "Prompt treatment of bacteremia and infections reduces the risk of joint seeding.",
        "Prophylactic antibiotics are used before joint surgery and in at-risk procedures.",
        "Good skin care and management of breaks in the skin reduce direct infection.",
        "There is no reliable way to prevent septic arthritis in all cases.",
        "Early recognition and treatment of a painful, swollen joint are essential to prevent joint damage.",
    ],
    [
        "A painful, swollen, hot, or immobile joint, especially with fever, requires urgent evaluation.",
        "Any suspicion of septic arthritis is a medical emergency and warrants immediate assessment.",
        "A person with a prosthetic joint who develops joint pain and swelling should be evaluated promptly.",
    ],
    [
        "Osteomyelitis",
        "Cellulitis",
        "Rheumatoid arthritis",
        "Osteoarthritis",
        "Gout",
        "Endocarditis",
    ],
    [
        "MedlinePlus. Septic Arthritis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/septicarthritis.html",
        "Mathews CJ, et al. Management of septic arthritis: A systematic review. \\textit{Ann Rheum Dis}. 2010.",
        "Ross JJ. Septic arthritis of native joints. \\textit{Infect Dis Clin North Am}. 2017.",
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
