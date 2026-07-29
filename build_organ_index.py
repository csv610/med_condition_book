#!/usr/bin/env python3
"""Build organ-to-conditions index for MedConditions book - refined version."""

import re
import os
from collections import defaultdict

CHAPTERS_DIR = "chapters"

# Organ categories with rules
# (organ_name, [positive keywords matching filename], [positive keywords matching description], [negative keywords in filename])
ORGAN_RULES = [
    ("Brain \\& Nervous System", [
        "alzheimers", "parkinsons", "multiple_sclerosis", "migraine",
        "stroke", "epilepsy", "seizure", "meningitis", "encephalitis",
        "brain_tumor", "brain_aneurysm", "brain_cancer", "glioblastoma",
        "glioma", "neuropathy", "neuralgia", "trigeminal", "bell_palsy",
        "myasthenia_gravis", "guillain_barre", "hydrocephalus", "spina_bifida",
        "cauda_equina", "cerebral_palsy", "dementia", "alzheimer",
        "parkinson", "essential_tremor", "restless_legs", "narcolepsy",
        "tourette", "carpal_tunnel", "tinnitus", "vertigo", "menieres",
        "amyotrophic_lateral", "ataxia", "brachial_plexus", "cerebral_aneurysm",
        "charcot_marie_tooth", "chiari_malformation", "concussion",
        "dystonia", "encephalopathy", "headache", "hydrocephalus",
        "intracranial", "moyamoya", "syringomyelia", "transient_ischemic",
        "trigeminal_neuralgia", "vascular_dementia"
    ], [
        "brain", "cerebral", "cerebellar", "stroke", "seizure", "epilepsy",
        "migraine", "headache", "neuropathy", "neuralgia", "meningitis",
        "encephalitis", "parkinson", "alzheimer", "dementia", "multiple sclerosis",
        "spinal cord", "neuroblastoma", "glioblastoma", "glioma",
        "hydrocephalus", "cauda equina", "trigeminal", "bell palsy",
        "myasthenia gravis", "guillain", "intracranial", "concussion",
        "transient ischemic", "subarachnoid", "subdural",
        "cranial nerve", "cerebral palsy", "essential tremor",
        "restless legs", "narcolepsy", "carpal tunnel",
        "tourette", "tinnitus", "vertigo", "meniere",
        "nervous system", "neurologic", "neuronal"
    ], []),
    ("Eye", [
        "macular_degeneration", "glaucoma", "cataract", "conjunctivitis",
        "uveitis", "strabismus", "amblyopia", "retinopathy",
        "color_blindness", "colorblindness", "blepharitis", "dry_eye",
        "chalazion", "stye", "optic_neuritis", "retinal_detachment",
        "diabetic_retinopathy", "nystagmus", "presbyopia",
        "vision", "blindness", "eye"
    ], [
        "eye", "ocular", "retina", "corneal", "cataract", "glaucoma",
        "macular degeneration", "conjunctivitis", "uveitis",
        "strabismus", "amblyopia", "blindness", "vision",
        "retinopathy", "optic", "chalazion", "stye",
        "color blindness", "keratitis", "retinal", "vitreous",
        "choroidal", "blepharitis", "dry eye", "nystagmus",
        "presbyopia", "ophthalmic"
    ], []),
    ("Ear, Nose \\& Throat", [
        "sinusitis", "otitis", "tonsillitis", "pharyngitis",
        "laryngitis", "hearing_loss", "deafness", "epiglottitis",
        "mastoiditis", "labyrinthitis", "menieres", "tinnitus",
        "vertigo", "nose", "nasal", "throat", "ear",
        "allergic_rhinitis", "hay_fever", "voice", "hoarseness",
        "smell_disorder", "anosmia", "eustachian"
    ], [
        "ear", "hearing", "otitis", "sinusitis", "pharyngitis",
        "tonsillitis", "laryngitis", "voice", "hoarseness",
        "swallowing", "dysphagia", "nasal", "sinus",
        "mastoiditis", "epiglottitis", "hearing loss",
        "labyrinthitis", "eustachian", "olfactory"
    ], []),
    ("Lungs \\& Respiratory", [
        "asthma", "copd", "bronchitis", "pneumonia", "emphysema",
        "tuberculosis", "sarcoidosis", "cystic_fibrosis",
        "pulmonary_embolism", "pulmonary_hypertension",
        "pulmonary_fibrosis", "bronchiectasis", "sleep_apnea",
        "lung_cancer", "mesothelioma", "pleurisy", "croup",
        "bronchiolitis", "atelectasis", "asbestosis", "silicosis",
        "covid", "respiratory", "pleural", "pneumothorax",
        "hypersensitivity_pneumonitis", "pneumoconiosis",
        "pulmonary_edema", "respiratory_failure", "ards"
    ], [
        "lung", "pulmonary", "respiratory", "breathing", "asthma",
        "copd", "bronchitis", "pneumonia", "emphysema", "pneumothorax",
        "pleural", "tuberculosis", "sarcoidosis", "cystic fibrosis",
        "pulmonary embolism", "pulmonary hypertension",
        "interstitial lung", "pulmonary fibrosis", "bronchiectasis",
        "sleep apnea", "croup", "bronchiolitis", "lung cancer",
        "mesothelioma", "pleurisy", "asbestosis", "silicosis",
        "pneumoconiosis", "chest infection"
    ], []),
    ("Heart \\& Blood Vessels", [
        "heart_attack", "myocardial_infarction", "coronary_artery",
        "angina", "heart_failure", "cardiomyopathy", "pericarditis",
        "myocarditis", "endocarditis", "aortic_stenosis",
        "mitral_valve", "atrial_fibrillation", "arrhythmia",
        "hypertension", "peripheral_artery_disease",
        "aneurysm", "atherosclerosis", "hyperlipidemia",
        "varicose_veins", "deep_vein_thrombosis", "dvt",
        "pulmonary_embolism", "lymphedema", "vasculitis",
        "raynauds_disease", "buerger", "tachycardia",
        "heart_block", "syncope", "rheumatic_heart",
        "coarctation", "ventricular_septal", "patent_ductus",
        "tetralogy_of_fallot", "orthostatic_hypotension",
        "giant_cell_arteritis", "takayasus", "cardiac",
        "cardiovascular", "blood_pressure", "cholesterol",
        "intermittent_claudication", "venous", "phlebitis"
    ], [
        "heart", "cardiac", "cardiovascular", "myocardial", "coronary",
        "arrhythmia", "atrial fibrillation", "angina", "heart failure",
        "cardiomyopathy", "pericarditis", "myocarditis", "endocarditis",
        "valvular", "aortic stenosis", "mitral", "hypertension",
        "artery", "arterial", "vein", "venous",
        "peripheral artery", "aneurysm", "atherosclerosis",
        "claudication", "varicose", "deep vein",
        "dvt", "pulmonary embolism", "vasculitis",
        "raynaud", "tachycardia", "bradycardia",
        "heart block", "palpitations", "syncope",
        "septal defect", "rheumatic heart",
        "high blood pressure", "orthostatic blood pressure"
    ], []),
    ("Blood \\& Lymphatic", [
        "anemia", "leukemia", "lymphoma", "multiple_myeloma",
        "sickle_cell_disease", "thalassemia", "hemophilia",
        "hemochromatosis", "polycythemia", "myelofibrosis",
        "myelodysplastic", "aplastic_anemia", "iron_deficiency",
        "pernicious_anemia", "vitamin_b12_deficiency",
        "folate_deficiency", "neutropenia", "thrombocytopenia",
        "pancytopenia", "thrombophilia", "antiphospholipid",
        "hodgkin", "non_hodgkin_lymphoma", "hairy_cell",
        "blood_disorders", "bleeding_disorders", "blood_clots",
        "lymphatic", "lymph_node", "spleen", "splenic",
        "g6pd_deficiency", "hemoglobin"
    ], [
        "anemia", "leukemia", "lymphoma", "myeloma",
        "hemoglobin", "sickle cell", "thalassemia", "hemophilia",
        "coagulation", "clotting", "thrombophilia",
        "hemochromatosis", "lymph node", "spleen", "splenic",
        "lymphatic", "pancytopenia", "neutropenia",
        "thrombocytopenia", "polycythemia", "myelofibrosis",
        "myelodysplastic", "aplastic anemia",
        "iron deficiency", "pernicious anemia",
        "vitamin b12 deficiency", "folate deficiency",
        "g6pd deficiency", "blood cell", "hematologic"
    ], ["atherosclerosis", "angina", "myocardial", "stroke", "aneurysm",
        "colorectal", "hemorrhoid", "ulcerative", "gastritis",
        "esophageal", "colon", "animal_bite", "dengue", "fifth_disease",
        "balantidiasis", "cancer_in_children", "colonic_polyps"]),
    ("Immune System \\& Autoimmune", [
        "lupus", "systemic_lupus", "scleroderma", "sjogrens",
        "rheumatoid_arthritis", "ankylosing_spondylitis",
        "psoriatic_arthritis", "vasculitis", "granulomatosis",
        "allergy", "anaphylaxis", "angioedema", "urticaria",
        "hives", "hiv", "aids", "immunodeficiency",
        "polymyositis", "dermatomyositis", "mixed_connective_tissue",
        "cryoglobulinemia", "graft_versus_host",
        "chronic_fatigue", "fibromyalgia", "autoimmune",
        "immune", "connective_tissue_disorders",
        "allergic_rhinitis", "hay_fever", "food_allergy",
        "drug_allergy", "bee_sting", "latex_allergy"
    ], [
        "immune", "autoimmune", "lupus", "scleroderma", "sjogren",
        "rheumatoid arthritis", "ankylosing spondylitis",
        "psoriatic arthritis", "vasculitis", "granulomatosis",
        "allergy", "allergic", "anaphylaxis", "angioedema",
        "urticaria", "hives", "immunodeficiency",
        "graft versus host", "transplant rejection",
        "cryoglobulinemia", "mixed connective tissue",
        "polymyositis", "dermatomyositis",
        "chronic fatigue syndrome"
    ], []),
    ("Digestive System", [
        "gerd", "gastroesophageal", "peptic_ulcer", "gastritis",
        "crohns", "ulcerative_colitis", "irritable_bowel",
        "ibs", "diverticulitis", "appendicitis", "pancreatitis",
        "celiac", "hemorrhoids", "constipation", "hernia",
        "hiatal_hernia", "inguinal_hernia", "gastroparesis",
        "gallstones", "cholecystitis", "cholelithiasis",
        "gastroenteritis", "colorectal_cancer", "colon_cancer",
        "rectal_cancer", "anal_cancer", "anal_fissure",
        "anal_fistula", "peritonitis", "malabsorption",
        "lactose_intolerance", "dyspepsia", "pyloric_stenosis",
        "intestinal_obstruction", "short_bowel",
        "gastric_cancer", "esophageal_cancer",
        "barretts", "abdominal_pain", "colonic_polyps",
        "gastrointestinal_bleeding", "stomach", "intestine",
        "anus", "rectal", "bowel", "digestive"
    ], [
        "digestive", "gastrointestinal", "stomach", "intestine",
        "colon", "bowel", "esophageal", "rectal",
        "anus", "anal", "gastritis", "peptic",
        "gastroesophageal", "reflux", "crohn",
        "ulcerative colitis", "irritable bowel",
        "diverticulitis", "appendicitis", "pancreatitis",
        "celiac", "gluten", "hemorrhoids",
        "constipation", "diarrhea", "vomiting",
        "hernia", "gastroparesis", "dyspepsia",
        "gallbladder", "gallstone", "cholecystitis",
        "peritonitis", "gastroenteritis", "colorectal",
        "anal fissure", "pyloric", "intestinal obstruction",
        "malabsorption", "lactose intolerance",
        "gastric", "barrett", "esophagus"
    ], []),
    ("Liver \\& Gallbladder", [
        "hepatitis", "cirrhosis", "fatty_liver", "nash",
        "primary_biliary_cholangitis", "primary_sclerosing_cholangitis",
        "autoimmune_hepatitis", "wilson_disease",
        "hemochromatosis", "cholecystitis", "gallstones",
        "cholangiocarcinoma", "liver_cancer", "hepatocellular",
        "budd_chiari", "alpha_1_antitrypsin", "jaundice",
        "ascites", "liver", "hepatic", "biliary"
    ], [
        "liver", "hepatic", "hepatitis", "cirrhosis", "hepatocellular",
        "fatty liver", "alcoholic liver", "primary biliary",
        "primary sclerosing cholangitis", "autoimmune hepatitis",
        "wilson", "biliary", "gallbladder",
        "gallstone", "cholecystitis", "cholangiocarcinoma",
        "portal hypertension", "ascites", "jaundice",
        "budd-chiari", "alpha-1 antitrypsin"
    ], []),
    ("Kidneys \\& Urinary", [
        "glomerulonephritis", "nephrotic_syndrome", "kidney_stone",
        "nephrolithiasis", "uti", "urinary_tract", "cystitis",
        "pyelonephritis", "urethritis", "kidney_failure",
        "renal_failure", "polycystic_kidney", "hydronephrosis",
        "interstitial_cystitis", "bladder_cancer",
        "kidney_cancer", "renal_cell_carcinoma",
        "prostatitis", "benign_prostatic_hyperplasia",
        "incontinence", "enuresis", "urethral_stricture",
        "kidney", "renal", "urinary", "bladder"
    ], [
        "kidney", "renal", "nephrotic", "nephritic", "glomerulonephritis",
        "glomerular", "nephropathy", "urinary tract",
        "bladder", "cystitis", "pyelonephritis", "kidney stone",
        "nephrolithiasis", "urethra", "urethritis", "incontinence",
        "kidney failure", "end stage renal", "dialysis",
        "polycystic kidney", "hydronephrosis", "interstitial cystitis",
        "bladder cancer", "kidney cancer", "renal cell"
    ], []),
    ("Endocrine System", [
        "diabetes", "thyroid_cancer", "hyperthyroidism", "hypothyroidism",
        "graves", "hashimoto", "cushing", "addison",
        "acromegaly", "prolactinoma", "hyperparathyroidism",
        "osteoporosis", "menopause", "diabetes_insipidus",
        "siadh", "hypogonadism", "hyperaldosteronism",
        "pheochromocytoma", "goiter", "thyroiditis",
        "metabolic_syndrome", "obesity", "gout", "osteomalacia",
        "paget_disease_of_bone", "rickets", "vitamin_d_deficiency",
        "turner_syndrome", "klinefelter", "dwarfism",
        "growth_hormone", "parathyroid", "adrenal"
    ], [
        "endocrine", "hormone", "diabetes", "thyroid", "parathyroid",
        "adrenal", "pituitary", "hypothalamus", "hyperthyroidism",
        "hypothyroidism", "graves", "hashimoto", "cushing",
        "addison", "acromegaly", "prolactinoma",
        "diabetes insipidus", "siadh",
        "hypogonadism", "hyperaldosteronism", "pheochromocytoma",
        "goiter", "thyroiditis", "metabolic syndrome",
        "turner syndrome", "klinefelter"
    ], []),
    ("Bones \\& Joints", [
        "arthritis", "osteoarthritis", "rheumatoid_arthritis",
        "osteoporosis", "osteomyelitis", "paget_disease_of_bone",
        "gout", "pseudogout", "bursitis", "tendonitis",
        "tennis_elbow", "rotator_cuff", "frozen_shoulder",
        "sciatica", "herniated_disc", "spinal_stenosis",
        "ankylosing_spondylitis", "reactive_arthritis",
        "septic_arthritis", "osteogenesis_imperfecta",
        "rickets", "avascular_necrosis", "hip_fracture",
        "meniscus", "acl_injury", "fibromyalgia",
        "plantar_fasciitis", "achilles_tendonitis",
        "carpal_tunnel", "scoliosis", "kyphosis",
        "bunion", "hammer_toe", "flat_feet",
        "bone_cancer", "bone_diseases", "bone_infections",
        "fractures", "dislocations", "joint_disorders",
        "cartilage", "elbow", "shoulder", "knee",
        "hip", "ankle", "foot", "hand", "wrist",
        "finger", "toe", "neck_pain", "back_pain",
        "temporomandibular", "tmj", "jaw"
    ], [
        "bone", "joint", "arthritis", "osteoarthritis",
        "fracture", "spine", "vertebral", "scoliosis", "kyphosis",
        "osteoporosis", "osteomyelitis", "paget disease",
        "gout", "pseudogout", "bursitis", "tendonitis",
        "rotator cuff", "frozen shoulder", "back pain",
        "sciatica", "disc", "spinal stenosis",
        "ankylosing spondylitis", "reactive arthritis",
        "septic arthritis", "osteogenesis imperfecta",
        "avascular necrosis", "hip fracture",
        "shoulder", "knee", "meniscus", "acl",
        "fibromyalgia", "flat feet", "bunions",
        "plantar fasciitis", "achilles",
        "carpal tunnel", "temporomandibular",
        "tmj", "musculoskeletal"
    ], []),
    ("Muscles", [
        "muscular_dystrophy", "myasthenia_gravis", "polymyositis",
        "dermatomyositis", "rhabdomyolysis", "fibromyalgia",
        "compartment_syndrome", "myotonic", "myopathy",
        "muscle", "muscular"
    ], [
        "muscle", "muscular", "myopathy", "myositis",
        "polymyositis", "dermatomyositis", "muscular dystrophy",
        "myotonic", "myasthenia gravis", "rhabdomyolysis",
        "myalgia", "muscle strain", "compartment syndrome"
    ], []),
    ("Skin", [
        "acne", "rosacea", "psoriasis", "eczema", "dermatitis",
        "cellulitis", "abscess", "impetigo", "warts",
        "molluscum", "ringworm", "tinea", "candidiasis",
        "melanoma", "skin_cancer", "basal_cell", "squamous_cell",
        "urticaria", "hives", "alopecia", "vitiligo",
        "hidradenitis", "lichen_planus", "seborrheic_dermatitis",
        "actinic_keratosis", "seborrheic_keratosis",
        "scabies", "lice", "chickenpox", "shingles",
        "necrotizing_fasciitis", "burns", "pressure_ulcer",
        "bedsores", "ingrown_toenail", "onychomycosis",
        "hyperhidrosis", "contact_dermatitis",
        "poison_ivy", "keloid", "mole", "nevus",
        "skin_infections", "skin_disorders", "skin_tags",
        "calluses", "corns", "bruises", "frostbite",
        "wounds", "bed_sore", "scars", "stretch_marks"
    ], [
        "skin", "dermatitis", "eczema", "psoriasis", "acne",
        "rosacea", "cellulitis", "impetigo",
        "warts", "molluscum", "fungal skin",
        "ringworm", "tinea", "melanoma",
        "skin cancer", "basal cell", "squamous cell",
        "urticaria", "hives", "alopecia",
        "hair loss", "vitiligo", "pressure ulcer",
        "burn", "scar", "keloid",
        "hyperhidrosis", "lichen planus",
        "hidradenitis", "pruritus",
        "nail infection", "onychomycosis",
        "ingrown toenail", "seborrheic",
        "contact dermatitis", "poison ivy",
        "actinic keratosis", "seborrheic keratosis",
        "mole", "scabies", "lice",
        "chickenpox", "measles", "rubella",
        "hand foot mouth", "scarlet fever",
        "necrotizing fasciitis", "wound"
    ], []),
    ("Breast", [
        "breast_cancer", "mastitis", "fibrocystic_breast",
        "gynecomastia", "breast_lump", "breast"
    ], [
        "breast", "mammary", "lactation", "mastitis",
        "breast cancer", "breast lump", "fibrocystic",
        "gynecomastia", "nipple"
    ], []),
    ("Female Reproductive", [
        "uterine_fibroids", "endometriosis", "pcos",
        "polycystic_ovary", "ovarian_cancer", "cervical_cancer",
        "uterine_cancer", "endometrial_cancer", "vaginal_cancer",
        "vulvar_cancer", "pelvic_inflammatory_disease",
        "preeclampsia", "eclampsia", "ectopic_pregnancy",
        "miscarriage", "infertility", "vaginitis",
        "bacterial_vaginosis", "yeast_infection",
        "genital_warts", "hpv", "pmdd",
        "premenstrual", "menopause", "postpartum_depression",
        "gestational_diabetes", "cervical_dysplasia",
        "ovarian_cyst", "menstrual", "endometrial",
        "uterus", "ovary", "cervix", "vagina",
        "vulva", "fallopian", "pregnancy",
        "contraception", "birth_control",
        "abortion", "miscarriage", "amniotic",
        "placenta_previa", "placental"
    ], [
        "uterus", "uterine", "ovary", "ovarian", "cervix", "cervical",
        "vagina", "vaginal", "vulva", "vulvar", "fallopian",
        "endometriosis", "endometrial", "fibroid", "menstrual",
        "premenstrual", "pregnancy", "prenatal",
        "postpartum", "eclampsia", "preeclampsia", "gestational",
        "menopause", "ovarian cancer", "cervical cancer",
        "uterine cancer", "pelvic inflammatory",
        "polycystic ovary", "infertility",
        "contraception", "abortion",
        "miscarriage", "ectopic pregnancy",
        "placental", "amniotic",
        "vaginitis", "yeast infection", "bacterial vaginosis",
        "human papillomavirus", "genital warts"
    ], []),
    ("Male Reproductive", [
        "prostatitis", "benign_prostatic_hyperplasia", "prostate_cancer",
        "testicular_cancer", "penile_cancer", "erectile_dysfunction",
        "priapism", "balanitis", "orchitis", "epididymitis",
        "varicocele", "hydrocele", "spermatocele",
        "hypogonadism", "peyronie", "phimosis",
        "paraphimosis", "male_infertility", "vasectomy",
        "testicle", "penis", "scrotum", "semen", "sperm"
    ], [
        "prostate", "testicle", "testicular", "penis", "penile",
        "scrotum", "epididymis", "semen", "sperm",
        "ejaculation", "erectile", "priapism", "balanitis",
        "prostatitis", "benign prostatic",
        "testicular cancer", "penile cancer", "orchitis",
        "varicocele", "hydrocele",
        "hypogonadism", "low testosterone",
        "vasectomy", "phimosis", "paraphimosis", "peyronie"
    ], []),
    ("Mental \\& Behavioral", [
        "depression", "anxiety", "bipolar", "schizophrenia",
        "ptsd", "ocd", "panic_disorder", "phobia",
        "anorexia", "bulimia", "eating_disorder",
        "adhd", "autism", "borderline",
        "alcoholism", "addiction", "insomnia",
        "seasonal_affective", "postpartum_depression",
        "personality_disorder", "narcissistic",
        "antisocial", "grief", "bereavement",
        "panic", "social_anxiety", "agoraphobia",
        "mental", "psychiatric", "psychological",
        "stress", "adjustment_disorder",
        "dissociative", "somatic", "conversion",
        "sleep_disorder", "gambling_addiction",
        "substance_abuse", "drug_addiction"
    ], [
        "depression", "anxiety", "bipolar", "schizophrenia",
        "psychosis", "ptsd", "post-traumatic",
        "ocd", "obsessive compulsive", "panic",
        "phobia", "eating disorder", "anorexia",
        "bulimia", "adhd", "attention deficit",
        "autism", "personality disorder",
        "borderline", "narcissistic", "antisocial",
        "suicide", "addiction", "substance abuse",
        "alcoholism", "sleep disorder", "insomnia",
        "stress", "adjustment disorder",
        "seasonal affective", "postpartum depression",
        "grief", "bereavement", "dissociative",
        "somatic", "conversion", "factitious",
        "mental health", "psychiatric"
    ], []),
    ("Dental \\& Oral", [
        "cavity", "tooth_decay", "gingivitis", "periodontitis",
        "oral_cancer", "mouth_cancer", "tmj", "temporomandibular",
        "canker_sore", "cold_sore", "oral_herpes",
        "salivary_gland", "sjogrens", "leukoplakia",
        "halitosis", "impacted_tooth", "wisdom_tooth",
        "abscess_tooth", "pericoronitis", "dental_caries",
        "aphthous_ulcer", "dry_socket", "dental",
        "tooth", "teeth", "gum", "mouth", "tongue", "lip"
    ], [
        "tooth", "teeth", "dental", "gum", "periodontal",
        "gingivitis", "cavity", "caries",
        "oral cancer", "mouth cancer", "tongue",
        "salivary gland", "dry mouth", "xerostomia",
        "temporomandibular", "tmj", "jaw",
        "halitosis", "canker sore", "aphthous",
        "cold sore", "leukoplakia", "impacted tooth",
        "pericoronitis", "pulpitis", "dental abscess"
    ], []),
    ("Nutrition \\& Metabolism", [
        "obesity", "g6pd_deficiency", "phenylketonuria", "pku",
        "galactosemia", "maple_syrup_urine", "gaucher",
        "fabry", "pompe", "mucopolysaccharidosis",
        "porphyria", "hyperlipidemia", "hypercholesterolemia",
        "lysosomal_storage", "glycogen_storage",
        "wilson_disease", "hemochromatosis",
        "vitamin_deficiency", "malnutrition",
        "calcium_deficiency", "iron_deficiency",
        "vitamin_b12_deficiency", "folate_deficiency",
        "metabolic_disorder", "nutrition"
    ], [
        "nutrition", "malnutrition", "vitamin", "deficiency",
        "obesity", "overweight", "metabolic",
        "iron deficiency", "vitamin b12", "folate",
        "scurvy", "beriberi", "pellagra",
        "g6pd", "phenylketonuria", "pku",
        "galactosemia", "maple syrup",
        "lysosomal", "glycogen storage",
        "gaucher", "fabry", "pompe",
        "mucopolysaccharidosis", "porphyria",
        "hyperlipidemia", "hypercholesterolemia",
        "inborn error", "metabolic disorder"
    ], []),
    ("Infectious Diseases", [
        "tuberculosis", "hiv", "aids", "covid",
        "influenza", "common_cold", "strep_throat",
        "tetanus", "diphtheria", "pertussis",
        "measles", "mumps", "rubella", "chickenpox",
        "shingles", "herpes_simplex", "herpes_zoster",
        "hpv", "hepatitis", "mononucleosis",
        "west_nile", "zika", "dengue", "malaria",
        "lyme_disease", "syphilis", "gonorrhea",
        "chlamydia", "trichomoniasis",
        "aspergillosis", "histoplasmosis",
        "coccidioidomycosis", "blastomycosis",
        "cryptococcosis", "toxoplasmosis",
        "giardia", "pinworm", "rabies",
        "botulism", "anthrax", "plague",
        "leprosy", "cholera", "typhoid",
        "brucellosis", "leptospirosis",
        "ehrlichiosis", "anaplasmosis", "babesiosis",
        "cryptosporidium", "necrotizing_fasciitis",
        "scarlet_fever", "impetigo", "cellulitis",
        "mrsa", "staph_infection", "strep_infection",
        "sepsis", "septic_shock", "chikungunya",
        "hand_foot_mouth", "fifth_disease",
        "roseola", "rotavirus", "norovirus",
        "adenovirus", "rsv", "respiratory_syncytial",
        "parvovirus", "epstein_barr", "cytomegalovirus",
        "hantavirus", "yellow_fever", "typhus",
        "listeria", "salmonella", "shigella",
        "e_coli", "campylobacter", "clostridium",
        "staphylococcus", "streptococcus",
        "pneumococcal", "meningococcal",
        "haemophilus", "legionella", "psittacosis",
        "cat_scratch", "toxocariasis", "trichinosis",
        "schistosomiasis", "filariasis", "leishmaniasis",
        "african_trypanosomiasis", "chagas",
        "amoeba", "tapeworm", "hookworm", "roundworm",
        "scabies", "pediculosis", "lice",
        "fungal_infection", "ringworm", "candidiasis",
        "animal_bites", "insect_bites", "tick_bite"
    ], [
        "infection", "infectious", "bacterial", "viral", "fungal",
        "parasitic", "sepsis", "fever", "abscess",
        "pneumonia", "meningitis", "encephalitis",
        "tuberculosis", "hiv", "aids", "covid",
        "influenza", "cold", "strep",
        "tetanus", "diphtheria", "pertussis",
        "measles", "mumps", "rubella", "chickenpox",
        "shingles", "herpes", "hpv",
        "hepatitis", "mononucleosis",
        "west nile", "zika", "dengue", "malaria",
        "lyme", "syphilis", "gonorrhea",
        "chlamydia", "trichomoniasis",
        "aspergillosis", "histoplasmosis",
        "coccidioidomycosis", "blastomycosis",
        "cryptococcosis", "toxoplasmosis",
        "giardia", "pinworm", "rabies",
        "botulism", "anthrax", "plague",
        "leprosy", "cholera", "typhoid",
        "brucellosis", "leptospirosis",
        "anaplasmosis", "babesiosis",
        "cryptosporidium", "scarlet fever",
        "septic shock", "chikungunya",
        "hand foot mouth", "fifth disease",
        "roseola", "rotavirus", "norovirus",
        "rsv", "epstein-barr", "cytomegalovirus",
        "hantavirus", "yellow fever",
        "salmonella", "shigella", "e coli",
        "campylobacter", "listeria",
        "legionella", "cat scratch",
        "schistosomiasis", "leishmaniasis",
        "chagas", "amoeba", "tapeworm",
        "hookworm", "scabies", "lice",
        "animal bite", "insect bite",
        "tick-borne", "vector-borne",
        "food poisoning", "sexually transmitted",
        "sti", "std"
    ], []),
    ("Cancer \\& Oncology", [
        "cancer", "leukemia", "lymphoma", "myeloma",
        "melanoma", "glioma", "glioblastoma",
        "sarcoma", "mesothelioma", "carcinoma",
        "hodgkin", "non_hodgkin_lymphoma", "thymoma",
        "carcinoid", "meningioma", "neurofibroma",
        "schwannoma", "osteosarcoma", "retinoblastoma",
        "wilms_tumor", "nephroblastoma",
        "bone_cancer", "brain_cancer", "lung_cancer",
        "breast_cancer", "prostate_cancer", "colon_cancer",
        "rectal_cancer", "bladder_cancer", "kidney_cancer",
        "liver_cancer", "pancreatic_cancer", "ovarian_cancer",
        "cervical_cancer", "uterine_cancer", "testicular_cancer",
        "thyroid_cancer", "oral_cancer", "skin_cancer",
        "stomach_cancer", "esophageal_cancer", "anal_cancer",
        "vaginal_cancer", "vulvar_cancer", "penile_cancer",
        "cancer_in_children", "childhood_cancer"
    ], [
        "cancer", "carcinoma", "sarcoma", "tumor", "malignant",
        "metastasis", "neoplasm", "chemotherapy",
        "radiation therapy", "immunotherapy",
        "leukemia", "lymphoma", "myeloma", "melanoma",
        "glioma", "glioblastoma", "mesothelioma",
        "adenocarcinoma", "basal cell", "squamous cell",
        "hodgkin", "oncologic"
    ], []),
]


def get_condition_name(filepath):
    """Extract the condition name from the chapter title."""
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    m = re.search(r'\\chapter\{([^}]+)\}', content)
    if m:
        return m.group(1)
    return None

def get_description(filepath):
    """Extract just the Description section content."""
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    m = re.search(r'\\condsection\{Description\}\s*\n(.*?)(?:\\condsection|\\clearpage)', content, re.DOTALL)
    if m:
        return m.group(1).lower()
    return content.lower()

def classify_condition(filepath, filename):
    """Classify a condition by organ system."""
    base = filename.replace('condition_', '').replace('.tex', '').lower()
    desc = get_description(filepath)

    matches = []
    for organ_name, fname_patterns, desc_keywords, neg_fname_patterns in ORGAN_RULES:
        score = 0

        # Check if filename matches negative patterns (exclude)
        excluded = False
        for pat in neg_fname_patterns:
            if pat.lower() in base:
                excluded = True
                break

        # Check filename patterns (strong signal)
        for pat in fname_patterns:
            if pat.lower() in base:
                score += 3
                break

        # Check description keywords
        for kw in desc_keywords:
            if kw.lower() in desc:
                score += 1

        if score >= 3 and not excluded:
            matches.append((organ_name, score))

    matches.sort(key=lambda x: -x[1])
    return [m[0] for m in matches[:3]]


def main():
    files = sorted([f for f in os.listdir(CHAPTERS_DIR) if f.endswith('.tex') and f.startswith('condition_')])
    print(f"Processing {len(files)} condition files...")

    organ_conditions = defaultdict(list)

    for fname in files:
        filepath = os.path.join(CHAPTERS_DIR, fname)
        name = get_condition_name(filepath)
        if not name:
            print(f"  Could not extract name from {fname}")
            continue

        organs = classify_condition(filepath, fname)
        if not organs:
            organs = ["General / Multiple Systems"]

        for organ in organs:
            if name not in organ_conditions[organ]:
                organ_conditions[organ].append(name)

    for organ in organ_conditions:
        organ_conditions[organ].sort()

    # Generate LaTeX
    lines = []
    lines.append(r"\chapter{Organ Index}")
    lines.append(r"\label{ch:organ_index}")
    lines.append("")
    lines.append(r"This appendix lists medical conditions grouped by the primary organ or body system they affect.")
    lines.append(r"Many conditions involve multiple systems and appear under more than one heading.")
    lines.append("")

    sorted_organs = sorted(organ_conditions.keys())
    for organ in sorted_organs:
        conditions = organ_conditions[organ]
        lines.append(r"\section*{" + organ + "}")
        lines.append(r"\begin{itemize}")
        for cond in conditions:
            cond_escaped = cond.replace('&', r'\&').replace('~', r'\textasciitilde{}').replace('_', r'\_')
            lines.append(r"  \item " + cond_escaped)
        lines.append(r"\end{itemize}")
        lines.append("")

    lines.append(r"\clearpage")

    output = "\n".join(lines)
    with open("appendix_organ_index.tex", "w", encoding="utf-8") as f:
        f.write(output)

    print(f"\nDone! {len(sorted_organs)} organ categories, {sum(len(v) for v in organ_conditions.values())} total entries.")
    for organ in sorted_organs:
        print(f"  {organ}: {len(organ_conditions[organ])} conditions")

if __name__ == "__main__":
    main()
