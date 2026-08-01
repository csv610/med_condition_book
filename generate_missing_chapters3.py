#!/usr/bin/env python3
"""Generate a third batch of missing condition chapters for the Medical Conditions reference book."""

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
    "Rosacea",
    "Rosacea is a chronic inflammatory skin disorder of the central face characterized by flushing, erythema, papules and pustules, telangiectasia, and, in some patients, ocular involvement and rhinophyma. It is a common condition, affecting an estimated 10\\% of the population, most often fair-skinned middle-aged adults. Rosacea is not curable but is controllable with treatment, and its triggers vary among individuals.",
    [
        "Transient flushing and persistent erythema of the cheeks, nose, chin, and forehead are early features.",
        "Telangiectasia, visible dilated blood vessels, develops over time.",
        "Inflammatory papules and pustules occur, which may be mistaken for acne.",
        "Ocular rosacea causes burning, tearing, dryness, foreign-body sensation, and blepharitis.",
        "Rhinophyma, thickening of the nasal skin, occurs predominantly in men with long-standing disease.",
    ],
    [
        "The exact cause is unknown; an interplay of genetic predisposition, abnormal innate immunity, and neurovascular dysregulation is implicated.",
        "Triggers include sun exposure, heat, hot drinks, spicy foods, alcohol, and emotional stress.",
        "The Demodex mite and cutaneous microorganisms may contribute to inflammation.",
        "Risk factors include fair skin, family history, and a tendency to flush.",
        "Smoking and certain skin care products can worsen symptoms.",
    ],
    [
        "Diagnosis is clinical, based on the presence of persistent facial erythema and flushing with or without papules, pustules, or ocular features.",
        "No confirmatory laboratory testing exists.",
        "Dermoscopy may help distinguish rosacea from other facial dermatoses.",
        "Assessment of ocular symptoms and examination of the eyelids are part of the evaluation.",
    ],
    [
        "Trigger avoidance, gentle skin care, and daily broad-spectrum sunscreen are foundational.",
        "Topical brimonidine and oxymetazoline reduce persistent erythema.",
        "Topical metronidazole, azelaic acid, ivermectin, and sodium sulfacetamide treat papules and pustules.",
        "Oral antibiotics, including doxycycline and minocycline, control inflammatory lesions.",
        "Oral isotretinoin is used for severe or refractory cases.",
        "Laser and intense pulsed light therapy reduce telangiectasia and redness, and surgery or laser treats rhinophyma.",
        "Ocular rosacea is managed with lid hygiene, artificial tears, and oral antibiotics when needed.",
    ],
    [
        "Daily use of broad-spectrum sunscreen and sun avoidance reduce flares.",
        "Avoidance of personal triggers, including alcohol, spicy food, and extreme temperatures, prevents exacerbations.",
        "Gentle cleansing and avoidance of irritating skin care products protect the skin barrier.",
    ],
    [
        "Persistent or progressive facial redness, burning, or worsening lesions warrant evaluation and treatment.",
        "Eye symptoms, including pain, redness, or visual change, require prompt ophthalmologic assessment.",
    ],
    [
        "Acne",
        "Seborrheic dermatitis",
        "Perioral dermatitis",
        "Contact dermatitis",
        "Systemic lupus erythematosus",
        "Demodicosis",
    ],
    [
        "MedlinePlus. Rosacea. U.S. National Library of Medicine. Available at: https://medlineplus.gov/rosacea.html",
        "van Zuuren EJ, et al. Interventions for rosacea based on the phenotype approach: An updated systematic review. \\textit{Br J Dermatol}. 2019.",
        "Gallo RL, et al. Standard classification and pathophysiology of rosacea: The 2017 update. \\textit{J Am Acad Dermatol}. 2018.",
    ],
)


c(
    "Hives",
    "Hives, or urticaria, is a common skin condition characterized by pruritic, erythematous, raised wheals that blanch with pressure and resolve within 24 hours. It results from mast cell degranulation and histamine release. Urticaria is classified as acute, lasting less than six weeks, or chronic when it persists beyond six weeks, and the underlying cause is often not identified. Severe cases may be accompanied by angioedema and, rarely, anaphylaxis.",
    [
        "Pruritic, raised, pale-centered wheals with surrounding erythema of variable size and shape.",
        "Lesions appear suddenly, migrate, and typically resolve within 24 hours without scarring.",
        "Angioedema, deeper swelling of the eyelids, lips, tongue, hands, and genitalia, may accompany hives.",
        "Dermatographism, wheals induced by stroking the skin, is common.",
        "Chronic urticaria causes recurrent episodes over weeks to months with significant sleep and quality-of-life impact.",
    ],
    [
        "Acute urticaria is often triggered by infection, foods, medications, insect stings, or latex.",
        "Common triggers include antibiotics, aspirin and nonsteroidal anti-inflammatory drugs, nuts, shellfish, and eggs.",
        "Chronic spontaneous urticaria is frequently idiopathic, with autoimmune mechanisms implicated in a substantial proportion.",
        "Physical urticarias are induced by cold, heat, pressure, sunlight, water, or exercise.",
        "Stress, heat, alcohol, and tight clothing can exacerbate symptoms.",
    ],
    [
        "Diagnosis is clinical, based on the characteristic transient wheals.",
        "A detailed history of triggers, duration, and associated symptoms, including angioedema and anaphylaxis, is essential.",
        "Provocation testing may identify physical urticarias.",
        "Allergy testing is of limited value in chronic spontaneous urticaria.",
        "Recurrent angioedema without hives warrants evaluation for hereditary or acquired C1 inhibitor deficiency.",
    ],
    [
        "Avoidance of identified triggers and removal of culprit medications are the first steps.",
        "Second-generation H1 antihistamines are first-line and are taken regularly, with dose escalation as needed.",
        "Short courses of oral corticosteroids are used for severe acute flares.",
        "Chronic urticaria that is refractory to antihistamines is treated with omalizumab, an anti-IgE monoclonal antibody.",
        "Cyclosporine is an option for severe refractory disease under specialist care.",
        "Anaphylaxis is treated as an emergency with intramuscular epinephrine.",
    ],
    [
        "Avoidance of known triggers, including culprit foods, drugs, and physical stimuli, prevents flares.",
        "There is no reliable way to prevent chronic spontaneous urticaria.",
        "Carrying epinephrine autoinjectors is recommended for patients with anaphylaxis risk.",
    ],
    [
        "Hives with lip, tongue, or throat swelling, difficulty breathing, wheezing, or hypotension require emergency care for possible anaphylaxis.",
        "Chronic urticaria that is distressing or refractory to treatment warrants specialist evaluation.",
    ],
    [
        "Anaphylaxis",
        "Angioedema",
        "Atopic dermatitis",
        "Eczema",
        "Allergy",
        "Mastocytosis",
        "Autoimmune urticaria",
    ],
    [
        "MedlinePlus. Hives. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hives.html",
        "Zuberbier T, et al. The international EAACI/GA2LEN/EuroGuiDerm/APAAACI guideline for the definition, classification, diagnosis, and management of urticaria. \\textit{Allergy}. 2022.",
        "Saini SS, et al. Urticaria. \\textit{Nat Rev Dis Primers}. 2017.",
    ],
)


c(
    "Hypoglycemia",
    "Hypoglycemia is a state of abnormally low blood glucose, typically below 70 mg/dL, associated with symptoms that resolve with glucose administration (Whipple triad). It is most commonly caused by glucose-lowering therapy in people with diabetes, particularly insulin and sulfonylureas, but can also occur in other clinical settings. Hypoglycemia ranges from mild autonomic symptoms to severe neuroglycopenia with seizures, coma, and death, and is a major barrier to optimal glycemic control.",
    [
        "Autonomic symptoms include tremor, palpitations, sweating, anxiety, and hunger.",
        "Neuroglycopenic symptoms include confusion, difficulty concentrating, blurred vision, slurred speech, and behavioral changes.",
        "Severe hypoglycemia causes seizures, loss of consciousness, and coma.",
        "Hypoglycemia unawareness, the loss of warning symptoms, occurs with recurrent episodes and long-standing diabetes.",
        "Nocturnal hypoglycemia causes night sweats, nightmares, and morning headache or fatigue.",
    ],
    [
        "Insulin and sulfonylureas are the most common causes in people with diabetes.",
        "Missed or delayed meals, excessive exercise, and alcohol consumption predispose to hypoglycemia.",
        "Renal failure, hepatic disease, sepsis, and adrenal or pituitary insufficiency reduce glucose counterregulation.",
        "Insulinomas, rare insulin-secreting tumors, cause fasting hypoglycemia.",
        "Certain medications, including quinolones and pentamidine, and non-islet cell tumors cause hypoglycemia.",
        "Ingestion of certain substances, including salicylates and some herbal products, can lower glucose.",
    ],
    [
        "The Whipple triad, low plasma glucose, symptoms consistent with hypoglycemia, and resolution of symptoms after glucose administration, establishes the diagnosis.",
        "Point-of-care glucose measurement during symptoms is the key diagnostic step.",
        "Fasting studies, mixed-meal tests, and measurement of insulin, C-peptide, and counterregulatory hormones evaluate nondiabetic hypoglycemia.",
        "Imaging of the pancreas is performed when an insulinoma is suspected.",
        "Screening for renal, hepatic, endocrine, and infectious causes is guided by the clinical context.",
    ],
    [
        "Mild to moderate hypoglycemia is treated with 15 grams of fast-acting carbohydrate, repeated if symptoms persist after 15 minutes, followed by a snack.",
        "Severe hypoglycemia with an unresponsive patient is treated with glucagon injection or intravenous dextrose.",
        "Family members and caregivers should be trained to administer glucagon.",
        "Adjustment of insulin or oral agents, and the use of continuous glucose monitoring and automated insulin delivery, reduce episodes.",
        "Hypoglycemia unawareness improves with several weeks of strict avoidance of hypoglycemia.",
        "Treatment of the underlying cause is essential in nondiabetic hypoglycemia.",
    ],
    [
        "People with diabetes should be educated about the signs, treatment, and prevention of hypoglycemia.",
        "Regular meal timing, carbohydrate awareness, and adjustment of insulin around exercise and alcohol reduce risk.",
        "Continuous glucose monitoring with alerts helps prevent and detect hypoglycemia.",
        "Avoidance of long-acting sulfonylureas in the elderly and renally impaired reduces severe episodes.",
        "Patients who experience recurrent severe episodes require review of their treatment regimen.",
    ],
    [
        "Confusion, seizures, or loss of consciousness in a person with diabetes requires immediate emergency treatment.",
        "Recurrent unexplained hypoglycemia, especially in people without diabetes, warrants medical evaluation.",
    ],
    [
        "Diabetes",
        "Insulinoma",
        "Adrenal insufficiency",
        "Sepsis",
        "Alcohol use disorder",
        "Kidney failure",
        "Eating disorders",
    ],
    [
        "MedlinePlus. Hypoglycemia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hypoglycemia.html",
        "American Diabetes Association. Standards of care in diabetes: Hypoglycemia. \\textit{Diabetes Care}. 2025.",
        "Cryer PE, et al. Hypoglycemia in diabetes. \\textit{Diabetes Care}. 2009.",
    ],
)


c(
    "Peripheral Neuropathy",
    "Peripheral neuropathy is a disorder of the peripheral nerves, including sensory, motor, and autonomic fibers, that causes weakness, numbness, and pain, most often in the hands and feet. It is common, with a lifetime prevalence of roughly 2 to 8\\% in the general population, and has numerous causes, of which diabetes, metabolic disease, infection, autoimmune disease, and toxins are the most important. The condition may be acute or chronic, symmetric or asymmetric, and demyelinating or axonal.",
    [
        "Numbness, tingling, burning, or electric-shock-like pain in a glove-and-stocking distribution is characteristic.",
        "Muscle weakness, cramps, and atrophy occur in motor involvement.",
        "Sensory loss predisposes to unnoticed injury and ulceration, particularly in the feet.",
        "Gait instability and falls result from proprioceptive loss.",
        "Autonomic involvement causes orthostatic hypotension, urinary retention, constipation, and erectile dysfunction.",
    ],
    [
        "Diabetes mellitus is the leading cause of peripheral neuropathy.",
        "Metabolic causes include hypothyroidism, renal failure, and vitamin B12 deficiency.",
        "Infections, including HIV, hepatitis C, and Lyme disease, cause neuropathy.",
        "Autoimmune diseases, including Guillain-Barr\\'e syndrome, chronic inflammatory demyelinating polyneuropathy, and vasculitis, are important causes.",
        "Toxins include alcohol, heavy metals, and certain medications, including chemotherapy and some antibiotics.",
        "Hereditary neuropathies, including Charcot-Marie-Tooth disease, are inherited causes.",
    ],
    [
        "Diagnosis is based on history and neurologic examination, including assessment of sensation, strength, and reflexes.",
        "Electromyography and nerve conduction studies characterize the pattern and severity.",
        "Blood tests evaluate glucose and HbA1c, vitamin B12, thyroid function, renal function, and autoimmune serologies.",
        "Nerve biopsy is reserved for selected asymmetric or suspected vasculitic cases.",
        "Skin biopsy measuring intraepidermal nerve fiber density detects small fiber neuropathy.",
        "Screening for glucose intolerance is appropriate when diabetes is suspected.",
    ],
    [
        "Treatment addresses the underlying cause, including glycemic control, vitamin B12 replacement, and treatment of infection or autoimmune disease.",
        "Pain is managed with gabapentinoids, tricyclic antidepressants, and serotonin-norepinephrine reuptake inhibitors.",
        "Duloxetine and pregabalin are approved for diabetic and other painful neuropathies.",
        "Capsaicin patches and topical lidocaine provide local relief.",
        "Physical therapy, orthotics, and foot care reduce injury and improve function.",
        "Immunomodulatory therapy is used for inflammatory and immune-mediated neuropathies.",
    ],
    [
        "Optimal glycemic control reduces the incidence and progression of diabetic neuropathy.",
        "Adequate intake of B vitamins and treatment of nutritional deficiencies prevent deficiency-related neuropathy.",
        "Limiting alcohol and avoiding neurotoxic drugs and occupational toxins reduce risk.",
        "Regular foot inspection and protective footwear prevent ulceration in sensory loss.",
    ],
    [
        "Rapidly progressive weakness, particularly ascending, requires urgent evaluation for Guillain-Barr\\'e syndrome.",
        "New numbness, weakness, or pain that is progressive or asymmetric warrants assessment.",
        "Red, warm, or ulcerated feet in a neuropathic patient require prompt care.",
    ],
    [
        "Diabetic neuropathy",
        "Guillain-Barr\\'e syndrome",
        "Vitamin B12 deficiency",
        "Carpal tunnel syndrome",
        "Multiple sclerosis",
        "Charcot-Marie-Tooth disease",
    ],
    [
        "MedlinePlus. Peripheral Neuropathy. U.S. National Library of Medicine. Available at: https://medlineplus.gov/peripheralneuropathy.html",
        "Callaghan BC, et al. Diabetic neuropathy: Clinical manifestations and current treatments. \\textit{Lancet Neurol}. 2012.",
        "Watson JC, Dyck PJ. Peripheral neuropathy: A practical approach to diagnosis and symptom management. \\textit{Mayo Clin Proc}. 2015.",
    ],
)


c(
    "Tonsillitis",
    "Tonsillitis is inflammation of the palatine tonsils, most often caused by viral or bacterial infection, that presents with sore throat, fever, and tonsillar swelling and exudate. It is common in children and young adults. Bacterial tonsillitis, most commonly group A Streptococcus, requires antibiotic treatment to prevent suppurative complications and rheumatic fever, while viral tonsillitis is self-limited.",
    [
        "Sore throat, odynophagia, and a sensation of throat fullness are typical.",
        "Red, swollen tonsils with exudate, cervical lymphadenopathy, and fever occur.",
        "Bad breath, headache, and malaise are common.",
        "Young children may present with refusal to eat, drooling, and irritability.",
        "Complications include peritonsillar abscess, parapharyngeal abscess, and, with streptococcal infection, scarlet fever and rheumatic fever.",
    ],
    [
        "Viral infections, including adenovirus, Epstein-Barr virus, and respiratory viruses, cause most cases.",
        "Group A Streptococcus causes bacterial tonsillitis, particularly in school-aged children.",
        "Transmission is by respiratory droplets and direct contact.",
        "Recurrent tonsillitis results from repeated infections or persistent colonization.",
        "Rarely, chronic tonsillitis with tonsilloliths causes recurrent discomfort.",
    ],
    [
        "Clinical features and the Centor criteria estimate the likelihood of streptococcal infection.",
        "Rapid antigen detection testing and throat culture identify group A Streptococcus.",
        "A complete blood count and heterophile testing may support viral or mononucleosis causes.",
        "Peritonsillar abscess is diagnosed clinically and with imaging in equivocal cases.",
        "Asymmetric tonsillar enlargement persisting beyond a few weeks warrants evaluation for malignancy, particularly in adults.",
    ],
    [
        "Analgesics, including acetaminophen and ibuprofen, control pain and fever.",
        "Antibiotics, including penicillin or amoxicillin for 10 days, are given for confirmed or suspected streptococcal tonsillitis.",
        "Saltwater gargles, hydration, and throat lozenges provide symptomatic relief.",
        "Peritonsillar abscess is drained and treated with antibiotics.",
        "Tonsillectomy is considered for recurrent tonsillitis, defined as seven or more episodes in one year, or for complications such as obstruction.",
    ],
    [
        "Hand hygiene and avoidance of sharing utensils reduce transmission.",
        "Prompt treatment of streptococcal infection prevents rheumatic fever and suppurative complications.",
        "There is no vaccine against the common causes of tonsillitis.",
    ],
    [
        "Severe pain, difficulty breathing or swallowing, drooling, or muffled voice warrant urgent evaluation.",
        "Sore throat with fever persisting beyond 48 hours, or a unilateral tonsillar bulge, requires assessment.",
        "Persistent unilateral tonsillar enlargement in an adult warrants evaluation.",
    ],
    [
        "Strep throat",
        "Mononucleosis",
        "Peritonsillar abscess",
        "Common cold",
        "Pharyngitis",
        "Adenoids",
    ],
    [
        "MedlinePlus. Tonsillitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/tonsillitis.html",
        "Shulman ST, et al. Clinical practice guideline for the diagnosis and management of group A streptococcal pharyngitis. \\textit{Clin Infect Dis}. 2012.",
        "Morad A, et al. Treatment of acute sore throat. \\textit{JAMA}. 2017.",
    ],
)


c(
    "Hearing Loss",
    "Hearing loss is the partial or complete inability to perceive sound, classified as conductive, sensorineural, or mixed, and by age of onset and severity. It is one of the most common chronic conditions, affecting about one in three adults over 65 and half of those over 75, and the leading cause of disability worldwide in the elderly. Untreated hearing loss is associated with social isolation, depression, cognitive decline, and reduced quality of life, and it is frequently underrecognized.",
    [
        "Difficulty hearing speech, especially in noise, and asking others to repeat themselves are common.",
        "Turning up the volume, tinnitus, and a feeling of fullness in the ears may occur.",
        "Sudden sensorineural hearing loss presents with rapid onset of deafness, often unilateral, and is an otologic emergency.",
        "Conductive hearing loss causes reduced loudness with relatively preserved clarity.",
        "Children with hearing loss may show delayed speech, language, and academic development.",
    ],
    [
        "Age-related sensorineural hearing loss (presbycusis) results from degeneration of cochlear hair cells.",
        "Noise exposure, both occupational and recreational, is a leading preventable cause.",
        "Conductive causes include cerumen impaction, otitis media, otosclerosis, and tympanic membrane perforation.",
        "Ototoxic medications, including aminoglycosides, loop diuretics, and some chemotherapies, damage the cochlea.",
        "Genetic causes, congenital infection, and syndromes such as Down and Turner syndromes cause childhood hearing loss.",
        "Meni\\`ere disease and vestibular schwannoma cause asymmetric or fluctuating hearing loss.",
    ],
    [
        "Pure-tone audiometry measures thresholds and identifies the type and degree of loss.",
        "Speech audiometry assesses word recognition.",
        "Tympanometry and acoustic reflexes evaluate the middle ear and conductive pathway.",
        "Otoscopy identifies cerumen, infection, perforation, and masses.",
        "Imaging with MRI is indicated for asymmetric, sudden, or suspected retrocochlear causes.",
        "Newborn hearing screening and developmental surveillance detect childhood hearing loss.",
    ],
    [
        "Cerumen removal, treatment of otitis media, and surgery for otosclerosis and perforations treat conductive causes.",
        "Hearing aids are the mainstay of rehabilitation for sensorineural hearing loss.",
        "Cochlear implantation is used for severe to profound bilateral loss in children and adults.",
        "Bone-anchored hearing aids and middle ear implants are options for conductive and mixed loss.",
        "Sudden sensorineural hearing loss is treated emergently with corticosteroids.",
        "Tinnitus management, lip-reading, and communication strategies are integrated into care.",
    ],
    [
        "Protection from loud noise, including earplugs and limits on personal audio device volume, prevents noise-induced loss.",
        "Avoidance of ototoxic medications where possible and monitoring of therapeutic levels reduce risk.",
        "Vaccination and prompt treatment of otitis media prevent infection-related hearing loss.",
        "Universal newborn screening and prompt rehabilitation optimize outcomes in childhood hearing loss.",
    ],
    [
        "Sudden hearing loss, hearing loss with pain, discharge, or dizziness, or loss in one ear warrants prompt evaluation.",
        "Suspected hearing loss in a child, or progressive difficulty communicating in an adult, should be assessed.",
    ],
    [
        "Tinnitus",
        "Otitis media",
        "Otosclerosis",
        "Meni\\`ere disease",
        "Acoustic neuroma",
        "Presbycusis",
    ],
    [
        "MedlinePlus. Hearing Loss. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hearingloss.html",
        "World Health Organization. World report on hearing. 2021.",
        "Cunningham LL, Tucci DL. Hearing loss in adults. \\textit{N Engl J Med}. 2017.",
    ],
)


c(
    "Spinal Stenosis",
    "Spinal stenosis is the narrowing of the spinal canal or nerve root foramina, most commonly due to age-related degenerative changes of the spine, causing compression of the spinal cord and nerve roots. It most often affects the lumbar spine, producing neurogenic claudication, and less commonly the cervical spine, where it can cause myelopathy. Lumbar spinal stenosis is one of the most common reasons for spinal surgery in older adults.",
    [
        "Lumbar stenosis causes pain, numbness, and weakness in the buttocks and legs, relieved by bending forward or sitting.",
        "Neurogenic claudication, leg symptoms provoked by walking and eased by resting or leaning forward, is characteristic.",
        "Bilateral or asymmetric symptoms and a wide-based, unsteady gait occur.",
        "Cervical stenosis causes neck pain, radiating arm pain, gait disturbance, and hand clumsiness.",
        "Severe compression causes urinary incontinence and progressive weakness, indicating myelopathy.",
    ],
    [
        "Age-related degeneration of intervertebral discs, facet joints, and ligaments causes the narrowing.",
        "Degenerative spondylolisthesis, the forward slippage of a vertebra, contributes.",
        "Congenital short pedicles produce a narrow canal from birth.",
        "Paget disease, ankylosing spondylitis, and prior spinal surgery are rarer causes.",
        "Rheumatoid arthritis can cause atlantoaxial instability with cervical stenosis.",
    ],
    [
        "Diagnosis is clinical and confirmed by MRI, which demonstrates narrowing and nerve compression.",
        "CT myelography is used when MRI is contraindicated or for detailed bone assessment.",
        "Electromyography and nerve conduction studies may help distinguish neuropathy from radiculopathy.",
        "Plain radiographs assess alignment, spondylolisthesis, and degeneration.",
        "Symptoms relieved by bending forward and a positive bicycle test, forward bending without symptoms but extension reproducing them, support the diagnosis.",
    ],
    [
        "Nonoperative treatment includes analgesics, nonsteroidal anti-inflammatory drugs, gabapentinoids, and physiotherapy.",
        "Epidural corticosteroid injections provide temporary relief for selected patients.",
        "Regular exercise, including cycling and flexion-based programs, improves function.",
        "Surgical decompression, laminectomy, with or without fusion, is offered for refractory pain, progressive weakness, or myelopathy.",
        "Postoperative outcomes are generally favorable for leg symptoms.",
    ],
    [
        "There is no known way to prevent degenerative spinal stenosis.",
        "Maintaining fitness, healthy weight, and good posture may slow functional decline.",
        "Early recognition of neurogenic claudication allows timely treatment.",
    ],
    [
        "Progressive leg weakness, loss of balance, or falls warrant evaluation.",
        "Urinary or fecal incontinence, saddle anesthesia, or acute severe neurologic deficit requires emergency assessment.",
    ],
    [
        "Sciatica",
        "Peripheral neuropathy",
        "Back pain",
        "Spondylolisthesis",
        "Cauda equina syndrome",
        "Osteoarthritis",
    ],
    [
        "MedlinePlus. Spinal Stenosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/spinalstenosis.html",
        "Kreiner DS, et al. Diagnosis and treatment of degenerative lumbar spinal stenosis: NASS evidence-based clinical guidelines. \\textit{Spine J}. 2013.",
        "Lurie J, Tomkins-Lane C. Management of lumbar spinal stenosis. \\textit{BMJ}. 2016.",
    ],
)


c(
    "Retinal Detachment",
    "Retinal detachment is the separation of the neurosensory retina from the underlying retinal pigment epithelium, which deprives the retina of oxygen and nutrients and causes progressive vision loss. It is an ophthalmic emergency, and without prompt treatment it causes permanent blindness in the affected eye. The most common form is rhegmatogenous detachment, related to a retinal tear, and it most often affects middle-aged and older adults.",
    [
        "Sudden flashes of light (photopsia) and new floaters are early warning symptoms.",
        "A shadow or curtain across part of the visual field progresses as the detachment spreads.",
        "Blurred or distorted vision and a feeling of a gray veil are common.",
        "Loss of central vision occurs when the macula detaches.",
        "Detachment is painless, and symptoms may be intermittent initially.",
    ],
    [
        "Rhegmatogenous detachment follows a retinal tear, allowing fluid to accumulate beneath the retina.",
        "Posterior vitreous detachment, increasingly common with age, can cause retinal tears.",
        "High myopia, prior cataract surgery, and a family history increase risk.",
        "Trauma, including blunt ocular injury, can cause tears and detachment.",
        "Tractional detachment occurs in proliferative diabetic retinopathy, and exudative detachment in inflammation, tumors, and vascular disease.",
    ],
    [
        "Dilated fundus examination is the diagnostic standard and identifies the tear and extent of detachment.",
        "Ultrasonography is used when the view is obscured by hemorrhage or cataract.",
        "Optical coherence tomography assesses the macula and subtle detachments.",
        "Visual field testing documents the extent of visual loss.",
        "Both eyes are examined because of the risk of bilateral pathology.",
    ],
    [
        "Retinal tears without detachment are treated urgently with laser photocoagulation or cryotherapy to prevent progression.",
        "Rhegmatogenous detachment requires surgical repair, including pneumatic retinopexy, scleral buckle, or pars plana vitrectomy.",
        "Surgical success rates are high, and visual outcomes depend on macula involvement and promptness of repair.",
        "Tractional and exudative detachments are managed by treating the underlying cause.",
        "Postoperative positioning and activity restrictions are required in some procedures.",
    ],
    [
        "There is no known way to prevent most retinal detachments.",
        "Prompt evaluation of new flashes or floaters allows prophylactic treatment of tears.",
        "Protective eyewear reduces trauma-related detachment.",
        "Patients with high-risk features should undergo regular dilated examinations.",
    ],
    [
        "New flashes of light, a sudden increase in floaters, or a visual field defect warrants urgent ophthalmic evaluation.",
        "Any painless loss of vision should be assessed without delay.",
    ],
    [
        "Posterior vitreous detachment",
        "Diabetic retinopathy",
        "Flashes and floaters",
        "Macular hole",
        "Uveitis",
        "Ocular trauma",
    ],
    [
        "MedlinePlus. Retinal Detachment. U.S. National Library of Medicine. Available at: https://medlineplus.gov/retinaldetachment.html",
        "Feltgen N, Walter P. Rhegmatogenous retinal detachment: An evidence-based review. \\textit{Dtsch Arztebl Int}. 2014.",
        "The American Academy of Ophthalmology. Retinal detachment preferred practice pattern. 2023.",
    ],
)


c(
    "Trigeminal Neuralgia",
    "Trigeminal neuralgia is a severe, paroxysmal facial pain disorder confined to the distribution of the trigeminal nerve, described as sudden, electric-shock-like or stabbing pain lasting seconds to minutes and triggered by trivial stimuli. It is most common in adults over 50 and slightly more frequent in women. The pain is typically unilateral and is among the most severe forms of pain known, but it is usually controllable with medication or surgery.",
    [
        "Sudden, severe, stabbing, or electric-shock-like pain in the face, typically unilateral.",
        "Pain is limited to one or more divisions of the trigeminal nerve, most often the maxillary or mandibular.",
        "Attacks last from a fraction of a second to two minutes and may occur in clusters.",
        "Pain is triggered by light touch, chewing, speaking, brushing teeth, or a cold breeze.",
        "Patients may have a refractory period, during which further stimulation does not trigger pain.",
    ],
    [
        "Classic trigeminal neuralgia is usually caused by vascular compression of the trigeminal nerve root by an adjacent artery.",
        "Secondary causes include multiple sclerosis, in which demyelinating plaques affect the nerve, and posterior fossa tumors.",
        "Nerve injury from surgery, trauma, or infection is a rarer cause.",
        "The condition is not associated with structural dental disease, although it may be misdiagnosed as such.",
        "The pain results from ectopic generation of impulses at sites of demyelination or compression.",
    ],
    [
        "Diagnosis is clinical, based on the characteristic paroxysmal pain distribution and triggers.",
        "Neurologic examination is usually normal in classic trigeminal neuralgia.",
        "MRI of the brain with high-resolution trigeminal sequences identifies neurovascular compression and excludes secondary causes.",
        "Sensory deficits or atypical features warrant investigation for symptomatic causes, including multiple sclerosis and tumors.",
    ],
    [
        "Carbamazepine is the first-line medication and is effective in most patients.",
        "Oxcarbazepine is an alternative with a better side-effect profile.",
        "Second-line agents include gabapentin, pregabalin, lamotrigine, and baclofen.",
        "Microvascular decompression surgery is the most effective surgical option for refractory vascular compression.",
        "Stereotactic radiosurgery, percutaneous balloon compression, glycerol rhizotomy, and radiofrequency thermocoagulation are alternatives.",
        "Sensory side effects, including facial numbness, are the main trade-off of surgical procedures.",
    ],
    [
        "There is no known way to prevent trigeminal neuralgia.",
        "Avoidance of known triggers, including touching the face and eating, may reduce attacks, though this is not reliably effective.",
        "Prompt recognition and treatment reduce the burden of severe pain.",
    ],
    [
        "Severe, recurrent facial pain, especially unilateral, paroxysmal, or triggered by touch, warrants evaluation.",
        "New facial pain with numbness, weakness, hearing loss, or other neurologic symptoms requires assessment for secondary causes.",
    ],
    [
        "Facial pain",
        "Toothache",
        "Temporomandibular joint disorders",
        "Multiple sclerosis",
        "Cluster headache",
        "Postherpetic neuralgia",
    ],
    [
        "MedlinePlus. Trigeminal Neuralgia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/trigeminalneuralgia.html",
        "Cruccu G, et al. Trigeminal neuralgia: New classification and diagnostic grading for practice and research. \\textit{Neurology}. 2016.",
        "Bendtsen L, et al. Advances in diagnosis, classification, pathophysiology, and management of trigeminal neuralgia. \\textit{Lancet Neurol}. 2020.",
    ],
)


c(
    "Nosebleed",
    "A nosebleed, or epistaxis, is bleeding from the nose and is one of the most common medical complaints, affecting most people at some time in life, most often in childhood and older age. The vast majority originate from the anterior nasal septum (Kiesselbach plexus) and are self-limited or controlled with simple measures. Posterior epistaxis is less common, more severe, and more common in older adults, often requiring specialist intervention.",
    [
        "Blood from the nostril or draining down the back of the throat is the primary symptom.",
        "Anterior nosebleeds are usually unilateral and stop with simple pressure.",
        "Posterior epistaxis causes profuse, bilateral, or recurrent bleeding, often with swallowing of blood and vomiting.",
        "Lightheadedness, pallor, and tachycardia suggest significant blood loss.",
        "Recurrent or persistent bleeding is associated with underlying bleeding disorders or medication use.",
    ],
    [
        "Local trauma, including nose picking and vigorous blowing, is the most common cause.",
        "Nasal dryness from low humidity, air conditioning, or heating damages the nasal mucosa.",
        "Allergic rhinitis, sinusitis, and nasal sprays irritate the mucosa.",
        "Anticoagulants, antiplatelet agents, and nonsteroidal anti-inflammatory drugs increase bleeding risk.",
        "Hypertension may aggravate and complicate epistaxis, though it is rarely the sole cause.",
        "Less common causes include tumors, coagulopathies, hereditary hemorrhagic telangiectasia, and pregnancy.",
    ],
    [
        "Diagnosis is clinical, with anterior rhinoscopy and, for posterior bleeding, nasal endoscopy.",
        "Blood pressure, hemoglobin, and coagulation studies are obtained when blood loss is significant or recurrent.",
        "Nasal cautery sites or a bleeding point may be identified during examination.",
        "Rarely, imaging is used to evaluate recurrent or obscure bleeding.",
        "A history of bleeding disorders, medications, and family history of bleeding informs evaluation.",
    ],
    [
        "First aid involves leaning forward and applying continuous pressure to the nasal alae for 10 to 15 minutes.",
        "Nasal saline and moisturizing agents reduce mucosal dryness.",
        "Anterior bleeding is controlled with chemical cautery, silver nitrate, or nasal packing.",
        "Posterior epistaxis requires posterior packing, balloon tamponade, or arterial ligation or embolization.",
        "Tranexamic acid may reduce bleeding, and iron supplementation treats resulting anemia.",
        "Identification and treatment of the underlying cause, including hypertension and bleeding disorders, are essential.",
    ],
    [
        "Humidification of indoor air and avoidance of nasal trauma reduce episodes.",
        "Applying petroleum jelly to the nasal septum in dry climates protects the mucosa.",
        "Treatment of allergic rhinitis and avoidance of irritants reduce mucosal inflammation.",
        "Judicious use of anticoagulants and nonsteroidal anti-inflammatory drugs reduces bleeding risk.",
    ],
    [
        "Bleeding that does not stop after 20 minutes of pressure, heavy or recurrent bleeding, or bleeding with lightheadedness warrants medical evaluation.",
        "Bleeding in patients taking anticoagulants, those with bleeding disorders, or those on high blood pressure medications requires assessment.",
    ],
    [
        "Nasal polyps",
        "Allergic rhinitis",
        "Sinusitis",
        "Bleeding disorders",
        "Hypertension",
        "Nasal obstruction",
    ],
    [
        "MedlinePlus. Nosebleeds. U.S. National Library of Medicine. Available at: https://medlineplus.gov/nosebleeds.html",
        "Beck R, et al. Management of epistaxis. \\textit{Am Fam Physician}. 2018.",
        "Villwock JA, Jones K. Recent trends in epistaxis management in the United States. \\textit{JAMA Otolaryngol Head Neck Surg}. 2013.",
    ],
)


c(
    "Narcolepsy",
    "Narcolepsy is a chronic neurologic disorder of sleep-wake regulation characterized by excessive daytime sleepiness and, in the most common form, cataplexy, sleep paralysis, and hypnagogic hallucinations. It results from the loss of hypocretin (orexin)-producing neurons in the hypothalamus in type 1 narcolepsy. Narcolepsy affects approximately 1 in 2,000 people and typically begins in adolescence or young adulthood, with a substantial delay between symptom onset and diagnosis.",
    [
        "Excessive daytime sleepiness with irresistible sleep attacks is the hallmark.",
        "Cataplexy, the sudden loss of muscle tone triggered by strong emotion, often laughter, occurs in type 1 narcolepsy.",
        "Sleep paralysis, the transient inability to move on falling asleep or waking, is common.",
        "Hypnagogic and hypnopompic hallucinations occur at sleep onset and on waking.",
        "Disturbed nocturnal sleep, automatic behaviors, and memory or concentration problems are frequent.",
    ],
    [
        "Type 1 narcolepsy is caused by loss of hypocretin-producing neurons in the hypothalamus, thought to be autoimmune.",
        "A genetic predisposition, particularly the HLA-DQB1*06:02 haplotype, is strongly associated.",
        "Environmental triggers, including infections and head injury, may precipitate onset.",
        "The cause of type 2 narcolepsy, without cataplexy and with normal hypocretin, is less understood.",
        "Secondary narcolepsy occurs with hypothalamic lesions, including tumors and stroke.",
    ],
    [
        "Diagnosis requires the combination of clinical features and objective testing.",
        "Multiple sleep latency test demonstrates short mean sleep latency and two or more sleep-onset rapid eye movement periods.",
        "Nocturnal polysomnography excludes other sleep disorders and precedes the multiple sleep latency test.",
        "Low cerebrospinal fluid hypocretin-1 levels confirm type 1 narcolepsy.",
        "Screening questionnaires, including the Epworth Sleepiness Scale, quantify daytime sleepiness.",
    ],
    [
        "Pharmacologic treatment includes wake-promoting agents, including modafinil, armodafinil, and solriamfetol.",
        "Sodium oxybate improves sleepiness, cataplexy, and nocturnal sleep.",
        "Pitolisant and stimulants, including methylphenidate and amphetamines, are alternatives.",
        "Antidepressants, particularly serotonin-norepinephrine reuptake inhibitors, reduce cataplexy.",
        "Scheduled daytime naps and consistent sleep schedules improve daytime alertness.",
        "Counseling about driving, safety, and employment accommodations is essential.",
    ],
    [
        "There is no known way to prevent narcolepsy.",
        "Regular sleep schedules, scheduled naps, and avoidance of sleep deprivation reduce symptom severity.",
        "Early recognition and diagnosis improve safety and quality of life.",
    ],
    [
        "Persistent excessive daytime sleepiness, cataplexy, or sleep attacks that impair function warrant evaluation.",
        "Sudden loss of muscle tone with strong emotion, or falling asleep while driving, requires prompt assessment.",
    ],
    [
        "Insomnia",
        "Obstructive sleep apnea",
        "Restless legs syndrome",
        "Depression",
        "Idiopathic hypersomnia",
        "Circadian rhythm disorders",
    ],
    [
        "MedlinePlus. Narcolepsy. U.S. National Library of Medicine. Available at: https://medlineplus.gov/narcolepsy.html",
        "Kornum BR, et al. Narcolepsy. \\textit{Nat Rev Dis Primers}. 2017.",
        "Bassetti CLA, et al. European guideline and expert statements on the management of narcolepsy in adults and children. \\textit{J Sleep Res}. 2021.",
    ],
)


c(
    "Anal Fissure",
    "An anal fissure is a tear in the anoderm, the lining of the anal canal, most commonly in the posterior midline, causing severe pain on defecation and bright red rectal bleeding. It is extremely common, occurring at all ages, and is usually acute and self-limited. Chronic fissures, lasting more than six to eight weeks, are associated with sphincter spasm and impaired healing and may require more intensive treatment.",
    [
        "Sharp, tearing, or burning anal pain during and after defecation is characteristic.",
        "Bright red blood on the toilet paper or streaking the stool occurs in most cases.",
        "A visible tear or sentinel tag may be seen at the anal verge.",
        "Severe pain can cause withholding of bowel movements and subsequent constipation.",
        "Chronic fissures cause recurrent pain and may be associated with a hypertrophied anal papilla and fibrosis.",
    ],
    [
        "Passage of hard or large stools is the most common cause of the tear.",
        "Chronic constipation and straining predispose to fissures.",
        "Recurrent diarrhea and childbirth are associated with fissures.",
        "Anal sphincter spasm after the tear impairs blood flow and healing.",
        "Less common causes include inflammatory bowel disease, infection, and anal trauma.",
    ],
    [
        "Diagnosis is clinical, based on inspection of the anal verge; an acute fissure is a fresh linear tear.",
        "Gentle separation of the buttocks reveals the fissure; digital examination and proctoscopy are performed with caution because of pain.",
        "Atypical location, multiple fissures, or lack of healing warrants evaluation for Crohn disease and other causes.",
        "Chronic fissures show a fibrotic base, induration, and a sentinel tag.",
    ],
    [
        "Conservative treatment includes increased fiber and fluid intake, stool softeners, and sitz baths.",
        "Topical anesthetics and analgesics relieve pain.",
        "Topical nitroglycerin or diltiazem ointments relax the sphincter and promote healing of chronic fissures.",
        "Botulinum toxin injection into the sphincter is used for refractory cases.",
        "Lateral internal sphincterotomy is the surgical treatment for fissures unresponsive to medical therapy.",
        "Treatment of the underlying cause, including constipation and inflammatory bowel disease, is essential.",
    ],
    [
        "A high-fiber diet, adequate hydration, and regular exercise prevent constipation and fissure formation.",
        "Avoidance of straining and prompt attention to bowel habits reduce recurrences.",
        "Early treatment of acute fissures prevents progression to chronicity.",
    ],
    [
        "Severe anal pain, persistent bleeding, or a fissure that fails to heal after six to eight weeks warrants evaluation.",
        "Bleeding with signs of anemia, or a mass or swelling at the anus, requires assessment.",
    ],
    [
        "Hemorrhoids",
        "Anal fistula",
        "Crohn disease",
        "Ulcerative colitis",
        "Constipation",
        "Anal cancer",
    ],
    [
        "MedlinePlus. Anal Fissure. U.S. National Library of Medicine. Available at: https://medlineplus.gov/analfissure.html",
        "Stewart DB Sr, et al. Clinical practice guideline for the management of anal fissures. \\textit{Dis Colon Rectum}. 2017.",
        "Nelson RL, et al. Non-surgical therapy for anal fissure. \\textit{Cochrane Database Syst Rev}. 2012.",
    ],
)


c(
    "Infantile Colic",
    "Infantile colic is a behavioral syndrome of otherwise healthy infants, typically aged two weeks to four months, characterized by episodes of intense, inconsolable crying and fussing for more than three hours a day, more than three days a week, for more than three weeks. It affects roughly 20\\% of infants and is a major source of parental distress. Colic is self-limited and resolves by four to five months of age, and its cause remains incompletely understood.",
    [
        "Episodes of intense, inconsolable crying, often occurring in the late afternoon or evening.",
        "The infant may be red-faced, clench the fists, draw up the legs, and pass gas during episodes.",
        "Crying episodes are unpredictable and may continue despite feeding, soothing, and holding.",
        "The infant is otherwise healthy, feeding and growing normally between episodes.",
        "Parental exhaustion, anxiety, and feelings of inadequacy are common consequences.",
    ],
    [
        "The exact cause is unknown and likely multifactorial.",
        "Gastrointestinal factors, including gas, immature gut motility, and cow's milk protein sensitivity, have been proposed.",
        "Temperament and immature self-regulation of the nervous system may contribute.",
        "Overstimulation, feeding technique, and parental stress may exacerbate crying.",
        "No consistent organic disease is found in infants with classic colic.",
    ],
    [
        "The diagnosis is clinical and based on the Rome criteria of crying duration and the healthy appearance of the infant.",
        "A thorough history and physical examination exclude organic causes, including infection, reflux, and feeding problems.",
        "Red flags, including fever, poor weight gain, vomiting, lethargy, and abnormal stools, warrant investigation.",
        "Parental report and diaries document the crying pattern.",
    ],
    [
        "Reassurance and education about the natural history of colic are central to management.",
        "Feeding techniques, including paced feeding and burping, may reduce symptoms.",
        "In breastfed infants, maternal elimination of cow's milk may help in cases of sensitivity.",
        "Simethicone drops have limited benefit; probiotics may modestly reduce crying.",
        "Swaddling, gentle rocking, white noise, and a consistent soothing routine may comfort the infant.",
        "Parents should be advised to place the infant safely and take breaks when frustrated, and shaken baby prevention is emphasized.",
    ],
    [
        "There is no known way to prevent infantile colic.",
        "Responsive, calm caregiving and management of parental stress reduce the impact of crying.",
        "Prompt recognition of red-flag symptoms ensures that organic illness is not missed.",
    ],
    [
        "Crying with fever, poor feeding, vomiting, lethargy, or failure to gain weight warrants medical evaluation.",
        "Parents who feel overwhelmed, or who fear harming their infant, should seek immediate support.",
    ],
    [
        "Gastroesophageal reflux disease",
        "Cow's milk protein allergy",
        "Constipation",
        "Overfeeding",
        "Parental stress",
        "Urinary tract infection",
    ],
    [
        "MedlinePlus. Colic. U.S. National Library of Medicine. Available at: https://medlineplus.gov/colic.html",
        "Benninga MA, et al. Childhood functional gastrointestinal disorders: Neonate/toddler. \\textit{Gastroenterology}. 2016.",
        "Harb T, et al. Infant colic: What to know. \\textit{J Fam Pract}. 2016.",
    ],
)


c(
    "Strabismus",
    "Strabismus is a disorder of ocular alignment in which the eyes do not point in the same direction simultaneously, and it affects approximately 2 to 4\\% of children. It may be constant or intermittent, and convergent (esotropia) or divergent (exotropia), and is associated with double vision in adults and amblyopia, the suppression of vision in the deviated eye, in children. Early detection and treatment are essential to preserve binocular vision.",
    [
        "A visible misalignment of the eyes, which may be constant or intermittent, is the primary feature.",
        "Squinting, closing one eye, and tilting the head may be compensatory.",
        "Children may suppress the deviated eye, avoiding double vision but risking amblyopia.",
        "Adults with new strabismus experience diplopia.",
        "Eye strain, headache, and impaired depth perception may occur.",
    ],
    [
        "Infantile esotropia appears in the first six months and is associated with family history.",
        "Accommodative esotropia results from uncorrected hyperopia in toddlers and children.",
        "Exotropia, often intermittent, appears later in childhood.",
        "Refractive errors, cataract, and retinal disease can cause sensory strabismus.",
        "Neurologic causes, including cranial nerve palsies and brain tumors, cause paralytic strabismus in older children and adults.",
        "Prematurity, low birth weight, and family history are risk factors.",
    ],
    [
        "Diagnosis includes a detailed history and eye examination, including assessment of alignment with the cover test and corneal light reflex.",
        "Refraction after cycloplegia identifies accommodative and refractive causes.",
        "Assessment of visual acuity detects amblyopia.",
        "Ocular motility and neurologic examination identify paralytic causes.",
        "Imaging is indicated when neurologic features or a progressive or new-onset adult strabismus is present.",
    ],
    [
        "Correction of refractive error with glasses treats accommodative esotropia.",
        "Patching or atropine penalization treats amblyopia by forcing use of the weaker eye.",
        "Vision therapy and prism glasses may improve alignment in selected cases.",
        "Strabismus surgery realigns the eyes when nonoperative measures are insufficient.",
        "Botulinum toxin injection into extraocular muscles is used for some forms.",
        "Prompt treatment of the underlying cause is essential in paralytic and sensory strabismus.",
    ],
    [
        "There is no reliable way to prevent strabismus.",
        "Early vision screening, beginning in infancy, and prompt treatment prevent amblyopia and preserve binocularity.",
        "Routine pediatric vision screening at well-child visits is recommended.",
    ],
    [
        "Any eye misalignment in a child, especially after three months of age or associated with head tilt, warrants evaluation.",
        "Sudden onset of strabismus, double vision, headache, or neurologic symptoms requires urgent assessment.",
    ],
    [
        "Amblyopia",
        "Cataract",
        "Refractive errors",
        "Cranial nerve palsy",
        "Retinoblastoma",
        "Cerebral palsy",
    ],
    [
        "MedlinePlus. Strabismus. U.S. National Library of Medicine. Available at: https://medlineplus.gov/strabismus.html",
        "American Academy of Ophthalmology. Strabismus preferred practice pattern. 2022.",
        "Wallace DK, et al. Amblyopia preferred practice pattern. \\textit{Ophthalmology}. 2018.",
    ],
)


c(
    "Pelvic Organ Prolapse",
    "Pelvic organ prolapse is the descent of one or more of the pelvic organs, including the bladder (cystocele), uterus (uterine prolapse), rectum (rectocele), or bowel (enterocele), into or through the vagina. It is common, affecting a substantial proportion of parous women, and increases with age and menopause. Most prolapse is asymptomatic or minimally symptomatic, but severe cases cause bulging, urinary, and bowel symptoms that impair quality of life.",
    [
        "A sensation of a bulge or pressure in the vagina or of something falling out is the most common symptom.",
        "Urinary symptoms include incontinence, urgency, frequency, and incomplete emptying.",
        "Difficulty emptying the bowel, needing to splint the vagina or perineum to defecate, and fecal incontinence occur.",
        "Pelvic heaviness, backache, and dyspareunia are common.",
        "Prolapse beyond the introitus may be visible and associated with ulceration, discharge, and bleeding.",
    ],
    [
        "Pregnancy and vaginal childbirth, particularly multiple or instrumental deliveries, are the dominant risk factors.",
        "Weakness of the pelvic floor muscles, fascia, and ligaments underlies the descent.",
        "Obesity, chronic constipation, chronic cough, and heavy lifting increase intra-abdominal pressure.",
        "Menopause and hypoestrogenism contribute through loss of tissue support.",
        "A family history of prolapse, connective tissue disorders, and prior pelvic surgery are additional factors.",
    ],
    [
        "Diagnosis is clinical, based on a pelvic examination with the patient in the lithotomy and standing positions.",
        "The Pelvic Organ Prolapse Quantification system grades the degree of prolapse.",
        "Urodynamic testing and post-void residual assessment evaluate urinary symptoms.",
        "Imaging, including dynamic MRI and ultrasound, is used in complex cases.",
        "Examination identifies associated conditions, including atrophy, ulceration, and stress incontinence.",
    ],
    [
        "Asymptomatic prolapse generally requires no treatment beyond reassurance and observation.",
        "Pelvic floor muscle training is first-line for symptomatic prolapse and coexisting incontinence.",
        "A pessary provides nonsurgical support and symptom relief.",
        "Vaginal estrogen may improve symptoms in postmenopausal women.",
        "Surgical repair, including native tissue or mesh sacrocolpopexy and hysterectomy or uterine preservation, is offered for symptomatic prolapse.",
        "Treatment of constipation, cough, and obesity reduces symptoms and recurrence.",
    ],
    [
        "Pelvic floor muscle training before and after childbirth may reduce the risk of prolapse.",
        "Maintaining a healthy weight, avoiding constipation, and limiting heavy lifting reduce intra-abdominal pressure.",
        "There is no reliable way to fully prevent prolapse.",
    ],
    [
        "A new or worsening vaginal bulge, pelvic pressure, or urinary or bowel symptoms warrant evaluation.",
        "Sudden severe pelvic pain, inability to void, or a prolapse that cannot be reduced with severe symptoms requires prompt assessment.",
    ],
    [
        "Urinary incontinence",
        "Fecal incontinence",
        "Uterine fibroids",
        "Menopause",
        "Cystocele",
        "Enterocele",
    ],
    [
        "MedlinePlus. Pelvic Organ Prolapse. U.S. National Library of Medicine. Available at: https://medlineplus.gov/pelvicorganprolapse.html",
        "American College of Obstetricians and Gynecologists. Pelvic organ prolapse. ACOG Practice Bulletin. 2019.",
        "Jelovsek JE, et al. Pelvic organ prolapse. \\textit{Lancet}. 2007.",
    ],
)


c(
    "Cluster Headache",
    "Cluster headache is a primary headache disorder characterized by severe, strictly unilateral pain, typically centered on the eye or temple, occurring in clusters of attacks with a circadian and circannual periodicity. It is relatively rare, affecting about 0.1 to 0.3\\% of the population, and is more common in men. Cluster headache is among the most painful conditions known, and its distinctive pattern of attacks allows specific abortive and preventive therapy.",
    [
        "Severe, excruciating, unilateral headache centered on the eye, temple, or forehead.",
        "Attacks last 15 minutes to three hours and occur one to eight times daily during cluster periods.",
        "Ipsilateral autonomic features include lacrimation, conjunctival injection, nasal congestion, ptosis, and facial sweating.",
        "Patients are restless and agitated during attacks, in contrast to migraineurs who lie still.",
        "Clusters last weeks to months and are followed by remission periods; chronic cluster headache has no remission.",
    ],
    [
        "The cause is unknown; activation of the trigeminovascular system and the hypothalamus is implicated.",
        "The suprachiasmatic nucleus is thought to drive the circadian periodicity.",
        "Alcohol, nitroglycerin, smoking, and histamine can trigger attacks during cluster periods.",
        "Genetic factors and a family history increase susceptibility.",
        "The disorder is more common in men and typically begins in the 20s to 40s.",
    ],
    [
        "Diagnosis is clinical, based on the International Classification of Headache Disorders criteria.",
        "A careful history documenting attack duration, frequency, autonomic features, and periodicity is essential.",
        "Neuroimaging, including MRI of the brain, is recommended to exclude secondary causes, including pituitary and vascular lesions.",
        "Patients with atypical features, including persistent neurologic signs, require further investigation.",
    ],
    [
        "Abortive therapy includes high-flow oxygen by nonrebreather mask and subcutaneous or intranasal sumatriptan.",
        "Intranasal zolmitriptan and lidocaine are alternatives.",
        "Preventive therapy during clusters includes verapamil, lithium, and topiramate.",
        "Galcanezumab, a CGRP monoclonal antibody, is approved for episodic cluster headache prevention.",
        "Transitional therapy with corticosteroids, occipital nerve blocks, or a short course of ergotamine bridges the onset of preventive agents.",
        "Surgical and neurostimulation approaches, including sphenopalatine ganglion stimulation, are reserved for refractory cases.",
    ],
    [
        "Avoidance of alcohol and other triggers during cluster periods may reduce attacks.",
        "There is no known way to prevent the development of cluster headache.",
        "Smoking cessation is recommended.",
    ],
    [
        "A new severe, recurrent, unilateral headache, especially with eye pain or autonomic features, warrants evaluation.",
        "Sudden thunderclap headache, fever, or neurologic symptoms requires urgent assessment.",
    ],
    [
        "Migraine",
        "Trigeminal neuralgia",
        "Sinusitis",
        "Tension headache",
        "Glaucoma",
        "Pituitary tumors",
    ],
    [
        "MedlinePlus. Cluster Headache. U.S. National Library of Medicine. Available at: https://medlineplus.gov/clusterheadache.html",
        "May A, et al. Cluster headache: Diagnosis, treatment, and management. \\textit{Lancet}. 2018.",
        "Hoffmann J, May A. Diagnosis, pathophysiology, and management of cluster headache. \\textit{Lancet Neurol}. 2018.",
    ],
)


c(
    "Uveitis",
    "Uveitis is inflammation of the uvea, the middle layer of the eye, and encompasses iritis (anterior uveitis), intermediate uveitis, posterior uveitis, and panuveitis. It is a relatively common cause of visual impairment, affecting approximately 50 per 100,000 people, and may be infectious, autoimmune, or idiopathic. Uveitis can be acute or chronic and recurrent, and prompt diagnosis and treatment are essential to prevent complications including cataract, glaucoma, and permanent vision loss.",
    [
        "Anterior uveitis causes eye pain, redness, photophobia, and blurred vision.",
        "Posterior uveitis causes floaters, scotomas, and reduced vision, often without pain or redness.",
        "Intermediate uveitis is frequently asymptomatic or causes floaters and mild vision loss.",
        "Synechiae, the adhesion of the iris to the lens, and a miotic pupil may be present.",
        "Complications include cataract, glaucoma, macular edema, and retinal detachment.",
    ],
    [
        "Idiopathic and autoimmune causes are most common, including HLA-B27-associated disease.",
        "Systemic autoimmune diseases, including ankylosing spondylitis, sarcoidosis, and Behçet disease, are associated.",
        "Infections include herpes simplex and zoster viruses, tuberculosis, syphilis, toxoplasmosis, and cytomegalovirus.",
        "Trauma and surgery can cause postoperative or traumatic uveitis.",
        "Drugs, including certain bisphosphonates, can induce uveitis.",
    ],
    [
        "Diagnosis is by slit-lamp examination demonstrating anterior chamber cells and flare.",
        "Dilated fundus examination evaluates the posterior segment.",
        "Intraocular pressure measurement and gonioscopy identify glaucoma and angle disease.",
        "Fluorescein angiography and optical coherence tomography evaluate posterior segment complications.",
        "Laboratory evaluation and imaging are guided by the clinical pattern and may include HLA typing, serologies, and chest imaging.",
        "Referral to a specialist uveitis clinic is appropriate for recurrent or posterior disease.",
    ],
    [
        "Topical corticosteroids and cycloplegic agents are first-line for anterior uveitis.",
        "Periocular corticosteroid injections and systemic corticosteroids treat intermediate and posterior disease.",
        "Immunomodulatory therapy, including methotrexate, mycophenolate, and biologic agents, is used for chronic or corticosteroid-dependent disease.",
        "Antimicrobial therapy is essential for infectious uveitis.",
        "Complications, including cataract and glaucoma, are managed surgically and medically.",
    ],
    [
        "There is no known way to prevent most uveitis.",
        "Prompt treatment of infections and early management of systemic autoimmune disease may reduce eye involvement.",
        "Smoking cessation is associated with a reduced risk of certain forms of uveitis.",
    ],
    [
        "Eye pain, redness, photophobia, or blurred vision warrants prompt evaluation.",
        "Floaters, vision loss, or eye pain with headache and other systemic symptoms require urgent assessment.",
    ],
    [
        "Iritis",
        "Scleritis",
        "Conjunctivitis",
        "Sarcoidosis",
        "Ankylosing spondylitis",
        "Toxoplasmosis",
    ],
    [
        "MedlinePlus. Uveitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/uveitis.html",
        "Jabs DA, et al. Standardization of uveitis nomenclature for reporting clinical data. \\textit{Am J Ophthalmol}. 2005.",
        "Dick AD, et al. Guidance on noncorticosteroid systemic immunomodulatory therapy in noninfectious uveitis. \\textit{Ophthalmology}. 2018.",
    ],
)


c(
    "Meniere's Disease",
    "Meni\\`ere's disease is a disorder of the inner ear characterized by episodes of vertigo, fluctuating sensorineural hearing loss, tinnitus, and aural fullness. It typically affects one ear, begins between ages 40 and 60, and results from endolymphatic hydrops. Attacks are unpredictable and disabling, and the disease is progressive, with hearing loss becoming permanent over time.",
    [
        "Episodes of severe rotational vertigo lasting from 20 minutes to several hours.",
        "Fluctuating, low-frequency sensorineural hearing loss that becomes permanent with time.",
        "Tinnitus, often a low roaring or buzzing, and a sensation of aural fullness accompany attacks.",
        "Attacks are unpredictable and may be preceded by a warning period.",
        "Imbalance between attacks and, in advanced disease, bilateral involvement may occur.",
    ],
    [
        "The cause is unknown; endolymphatic hydrops, the excess accumulation of endolymph, is the pathologic hallmark.",
        "Genetic factors and a family history are implicated in some cases.",
        "Viral infection, autoimmune disease, and allergy have been proposed as triggers.",
        "Stress, dietary salt, caffeine, and alcohol may influence attack frequency.",
        "Migraine is a risk factor for Meni\\`ere's disease.",
    ],
    [
        "Diagnosis requires at least two episodes of spontaneous rotational vertigo lasting 20 minutes to 12 hours, audiometrically documented hearing loss, and fluctuating aural symptoms.",
        "Audiometry demonstrates low-frequency sensorineural hearing loss that fluctuates.",
        "Electrocochleography and the glycerol test support the diagnosis in some cases.",
        "MRI excludes vestibular schwannoma and other retrocochlear pathology.",
        "Caloric testing and vestibular evoked myogenic potentials assess vestibular function.",
    ],
    [
        "A low-salt diet, avoidance of caffeine and alcohol, and stress reduction reduce attack frequency.",
        "Diuretics, including hydrochlorothiazide, are used for symptom control.",
        "Betahistine is widely used, though evidence of benefit is limited.",
        "Abortive therapy includes vestibular suppressants, including benzodiazepines and antihistamines, during attacks.",
        "Intratympanic corticosteroids and gentamicin are used for refractory disease.",
        "Surgical options, including endolymphatic sac decompression and vestibular nerve section, are reserved for disabling disease.",
        "Vestibular rehabilitation improves balance between attacks.",
    ],
    [
        "There is no known way to prevent Meni\\`ere's disease.",
        "Dietary salt restriction and trigger avoidance may reduce attack frequency.",
        "Early diagnosis and treatment may slow hearing loss progression.",
    ],
    [
        "A first episode of severe vertigo, especially with hearing loss or neurologic symptoms, warrants urgent evaluation.",
        "Sudden hearing loss, progressive imbalance, or frequent disabling attacks require specialist assessment.",
    ],
    [
        "Vertigo",
        "Dizziness and vertigo",
        "Tinnitus",
        "Acoustic neuroma",
        "Vestibular migraine",
        "Labyrinthitis",
    ],
    [
        "MedlinePlus. Meniere's Disease. U.S. National Library of Medicine. Available at: https://medlineplus.gov/menieresdisease.html",
        "Lopez-Escamez JA, et al. Diagnostic criteria for Menière's disease. \\textit{J Vestib Res}. 2015.",
        "National Institute for Health and Care Excellence. Menière's disease. 2020.",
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
