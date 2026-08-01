#!/usr/bin/env python3
"""Generate a second batch of missing condition chapters for the Medical Conditions reference book."""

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
    "Malaria",
    "Malaria is a life-threatening parasitic infection caused by Plasmodium species, transmitted by the bite of infected female Anopheles mosquitoes. Plasmodium falciparum causes the most severe disease and the majority of deaths, while P. vivax, P. ovale, and P. malariae cause milder illness, with P. vivax and P. ovale establishing dormant liver stages. Malaria is endemic across much of the tropics and subtropics and remains one of the world's most important infectious causes of mortality, particularly in sub-Saharan Africa.",
    [
        "Cyclic fevers with chills and rigors, headache, myalgia, and malaise occur in paroxysms.",
        "Nausea, vomiting, diarrhea, and abdominal pain are common.",
        "Anemia and jaundice reflect hemolysis of parasitized red blood cells.",
        "Severe falciparum malaria causes confusion, seizures, coma (cerebral malaria), respiratory distress, renal failure, and circulatory collapse.",
        "Splenomegaly and hepatomegaly may be present; relapses occur with dormant liver hypnozoites in P. vivax and P. ovale infections.",
    ],
    [
        "Malaria is transmitted by the bite of infected female Anopheles mosquitoes, with transmission most intense in sub-Saharan Africa.",
        "Plasmodium falciparum, P. vivax, P. ovale, P. malariae, and P. knowlesi cause human disease.",
        "Blood transfusion, organ transplantation, needle sharing, and congenital transmission are rarer routes.",
        "Travelers to endemic regions are at risk; immunity wanes and nonimmune visitors develop severe disease more readily.",
        "Warm, humid climates and stagnant water favor mosquito breeding and transmission.",
    ],
    [
        "Thick and thin peripheral blood smears identify the species and quantify parasitemia and are the diagnostic standard.",
        "Rapid diagnostic tests detect parasite antigens and are useful where microscopy is unavailable.",
        "Nucleic acid amplification testing by polymerase chain reaction is highly sensitive and used to confirm species.",
        "Complete blood count shows anemia, thrombocytopenia, and leukopenia; organ function tests assess severity.",
        "Testing should be repeated every 12 to 24 hours if initial smears are negative but suspicion remains high.",
    ],
    [
        "Uncomplicated falciparum malaria is treated with artemisinin-based combination therapy, including artemether-lumefantrine or artesunate plus another agent.",
        "Severe malaria is a medical emergency treated with intravenous artesunate followed by a full oral course.",
        "P. vivax and P. ovale infections require treatment of blood stages plus primaquine to eradicate dormant liver hypnozoites.",
        "Chloroquine remains effective for susceptible P. vivax and other species in areas without resistance.",
        "Supportive care includes fluids, correction of hypoglycemia and anemia, and management of complications.",
    ],
    [
        "Vaccination with the RTS,S or RTS,S/AS01 vaccine provides partial protection in young children in endemic areas.",
        "Insecticide-treated bed nets and indoor residual spraying substantially reduce transmission.",
        "Prophylactic antimalarial drugs, including atovaquone-proguanil, doxycycline, or mefloquine, are recommended for travelers.",
        "Environmental management to reduce mosquito breeding sites and vector control are essential.",
        "Prompt diagnosis and treatment of cases interrupt transmission in communities.",
    ],
    [
        "Fever in anyone who has traveled to a malarial region within the past year requires urgent testing and treatment.",
        "Severe symptoms, including confusion, seizures, dark urine, difficulty breathing, or reduced urine output, are medical emergencies.",
    ],
    [
        "Dengue",
        "Typhoid fever",
        "Leptospirosis",
        "Sepsis",
        "Influenza",
        "Hepatitis",
    ],
    [
        "MedlinePlus. Malaria. U.S. National Library of Medicine. Available at: https://medlineplus.gov/malaria.html",
        "World Health Organization. World malaria report. 2024.",
        "White NJ, et al. Malaria. \\textit{Lancet}. 2014.",
    ],
)


c(
    "Rabies",
    "Rabies is a nearly always fatal viral encephalitis caused by the rabies virus, transmitted through the saliva of infected animals, most commonly by bites. Although rare in developed countries, rabies causes tens of thousands of deaths annually in Africa and Asia, primarily through dog-mediated transmission. Rabies is entirely preventable with prompt post-exposure prophylaxis, making immediate evaluation after potential exposure critical.",
    [
        "The incubation period averages one to three months but ranges from days to years.",
        "Prodromal symptoms include fever, malaise, headache, and paresthesia or pain at the bite site.",
        "Furious rabies causes hydrophobia, aerophobia, agitation, hypersalivation, and seizures.",
        "Paralytic rabies presents with progressive flaccid paralysis that may be mistaken for Guillain-Barr\\'e syndrome.",
        "Once clinical disease develops, the illness progresses rapidly to coma and death.",
    ],
    [
        "Rabies virus is transmitted by the bite of an infected mammal, most commonly dogs, bats, and wild carnivores.",
        "Nonbite transmission through saliva contamination of broken skin or mucous membranes is rare.",
        "Bat exposures, including unnoticed bites, are an important source in the Americas.",
        "The virus travels along peripheral nerves to the central nervous system, where it replicates.",
        "Domestic dog vaccination and control have eliminated canine rabies in many regions.",
    ],
    [
        "Post-exposure risk assessment and management begin immediately based on the exposure type and animal status.",
        "Diagnosis before death is suspected clinically and may be supported by saliva, skin, or cerebrospinal fluid testing for viral RNA.",
        "Antemortem diagnosis is difficult; laboratory confirmation is primarily by rabies virus-specific antibody, antigen, or RNA detection.",
        "Direct fluorescent antibody testing of brain tissue is used for postmortem and animal diagnosis.",
    ],
    [
        "Post-exposure prophylaxis consists of thorough wound cleaning, rabies vaccine, and rabies immune globulin for category III exposures.",
        "The vaccine is administered intramuscularly on days 0, 3, 7, and 14, or intradermally in abbreviated regimens.",
        "Rabies immune globulin is infiltrated around the wound on day 0 for previously unvaccinated persons.",
        "Preexposure prophylaxis vaccination is recommended for travelers and occupational groups at high risk.",
        "Clinical rabies has no effective treatment; supportive intensive care is the only option and is rarely successful.",
    ],
    [
        "Vaccination of domestic dogs and cats and animal control are the most effective preventive measures.",
        "Avoidance of contact with wild and stray animals, particularly bats, reduces exposure.",
        "Preexposure prophylaxis for at-risk travelers and laboratory workers provides baseline immunity.",
        "Immediate wound cleansing and post-exposure prophylaxis after any potential exposure prevent disease.",
        "Public education about bite prevention and prompt care is essential in endemic areas.",
    ],
    [
        "Any bite, scratch, or mucous membrane exposure from a potentially rabid animal, especially a bat or a dog in an endemic area, requires immediate medical evaluation.",
        "A bat found in the room of a sleeping person or unattended child warrants post-exposure prophylaxis even without a recognized bite.",
    ],
    [
        "Encephalitis",
        "Tetanus",
        "Guillain-Barr\\'e syndrome",
        "Meningitis",
        "Animal bites",
        "Botulism",
    ],
    [
        "MedlinePlus. Rabies. U.S. National Library of Medicine. Available at: https://medlineplus.gov/rabies.html",
        "World Health Organization. Rabies vaccines: WHO position paper. \\textit{Wkly Epidemiol Rec}. 2018.",
        "Rupprecht CE, et al. Rabies re-examined. \\textit{Lancet Infect Dis}. 2002.",
    ],
)


c(
    "Typhoid Fever",
    "Typhoid fever is a systemic bacterial infection caused by Salmonella enterica serotype Typhi, transmitted through contaminated food and water. It is characterized by prolonged fever, abdominal pain, and a stepwise course and remains a major public health problem in developing regions with poor sanitation. Untreated disease carries a significant mortality risk, and a small proportion of survivors become chronic biliary or urinary carriers.",
    [
        "Prolonged, stepwise fever that increases over the first week and persists without treatment.",
        "Headache, malaise, anorexia, and a dry cough are common early features.",
        "Abdominal pain, constipation, or diarrhea may occur; a relative bradycardia is characteristic.",
        "Rose spots, faint pink macules on the trunk, may appear; hepatosplenomegaly develops in the second week.",
        "Complications include intestinal hemorrhage, perforation, encephalopathy, and shock.",
    ],
    [
        "Salmonella Typhi is transmitted by the fecal-oral route through contaminated food and water.",
        "Poor sanitation, unsafe drinking water, and inadequate hygiene facilitate transmission.",
        "Chronic carriers excrete the organism and sustain transmission in communities.",
        "Crowded living conditions and travel to endemic regions increase risk.",
        "Gastric acid suppression and immunodeficiency increase susceptibility.",
    ],
    [
        "Blood culture is the reference standard and is most sensitive in the first week of illness.",
        "Bone marrow culture is more sensitive but invasive.",
        "Stool and urine cultures become positive later in the illness and for carrier detection.",
        "The Widal test is poorly specific and not recommended as the sole diagnostic method.",
        "Nucleic acid amplification tests may provide rapid identification.",
    ],
    [
        "Azithromycin, ceftriaxone, or fluoroquinolones are used according to local resistance patterns.",
        "Multidrug-resistant and fluoroquinolone-resistant strains require careful antimicrobial selection.",
        "Intravenous therapy and supportive care are used for severe or complicated disease.",
        "Corticosteroids are used in severe typhoid with encephalopathy.",
        "Chronic carriers are treated with prolonged antimicrobial courses, sometimes combined with cholecystectomy for gallbladder carriage.",
    ],
    [
        "Safe drinking water, adequate sanitation, and hand hygiene prevent transmission.",
        "Typhoid vaccines, including the parenteral Vi polysaccharide and oral live-attenuated vaccines, provide protection for travelers and endemic populations.",
        "Treatment of cases and carriers interrupts chains of transmission.",
        "Careful food handling and consumption of properly cooked food reduce risk in endemic areas.",
    ],
    [
        "Prolonged fever, especially after travel to an endemic region or with abdominal symptoms, warrants evaluation.",
        "Sudden worsening abdominal pain, distension, or signs of shock suggest intestinal perforation and require emergency care.",
    ],
    [
        "Malaria",
        "Dengue",
        "Sepsis",
        "Appendicitis",
        "Gastroenteritis",
        "Brucellosis",
    ],
    [
        "MedlinePlus. Typhoid Fever. U.S. National Library of Medicine. Available at: https://medlineplus.gov/typhoidfever.html",
        "Crump JA, et al. Global trends in typhoid and paratyphoid fever. \\textit{Clin Infect Dis}. 2010.",
        "World Health Organization. Typhoid vaccines: WHO position paper. \\textit{Wkly Epidemiol Rec}. 2018.",
    ],
)


c(
    "West Nile Virus",
    "West Nile virus is a mosquito-borne flavivirus that causes a spectrum of illness ranging from asymptomatic infection to West Nile fever and neuroinvasive disease, including meningitis, encephalitis, and acute flaccid paralysis. It is the leading cause of mosquito-borne neuroinvasive disease in the United States. The virus circulates between birds and Culex mosquitoes, with humans and horses as dead-end hosts.",
    [
        "Most infections, roughly 80\\%, are asymptomatic.",
        "West Nile fever causes fever, headache, fatigue, myalgia, rash, nausea, and vomiting lasting days to weeks.",
        "Neuroinvasive disease causes meningitis with neck stiffness, encephalitis with altered mental status, and acute flaccid paralysis.",
        "Seizures, movement disorders, and persistent neurologic deficits occur in severe cases.",
        "Prolonged fatigue, weakness, and cognitive complaints may persist for months.",
    ],
    [
        "West Nile virus is transmitted by the bite of infected Culex mosquitoes that feed on infected birds.",
        "Transmission peaks from summer through early fall in temperate regions.",
        "Rarer routes include blood transfusion, organ transplantation, and congenital transmission.",
        "Older age and immunosuppression are the strongest risk factors for neuroinvasive disease.",
    ],
    [
        "Diagnosis is confirmed by serum or cerebrospinal fluid IgM antibodies, which appear within days of symptom onset.",
        "Neutralizing antibody assays confirm specificity and distinguish from cross-reacting flaviviruses.",
        "Cerebrospinal fluid shows a lymphocytic pleocytosis, elevated protein, and normal glucose in neuroinvasive disease.",
        "Nucleic acid testing may detect the virus early but is less commonly positive in symptomatic cases.",
    ],
    [
        "There is no specific antiviral treatment; management is supportive.",
        "Hospitalization and intensive care are required for neuroinvasive disease.",
        "Analgesics, antipyretics, and intravenous fluids manage symptoms in milder disease.",
        "Rehabilitation supports recovery of neurologic function.",
    ],
    [
        "Personal protection includes mosquito repellents containing DEET, long sleeves and pants, and avoidance of peak mosquito activity.",
        "Elimination of standing water and mosquito source reduction lower transmission risk.",
        "Community vector control programs and surveillance are essential.",
        "Screening of blood and organ donors reduces transfusion-related transmission.",
    ],
    [
        "Sudden severe headache, fever with neck stiffness, confusion, weakness, or paralysis, particularly in mosquito season, requires urgent evaluation.",
        "Persistent fever or neurologic symptoms after mosquito exposure should be assessed.",
    ],
    [
        "Viral meningitis",
        "Encephalitis",
        "Dengue",
        "St. Louis encephalitis",
        "Guillain-Barr\\'e syndrome",
        "Acute flaccid myelitis",
    ],
    [
        "MedlinePlus. West Nile Virus. U.S. National Library of Medicine. Available at: https://medlineplus.gov/westnilevirus.html",
        "Petersen LR, et al. West Nile virus: Review of the literature. \\textit{JAMA}. 2013.",
        "Centers for Disease Control and Prevention. West Nile virus: For health care providers. 2024.",
    ],
)


c(
    "Toxoplasmosis",
    "Toxoplasmosis is an infection caused by the intracellular parasite Toxoplasma gondii, one of the most common parasitic infections worldwide. Most infections in immunocompetent individuals are asymptomatic and self-limited, but the disease is clinically significant in two groups: immunocompromised patients, in whom reactivation causes life-threatening encephalitis and other organ disease, and pregnant women, in whom primary infection can cause congenital toxoplasmosis with severe fetal and neonatal consequences.",
    [
        "Immunocompetent individuals are usually asymptomatic or develop mild, self-limited fever, lymphadenopathy, and fatigue.",
        "Cervical lymphadenopathy is the most common clinical manifestation.",
        "Immunocompromised patients develop encephalitis with headache, confusion, fever, seizures, and focal neurologic deficits.",
        "Ocular toxoplasmosis causes blurred vision, floaters, and retinal scarring.",
        "Congenital infection may cause hydrocephalus, intracranial calcifications, chorioretinitis, and developmental delay.",
    ],
    [
        "Toxoplasma gondii is acquired by ingesting tissue cysts in undercooked meat, particularly pork, lamb, and game.",
        "Oocysts shed in cat feces contaminate soil, water, and produce; infection follows ingestion or poor hand hygiene.",
        "Transplacental transmission occurs with primary maternal infection during pregnancy.",
        "Reactivation of latent cysts causes disease in severely immunocompromised patients.",
        "Organ transplantation and blood transfusion are rare transmission routes.",
    ],
    [
        "Serology with Toxoplasma-specific IgM, IgG, and avidity testing establishes acute versus past infection.",
        "Imaging with contrast-enhanced CT or MRI shows ring-enhancing brain lesions in cerebral toxoplasmosis.",
        "Cerebrospinal fluid polymerase chain reaction confirms neurotoxoplasmosis.",
        "Ocular examination identifies characteristic retinal lesions.",
        "Prenatal diagnosis uses amniotic fluid polymerase chain reaction after maternal infection.",
    ],
    [
        "Immunocompetent patients with mild disease rarely require treatment.",
        "Pyrimethamine plus sulfadiazine with folinic acid is the standard therapy for toxoplasmosis.",
        "Trimethoprim-sulfamethoxazole is used as alternative therapy and for prophylaxis.",
        "Spiramycin reduces transplacental transmission when maternal infection is acquired before fetal infection.",
        "Combined therapy with pyrimethamine and sulfadiazine is used for confirmed congenital infection.",
        "Antiretroviral therapy restores immunity and treats toxoplasmosis in HIV-infected patients.",
    ],
    [
        "Cooking meat to safe internal temperatures and freezing meat reduce tissue cyst transmission.",
        "Hand hygiene after handling raw meat and soil, and washing produce, prevent oocyst ingestion.",
        "Pregnant women and immunocompromised persons should avoid changing cat litter or use gloves and wash hands.",
        "Keeping cats indoors and feeding them commercial or cooked food reduces shedding.",
        "Trimethoprim-sulfamethoxazole prophylaxis is used for severely immunosuppressed patients with positive serology.",
    ],
    [
        "Pregnant women with suspected acute infection, including lymphadenopathy, or with known exposure require urgent evaluation.",
        "Immunocompromised patients with fever, headache, confusion, or focal neurologic signs need emergency assessment.",
        "New visual symptoms should prompt ophthalmic evaluation.",
    ],
    [
        "Lymphoma",
        "Tuberculosis",
        "Encephalitis",
        "HIV/AIDS",
        "Chorioretinitis",
        "Meningitis",
    ],
    [
        "MedlinePlus. Toxoplasmosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/toxoplasmosis.html",
        "Montoya JG, Liesenfeld O. Toxoplasmosis. \\textit{Lancet}. 2004.",
        "Centers for Disease Control and Prevention. Toxoplasmosis: Clinical overview. 2024.",
    ],
)


c(
    "Leptospirosis",
    "Leptospirosis is a zoonotic bacterial infection caused by Leptospira species, acquired through contact with water or soil contaminated by the urine of infected animals, particularly rodents. It occurs worldwide but is most common in tropical and subtropical regions, often following floods or occupational and recreational exposure. The disease ranges from a mild febrile illness to severe forms with jaundice, renal failure, and hemorrhage (Weil disease).",
    [
        "A biphasic illness begins with sudden fever, chills, severe headache, myalgia, particularly of the calves, and conjunctival suffusion.",
        "The second phase may cause recurrence of fever and symptoms with aseptic meningitis.",
        "Weil disease causes jaundice, acute kidney injury, hemorrhage, and hepatic dysfunction.",
        "Pulmonary involvement with cough, hemoptysis, and respiratory failure can be rapidly fatal.",
        "Fever, myalgia, and conjunctival redness form a characteristic clinical triad.",
    ],
    [
        "Leptospira is transmitted through contact with contaminated water, soil, or food via skin abrasions or mucous membranes.",
        "Rodents, cattle, pigs, and dogs are reservoir hosts that shed the organism in urine.",
        "Occupational exposure affects farmers, sewer workers, and veterinarians; recreational exposure includes swimming and water sports.",
        "Flooding and heavy rainfall facilitate environmental transmission.",
    ],
    [
        "Diagnosis is confirmed by serology using the microscopic agglutination test, which requires paired sera.",
        "Nucleic acid amplification testing of blood and urine is sensitive early in the illness.",
        "Blood cultures are positive in the first week; urine cultures become positive later.",
        "Laboratory abnormalities include elevated bilirubin, transaminases, creatinine, and inflammatory markers.",
        "Chest radiography may show patchy infiltrates or hemorrhage in pulmonary disease.",
    ],
    [
        "Doxycycline is the treatment of choice for mild disease; azithromycin is an alternative.",
        "Severe disease requires intravenous penicillin, ceftriaxone, or cefotaxime.",
        "Treatment is most effective when started early, though it remains beneficial in severe disease.",
        "Supportive care includes fluid and electrolyte management, renal replacement therapy, and ventilatory support as needed.",
    ],
    [
        "Avoidance of contaminated water, use of protective clothing and boots in occupational settings, and rodent control reduce risk.",
        "Prophylactic doxycycline may prevent infection in high-risk exposures.",
        "Vaccination of livestock and pets reduces animal reservoirs.",
        "Flood response measures and public health warnings limit exposure after heavy rains.",
    ],
    [
        "Fever with severe headache, muscle pain, conjunctival redness, or jaundice, particularly after exposure to potentially contaminated water, warrants evaluation.",
        "Respiratory distress, reduced urine output, or bleeding requires urgent care.",
    ],
    [
        "Dengue",
        "Malaria",
        "Hepatitis",
        "Influenza",
        "Sepsis",
        "Hantavirus infection",
    ],
    [
        "MedlinePlus. Leptospirosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/leptospirosis.html",
        "Haake DA, Levett PN. Leptospirosis in humans. \\textit{Curr Top Microbiol Immunol}. 2015.",
        "World Health Organization. Leptospirosis fact sheet. 2022.",
    ],
)


c(
    "Leprosy",
    "Leprosy, or Hansen disease, is a chronic, slowly progressive infection caused by Mycobacterium leprae, which predominantly affects the skin and peripheral nerves. It is curable with multidrug therapy and is not highly contagious, but without treatment it causes progressive peripheral neuropathy, disability, and social stigmatization. Leprosy has been eliminated as a public health problem in most countries, though new cases continue to be reported, particularly in parts of Asia, Africa, and Latin America.",
    [
        "Hypopigmented or erythematous skin lesions with reduced sensation are the hallmark finding.",
        "Numbness, paresthesia, and muscle weakness reflect peripheral nerve involvement.",
        "Enlarged peripheral nerves, particularly the ulnar and common peroneal nerves, may be palpable.",
        "Tuberculoid leprosy has few well-defined anesthetic lesions; lepromatous leprosy has widespread nodules and infiltration.",
        "Advanced disease causes clawing of the hands, foot drop, facial palsy, and corneal involvement.",
    ],
    [
        "Mycobacterium leprae is transmitted by prolonged, close contact with untreated patients through respiratory droplets.",
        "The organism has a very long incubation period, typically two to five years or more.",
        "Susceptibility is related to the host cellular immune response; most people are naturally resistant.",
        "Armadillos and, rarely, other animals are zoonotic reservoirs.",
        "Risk factors include poverty, crowding, and immunosuppression.",
    ],
    [
        "Diagnosis is clinical, based on anesthetic skin lesions, thickened peripheral nerves, and typical histology.",
        "Skin smears and skin biopsy with modified Ziehl-Neelsen staining demonstrate acid-fast bacilli.",
        "Classification by the Ridley-Jopling scale or the number of skin lesions guides treatment.",
        "Nerve conduction studies and sensory testing quantify neuropathy.",
        "Serologic and molecular tests are adjuncts, particularly for household contacts.",
    ],
    [
        "Multidrug therapy with rifampicin and dapsone for paucibacillary, or rifampicin, dapsone, and clofazimine for multibacillary disease, is standard.",
        "Treatment duration is six months for paucibacillary and 12 months for multibacillary disease.",
        "Patients become noninfectious within days of starting treatment.",
        "Management of reactions, including reversal reactions and erythema nodosum leprosum, uses corticosteroids or thalidomide.",
        "Physiotherapy, footwear, and surgical correction address disability from neuropathy.",
    ],
    [
        "Early case detection and prompt treatment reduce transmission.",
        "Contact tracing and screening of household contacts, with chemoprophylaxis in some programs, prevent spread.",
        "BCG vaccination provides partial protection against leprosy.",
        "Improved living conditions and reduced crowding lower risk.",
    ],
    [
        "Any anesthetic skin lesion, persistent numbness, weakness, or skin patch suspicious for leprosy warrants evaluation, particularly in endemic areas or with contact history.",
        "Acute pain, swelling, or new neurologic symptoms in a patient with leprosy may indicate a reaction requiring urgent treatment.",
    ],
    [
        "Peripheral neuropathy",
        "Sarcoidosis",
        "Fungal infections",
        "Tuberculosis",
        "Cutaneous leishmaniasis",
        "Granulomatosis with polyangiitis",
    ],
    [
        "MedlinePlus. Leprosy. U.S. National Library of Medicine. Available at: https://medlineplus.gov/leprosy.html",
        "World Health Organization. Global leprosy (Hansen disease) update. 2023.",
        "White C, Franco-Paredes C. Leprosy in the 21st century. \\textit{Clin Microbiol Rev}. 2015.",
    ],
)


c(
    "Lactose Intolerance",
    "Lactose intolerance is the reduced ability to digest lactose, the primary sugar in milk, because of deficient lactase enzyme activity in the small intestine. It is the most common form of carbohydrate malabsorption and affects an estimated 65 to 75\\% of the world's population to some degree, with wide variation by ethnicity. Undigested lactose is fermented by colonic bacteria, causing gastrointestinal symptoms that are distressing but not dangerous.",
    [
        "Abdominal pain, cramping, and bloating occur within 30 minutes to two hours after consuming dairy products.",
        "Diarrhea, flatus, and borborygmi result from colonic fermentation of undigested lactose.",
        "Symptoms are dose-dependent and vary with the amount of lactose and individual tolerance.",
        "Nausea may occur, but weight loss and malabsorption of other nutrients are unusual.",
        "Secondary causes may present with more systemic features of the underlying disease.",
    ],
    [
        "Primary lactose intolerance results from genetically determined decline in lactase production after weaning.",
        "Secondary lactose intolerance follows small intestinal injury from gastroenteritis, celiac disease, Crohn disease, or chemotherapy.",
        "Congenital lactase deficiency is a rare autosomal recessive disorder presenting in infancy.",
        "Preterm infants may have transient lactase deficiency.",
        "Prevalence varies widely, with high rates in East Asian, African, and Latin American populations and lower rates in Northern Europeans.",
    ],
    [
        "Diagnosis is suggested by symptom relief with a lactose-free diet and recurrence on reintroduction.",
        "The hydrogen breath test measures exhaled hydrogen after an oral lactose load and is the most commonly used test.",
        "The lactose tolerance test measures blood glucose after lactose ingestion.",
        "Stool acidity testing is used in infants and young children.",
        "A biopsy demonstrating low lactase activity confirms the diagnosis but is rarely needed in clinical practice.",
    ],
    [
        "Dietary modification with limitation or avoidance of lactose-containing foods is the mainstay.",
        "Lactase enzyme supplements taken with dairy improve digestion of lactose.",
        "Lactose-free milk and dairy products provide equivalent nutrition without symptoms.",
        "Adequate calcium and vitamin D intake must be maintained through dairy alternatives or supplements.",
        "Smaller, more frequent servings of dairy and consumption with meals improve tolerance.",
        "Secondary lactose intolerance resolves with treatment of the underlying condition.",
    ],
    [
        "There is no way to prevent primary lactose intolerance.",
        "Consuming dairy with meals, using enzyme supplements, and gradually increasing intake may reduce symptoms.",
        "Maintaining bone health with adequate calcium and vitamin D reduces long-term complications.",
    ],
    [
        "Persistent diarrhea, weight loss, or signs of malabsorption warrant evaluation for secondary causes such as celiac disease or inflammatory bowel disease.",
        "Abdominal pain or diarrhea not clearly related to dairy requires further assessment.",
    ],
    [
        "Celiac disease",
        "Irritable bowel syndrome",
        "Crohn disease",
        "Gastroenteritis",
        "Food allergy",
        "Small intestinal bacterial overgrowth",
    ],
    [
        "MedlinePlus. Lactose Intolerance. U.S. National Library of Medicine. Available at: https://medlineplus.gov/lactoseintolerance.html",
        "Storhaug CL, et al. Country, regional, and global estimates for lactose malabsorption in adults. \\textit{Lancet Gastroenterol Hepatol}. 2017.",
        "Suarez FL, et al. Diet and lactase deficiency. \\textit{Am J Clin Nutr}. 1995.",
    ],
)


c(
    "Fatty Liver Disease",
    "Fatty liver disease, or hepatic steatosis, is the accumulation of excess fat in more than 5\\% of hepatocytes and is broadly classified as alcohol-related or nonalcoholic fatty liver disease (NAFLD). NAFLD is now the most common chronic liver disease worldwide, closely linked to obesity, type 2 diabetes, and the metabolic syndrome. It ranges from simple steatosis to nonalcoholic steatohepatitis (NASH) with inflammation and fibrosis, which can progress to cirrhosis and hepatocellular carcinoma.",
    [
        "Most patients are asymptomatic and the condition is detected incidentally on imaging or liver tests.",
        "Fatigue, right upper quadrant discomfort, and a sense of fullness may occur.",
        "Features of the metabolic syndrome, including obesity, hypertension, and hyperlipidemia, are common.",
        "Progressive disease causes cirrhosis with ascites, jaundice, variceal bleeding, and encephalopathy.",
        "Hepatocellular carcinoma may develop, most often in the setting of advanced fibrosis.",
    ],
    [
        "Insulin resistance and the metabolic syndrome are the central drivers of NAFLD.",
        "Obesity, type 2 diabetes, dyslipidemia, and hypertension are strongly associated.",
        "Alcohol-related fatty liver results from regular, often heavy, alcohol consumption.",
        "Medications, including corticosteroids, methotrexate, and amiodarone, can cause fatty liver.",
        "Other causes include hepatitis C, Wilson disease, parenteral nutrition, and rapid weight loss.",
    ],
    [
        "Fatty liver is often identified on abdominal ultrasound, CT, or MRI as hepatic steatosis.",
        "Liver function tests may be normal or show mild transaminase elevations.",
        "Vibration-controlled transient elastography (FibroScan) measures steatosis and fibrosis noninvasively.",
        "The FIB-4 index and NAFLD fibrosis score use routine labs to estimate fibrosis risk.",
        "Liver biopsy is the reference standard for diagnosing NASH and staging fibrosis in selected cases.",
        "Other causes of liver disease are excluded with viral, autoimmune, and metabolic serologies.",
    ],
    [
        "Lifestyle modification with weight loss of 7 to 10\\% improves steatosis and inflammation and is the cornerstone.",
        "A Mediterranean-style diet, regular exercise, and limitation of alcohol are recommended.",
        "Control of diabetes, hypertension, and dyslipidemia reduces metabolic risk.",
        "Vitamin E may benefit selected nondiabetic patients with biopsy-proven NASH.",
        "Pioglitazone and, more recently, resmetirom are options for NASH under specialist guidance.",
        "Advanced cirrhosis is managed for complications and considered for transplantation.",
    ],
    [
        "Maintaining a healthy weight, regular physical activity, and a balanced diet prevent NAFLD.",
        "Control of blood sugar, blood pressure, and lipids reduces metabolic liver injury.",
        "Limiting alcohol consumption prevents alcohol-related fatty liver.",
        "Avoidance of unnecessary hepatotoxic medications reduces risk.",
    ],
    [
        "Abnormal liver tests, an incidentally detected fatty liver, or features of the metabolic syndrome warrant evaluation.",
        "Jaundice, ascites, gastrointestinal bleeding, or confusion suggest advanced disease and require urgent assessment.",
    ],
    [
        "Cirrhosis",
        "Hepatitis",
        "Type 2 diabetes",
        "Obesity",
        "Liver cancer",
        "Alcohol use disorder",
        "Hyperlipidemia",
    ],
    [
        "MedlinePlus. Fatty Liver Disease. U.S. National Library of Medicine. Available at: https://medlineplus.gov/fattyliverdisease.html",
        "Rinella ME, et al. AASLD practice guidance on the clinical assessment and management of nonalcoholic fatty liver disease. \\textit{Hepatology}. 2023.",
        "Younossi ZM, et al. The global epidemiology of NAFLD and NASH. \\textit{J Hepatol}. 2023.",
    ],
)


c(
    "Gastroparesis",
    "Gastroparesis is a disorder of impaired gastric emptying in the absence of mechanical obstruction, characterized by delayed emptying of the stomach, gastroparesis symptoms, and autonomic or enteric dysfunction. It is most commonly idiopathic or diabetic in origin and predominantly affects women. The condition is chronic and significantly impairs nutrition, quality of life, and glycemic control in affected patients.",
    [
        "Postprandial fullness, early satiety, nausea, and vomiting are the cardinal symptoms.",
        "Abdominal pain and bloating occur in a substantial proportion of patients.",
        "Vomiting of undigested food hours after a meal is characteristic.",
        "Weight loss, malnutrition, and dehydration complicate severe disease.",
        "Erratic glycemic control is common in diabetic gastroparesis.",
    ],
    [
        "Diabetes mellitus, particularly long-standing type 1 or type 2 diabetes, is the most common identifiable cause.",
        "Idiopathic gastroparesis accounts for a large proportion of cases and may follow a viral illness.",
        "Surgery on the esophagus, stomach, or fundoplication can injure the vagus nerve and cause gastroparesis.",
        "Medications, including opioids and GLP-1 receptor agonists, can delay gastric emptying.",
        "Neurologic, connective tissue, and infiltrative diseases, including scleroderma and amyloidosis, are rarer causes.",
    ],
    [
        "Gastric emptying scintigraphy of a solid meal is the diagnostic standard, with delayed emptying confirmed at four hours.",
        "Endoscopy excludes mechanical obstruction, strictures, and peptic disease.",
        "A 13C breath test is an alternative to scintigraphy.",
        "Manometry and functional imaging are used in selected refractory cases.",
        "Blood tests exclude metabolic and medication causes, including hyperglycemia and hypothyroidism.",
    ],
    [
        "Dietary modification with small, frequent, low-fat, low-fiber meals improves symptoms.",
        "Prokinetic agents, including metoclopramide, improve gastric emptying, though metoclopramide requires monitoring for neurologic side effects.",
        "Antiemetics control nausea and vomiting.",
        "Glycemic control is essential in diabetic gastroparesis.",
        "Enteral feeding through a jejunostomy or gastric electrical stimulation is used for refractory severe disease.",
        "Newer treatments, including ghrelin receptor agonists, are under investigation.",
    ],
    [
        "There is no known way to prevent gastroparesis.",
        "Tight glycemic control may reduce the risk of diabetic complications, including gastroparesis.",
        "Avoidance of opioid and other gastric-emptying-delaying medications reduces symptoms.",
    ],
    [
        "Inability to keep down fluids, intractable vomiting, weight loss, or signs of dehydration warrant evaluation.",
        "Severe abdominal pain or vomiting of blood requires urgent assessment.",
    ],
    [
        "Nausea and vomiting",
        "Gastroesophageal reflux disease",
        "Peptic ulcer disease",
        "Diabetes complications",
        "Intestinal pseudo-obstruction",
        "Anorexia nervosa",
    ],
    [
        "MedlinePlus. Gastroparesis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/gastroparesis.html",
        "Camilleri M, et al. ACG clinical guideline: Gastroparesis. \\textit{Am J Gastroenterol}. 2022.",
        "Camilleri M. Gastroparesis. \\textit{N Engl J Med}. 2021.",
    ],
)


c(
    "Achalasia",
    "Achalasia is a rare esophageal motility disorder characterized by failure of relaxation of the lower esophageal sphincter and loss of peristalsis in the esophageal body, causing functional obstruction at the gastroesophageal junction. It affects approximately 1 to 3 per 100,000 people and occurs equally in men and women, usually between ages 25 and 60. Without treatment, achalasia progresses and leads to esophageal dilation and complications.",
    [
        "Dysphagia for both solids and liquids is the most common symptom.",
        "Regurgitation of undigested food, especially when lying down, may cause aspiration and cough.",
        "Chest pain, described as retrosternal pressure, occurs in many patients.",
        "Heartburn and weight loss are common and may be mistaken for reflux disease.",
        "Aspiration pneumonia and esophageal dilation complicate advanced disease.",
    ],
    [
        "The cause is unknown; achalasia is thought to result from autoimmune destruction of the myenteric plexus neurons.",
        "Genetic susceptibility and viral infection have been proposed as triggers.",
        "Loss of inhibitory neurons in the esophageal myenteric plexus causes unopposed sphincter contraction and aperistalsis.",
        "Rare familial and hereditary forms occur.",
    ],
    [
        "High-resolution manometry is the diagnostic standard and classifies achalasia by esophageal contractility.",
        "Barium esophagram shows a dilated esophagus with a bird-beak appearance at the lower esophageal sphincter.",
        "Endoscopy excludes pseudoachalasia from malignancy at the gastroesophageal junction.",
        "CT or endoscopic ultrasound may be used to exclude infiltrative disease.",
        "The Eckardt score quantifies symptom severity and response to treatment.",
    ],
    [
        "Pneumatic dilation of the lower esophageal sphincter is effective in many patients.",
        "Laparoscopic Heller myotomy with partial fundoplication is the surgical standard.",
        "Peroral endoscopic myotomy is a minimally invasive endoscopic alternative with excellent results.",
        "Botulinum toxin injection provides temporary relief for patients unfit for definitive therapy.",
        "Pharmacologic nitrates and calcium channel blockers have limited efficacy and are rarely used.",
        "Surveillance for esophageal cancer is considered in long-standing disease, though risk is low.",
    ],
    [
        "There is no known way to prevent achalasia.",
        "Early diagnosis and treatment prevent esophageal dilation and aspiration complications.",
        "Prophylactic treatment of aspiration risk, including elevation of the head of bed, reduces pulmonary complications.",
    ],
    [
        "Progressive difficulty swallowing solids and liquids, regurgitation, weight loss, or new chest pain warrants evaluation.",
        "Cough, fever, or respiratory symptoms in a patient with achalasia may indicate aspiration and require assessment.",
    ],
    [
        "Esophageal cancer",
        "Gastroesophageal reflux disease",
        "Strictures",
        "Esophagus disorders",
        "Diffuse esophageal spasm",
        "Hiatal hernia",
    ],
    [
        "MedlinePlus. Achalasia. U.S. National Library of Medicine. Available at: https://medlineplus.gov/achalasia.html",
        "Vaezi MF, et al. ACG clinical guidelines: Diagnosis and management of achalasia. \\textit{Am J Gastroenterol}. 2020.",
        "Boeckxstaens GE, et al. Achalasia. \\textit{Lancet}. 2014.",
    ],
)


c(
    "Swallowing Disorders",
    "Swallowing disorders, or dysphagia, refer to difficulty moving food or liquid from the mouth to the stomach and may result from oropharyngeal or esophageal causes. Dysphagia is common, affecting a substantial proportion of older adults, patients with neurologic disease, and survivors of head and neck cancer. It has serious consequences, including malnutrition, dehydration, aspiration pneumonia, and reduced quality of life, and is associated with increased mortality.",
    [
        "Difficulty initiating swallowing, coughing, or choking during meals suggests oropharyngeal dysphagia.",
        "A sensation of food sticking in the chest or throat, retrosternal discomfort, or regurgitation suggests esophageal dysphagia.",
        "Drooling, nasal regurgitation, and a wet voice after swallowing indicate oropharyngeal dysfunction.",
        "Weight loss, malnutrition, and recurrent aspiration pneumonia complicate advanced disease.",
        "Painful swallowing (odynophagia) may accompany infectious, inflammatory, or malignant causes.",
    ],
    [
        "Oropharyngeal causes include stroke, Parkinson disease, dementia, amyotrophic lateral sclerosis, myasthenia gravis, and head and neck cancer treatment.",
        "Esophageal causes include achalasia, strictures, gastroesophageal reflux disease, eosinophilic esophagitis, and esophageal cancer.",
        "Aging-related changes in swallowing physiology predispose older adults.",
        "Medications, including neuroleptics, can impair oropharyngeal coordination.",
        "Zenker diverticulum and cricopharyngeal dysfunction cause specific patterns of dysphagia.",
    ],
    [
        "Clinical bedside assessment and screening with water swallow tests identify at-risk patients.",
        "Videofluoroscopic swallow study (modified barium swallow) is the reference standard for oropharyngeal dysphagia.",
        "Fiberoptic endoscopic evaluation of swallowing directly visualizes the pharynx and larynx.",
        "Esophageal dysphagia is evaluated with endoscopy, barium swallow, and high-resolution manometry.",
        "Nutritional assessment and consideration of aspiration risk guide management.",
    ],
    [
        "Treatment addresses the underlying cause where possible, including treatment of stroke, reflux, strictures, and eosinophilic esophagitis.",
        "Compensatory strategies, including texture-modified diets, thickened liquids, and postural maneuvers, reduce aspiration risk.",
        "Swallowing therapy by speech-language pathologists improves oropharyngeal function.",
        "Feeding tubes, including nasogastric or gastrostomy tubes, ensure nutrition in severe disease.",
        "Esophageal dilation, myotomy, or surgery treats mechanical and motility causes.",
    ],
    [
        "Oral hygiene and dental care reduce the risk of aspiration pneumonia.",
        "Early recognition and management in stroke units and care facilities reduce complications.",
        "There is no specific prevention for most causes of dysphagia.",
    ],
    [
        "New or progressive difficulty swallowing, weight loss, coughing with meals, or recurrent pneumonia warrants evaluation.",
        "Sudden inability to swallow, drooling, or stridor requires urgent assessment.",
    ],
    [
        "Achalasia",
        "Stroke",
        "Gastroesophageal reflux disease",
        "Esophageal cancer",
        "Parkinson's disease",
        "Aspiration pneumonia",
    ],
    [
        "MedlinePlus. Swallowing Disorders. U.S. National Library of Medicine. Available at: https://medlineplus.gov/swallowingdisorders.html",
        "Roden DF, Altman KW. Causes of dysphagia among different age groups. \\textit{Otolaryngol Head Neck Surg}. 2013.",
        "Speyer R, et al. Neurophysiology of swallowing: A systematic review. \\textit{Dysphagia}. 2019.",
    ],
)


c(
    "Neonatal Jaundice",
    "Neonatal jaundice is the yellow discoloration of the skin and sclera of newborns caused by elevated unconjugated bilirubin, affecting more than 60\\% of healthy term newborns. Although usually a benign, self-limited physiologic phenomenon, severe hyperbilirubinemia can lead to acute bilirubin encephalopathy and chronic irreversible kernicterus if untreated. Assessment of risk and timely treatment are essential to prevent neurologic injury.",
    [
        "Yellow discoloration of the face, trunk, and extremities progresses in a cephalocaudal direction as bilirubin rises.",
        "Scleral icterus and poor feeding, lethargy, or drowsiness may accompany higher levels.",
        "Acute bilirubin encephalopathy causes hypotonia or hypertonia, poor suck, high-pitched cry, and an opisthotonic posture.",
        "Kernicterus causes chronic choreoathetoid cerebral palsy, hearing loss, and dental enamel dysplasia.",
        "Dark urine and pale stools suggest cholestasis with conjugated hyperbilirubinemia.",
    ],
    [
        "Physiologic jaundice results from increased bilirubin production, immature hepatic conjugation, and increased enterohepatic circulation in the first days of life.",
        "Breastfeeding-associated jaundice relates to inadequate milk intake, while breast milk jaundice is a later, benign phenomenon.",
        "Hemolytic causes include ABO and Rh incompatibility, glucose-6-phosphate dehydrogenase deficiency, and hereditary spherocytosis.",
        "Prematurity, bruising, polycythemia, sepsis, and metabolic disorders increase risk.",
        "Conjugated hyperbilirubinemia indicates cholestatic disease, including biliary atresia and neonatal hepatitis.",
    ],
    [
        "Transcutaneous bilirubinometry provides noninvasive screening of term and near-term infants.",
        "Serum bilirubin with total and direct fractions confirms the level and distinguishes conjugated disease.",
        "The Bhutani nomogram plots bilirubin against age in hours to guide risk assessment and treatment.",
        "The direct antiglobulin test and blood type are performed for suspected hemolysis.",
        "G6PD testing, blood counts, and reticulocyte count evaluate hemolytic causes.",
        "Evaluation of cholestasis includes liver function tests and imaging, including hepatobiliary scintigraphy.",
    ],
    [
        "Phototherapy is the mainstay of treatment for hyperbilirubinemia and accelerates bilirubin excretion.",
        "Intensive phototherapy and exchange transfusion are used for levels at or above the exchange threshold to prevent kernicterus.",
        "Ensuring adequate feeding and hydration supports bilirubin elimination.",
        "Treatment of the underlying cause, including infection, hemolysis, or cholestasis, is essential.",
        "Biliary atresia requires prompt surgical correction with the Kasai procedure.",
    ],
    [
        "Screening and risk assessment of all newborns before discharge identify those at high risk.",
        "Routine follow-up of newborns within the first days of life, particularly early discharge and breastfeeding infants, detects developing jaundice.",
        "Adequate breastfeeding support prevents starvation-related jaundice.",
        "G6PD screening in at-risk populations and prophylaxis of Rh disease with anti-D immune globulin prevent hemolytic jaundice.",
    ],
    [
        "Jaundice appearing within the first 24 hours of life, worsening rapidly, or persisting beyond two weeks requires evaluation.",
        "Lethargy, poor feeding, high-pitched cry, or abnormal posturing in a jaundiced newborn is a medical emergency.",
    ],
    [
        "Hyperbilirubinemia",
        "G6PD deficiency",
        "Biliary atresia",
        "ABO incompatibility",
        "Sepsis",
        "Breastfeeding problems",
    ],
    [
        "MedlinePlus. Jaundice in Newborns. U.S. National Library of Medicine. Available at: https://medlineplus.gov/jaundiceinnewborns.html",
        "Kemper AR, et al. Clinical practice guideline revision: Management of hyperbilirubinemia in the newborn infant 35 or more weeks of gestation. \\textit{Pediatrics}. 2022.",
        "Bhutani VK, et al. Predictive ability of a predischarge hour-specific serum bilirubin for subsequent significant hyperbilirubinemia. \\textit{Pediatrics}. 1999.",
    ],
)


c(
    "Huntington's Disease",
    "Huntington's disease is an autosomal dominant neurodegenerative disorder caused by an expanded CAG trinucleotide repeat in the HTT gene, leading to progressive chorea, cognitive decline, and psychiatric disturbance. It typically begins in mid-adulthood and inexorably progresses over 15 to 20 years. The mutation is fully penetrant, and predictive genetic testing is available for at-risk family members.",
    [
        "Involuntary choreiform movements of the face, trunk, and limbs are the motor hallmark.",
        "Impairment of voluntary movements, including dysarthria, dysphagia, and gait instability, progresses.",
        "Cognitive decline affects executive function, attention, and memory, evolving to dementia.",
        "Psychiatric symptoms include depression, irritability, anxiety, obsessive-compulsive behavior, and psychosis.",
        "Weight loss, sleep disturbance, and apathy are common as disease advances.",
    ],
    [
        "An expanded CAG repeat of 40 or more in the HTT gene causes the disease and is inherited in an autosomal dominant pattern.",
        "The repeat length correlates inversely with age of onset and expands across generations (anticipation), particularly with paternal transmission.",
        "The mutant huntingtin protein causes neuronal dysfunction and death, especially in the striatum.",
        "Juvenile-onset disease, with more than 60 CAG repeats, presents with rigidity and seizures.",
    ],
    [
        "Diagnosis is confirmed by genetic testing demonstrating an expanded CAG repeat.",
        "Clinical features of chorea, cognitive impairment, and psychiatric symptoms support the diagnosis.",
        "MRI shows caudate atrophy and may help in atypical presentations.",
        "Predictive testing of asymptomatic at-risk adults follows comprehensive genetic counseling.",
        "Prenatal and preimplantation genetic diagnosis are available for at-risk couples.",
    ],
    [
        "There is no disease-modifying therapy; treatment is symptomatic and multidisciplinary.",
        "Tetrabenazine and deutetrabenazine reduce chorea, and antipsychotics, including olanzapine and risperidone, are alternatives.",
        "Antidepressants, including selective serotonin reuptake inhibitors, manage depression and irritability.",
        "Speech, swallowing, physical, and occupational therapy maintain function and safety.",
        "Nutritional support, including feeding tubes in advanced disease, addresses dysphagia and weight loss.",
    ],
    [
        "There is no known way to prevent Huntington's disease.",
        "Genetic counseling and testing allow informed reproductive decisions.",
        "Management of sleep, nutrition, and psychosocial support improve quality of life.",
    ],
    [
        "New involuntary movements, cognitive changes, or psychiatric symptoms in an individual with a family history warrant evaluation.",
        "Difficulty swallowing, falls, or suspected aspiration require timely assessment.",
    ],
    [
        "Parkinson's disease",
        "Dystonia",
        "Tourette syndrome",
        "Dementia",
        "Wilson disease",
        "Depression",
    ],
    [
        "MedlinePlus. Huntington's Disease. U.S. National Library of Medicine. Available at: https://medlineplus.gov/huntingtonsdisease.html",
        "Bates GP, et al. Huntington disease. \\textit{Nat Rev Dis Primers}. 2015.",
        "McColgan P, Tabrizi SJ. Huntington's disease: A clinical review. \\textit{Eur J Neurol}. 2018.",
    ],
)


c(
    "Hydrocephalus",
    "Hydrocephalus is the abnormal accumulation of cerebrospinal fluid within the ventricles of the brain, causing increased intracranial pressure and ventricular dilation. It may be congenital or acquired, and communicating or noncommunicating (obstructive). Hydrocephalus is one of the most common conditions requiring neurosurgery in children, and without treatment causes progressive neurologic injury, developmental delay, and, in severe cases, death.",
    [
        "Infants present with rapid head growth, a bulging fontanelle, irritability, poor feeding, and vomiting.",
        "Setting-sun eye sign, with downward deviation of the eyes, and a prominent scalp vein pattern occur with elevated pressure.",
        "Older children and adults present with headache, nausea, vomiting, and blurred vision.",
        "Gait disturbance, urinary incontinence, and cognitive decline characterize normal pressure hydrocephalus in older adults.",
        "Lethargy, seizures, and papilledema indicate significant intracranial hypertension.",
    ],
    [
        "Congenital causes include aqueductal stenosis, spina bifida and Chiari malformation, and intrauterine infection.",
        "Acquired causes include intraventricular hemorrhage of prematurity, meningitis, and brain tumors.",
        "Obstruction of cerebrospinal fluid flow at the aqueduct or foramina causes noncommunicating hydrocephalus.",
        "Impaired cerebrospinal fluid absorption after hemorrhage or infection causes communicating hydrocephalus.",
        "Head trauma and certain surgical procedures can precipitate hydrocephalus.",
    ],
    [
        "Diagnosis is confirmed by cranial ultrasound in infants and CT or MRI in older children and adults.",
        "Imaging identifies ventricular dilation, obstruction, and underlying causes.",
        "Measurement of head circumference plotted on growth charts tracks progression in infants.",
        "Ophthalmologic examination assesses papilledema.",
        "Lumbar puncture and intracranial pressure monitoring are used in selected cases, including normal pressure hydrocephalus.",
    ],
    [
        "Surgical insertion of a ventriculoperitoneal shunt is the mainstay of treatment and diverts cerebrospinal fluid.",
        "Endoscopic third ventriculostomy with choroid plexus cauterization is an alternative for obstructive hydrocephalus.",
        "Treatment of the underlying cause, including tumor resection or treatment of infection, may resolve the hydrocephalus.",
        "Shunt complications, including infection and obstruction, require prompt surgical management.",
        "Supportive care addresses developmental, educational, and rehabilitation needs.",
    ],
    [
        "Prevention focuses on avoiding preventable causes, including intrauterine infections and hemorrhage of prematurity.",
        "Antenatal care, timely treatment of meningitis, and management of prematurity reduce risk.",
        "There is no primary prevention for most congenital cases.",
    ],
    [
        "Rapid head growth, vomiting, lethargy, or seizures in an infant warrant urgent evaluation.",
        "New severe headache, vomiting, vision change, or altered consciousness in a child or adult with a shunt or known hydrocephalus requires emergency assessment.",
    ],
    [
        "Spina bifida",
        "Chiari malformation",
        "Brain tumors",
        "Intraventricular hemorrhage",
        "Meningitis",
        "Normal pressure hydrocephalus",
    ],
    [
        "MedlinePlus. Hydrocephalus. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hydrocephalus.html",
        "Kahle KT, et al. Hydrocephalus in children. \\textit{Lancet}. 2016.",
        "World Health Organization. Hydrocephalus: A review. 2020.",
    ],
)


c(
    "Spina Bifida",
    "Spina bifida is a neural tube defect resulting from the failure of the spinal cord and its coverings to close normally during the fourth week of embryonic development. The most severe form, myelomeningocele, exposes the spinal cord and is associated with paralysis, bowel and bladder dysfunction, and hydrocephalus. Spina bifida is largely preventable with folic acid supplementation before conception, and affected individuals require lifelong multidisciplinary care.",
    [
        "Myelomeningocele presents as a visible sac over the spine containing meninges and neural tissue.",
        "Meningocele is a sac containing meninges without neural tissue, with milder consequences.",
        "Spina bifida occulta is usually asymptomatic, with a dimple, hair patch, or birthmark over the defect.",
        "Lower-limb paralysis, sensory loss, and orthopedic deformities including clubfoot occur below the lesion level.",
        "Neurogenic bladder and bowel, hydrocephalus, and learning difficulties are common comorbidities.",
    ],
    [
        "Folate deficiency is the most important modifiable risk factor.",
        "Genetic factors, including family history and specific gene variants, increase risk.",
        "Maternal conditions, including diabetes, obesity, and hyperthermia, are associated with higher risk.",
        "Exposure to valproic acid and other teratogens during early pregnancy increases risk.",
        "The precise cause is multifactorial and incompletely understood.",
    ],
    [
        "Prenatal diagnosis uses maternal serum alpha-fetoprotein screening and high-resolution ultrasound.",
        "Amniotic fluid alpha-fetoprotein and acetylcholinesterase confirm open defects.",
        "Postnatal diagnosis is clinical, and MRI defines the lesion level and associated anomalies.",
        "Ultrasound of the kidneys and bladder and urodynamic studies assess genitourinary function.",
        "Evaluation for Chiari malformation and hydrocephalus is performed at birth.",
    ],
    [
        "Prenatal fetal surgery can reduce the severity of neurologic deficit in selected cases.",
        "Postnatal surgical closure of the defect is performed within the first days of life.",
        "Hydrocephalus is treated with ventriculoperitoneal shunting when indicated.",
        "Multidisciplinary care includes urology, orthopedics, physiotherapy, and developmental services.",
        "Clean intermittent catheterization and bowel programs manage neurogenic dysfunction.",
        "Surveillance for pressure injury, urinary tract infection, and tethered cord is ongoing.",
    ],
    [
        "Folic acid supplementation of 400 micrograms daily before conception and in early pregnancy markedly reduces the risk of neural tube defects.",
        "Higher doses of folic acid are recommended for women with a prior affected pregnancy or on certain medications.",
        "Management of maternal diabetes, obesity, and avoidance of hyperthermia reduce risk.",
        "Routine prenatal screening enables informed counseling and planning.",
    ],
    [
        "Any back lesion, dimple, or tuft of hair over the spine in a newborn warrants evaluation.",
        "New neurologic symptoms, worsening bladder function, or signs of shunt malfunction require prompt assessment.",
    ],
    [
        "Hydrocephalus",
        "Chiari malformation",
        "Tethered cord syndrome",
        "Clubfoot",
        "Neurogenic bladder",
        "Cerebral palsy",
    ],
    [
        "MedlinePlus. Spina Bifida. U.S. National Library of Medicine. Available at: https://medlineplus.gov/spinabifida.html",
        "Copp AJ, et al. Spina bifida. \\textit{Nat Rev Dis Primers}. 2015.",
        "Centers for Disease Control and Prevention. Folic acid and spina bifida prevention. 2023.",
    ],
)


c(
    "Tourette Syndrome",
    "Tourette syndrome is a neurodevelopmental disorder characterized by multiple motor tics and at least one vocal tic persisting for more than one year, with onset before age 18. Tics are sudden, rapid, recurrent, nonrhythmic movements or vocalizations that are often preceded by a premonitory urge. Tourette syndrome is frequently associated with attention-deficit/hyperactivity disorder and obsessive-compulsive disorder, and although tics typically improve in adolescence, the syndrome persists in many adults.",
    [
        "Motor tics include eye blinking, head jerking, shoulder shrugging, and more complex movements.",
        "Vocal tics include throat clearing, grunting, sniffing, and, rarely, coprolalia.",
        "Tics are preceded by a premonitory urge and are temporarily suppressible.",
        "Tics fluctuate in frequency and severity, worsen with stress and fatigue, and are often absent during sleep.",
        "Comorbidities, including ADHD, OCD, anxiety, and sleep disturbance, commonly coexist.",
    ],
    [
        "The cause is not fully understood; a genetic predisposition with complex inheritance is implicated.",
        "Disruption of cortico-striato-thalamo-cortical circuits is central to tic generation.",
        "Environmental factors, including perinatal events and streptococcal infection, may contribute.",
        "Males are affected more often than females.",
        "A family history of tics, OCD, or ADHD is common.",
    ],
    [
        "Diagnosis is clinical and based on the presence of multiple motor and at least one vocal tic for more than one year before age 18.",
        "No laboratory or imaging tests confirm the diagnosis.",
        "Screening for ADHD, OCD, anxiety, and depression is essential.",
        "The Yale Global Tic Severity Scale quantifies tic severity and impairment.",
    ],
    [
        "Psychoeducation and reassurance are first-line for mild disease that does not impair function.",
        "Comprehensive behavioral intervention for tics, including habit reversal training, is the preferred psychological treatment.",
        "Alpha-2 agonists, including clonidine and guanfacine, are first-line pharmacotherapy.",
        "Antipsychotics, including aripiprazole, risperidone, and haloperidol, are used for severe tics.",
        "Treatment of comorbid ADHD and OCD is essential and may require specialist adjustment of medications.",
    ],
    [
        "There is no known way to prevent Tourette syndrome.",
        "Reduction of stress, adequate sleep, and supportive education reduce tic severity and impairment.",
        "Early recognition and treatment of comorbidities improve outcomes.",
    ],
    [
        "Tics that are severe, impairing, or accompanied by significant distress or comorbid symptoms warrant specialist evaluation.",
        "Sudden onset of new involuntary movements or vocalizations, particularly after infection, should be assessed.",
    ],
    [
        "ADHD",
        "Obsessive-compulsive disorder",
        "Anxiety disorders",
        "Tic disorders",
        "Dystonia",
        "Autism spectrum disorder",
    ],
    [
        "MedlinePlus. Tourette Syndrome. U.S. National Library of Medicine. Available at: https://medlineplus.gov/tourettesyndrome.html",
        "American Academy of Neurology. Practice guideline recommendations summary: Treatment of tics in people with Tourette syndrome and chronic tic disorders. \\textit{Neurology}. 2019.",
        "Hollis C, et al. Comprehensive behavioural intervention for tics. \\textit{Br J Psychiatry}. 2016.",
    ],
)


c(
    "Neurofibromatosis",
    "Neurofibromatosis is a group of genetic disorders that cause tumors to grow on nerves, most commonly neurofibromatosis type 1 (NF1) and neurofibromatosis type 2 (NF2). NF1, caused by mutations in the NF1 gene, is one of the most common autosomal dominant disorders and is characterized by café-au-lait macules, neurofibromas, and Lisch nodules. NF2 is characterized by bilateral vestibular schwannomas. Disease manifestations are highly variable and require lifelong surveillance.",
    [
        "NF1 causes six or more café-au-lait macules, freckling of the axillae or groin, and multiple neurofibromas.",
        "Lisch nodules on the iris and optic pathway gliomas occur in NF1.",
        "Bone abnormalities, including scoliosis and tibial dysplasia, and learning difficulties are associated with NF1.",
        "NF2 causes bilateral vestibular schwannomas with hearing loss, tinnitus, and balance disturbance.",
        "Meningiomas, ependymomas, cataracts, and peripheral schwannomas occur in NF2.",
        "Malignant transformation of plexiform neurofibromas to malignant peripheral nerve sheath tumors is a serious complication.",
    ],
    [
        "NF1 is caused by mutations in the NF1 gene, which encodes neurofibromin, a tumor suppressor.",
        "NF2 is caused by mutations in the NF2 gene, which encodes merlin.",
        "Both are inherited in an autosomal dominant pattern, and up to half of cases are due to new mutations.",
        "Penetrance is complete, but expressivity is highly variable even within families.",
        "Mosaicism may cause segmental forms of the disease.",
    ],
    [
        "NF1 is diagnosed by clinical criteria, including café-au-lait macules, neurofibromas, freckling, Lisch nodules, optic glioma, osseous lesions, and family history.",
        "Genetic testing confirms the diagnosis and is used for prenatal and predictive testing.",
        "NF2 is diagnosed clinically by bilateral vestibular schwannomas or a combination of tumors with family history.",
        "MRI of the brain and spine evaluates intracranial and spinal tumors.",
        "Ophthalmologic, audiologic, and orthopedic assessments are part of baseline evaluation.",
    ],
    [
        "There is no cure; treatment is surveillance and management of complications.",
        "Annual skin, neurologic, and ophthalmologic examinations detect new lesions.",
        "Surgery is used for symptomatic or enlarging tumors, including vestibular schwannomas in NF2.",
        "Selumetinib, a MEK inhibitor, is approved for symptomatic inoperable plexiform neurofibromas in children with NF1.",
        "Hearing rehabilitation, including cochlear implantation and auditory brainstem implants, supports NF2 patients.",
        "Treatment of scoliosis, hypertension, and learning difficulties is integrated into multidisciplinary care.",
    ],
    [
        "There is no way to prevent neurofibromatosis.",
        "Genetic counseling and prenatal and preimplantation diagnosis inform reproductive decisions.",
        "Regular surveillance enables early detection and treatment of tumors and complications.",
    ],
    [
        "New or growing lumps, worsening pain, vision or hearing loss, or neurologic symptoms in a person with neurofibromatosis warrant evaluation.",
        "Rapid growth or severe pain in a neurofibroma may indicate malignant transformation and requires urgent assessment.",
    ],
    [
        "Tuberous sclerosis",
        "Schwannomatosis",
        "Legius syndrome",
        "Optic glioma",
        "Bone tumors",
        "Meningioma",
    ],
    [
        "MedlinePlus. Neurofibromatosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/neurofibromatosis.html",
        "Gutmann DH, et al. Neurofibromatosis type 1. \\textit{Nat Rev Dis Primers}. 2017.",
        "Evans DGR. Neurofibromatosis type 2. \\textit{Lancet}. 2009.",
    ],
)


c(
    "Tuberous Sclerosis",
    "Tuberous sclerosis complex (TSC) is a genetic multisystem disorder caused by mutations in TSC1 or TSC2, characterized by the growth of benign hamartomas in multiple organs, most notably the brain, kidneys, skin, and heart. It is an autosomal dominant condition with highly variable expression and is associated with seizures, intellectual disability, and autism. Advances in mTOR inhibitor therapy have transformed the management of many manifestations.",
    [
        "Seizures, including infantile spasms, are among the most common presentations.",
        "Developmental delay, intellectual disability, and autism spectrum disorder occur in a substantial proportion.",
        "Skin findings include hypopigmented ash-leaf macules, facial angiofibromas, shagreen patches, and ungual fibromas.",
        "Renal angiomyolipomas may cause hematuria, pain, and hemorrhage.",
        "Cardiac rhabdomyomas, subependymal giant cell astrocytomas, and pulmonary lymphangioleiomyomatosis are associated tumors.",
    ],
    [
        "Mutations in TSC1, encoding hamartin, or TSC2, encoding tuberin, cause the disorder.",
        "The proteins form a complex that inhibits the mechanistic target of rapamycin pathway, and loss of function drives tumor growth.",
        "Approximately two-thirds of cases arise from new mutations; inheritance is autosomal dominant.",
        "TSC2 mutations are generally associated with more severe disease.",
    ],
    [
        "Diagnosis is clinical, based on major and minor criteria, including skin lesions, brain tubers, renal angiomyolipomas, and cardiac rhabdomyomas.",
        "Genetic testing confirms the diagnosis and enables predictive testing.",
        "MRI of the brain identifies cortical tubers, subependymal nodules, and subependymal giant cell astrocytomas.",
        "Ultrasound or MRI of the kidneys screens for angiomyolipomas, and echocardiography for rhabdomyomas.",
        "Electroencephalography and developmental assessment guide seizure and neurodevelopmental management.",
    ],
    [
        "Seizures are treated with antiepileptic drugs, with vigabatrin preferred for infantile spasms; surgery is an option for refractory epilepsy.",
        "Everolimus and sirolimus, mTOR inhibitors, reduce the size of renal angiomyolipomas, subependymal giant cell astrocytomas, and skin lesions.",
        "Surgery is used for obstructive subependymal giant cell astrocytomas, bleeding angiomyolipomas, and refractory epilepsy.",
        "Pulmonary lymphangioleiomyomatosis is managed with sirolimus and pulmonary surveillance.",
        "Multidisciplinary care addresses dermatologic, renal, cardiac, neurologic, and neurodevelopmental needs.",
    ],
    [
        "There is no known way to prevent tuberous sclerosis.",
        "Genetic counseling and prenatal and preimplantation testing inform reproductive decisions.",
        "Regular surveillance of the brain, kidneys, heart, and lungs detects complications early.",
    ],
    [
        "New seizures, worsening neurologic symptoms, headache with vomiting, or hematuria warrant evaluation.",
        "Rapid tumor growth or new pain in a person with tuberous sclerosis requires assessment.",
    ],
    [
        "Epilepsy",
        "Autism spectrum disorder",
        "Neurofibromatosis",
        "Kidney cancer",
        "Cardiac rhabdomyoma",
        "Lymphangioleiomyomatosis",
    ],
    [
        "MedlinePlus. Tuberous Sclerosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/tuberoussclerosis.html",
        "Northrup H, et al. Updated international tuberous sclerosis complex diagnostic criteria and surveillance and management recommendations. \\textit{Pediatr Neurol}. 2021.",
        "Henske EP, et al. Tuberous sclerosis complex. \\textit{Nat Rev Dis Primers}. 2016.",
    ],
)


c(
    "Turner Syndrome",
    "Turner syndrome is a chromosomal condition affecting females, caused by complete or partial absence of one X chromosome (45,X), associated with short stature, gonadal dysgenesis, and characteristic physical features. It affects approximately 1 in 2,000 to 2,500 live-born girls. While affected individuals have a normal life expectancy with appropriate care, they require lifelong surveillance for cardiovascular, renal, and endocrine complications.",
    [
        "Short stature is the most consistent clinical feature.",
        "Physical features include webbed neck, low posterior hairline, widely spaced nipples, and lymphedema of the hands and feet at birth.",
        "Gonadal dysgenesis causes delayed puberty, primary amenorrhea, and infertility.",
        "Cardiovascular anomalies, including coarctation of the aorta and bicuspid aortic valve, and renal anomalies are common.",
        "Sensorineural hearing loss, otitis media, and thyroid disease, particularly hypothyroidism, occur frequently.",
    ],
    [
        "Complete or partial monosomy X results from loss of an X chromosome during gamete formation or early cell division.",
        "Mosaicism, with a mixture of 45,X and normal cells, causes milder phenotypes.",
        "Most cases are not inherited; advanced maternal or paternal age is not a risk factor.",
        "The condition is associated with an increased risk of pregnancy loss.",
    ],
    [
        "Karyotype analysis confirms the diagnosis and identifies mosaicism or structural abnormalities.",
        "Antenatal diagnosis may follow abnormal screening results or ultrasound findings, including cystic hygroma or fetal edema.",
        "Echocardiography and renal ultrasound evaluate cardiovascular and renal anomalies.",
        "Thyroid function, glucose tolerance, and liver enzymes are assessed.",
        "Audiology and ophthalmology assessments screen for hearing and vision problems.",
    ],
    [
        "Recombinant growth hormone improves adult height and is the standard therapy.",
        "Estrogen replacement induces puberty and supports bone health, with progestin added when the uterus is present.",
        "Oocyte donation and assisted reproductive technology offer fertility options.",
        "Surveillance and management of cardiovascular and renal anomalies are essential.",
        "Psychological support and management of learning and social difficulties are important.",
    ],
    [
        "There is no known way to prevent Turner syndrome.",
        "Early diagnosis and initiation of growth hormone therapy improve height outcomes.",
        "Lifelong surveillance for aortic dilation, thyroid disease, and osteoporosis reduces complications.",
    ],
    [
        "Short stature, pubertal delay, or amenorrhea in a girl warrants evaluation.",
        "Chest pain, palpitations, or syncope in an affected patient requires cardiac assessment.",
    ],
    [
        "Klinefelter syndrome",
        "Noonan syndrome",
        "Hypothyroidism",
        "Growth disorders",
        "Premature ovarian insufficiency",
        "Congenital heart defects",
    ],
    [
        "MedlinePlus. Turner Syndrome. U.S. National Library of Medicine. Available at: https://medlineplus.gov/turnersyndrome.html",
        "Gravholt CH, et al. Clinical practice guidelines for the care of girls and women with Turner syndrome. \\textit{Eur J Endocrinol}. 2017.",
        "Gravholt CH, et al. Turner syndrome: Mechanisms and management. \\textit{Nat Rev Endocrinol}. 2019.",
    ],
)


c(
    "Klinefelter Syndrome",
    "Klinefelter syndrome is a genetic condition in males caused by the presence of an extra X chromosome, most commonly 47,XXY. It is the most common sex chromosome disorder in males, affecting approximately 1 in 500 to 1,000 live-born boys. The condition is characterized by small testes, hypergonadotropic hypogonadism, gynecomastia, and infertility, with highly variable clinical expression and frequent underdiagnosis.",
    [
        "Small, firm testes and azoospermia are the cardinal features in adult men.",
        "Delayed or incomplete puberty, gynecomastia, and tall stature with long limbs are common.",
        "Learning difficulties, particularly with language, and attention and executive function problems occur.",
        "Decreased facial and body hair, reduced libido, and erectile dysfunction reflect testosterone deficiency.",
        "Osteoporosis, type 2 diabetes, and metabolic syndrome are associated long-term complications.",
    ],
    [
        "The condition results from an extra X chromosome, most often from nondisjunction during gamete formation.",
        "Advanced maternal age is a risk factor for nondisjunction.",
        "Most cases are not inherited; mosaicism with a 46,XY cell line causes milder phenotypes.",
        "The extra X chromosome impairs testicular development and testosterone production.",
    ],
    [
        "Karyotype analysis confirms the diagnosis and identifies mosaicism.",
        "Prenatal diagnosis may follow abnormal noninvasive prenatal screening results.",
        "Hormonal evaluation shows elevated follicle-stimulating hormone and luteinizing hormone with low or low-normal testosterone.",
        "Semen analysis confirms azoospermia or severe oligospermia.",
        "Screening for learning difficulties, osteoporosis, and metabolic disease is part of care.",
    ],
    [
        "Testosterone replacement therapy improves virilization, muscle mass, bone density, and well-being.",
        "Testosterone therapy is usually initiated in adolescence and continued lifelong.",
        "Microsurgical testicular sperm extraction with intracytoplasmic sperm injection offers fertility options.",
        "Speech and language therapy and educational support address learning difficulties.",
        "Screening for and management of osteoporosis, diabetes, and cardiovascular risk are essential.",
    ],
    [
        "There is no known way to prevent Klinefelter syndrome.",
        "Early diagnosis and treatment improve physical, cognitive, and metabolic outcomes.",
        "Testosterone therapy, when started in adolescence, improves bone health and reduces long-term complications.",
    ],
    [
        "Small testes, gynecomastia, delayed puberty, or infertility warrant evaluation.",
        "Persistent low libido, erectile dysfunction, or symptoms of hypogonadism should be assessed.",
    ],
    [
        "Turner syndrome",
        "Hypogonadism",
        "Infertility",
        "Gynecomastia",
        "Osteoporosis",
        "Growth disorders",
    ],
    [
        "MedlinePlus. Klinefelter Syndrome. U.S. National Library of Medicine. Available at: https://medlineplus.gov/klinefeltersyndrome.html",
        "Bojesen A, Gravholt CH. Morbidity and mortality in Klinefelter syndrome. \\textit{J Clin Endocrinol Metab}. 2007.",
        "Gravholt CH, et al. Klinefelter syndrome: Integrating genetics, neuropsychology, and endocrinology. \\textit{Endocr Rev}. 2018.",
    ],
)


c(
    "Phenylketonuria",
    "Phenylketonuria (PKU) is an inborn error of metabolism caused by deficiency of phenylalanine hydroxylase, leading to accumulation of phenylalanine and its metabolites with toxic effects on the developing brain. It is an autosomal recessive disorder affecting approximately 1 in 10,000 to 15,000 newborns, with marked variation by population. Universal newborn screening and lifelong dietary treatment prevent intellectual disability, which was the hallmark of untreated disease.",
    [
        "Untreated PKU causes progressive intellectual disability, behavioral problems, seizures, and microcephaly.",
        "A musty odor of urine and skin results from phenylacetic acid.",
        "Eczema, lightening of skin and hair, and hypertonia occur with severe disease.",
        "With treatment, affected individuals are neurologically normal; elevated phenylalanine in older patients causes poor concentration, irritability, and executive dysfunction.",
        "Maternal PKU syndrome causes fetal damage, including microcephaly and congenital heart disease, when phenylalanine is elevated during pregnancy.",
    ],
    [
        "Mutations in the PAH gene cause deficiency of phenylalanine hydroxylase.",
        "The disorder is inherited in an autosomal recessive pattern.",
        "Deficiency prevents conversion of phenylalanine to tyrosine, causing accumulation of phenylalanine.",
        "Dietary phenylalanine intake, genotype, and residual enzyme activity determine blood levels.",
        "Coenzyme tetrahydrobiopterin defects cause related forms of hyperphenylalaninemia.",
    ],
    [
        "Newborn screening with tandem mass spectrometry detects elevated phenylalanine in the first days of life.",
        "Confirmatory quantitative plasma amino acid analysis measures phenylalanine and tyrosine.",
        "Genetic testing identifies PAH mutations and guides prognostication.",
        "Tetrahydrobiopterin loading testing distinguishes responsive forms.",
        "Frequent monitoring of blood phenylalanine maintains levels in the therapeutic range.",
    ],
    [
        "A low-phenylalanine diet with medical formula is the cornerstone of treatment and must begin early in life.",
        "Dietary control is recommended for life, with particularly strict control before and during pregnancy.",
        "Sapropterin, a synthetic tetrahydrobiopterin, lowers phenylalanine in responsive patients.",
        "Pegvaliase, an enzyme substitution therapy, reduces phenylalanine in adults.",
        "Monitoring of growth, nutrition, and neurodevelopment is integrated into multidisciplinary care.",
    ],
    [
        "Universal newborn screening enables presymptomatic treatment.",
        "Dietary restriction from the neonatal period prevents intellectual disability.",
        "Strict metabolic control before and throughout pregnancy prevents maternal PKU syndrome.",
        "Genetic counseling informs families about recurrence risk.",
    ],
    [
        "Any infant with an abnormal newborn screen requires urgent confirmatory testing and specialist referral.",
        "Patients with PKU who develop poor concentration, depression, or any new neurologic symptom warrant metabolic review.",
    ],
    [
        "Galactosemia",
        "Maple syrup urine disease",
        "Hypothyroidism",
        "Other amino acid metabolism disorders",
        "Intellectual disability",
        "Seizure disorders",
    ],
    [
        "MedlinePlus. Phenylketonuria. U.S. National Library of Medicine. Available at: https://medlineplus.gov/phenylketonuria.html",
        "Blau N, et al. Phenylketonuria. \\textit{Lancet}. 2010.",
        "Vockley J, et al. Phenylalanine hydroxylase deficiency: Diagnosis and management guideline. \\textit{Genet Med}. 2014.",
    ],
)


c(
    "Alopecia",
    "Alopecia, or hair loss, is a common and distressing condition with multiple causes, classified as scarring or nonscarring, and focal or diffuse. The most common form is androgenetic alopecia, followed by alopecia areata, telogen effluvium, and tinea capitis. Hair loss affects both sexes at all ages and has significant psychological impact, warranting a systematic evaluation to identify reversible and treatable causes.",
    [
        "Androgenetic alopecia causes frontotemporal and vertex thinning in men and diffuse crown thinning with preserved frontal hairline in women.",
        "Alopecia areata causes well-demarcated, round patches of hair loss, sometimes progressing to total loss of scalp or body hair.",
        "Telogen effluvium causes diffuse shedding weeks to months after a physiologic stressor.",
        "Tinea capitis causes scaly, broken hairs with patches of hair loss and inflammation.",
        "Scarring alopecias, including lichen planopilaris and discoid lupus, cause permanent hair loss with scalp symptoms.",
    ],
    [
        "Androgenetic alopecia is driven by genetics and dihydrotestosterone in genetically susceptible hair follicles.",
        "Alopecia areata is an autoimmune disorder with a genetic predisposition.",
        "Telogen effluvium follows childbirth, surgery, illness, rapid weight loss, or emotional stress.",
        "Nutritional deficiencies, including iron and vitamin D, and thyroid disease can cause hair loss.",
        "Medications, including chemotherapy, anticoagulants, and hormonal agents, are common causes.",
        "Traction alopecia and trichotillomania are physical and behavioral causes.",
    ],
    [
        "A detailed history of onset, pattern, medications, and stressors and an examination of the scalp and hair are essential.",
        "The hair pull test and trichoscopy assist in diagnosis.",
        "Scalp biopsy distinguishes scarring from nonscarring alopecia and identifies inflammatory causes.",
        "Blood tests, including iron studies, thyroid function, and hormone profiles, evaluate systemic causes.",
        "Wood lamp examination and fungal culture identify tinea capitis.",
    ],
    [
        "Minoxidil and finasteride are effective for androgenetic alopecia; low-level light therapy and hair transplantation are options.",
        "Intralesional corticosteroids are first-line for localized alopecia areata.",
        "Janus kinase inhibitors, including ritlecitinib and baricitinib, are approved for severe alopecia areata.",
        "Telogen effluvium resolves with correction of the precipitating cause.",
        "Oral antifungal therapy is required for tinea capitis.",
        "Hair systems, wigs, and psychosocial support address the psychological impact.",
    ],
    [
        "There is no reliable way to prevent androgenetic or autoimmune hair loss.",
        "Avoidance of tight hairstyles, chemical damage, and excessive heat styling prevents traction and styling alopecia.",
        "Adequate nutrition and treatment of underlying medical conditions reduce reversible causes.",
    ],
    [
        "Sudden, rapid, or patchy hair loss, hair loss with scalp pain or redness, or associated weight loss or systemic symptoms warrants evaluation.",
        "Hair loss causing significant distress should be assessed and managed.",
    ],
    [
        "Hypothyroidism",
        "Iron deficiency anemia",
        "Tinea capitis",
        "Androgen excess disorders",
        "Systemic lupus erythematosus",
        "Telogen effluvium",
    ],
    [
        "MedlinePlus. Hair Loss. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hairloss.html",
        "Phillips TG, et al. Hair loss: Common causes and treatment. \\textit{Am Fam Physician}. 2017.",
        "Messenger AG, et al. British Association of Dermatologists' guidelines for the management of alopecia areata. \\textit{Br J Dermatol}. 2012.",
    ],
)


c(
    "Rickets",
    "Rickets is a metabolic bone disease of infancy and childhood caused by inadequate mineralization of growing bone, most commonly from vitamin D deficiency. Vitamin D deficiency leads to impaired calcium and phosphate absorption, hypocalcemia, and defective bone mineralization, causing growth failure and skeletal deformity. Although rickets was historically uncommon in developed countries, it is increasingly recognized, and nutritional vitamin D deficiency remains the leading cause worldwide.",
    [
        "Bowing of the legs, knock-knees, and other long-bone deformities are characteristic.",
        "Widening of the wrists, knees, and costochondral junctions (rachitic rosary) reflects undermineralized growth plates.",
        "Growth failure, delayed milestones, and muscle weakness are common.",
        "Bone pain, irritability, and hypocalcemic seizures or tetany occur in severe deficiency.",
        "Craniotabes, softening of the skull, and delayed fontanelle closure are early signs in infants.",
    ],
    [
        "Vitamin D deficiency from inadequate sunlight exposure or dietary intake is the most common cause.",
        "Insufficient dietary calcium and phosphate and exclusive breastfeeding without supplementation contribute.",
        "Dark skin pigmentation, latitude, clothing covering the skin, and air pollution reduce cutaneous vitamin D synthesis.",
        "Malabsorption syndromes, including celiac disease, and chronic liver or kidney disease impair vitamin D metabolism.",
        "Rare inherited forms, including vitamin D-dependent and hypophosphatemic rickets, are genetic.",
    ],
    [
        "Diagnosis is clinical, with radiographs of the wrists and knees showing metaphyseal cupping, fraying, and widened growth plates.",
        "Laboratory findings include low or normal calcium, low phosphate, elevated alkaline phosphatase, and low 25-hydroxyvitamin D.",
        "Parathyroid hormone is elevated in vitamin D-deficient rickets.",
        "Identification of the underlying cause, including dietary, malabsorptive, and genetic forms, guides treatment.",
    ],
    [
        "High-dose vitamin D (ergocalciferol or cholecalciferol) is the mainstay of treatment.",
        "Calcium supplementation is given concurrently to prevent hungry bone syndrome.",
        "Maintenance vitamin D and adequate dietary calcium continue after correction.",
        "Hypophosphatemic rickets is treated with phosphate and active vitamin D analogues.",
        "Orthopedic surgery may be needed for severe residual deformity.",
    ],
    [
        "Vitamin D supplementation of 400 IU daily is recommended for all infants, and continuing supplementation for at-risk children and adults.",
        "Adequate dietary calcium and safe sun exposure reduce risk.",
        "Screening of at-risk populations, including dark-skinned infants, exclusively breastfed infants, and those with malabsorption, enables early treatment.",
        "Fortification of foods, including milk and formula, has markedly reduced rickets in developed countries.",
    ],
    [
        "Leg bowing, growth failure, bone pain, or hypocalcemic seizures in a child warrant evaluation.",
        "Children with risk factors for deficiency, including exclusive breastfeeding without supplementation, should be assessed.",
    ],
    [
        "Osteoporosis",
        "Vitamin D deficiency",
        "Calcium deficiency",
        "Celiac disease",
        "Growth disorders",
        "Cystic fibrosis",
    ],
    [
        "MedlinePlus. Rickets. U.S. National Library of Medicine. Available at: https://medlineplus.gov/rickets.html",
        "Munns CF, et al. Global consensus recommendations on prevention and management of nutritional rickets. \\textit{J Clin Endocrinol Metab}. 2016.",
        "Holick MF. Vitamin D deficiency. \\textit{N Engl J Med}. 2007.",
    ],
)


c(
    "Common Warts",
    "Common warts are benign epithelial proliferations caused by human papillomavirus infection, most often affecting the hands, fingers, and knees. They are extremely common, particularly in children and young adults, and resolve spontaneously in many cases over months to years. Although generally harmless, warts can be painful, cosmetically distressing, and persistent, and multiple treatment options are available.",
    [
        "Firm, rough, flesh-colored or hyperpigmented papules with a cauliflower-like surface, most often on the hands and fingers.",
        "Tiny black dots, thrombosed capillaries, are often visible within the wart.",
        "Warts may be painful when located on pressure points.",
        "Periungual warts affect the nail folds and can distort nail growth.",
        "Immunosuppressed patients may develop numerous, extensive, and treatment-resistant warts.",
    ],
    [
        "Common warts are caused by human papillomavirus types 1, 2, 3, and related types.",
        "Transmission occurs through direct skin contact and autoinoculation.",
        "Minor skin trauma and maceration facilitate infection.",
        "Risk is increased in children, in occupational or recreational groups with wet environments, and with immunosuppression.",
        "The virus infects the basal epidermis and stimulates keratinocyte proliferation.",
    ],
    [
        "Diagnosis is clinical in typical cases.",
        "Dermoscopy reveals thrombosed capillaries and a characteristic pattern.",
        "Biopsy is reserved for atypical, rapidly growing, or pigmented lesions.",
        "Warts on the plantar surface (plantar warts) are distinguished from calluses by disruption of skin lines and pinpoint bleeding on paring.",
    ],
    [
        "Salicylic acid preparations are first-line and are applied daily with paring.",
        "Cryotherapy with liquid nitrogen is effective and is repeated every two to three weeks.",
        "Cantharidin, laser therapy, and curettage are used for resistant warts.",
        "Immunotherapy, including intralesional antigens and topical imiquimod, is used for multiple or refractory warts.",
        "Most warts resolve spontaneously; the goal of treatment is clearance and prevention of spread.",
    ],
    [
        "Avoidance of direct contact with warts and of picking at existing lesions reduces spread.",
        "Covering warts and wearing footwear in communal showers and pools prevent transmission.",
        "Prompt treatment of new lesions limits autoinoculation.",
    ],
    [
        "Warts that are painful, rapidly growing, bleeding, or unresponsive to home treatment warrant evaluation.",
        "Warts in immunocompromised patients, atypical lesions, or suspected malignancy should be assessed.",
    ],
    [
        "Genital warts",
        "Molluscum contagiosum",
        "Calluses and corns",
        "Skin cancer",
        "Seborrheic keratosis",
        "Viral infections of the skin",
    ],
    [
        "MedlinePlus. Common Warts. U.S. National Library of Medicine. Available at: https://medlineplus.gov/commonwarts.html",
        "Kwok CS, et al. Topical treatments for cutaneous warts. \\textit{Cochrane Database Syst Rev}. 2012.",
        "Sterling JC, et al. British Association of Dermatologists' guidelines for the management of cutaneous warts. \\textit{Br J Dermatol}. 2014.",
    ],
)


c(
    "Varicocele",
    "Varicocele is an abnormal dilation of the pampiniform plexus of veins in the scrotum, occurring most commonly on the left side. It is present in approximately 15\\% of all men and is the most common correctable cause of male infertility. Most varicoceles are asymptomatic, but they may cause a dull scrotal ache, testicular discomfort, and impaired sperm production through elevated scrotal temperature and venous reflux.",
    [
        "Most varicoceles are asymptomatic and found incidentally on examination.",
        "A dull, heavy, or aching sensation in the scrotum, worse with standing or exertion and relieved by lying down, may occur.",
        "A palpable, bag-of-worms mass above the testis is characteristic.",
        "Left-sided occurrence is most common.",
        "Infertility, abnormal semen parameters, and testicular atrophy are associated findings.",
    ],
    [
        "Varicoceles result from incompetent valves in the internal spermatic veins, causing venous reflux.",
        "The left side is predisposed by the perpendicular insertion of the left testicular vein into the renal vein.",
        "Risk increases during adolescence as the pampiniform plexus enlarges.",
        "Occupational factors involving prolonged standing may contribute.",
        "Secondary varicoceles from retroperitoneal masses are rare and warrant consideration of an underlying cause.",
    ],
    [
        "Diagnosis is clinical by palpation of the scrotum in the standing position, using the Valsalva maneuver to augment the varicocele.",
        "Scrotal ultrasound with Doppler confirms venous dilation and reflux and assesses testicular size.",
        "Semen analysis evaluates fertility status in affected men.",
        "Hormonal assessment, including testosterone and follicle-stimulating hormone, is performed when infertility or hypogonadism is present.",
        "A new right-sided or acute varicocele should prompt evaluation for retroperitoneal disease.",
    ],
    [
        "Asymptomatic varicoceles generally require only reassurance and follow-up.",
        "Symptomatic varicoceles are treated with surgical ligation or percutaneous embolization.",
        "Surgical repair is considered for infertility with abnormal semen parameters, testicular atrophy, or pain.",
        "Microsurgical varicocelectomy is associated with lower recurrence and complication rates.",
        "Improvements in semen parameters and pregnancy rates follow repair in selected patients.",
    ],
    [
        "There is no known way to prevent varicoceles.",
        "Early recognition and treatment of symptomatic or infertility-associated varicoceles preserve testicular function.",
    ],
    [
        "A palpable scrotal mass, persistent scrotal pain, or fertility concerns warrant evaluation.",
        "Rapid onset of a varicocele, a right-sided varicocele, or an acute change in symptoms requires assessment for underlying pathology.",
    ],
    [
        "Hydrocele",
        "Testicular cancer",
        "Inguinal hernia",
        "Epididymitis",
        "Spermatic cord torsion",
        "Male infertility",
    ],
    [
        "MedlinePlus. Varicocele. U.S. National Library of Medicine. Available at: https://medlineplus.gov/varicocele.html",
        "Jensen CFS, et al. Varicocele and male infertility. \\textit{Nat Rev Urol}. 2017.",
        "Zini A, Dohle G. Are varicoceles associated with increased deoxyribonucleic acid fragmentation? \\textit{Fertil Steril}. 2011.",
    ],
)


c(
    "Hydrocele",
    "A hydrocele is an accumulation of serous fluid within the tunica vaginalis of the scrotum, causing scrotal swelling. It is common in newborns, in whom it is usually a communicating process related to a patent processus vaginalis, and in older men, in whom it is often idiopathic. Hydroceles are generally benign and painless, but they must be distinguished from hernias and testicular tumors.",
    [
        "A soft, painless, fluctuant scrotal mass that enlarges gradually.",
        "The swelling transilluminates on light examination.",
        "Communicating hydroceles in infants fluctuate in size with position and activity.",
        "Large hydroceles may cause a sensation of heaviness or discomfort.",
        "Acute enlargement or pain suggests an alternative diagnosis, including torsion or tumor.",
    ],
    [
        "Congenital hydroceles result from a patent processus vaginalis allowing peritoneal fluid into the scrotum.",
        "Most infantile hydroceles resolve spontaneously by one to two years of age.",
        "Adult hydroceles are often idiopathic or follow trauma, infection, or prior surgery.",
        "Secondary causes include epididymitis, orchitis, and testicular tumors.",
        "Inguinal hernia coexists when the processus vaginalis remains widely patent.",
    ],
    [
        "Diagnosis is clinical; transillumination and a soft, nontender consistency support the diagnosis.",
        "Scrotal ultrasound confirms a fluid-filled sac and excludes testicular tumors, epididymitis, and hernias.",
        "A normal testicle is confirmed by palpation and imaging.",
        "Acute painful swelling requires urgent evaluation to exclude torsion.",
    ],
    [
        "Observation is appropriate for small or infantile hydroceles, which often resolve spontaneously.",
        "Surgical repair, hydrocelectomy, is performed for persistent, large, or symptomatic hydroceles.",
        "Aspiration is generally avoided because of high recurrence and infection risk.",
        "Associated inguinal hernias are repaired concurrently.",
    ],
    [
        "There is no reliable way to prevent hydroceles.",
        "Prompt evaluation of scrotal masses distinguishes hydrocele from more serious conditions.",
    ],
    [
        "Any new or enlarging scrotal mass warrants evaluation to exclude testicular cancer and hernia.",
        "Acute scrotal pain or rapid swelling requires emergency assessment for torsion.",
    ],
    [
        "Varicocele",
        "Inguinal hernia",
        "Testicular cancer",
        "Epididymitis",
        "Testicular torsion",
        "Spermatoceles",
    ],
    [
        "MedlinePlus. Hydrocele. U.S. National Library of Medicine. Available at: https://medlineplus.gov/hydrocele.html",
        "Rukstalis DB, et al. Contemporary evaluation and management of hydrocele. \\textit{Urology}. 2000.",
        "Shabbir J, et al. The management of hydrocele. \\textit{Br J Hosp Med}. 2010.",
    ],
)


c(
    "Epididymitis",
    "Epididymitis is inflammation of the epididymis, the coiled tube at the back of the testis, usually caused by infection. In younger sexually active men, sexually transmitted pathogens such as Chlamydia trachomatis and Neisseria gonorrhoeae predominate, whereas in older men, urinary pathogens including E. coli are more common. Epididymitis causes acute scrotal pain and must be distinguished from testicular torsion, a surgical emergency.",
    [
        "Gradual onset of unilateral scrotal pain and swelling, often with erythema and warmth.",
        "Tenderness along the epididymis, which may be separated from the testis.",
        "Fever, dysuria, and urethral discharge occur with infectious causes.",
        "The cremasteric reflex is typically preserved, distinguishing it from torsion.",
        "Chronic epididymitis causes persistent, less severe discomfort.",
    ],
    [
        "Sexually transmitted infections, including Chlamydia trachomatis and Neisseria gonorrhoeae, cause most cases in men under 35.",
        "Enteric urinary pathogens, including E. coli, predominate in older men and in those with urinary tract instrumentation or obstruction.",
        "Urinary retention, benign prostatic hyperplasia, and catheterization are risk factors.",
        "Prolonged sitting, heavy lifting, and trauma may contribute, and amiodarone is a rare drug cause.",
        "Autoimmune and granulomatous epididymitis, including tuberculous disease, occur less commonly.",
    ],
    [
        "Diagnosis is clinical and supported by urinalysis and urine culture.",
        "Nucleic acid amplification testing of urine or urethral swab detects chlamydia and gonorrhea.",
        "Scrotal ultrasound with Doppler distinguishes epididymitis from torsion and identifies abscess.",
        "Elevated inflammatory markers and fever support infection.",
        "Urgent urologic assessment is required when torsion cannot be excluded.",
    ],
    [
        "Empiric antibiotics cover gonorrhea and chlamydia in younger men and urinary pathogens in older men, adjusted to culture results.",
        "Nonsteroidal anti-inflammatory drugs, scrotal support, elevation, and rest relieve pain.",
        "Sexual partners of men with sexually transmitted epididymitis are treated.",
        "Abscess is drained, and underlying obstruction is managed.",
        "Chronic epididymitis is treated with analgesics, scrotal support, and management of contributing factors.",
    ],
    [
        "Condom use and partner treatment reduce sexually transmitted epididymitis.",
        "Treatment of urinary obstruction and avoidance of unnecessary catheterization reduce urinary-related cases.",
        "There is no specific prevention for traumatic or idiopathic cases.",
    ],
    [
        "Acute scrotal pain requires urgent evaluation to exclude testicular torsion, which is time-critical.",
        "Fever, persistent pain, or failure to improve with treatment warrants reassessment.",
    ],
    [
        "Testicular torsion",
        "Orchitis",
        "Urinary tract infection",
        "Chlamydia infections",
        "Gonorrhea",
        "Inguinal hernia",
    ],
    [
        "MedlinePlus. Epididymitis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/epididymitis.html",
        "Trojian TH, et al. Epididymitis and orchitis: An overview. \\textit{Am Fam Physician}. 2009.",
        "Workowski KA, et al. Sexually transmitted infections treatment guidelines. \\textit{MMWR}. 2021.",
    ],
)


c(
    "Kidney Failure",
    "Kidney failure is the loss of renal function sufficient to require renal replacement therapy or to cause life-threatening complications, and it may be acute or chronic. Acute kidney injury develops over hours to days and is potentially reversible, whereas chronic kidney disease progresses over months to years and often culminates in end-stage renal disease. Both forms are associated with high morbidity and mortality and substantial healthcare burden.",
    [
        "Acute kidney injury causes reduced urine output, edema, nausea, confusion, and, in severe cases, seizures.",
        "Chronic kidney disease is asymptomatic until advanced; fatigue, pruritus, anorexia, and decreased appetite appear with progression.",
        "Signs of fluid overload include peripheral edema, pulmonary edema, and dyspnea.",
        "Electrolyte disturbances cause muscle cramps, cardiac arrhythmias, and altered mental status.",
        "Complications include anemia, metabolic acidosis, hyperkalemia, and bone-mineral disease.",
        "End-stage disease causes uremic symptoms, including encephalopathy, pericarditis, and bleeding.",
    ],
    [
        "Acute kidney injury results from prerenal causes such as hypovolemia and heart failure, intrinsic causes including acute tubular necrosis, glomerulonephritis, and interstitial nephritis, and postrenal obstruction.",
        "Chronic kidney disease is most commonly caused by diabetes and hypertension.",
        "Glomerulonephritis, polycystic kidney disease, and obstructive uropathy are other causes.",
        "Nephrotoxic medications, including nonsteroidal anti-inflammatory drugs and contrast agents, can precipitate injury.",
        "Family history, older age, and cardiovascular disease increase risk.",
    ],
    [
        "Serum creatinine, blood urea nitrogen, and estimated glomerular filtration rate assess renal function.",
        "Urinalysis and urine sediment examination identify nephritic or nephrotic patterns.",
        "Renal ultrasound evaluates kidney size, echogenicity, and obstruction.",
        "Biopsy is used to diagnose glomerulonephritis and other intrinsic disease.",
        "Electrolytes, bicarbonate, calcium, phosphate, hemoglobin, and ferritin assess complications.",
        "Staging of chronic kidney disease uses the glomerular filtration rate and albuminuria.",
    ],
    [
        "Acute kidney injury is managed by correcting the precipitating cause, optimizing volume status, and avoiding nephrotoxins.",
        "Hyperkalemia, acidosis, and fluid overload are treated emergently; dialysis is indicated for refractory cases.",
        "Chronic kidney disease is managed with control of blood pressure, blood glucose, and proteinuria using ACE inhibitors or ARBs.",
        "Sodium-glucose cotransporter-2 inhibitors slow progression of diabetic and proteinuric kidney disease.",
        "Anemia is treated with iron and erythropoiesis-stimulating agents, and metabolic bone disease with phosphate binders and active vitamin D.",
        "End-stage renal disease is treated with hemodialysis, peritoneal dialysis, or kidney transplantation.",
    ],
    [
        "Control of diabetes and hypertension is the most effective prevention.",
        "Avoidance of nephrotoxic medications, adequate hydration, and early treatment of infection reduce acute injury.",
        "Screening of at-risk individuals with urine albumin and serum creatinine enables early intervention.",
        "A heart-healthy diet, smoking cessation, and weight management reduce progression.",
        "Vaccination and preventive care reduce infectious complications in chronic kidney disease.",
    ],
    [
        "Reduced urine output, severe edema, confusion, or uncontrolled hypertension requires urgent evaluation.",
        "Patients with known kidney disease should seek care for new symptoms, including fatigue, nausea, or pruritus.",
        "Emergency care is needed for signs of hyperkalemia, arrhythmia, or uremic pericarditis.",
    ],
    [
        "Chronic kidney disease",
        "Diabetes",
        "Hypertension",
        "Glomerulonephritis",
        "Diabetic kidney problems",
        "Urinary tract infection",
        "Nephrotic syndrome",
    ],
    [
        "MedlinePlus. Kidney Failure. U.S. National Library of Medicine. Available at: https://medlineplus.gov/kidneyfailure.html",
        "KDIGO. Clinical practice guideline for acute kidney injury. \\textit{Kidney Int Suppl}. 2012.",
        "KDIGO. Clinical practice guideline for the evaluation and management of chronic kidney disease. \\textit{Kidney Int}. 2024.",
    ],
)


c(
    "Pulmonary Fibrosis",
    "Pulmonary fibrosis is a progressive interstitial lung disease characterized by scarring of the lung parenchyma, leading to restrictive physiology, reduced gas exchange, and progressive dyspnea. Idiopathic pulmonary fibrosis is the most common and severe form, with a median survival of three to five years without treatment. Other causes include connective tissue disease, occupational and environmental exposures, drugs, and sarcoidosis.",
    [
        "Progressive exertional dyspnea is the dominant symptom and develops insidiously.",
        "A dry, nonproductive cough is present in most patients.",
        "Clubbing of the fingers, inspiratory crackles (Velcro crackles), and tachypnea are characteristic findings.",
        "Fatigue, weight loss, and reduced exercise tolerance progress over time.",
        "Acute exacerbations cause rapid worsening with hypoxemia and respiratory failure.",
        "Complications include pulmonary hypertension, cor pulmonale, and respiratory failure.",
    ],
    [
        "Idiopathic pulmonary fibrosis is of unknown cause, with genetic susceptibility and recurrent alveolar injury implicated.",
        "Tobacco smoking, aging, and family history are risk factors.",
        "Occupational and environmental exposures, including asbestos, silica, and metal dusts, cause pneumoconioses.",
        "Connective tissue diseases, including rheumatoid arthritis and scleroderma, cause interstitial fibrosis.",
        "Drugs, including bleomycin and amiodarone, and radiation therapy are iatrogenic causes.",
        "Chronic hypersensitivity pneumonitis and sarcoidosis progress to fibrosis in some patients.",
    ],
    [
        "High-resolution CT shows characteristic patterns, including usual interstitial pneumonia with honeycombing and traction bronchiectasis.",
        "Pulmonary function testing demonstrates a restrictive pattern with reduced forced vital capacity and diffusing capacity.",
        "Bronchoscopy with bronchoalveolar lavage and, in selected cases, surgical lung biopsy establish the diagnosis.",
        "Autoimmune serologies identify connective tissue disease.",
        "Six-minute walk testing and exercise oximetry assess functional capacity and prognosis.",
        "Multidisciplinary discussion is the diagnostic standard for interstitial lung disease.",
    ],
    [
        "Antifibrotic therapy with pirfenidone or nintedanib slows disease progression and is the standard of care.",
        "Corticosteroids and immunosuppressants are used for inflammatory and connective tissue disease-associated fibrosis.",
        "Supplemental oxygen corrects hypoxemia and improves symptoms and survival.",
        "Pulmonary rehabilitation improves exercise capacity and quality of life.",
        "Lung transplantation is considered for eligible patients with advanced disease.",
        "Acute exacerbations are treated with corticosteroids and supportive care.",
    ],
    [
        "Smoking cessation and avoidance of occupational and environmental exposures reduce risk.",
        "Screening of exposed workers and early recognition of connective tissue disease-associated disease enable timely treatment.",
        "There is no proven way to prevent idiopathic pulmonary fibrosis.",
    ],
    [
        "Persistent or progressive dyspnea or cough warrants evaluation.",
        "Rapid worsening of breathlessness, hemoptysis, or symptoms of respiratory failure require urgent care.",
    ],
    [
        "Idiopathic pulmonary fibrosis",
        "COPD",
        "Sarcoidosis",
        "Hypersensitivity pneumonitis",
        "Asbestosis",
        "Rheumatoid arthritis",
        "Scleroderma",
    ],
    [
        "MedlinePlus. Pulmonary Fibrosis. U.S. National Library of Medicine. Available at: https://medlineplus.gov/pulmonaryfibrosis.html",
        "Raghu G, et al. Idiopathic pulmonary fibrosis: An official ATS/ERS/JRS/ALAT clinical practice guideline. \\textit{Am J Respir Crit Care Med}. 2022.",
        "Raghu G, et al. Idiopathic pulmonary fibrosis. \\textit{N Engl J Med}. 2011.",
    ],
)


c(
    "Lymphedema",
    "Lymphedema is chronic swelling of a limb or other body part resulting from impaired lymphatic drainage, with accumulation of protein-rich interstitial fluid. It most commonly affects the arm after breast cancer treatment and the leg after pelvic cancer treatment or infection, and is a lifelong, progressive condition. Early diagnosis and multidisciplinary management prevent progression, infection, and disability.",
    [
        "Progressive, painless swelling of a limb that may improve with elevation initially.",
        "A sensation of heaviness, tightness, and reduced flexibility in the affected limb.",
        "Nonpitting edema in later stages with skin thickening, fibrosis, and a positive Stemmer sign.",
        "Recurrent cellulitis and lymphangitis are common complications.",
        "Skin changes include hyperkeratosis, papillomatosis, and, in tropical filariasis, elephantiasis.",
    ],
    [
        "Secondary lymphedema follows surgery, particularly lymph node dissection, radiation therapy, trauma, or infection.",
        "Malignancy and its treatment, especially breast, gynecologic, and prostate cancer, are common causes.",
        "Infection with Wuchereria bancrofti causes filarial lymphedema in endemic regions.",
        "Primary lymphedema is genetic, with onset from infancy to adulthood.",
        "Obesity is an increasingly recognized risk factor.",
    ],
    [
        "Diagnosis is clinical, based on the history and characteristic swelling.",
        "Lymphoscintigraphy, or lymphangioscintigraphy, is the imaging standard and demonstrates impaired lymphatic transport.",
        "Magnetic resonance imaging and ultrasound may identify proximal obstruction and exclude venous disease.",
        "The Stemmer sign, the inability to pinch a fold of skin on the dorsal toes or fingers, is a specific finding.",
        "Venous duplex excludes chronic venous insufficiency as a cause.",
    ],
    [
        "Complete decongestive therapy, combining manual lymphatic drainage, compression bandaging, exercise, and skin care, is the cornerstone.",
        "Compression garments are worn after the reduction phase to maintain control.",
        "Intermittent pneumatic compression and specialized exercise programs are adjuncts.",
        "Surgical options include lymphaticovenous anastomosis and vascularized lymph node transfer for selected patients.",
        "Meticulous skin care and prompt treatment of cellulitis prevent infection.",
    ],
    [
        "Minimally invasive surgery and axillary reverse mapping reduce lymphedema after cancer surgery.",
        "Weight management and avoidance of limb injury and infection lower risk.",
        "There is no way to prevent primary lymphedema.",
        "Early recognition and treatment after at-risk surgery prevent progression.",
    ],
    [
        "New or progressive limb swelling, particularly after cancer treatment or with recurrent infection, warrants evaluation.",
        "Fever, erythema, or signs of cellulitis in a lymphedematous limb require prompt treatment.",
    ],
    [
        "Chronic venous insufficiency",
        "Deep vein thrombosis",
        "Cellulitis",
        "Lipedema",
        "Filariasis",
        "Postoperative complications",
    ],
    [
        "MedlinePlus. Lymphedema. U.S. National Library of Medicine. Available at: https://medlineplus.gov/lymphedema.html",
        "International Society of Lymphology. The diagnosis and treatment of peripheral lymphedema: 2020 consensus document. \\textit{Lymphology}. 2020.",
        "Rockson SG. Lymphedema. \\textit{Am J Med}. 2001.",
    ],
)


c(
    "Urinary Incontinence",
    "Urinary incontinence is the involuntary leakage of urine and is a common, distressing, and underreported condition that increases with age and affects both sexes, though it is twice as common in women. The main types are stress, urge, mixed, and overflow incontinence, and functional incontinence occurs in patients with physical or cognitive impairment. Incontinence is treatable and in many cases curable, and evaluation should be proactive.",
    [
        "Stress incontinence causes leakage with coughing, sneezing, laughing, or exertion.",
        "Urge incontinence causes a sudden, strong urge to void followed by leakage.",
        "Mixed incontinence combines stress and urge features.",
        "Overflow incontinence presents with frequent or continuous dribbling and incomplete emptying.",
        "Nocturia, frequency, urgency, and recurrent urinary tract infections may accompany the condition.",
    ],
    [
        "Stress incontinence results from urethral hypermobility or sphincter weakness, often after childbirth, pelvic surgery, or with aging.",
        "Urge incontinence reflects detrusor overactivity, often idiopathic or associated with neurologic disease.",
        "Overflow incontinence results from bladder outlet obstruction, as in benign prostatic hyperplasia, or an underactive detrusor.",
        "Risk factors include obesity, pregnancy, childbirth, pelvic organ prolapse, and prostate disease.",
        "Medications, including diuretics and anticholinergics, and functional impairment contribute.",
    ],
    [
        "A history of onset, triggers, voiding diary, and pad use characterizes the type and severity.",
        "A bladder diary records voiding frequency, volumes, and leakage episodes.",
        "Urinalysis excludes infection and hematuria.",
        "Post-void residual measurement identifies incomplete emptying.",
        "Urodynamic testing, cystoscopy, and imaging are reserved for complex cases or when surgery is planned.",
    ],
    [
        "Pelvic floor muscle training is first-line for stress and mixed incontinence.",
        "Bladder training and scheduled voiding improve urgency and frequency.",
        "Behavioral measures include fluid management, weight loss, and treatment of constipation.",
        "Antimuscarinics and beta-3 agonists, including mirabegron, treat urge incontinence.",
        "Midurethral slings and other surgical procedures treat stress incontinence refractory to conservative care.",
        "Catheterization and management of obstruction address overflow incontinence.",
    ],
    [
        "Pelvic floor muscle training before and after childbirth may reduce postpartum stress incontinence.",
        "Maintaining a healthy weight, avoiding constipation, and limiting bladder irritants reduce risk.",
        "Screening for incontinence at routine visits enables early treatment.",
        "Management of benign prostatic hyperplasia and diabetes may prevent associated incontinence.",
    ],
    [
        "Incontinence causing distress, social limitation, or recurrent urinary tract infection warrants evaluation.",
        "Sudden severe incontinence, blood in urine, or symptoms with neurologic signs require prompt assessment.",
    ],
    [
        "Urinary tract infection",
        "Overactive bladder",
        "Benign prostatic hyperplasia",
        "Pelvic organ prolapse",
        "Enuresis",
        "Kidney stones",
    ],
    [
        "MedlinePlus. Urinary Incontinence. U.S. National Library of Medicine. Available at: https://medlineplus.gov/urinaryincontinence.html",
        "Lukacz ES, et al. Urinary incontinence in women: A review. \\textit{JAMA}. 2017.",
        "National Institute for Health and Care Excellence. Urinary incontinence and pelvic organ prolapse in women: Management. NICE guideline. 2019.",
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
