# AI Job Automation Index

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Jobs](https://img.shields.io/badge/Jobs_Analyzed-103-FF6F00?style=for-the-badge)](output/emplois_scores.csv)
[![Tasks](https://img.shields.io/badge/Task_Taxonomy-49_Tasks-4CAF50?style=for-the-badge)](task_taxonomy.py)
[![Sectors](https://img.shields.io/badge/Sectors-19-9C27B0?style=for-the-badge)](job_database.py)
[![Sources](https://img.shields.io/badge/Academic_Sources-8+-2196F3?style=for-the-badge)](#academic-sources)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](#license)

> **Systeme complet de mesure de l'automatisation AI par emploi.** Chaque emploi est decompose en taches ponderees, chaque tache recoit un score d'automatisation AI (%) base sur la recherche academique, et le score final de l'emploi est calcule par composition ponderee.

---

## Table des matieres

- [Concept](#concept)
- [Architecture du systeme](#architecture-du-systeme)
- [Sources academiques](#academic-sources)
- [Resultats cles](#resultats-cles)
- [Taxonomie des taches (49 taches)](#taxonomie-des-taches)
- [Classement par secteur](#classement-par-secteur)
- [Classement complet des 103 emplois](#classement-complet-des-103-emplois)
- [Graphiques](#graphiques)
- [Installation et utilisation](#installation-et-utilisation)
- [Methodologie](#methodologie)
- [Creer un emploi personnalise](#creer-un-emploi-personnalise)
- [Fichiers CSV disponibles](#fichiers-csv-disponibles)
- [License](#license)

---

## Concept

```
                    EMPLOI
                      |
         +------------+------------+
         |            |            |
      Tache A      Tache B      Tache C
     (poids 40%)  (poids 35%)  (poids 25%)
     AI: 80%      AI: 30%      AI: 60%
         |            |            |
         v            v            v
   Score = (0.40 x 80) + (0.35 x 30) + (0.25 x 60) = 57.5% automatisation AI
```

**Trois couches fondamentales :**

1. **Taxonomie de taches** - 49 taches professionnelles universelles, chacune avec un score d'automatisation AI (0-100%) base sur la recherche
2. **Base de donnees d'emplois** - 103 emplois dans 19 secteurs, chacun defini comme une combinaison ponderee de taches (somme = 100%)
3. **Moteur de calcul** - Score d'un emploi = somme ponderee des scores AI de ses taches composantes

---

## Architecture du systeme

```
AI-task-metrics/
|-- task_taxonomy.py       # 49 taches universelles avec scores AI%
|-- job_database.py        # 103 emplois (19 secteurs) avec composition en taches
|-- automation_engine.py   # Moteur de calcul de l'indice d'automatisation
|-- report_generator.py    # Visualisations (console, matplotlib, CSV)
|-- main.py                # Point d'entree CLI
|-- output/
|   |-- emplois_scores.csv         # Scores de tous les emplois
|   |-- taches_taxonomie.csv       # Taxonomie complete des taches
|   |-- emplois_composition.csv    # Decomposition taches par emploi
|   |-- secteurs_scores.csv        # Scores agreges par secteur
|   |-- 01_distribution_scores.png # Distribution des scores
|   |-- 02_scores_par_secteur.png  # Barres par secteur
|   |-- 03_scores_par_categorie_tache.png
|   |-- 04_top_bottom_emplois.png  # Top/bottom 25
|   |-- 05_calcule_vs_reference.png # Calcule vs Frey & Osborne
|   |-- 06_heatmap_taches_emplois.png
```

---

## Academic Sources

| Source | Annee | Contribution |
|--------|-------|-------------|
| **OpenAI / UPenn "GPTs are GPTs"** | 2023 | Scores d'exposition LLM (alpha/beta/zeta) pour 1,016 occupations |
| **McKinsey Global Institute** | 2017, 2023 | 7 types d'activites avec % d'automatisation; mise a jour gen AI 2023 |
| **Frey & Osborne (Oxford)** | 2013 | Probabilite de computerisation pour 702 occupations |
| **World Economic Forum** | 2023, 2025 | Future of Jobs Report - projections d'automatisation par tache |
| **O\*NET (US Dept of Labor)** | continu | Taxonomie de 41 activites de travail generalisees, importance par occupation |
| **Goldman Sachs** | 2023 | Exposition AI par secteur et fonction |
| **Brookings / Felten-Raj-Seamans** | 2021 | AIOE - AI Occupational Exposure index |
| **OECD Employment Outlook** | 2023 | 27% des emplois OCDE a haut risque d'automatisation |
| **PwC** | 2018 | "Will Robots Really Steal Our Jobs?" - analyse par secteur |
| **Autor-Levy-Murnane** | 2003 | Framework theorique routine/non-routine, cognitif/manuel |

---

## Resultats cles

| Metrique | Valeur |
|----------|--------|
| Score moyen d'automatisation | **52.8%** |
| Score median | **51.0%** |
| Emploi le plus automatisable | Commis saisie de donnees (**91.8%**) |
| Emploi le moins automatisable | Enseignant education specialisee (**21.6%**) |
| Secteur le plus expose | Finance & Banque (**67.5%**) |
| Secteur le moins expose | Education (**37.4%**) |

### Distribution par niveau de risque

| Niveau | Seuil | Nombre d'emplois | Proportion |
|--------|-------|------------------|------------|
| ![#f85149](https://via.placeholder.com/12/f85149/f85149.png) Tres Eleve | >= 75% | 12 | 11.7% |
| ![#f0883e](https://via.placeholder.com/12/f0883e/f0883e.png) Eleve | 55-74% | 34 | 33.0% |
| ![#d29922](https://via.placeholder.com/12/d29922/d29922.png) Modere | 35-54% | 40 | 38.8% |
| ![#3fb950](https://via.placeholder.com/12/3fb950/3fb950.png) Bas | < 35% | 17 | 16.5% |

---

## Taxonomie des taches

### Scores AI par categorie de taches

| Categorie | Score moyen AI |
|-----------|---------------|
| Traitement & Analyse de Donnees | **84.0%** |
| Administratif & Organisation | **80.4%** |
| Surveillance & Qualite | **64.0%** |
| Decision & Strategie | **56.4%** |
| Technique & Specialise | **56.2%** |
| Creation & Design | **48.0%** |
| Physique & Manuel | **44.0%** |
| Communication & Langage | **43.6%** |
| Soins & Services a la Personne | **16.6%** |
| Interpersonnel & Management | **15.4%** |

### Les 49 taches avec scores AI detailles

#### Traitement & Analyse de Donnees (moy. 84.0%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 94% | Saisie de donnees et transcription | Data entry and transcription |
| 88% | Traitement et transformation de donnees | Data processing and transformation |
| 85% | Recherche d'information et veille | Information retrieval and research |
| 78% | Analyse de donnees et reconnaissance de patterns | Data analysis and pattern recognition |
| 75% | Modelisation statistique et predictive | Statistical and predictive modeling |

#### Administratif & Organisation (moy. 80.4%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 92% | Classement, documentation et tenue de dossiers | Filing, documentation and record keeping |
| 90% | Planification et gestion d'agenda | Scheduling and calendar management |
| 90% | Comptabilite courante et tenue de livres | Bookkeeping and routine accounting |
| 72% | Approvisionnement et achats | Procurement and purchasing |
| 58% | Coordination de projet et suivi | Project coordination and tracking |

#### Surveillance & Qualite (moy. 64.0%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 72% | Surveillance de processus et supervision | Process monitoring and supervision |
| 72% | Inspection qualite et tests | Quality inspection and testing |
| 60% | Surveillance de securite informatique | Cybersecurity monitoring |
| 52% | Surveillance securite et conformite HSE | Safety monitoring and HSE compliance |

#### Decision & Strategie (moy. 56.4%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 82% | Decisions routinieres basees sur des regles | Routine rule-based decisions |
| 72% | Evaluation de conformite reglementaire | Regulatory compliance evaluation |
| 68% | Evaluation et gestion des risques | Risk assessment and management |
| 35% | Resolution creative de problemes | Creative problem solving |
| 25% | Jugement complexe et planification strategique | Complex judgment and strategic planning |

#### Technique & Specialise (moy. 56.2%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 82% | Analyse mathematique et quantitative | Mathematical and quantitative analysis |
| 65% | Developpement logiciel et programmation | Software development and programming |
| 62% | Analyse juridique et recherche de jurisprudence | Legal analysis and case research |
| 42% | Diagnostic medical et jugement clinique | Medical diagnosis and clinical judgment |
| 30% | Recherche scientifique et experimentation | Scientific research and experimentation |

#### Creation & Design (moy. 48.0%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 72% | Creation de contenu et copywriting | Content creation and copywriting |
| 58% | Design visuel et mise en page | Visual design and layout |
| 48% | Creation artistique et musicale | Artistic and musical creation |
| 32% | Conception de produits et architecture systeme | Product design and system architecture |
| 30% | Innovation et ideation | Innovation and ideation |

#### Physique & Manuel (moy. 44.0%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 78% | Taches physiques previsibles et repetitives | Predictable and repetitive physical tasks |
| 55% | Conduite de vehicules et operation d'equipement lourd | Vehicle operation and heavy equipment |
| 35% | Motricite fine et travail de precision | Fine motor skills and precision work |
| 30% | Maintenance et reparation d'equipement | Equipment maintenance and repair |
| 22% | Taches physiques en environnement variable | Physical tasks in variable environments |

#### Communication & Langage (moy. 43.6%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 80% | Redaction de rapports et documents | Report writing and documentation |
| 76% | Traduction et interpretation | Translation and interpretation |
| 25% | Communication verbale et presentations | Verbal communication and presentations |
| 22% | Ecoute active et comprehension contextuelle | Active listening and contextual comprehension |
| 15% | Persuasion, vente et negociation | Persuasion, sales and negotiation |

#### Soins & Services a la Personne (moy. 16.6%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 45% | Preparation alimentaire et service | Food preparation and service |
| 12% | Soins physiques aux personnes | Physical care of people |
| 10% | Garde d'enfants et soins aux aines | Childcare and elder care |
| 8% | Soutien emotionnel et counseling | Emotional support and counseling |
| 8% | Intervention d'urgence et premiers secours | Emergency response and first aid |

#### Interpersonnel & Management (moy. 15.4%)

| Score AI | Tache (FR) | Tache (EN) |
|----------|-----------|------------|
| 25% | Enseignement et formation | Teaching and training |
| 20% | Gestion de la relation client/parties prenantes | Client and stakeholder relationship management |
| 12% | Mentorat et developpement des personnes | Mentoring and people development |
| 12% | Leadership d'equipe et gestion de personnel | Team leadership and people management |
| 8% | Resolution de conflits et mediation | Conflict resolution and mediation |

---

## Classement par secteur

| Rang | Secteur | Score moy. | Min | Max | Emplois |
|------|---------|-----------|-----|-----|---------|
| 1 | Finance & Banque | **67.5%** | 37.4% | 80.7% | 8 |
| 2 | Technologie & Informatique | **62.8%** | 42.7% | 91.8% | 10 |
| 3 | Manufacturier & Industriel | **57.8%** | 40.9% | 73.5% | 7 |
| 4 | Science & Recherche | **57.2%** | 46.3% | 74.5% | 3 |
| 5 | Transport & Logistique | **56.4%** | 40.8% | 73.5% | 5 |
| 6 | Marketing & Communication | **55.8%** | 39.0% | 70.8% | 5 |
| 7 | Commerce & Vente au detail | **55.8%** | 36.6% | 75.4% | 5 |
| 8 | Creatif & Medias | **54.9%** | 41.6% | 71.5% | 6 |
| 9 | Juridique | **54.1%** | 25.3% | 82.8% | 5 |
| 10 | Immobilier | **53.4%** | 41.9% | 71.4% | 3 |
| 11 | Ressources Humaines | **52.4%** | 32.2% | 87.5% | 4 |
| 12 | Energie & Services publics | **52.1%** | 41.3% | 61.0% | 3 |
| 13 | Service Client & Support | **51.8%** | 31.4% | 66.5% | 6 |
| 14 | Sante & Medical | **45.4%** | 22.2% | 85.5% | 10 |
| 15 | Agriculture | **45.0%** | 30.6% | 55.1% | 3 |
| 16 | Hotellerie & Restauration | **44.2%** | 34.7% | 57.6% | 5 |
| 17 | Gouvernement & Admin. publique | **42.7%** | 21.7% | 77.3% | 5 |
| 18 | Construction & Metiers | **41.2%** | 31.4% | 54.0% | 5 |
| 19 | Education | **37.4%** | 21.6% | 69.0% | 5 |

---

## Classement complet des 103 emplois

### Risque Tres Eleve (>= 75%)

| Rang | Score | Emploi | Job (EN) | Secteur | Ref. F&O |
|------|-------|--------|----------|---------|----------|
| 1 | **91.8%** | Commis a la saisie de donnees | Data Entry Clerk | Technologie & Informatique | 98% |
| 2 | **87.5%** | Commis a la paie | Payroll Clerk | Ressources Humaines | 97% |
| 3 | **85.5%** | Codeur medical | Medical Coder/Biller | Sante & Medical | 84% |
| 4 | **82.8%** | Secretaire juridique | Legal Secretary | Juridique | 98% |
| 5 | **80.7%** | Preparateur d'impots | Tax Preparer | Finance & Banque | 99% |
| 6 | **80.7%** | Transcripteur medical | Medical Transcriptionist | Sante & Medical | 98% |
| 7 | **79.9%** | Parajuriste / Assistant juridique | Paralegal / Legal Assistant | Juridique | 94% |
| 8 | **79.7%** | Comptable | Accountant / Auditor | Finance & Banque | 94% |
| 9 | **77.4%** | Caissier de banque | Bank Teller | Finance & Banque | 98% |
| 10 | **77.3%** | Examinateur fiscal | Tax Examiner / Revenue Agent | Gouvernement & Admin. publique | 93% |
| 11 | **76.4%** | Souscripteur d'assurance | Insurance Underwriter | Finance & Banque | 99% |
| 12 | **75.4%** | Manutentionnaire / Magasinier | Warehouse Worker | Commerce & Vente au detail | 85% |

### Risque Eleve (55-74%)

| Rang | Score | Emploi | Job (EN) | Secteur | Ref. F&O |
|------|-------|--------|----------|---------|----------|
| 13 | **74.5%** | Technicien de laboratoire | Lab Technician | Science & Recherche | 91% |
| 14 | **73.5%** | Analyste logistique | Logistics Analyst | Transport & Logistique | 59% |
| 15 | **73.5%** | Inspecteur qualite | Quality Control Inspector | Manufacturier & Industriel | 81% |
| 16 | **71.8%** | Redacteur technique | Technical Writer | Technologie & Informatique | 89% |
| 17 | **71.5%** | Traducteur / Interprete | Translator / Interpreter | Creatif & Medias | 38% |
| 18 | **71.4%** | Evaluateur immobilier | Appraiser / Assessor | Immobilier | 90% |
| 19 | **71.3%** | Analyste financier | Financial Analyst | Finance & Banque | 23% |
| 20 | **71.1%** | Scientifique des donnees | Data Scientist | Technologie & Informatique | 5% |
| 21 | **70.8%** | Ouvrier d'assemblage | Assembly Line Worker | Manufacturier & Industriel | 97% |
| 22 | **70.8%** | Specialiste SEO/SEM | SEO / SEM Specialist | Marketing & Communication | 50% |
| 23 | **70.6%** | Actuaire | Actuary | Finance & Banque | 21% |
| 24 | **70.4%** | Ingenieur QA / Testeur | QA Engineer | Technologie & Informatique | 57% |
| 25 | **69.0%** | Bibliothecaire | Librarian | Education | 65% |
| 26 | **67.2%** | Repartiteur / Dispatcher | Dispatcher | Transport & Logistique | 78% |
| 27 | **66.8%** | Analyste d'etudes de marche | Market Research Analyst | Marketing & Communication | 61% |
| 28 | **66.7%** | Caissier | Cashier | Commerce & Vente au detail | 97% |
| 29 | **66.5%** | Receptionniste | Receptionist | Service Client & Support | 96% |
| 30 | **66.5%** | Coordinateur chaine d'approvisionnement | Supply Chain Coordinator | Manufacturier & Industriel | 59% |
| 31 | **64.5%** | Support technique (Niveau 1) | Help Desk / Tech Support (Tier 1) | Service Client & Support | 65% |
| 32 | **63.7%** | Analyste en cybersecurite | Cybersecurity Analyst | Technologie & Informatique | 21% |
| 33 | **61.0%** | Operateur de centrale electrique | Power Plant Operator | Energie & Services publics | 85% |
| 34 | **60.0%** | Redacteur publicitaire | Copywriter | Creatif & Medias | 65% |
| 35 | **59.4%** | Gestionnaire de medias sociaux | Social Media Manager | Marketing & Communication | 20% |
| 36 | **58.6%** | Administrateur systemes | Systems Administrator | Technologie & Informatique | 65% |
| 37 | **58.0%** | Ingenieur DevOps / Cloud | DevOps / Cloud Engineer | Technologie & Informatique | 7% |
| 38 | **57.7%** | Camionneur (longue distance) | Truck Driver (Long-haul) | Transport & Logistique | 79% |
| 39 | **57.6%** | Gestionnaire e-commerce | E-commerce Manager | Commerce & Vente au detail | 10% |
| 40 | **57.6%** | Receptionniste d'hotel | Hotel Front Desk Clerk | Hotellerie & Restauration | 94% |
| 41 | **57.6%** | Pharmacien | Pharmacist | Sante & Medical | 1% |
| 42 | **56.7%** | Journaliste | Journalist / Reporter | Creatif & Medias | 11% |
| 43 | **55.9%** | Agent de centre d'appels | Call Center Agent | Service Client & Support | 85% |
| 44 | **55.7%** | Ingenieur logiciel | Software Engineer | Technologie & Informatique | 4% |
| 45 | **55.4%** | Soudeur | Welder | Manufacturier & Industriel | 94% |
| 46 | **55.1%** | Ouvrier agricole | Farm Worker / Laborer | Agriculture | 87% |

### Risque Modere (35-54%)

| Rang | Score | Emploi | Job (EN) | Secteur | Ref. F&O |
|------|-------|--------|----------|---------|----------|
| 47 | **54.0%** | Ingenieur petrolier | Petroleum Engineer | Energie & Services publics | 2% |
| 48 | **54.0%** | Ingenieur civil | Civil Engineer | Construction & Metiers | 2% |
| 49 | **53.9%** | Ingenieur industriel | Industrial Engineer | Manufacturier & Industriel | 2% |
| 50 | **51.8%** | Representant du service a la clientele | Customer Service Representative | Service Client & Support | 55% |
| 51 | **51.5%** | Radiologue | Radiologist | Sante & Medical | 4% |
| 52 | **51.0%** | Urbaniste | City / Town Planner | Gouvernement & Admin. publique | 14% |
| 53 | **50.8%** | Designer graphique | Graphic Designer | Creatif & Medias | 8% |
| 54 | **50.8%** | Chercheur scientifique | Research Scientist | Science & Recherche | 7% |
| 55 | **49.2%** | Agronome / Scientifique agricole | Crop Scientist / Agronomist | Agriculture | 2% |
| 56 | **49.0%** | Monteur video | Video / Film Editor | Creatif & Medias | 18% |
| 57 | **48.0%** | Recruteur | Recruiter / Talent Acquisition | Ressources Humaines | 40% |
| 58 | **47.3%** | Organisateur d'evenements | Event / Meeting Planner | Hotellerie & Restauration | 7% |
| 59 | **47.0%** | Gestionnaire immobilier | Property Manager | Immobilier | 36% |
| 60 | **46.3%** | Ingenieur biomedical | Biomedical Engineer | Science & Recherche | 4% |
| 61 | **46.2%** | Banquier d'investissement | Investment Banker | Finance & Banque | 10% |
| 62 | **44.4%** | Designer UX/UI | UX/UI Designer | Technologie & Informatique | 14% |
| 63 | **44.2%** | Avocat | Lawyer | Juridique | 4% |
| 64 | **43.6%** | Technicien de maintenance | Maintenance Technician | Manufacturier & Industriel | 64% |
| 65 | **43.1%** | Specialiste en relations publiques | Public Relations Specialist | Marketing & Communication | 18% |
| 66 | **43.0%** | Pilote commercial | Commercial Pilot | Transport & Logistique | 18% |
| 67 | **42.7%** | Chef de projet TI | IT Project Manager | Technologie & Informatique | 12% |
| 68 | **42.7%** | Vendeur au detail | Retail Salesperson | Commerce & Vente au detail | 92% |
| 69 | **42.5%** | Directeur de construction | Construction Manager | Construction & Metiers | 8% |
| 70 | **42.5%** | Professeur d'universite | University Professor | Education | 3% |
| 71 | **42.2%** | Serveur | Waiter / Waitress | Hotellerie & Restauration | 94% |
| 72 | **42.1%** | Specialiste en formation | Training / L&D Specialist | Ressources Humaines | 12% |
| 73 | **41.9%** | Agent immobilier | Real Estate Agent / Broker | Immobilier | 86% |
| 74 | **41.6%** | Musicien / Compositeur | Musician / Composer | Creatif & Medias | 7% |
| 75 | **41.3%** | Technicien eolien | Wind Turbine Technician | Energie & Services publics | 10% |
| 76 | **41.0%** | Architecte | Architect | Construction & Metiers | 2% |
| 77 | **40.9%** | Directeur d'usine | Plant / Factory Manager | Manufacturier & Industriel | 5% |
| 78 | **40.8%** | Technicien de service sur le terrain | Field Service Technician | Service Client & Support | 12% |
| 79 | **40.8%** | Controleur aerien | Air Traffic Controller | Transport & Logistique | 1% |
| 80 | **39.5%** | Chef cuisinier | Chef / Head Cook | Hotellerie & Restauration | 10% |
| 81 | **39.0%** | Directeur marketing | Marketing Manager | Marketing & Communication | 1% |
| 82 | **38.5%** | Juge | Judge / Magistrate | Juridique | 1% |
| 83 | **37.4%** | Conseiller financier | Financial Advisor | Finance & Banque | 58% |
| 84 | **37.2%** | Electricien | Electrician | Construction & Metiers | 15% |
| 85 | **36.6%** | Gerant de magasin | Store Manager | Commerce & Vente au detail | 18% |
| 86 | **36.2%** | Chirurgien | Surgeon | Sante & Medical | 0% |

### Risque Bas (< 35%)

| Rang | Score | Emploi | Job (EN) | Secteur | Ref. F&O |
|------|-------|--------|----------|---------|----------|
| 87 | **34.9%** | Medecin generaliste | General Physician | Sante & Medical | 0% |
| 88 | **34.7%** | Directeur d'hotel | Hotel Manager | Hotellerie & Restauration | 7% |
| 89 | **34.6%** | Policier | Police Officer | Gouvernement & Admin. publique | 10% |
| 90 | **33.1%** | Infirmier/Infirmiere | Registered Nurse | Sante & Medical | 1% |
| 91 | **32.2%** | Directeur des ressources humaines | HR Manager | Ressources Humaines | 10% |
| 92 | **31.4%** | Plombier | Plumber | Construction & Metiers | 7% |
| 93 | **31.4%** | Gestionnaire de la reussite client | Customer Success Manager | Service Client & Support | 10% |
| 94 | **30.6%** | Veterinaire | Veterinarian | Agriculture | 0% |
| 95 | **28.7%** | Travailleur social | Social Worker | Gouvernement & Admin. publique | 0% |
| 96 | **28.5%** | Enseignant du primaire | Elementary School Teacher | Education | 0% |
| 97 | **26.8%** | Physiotherapeute | Physical Therapist | Sante & Medical | 2% |
| 98 | **25.4%** | Conseiller scolaire | School Counselor | Education | 0% |
| 99 | **25.3%** | Mediateur / Arbitre | Mediator / Arbitrator | Juridique | 2% |
| 100 | **25.0%** | Conseiller en sante mentale | Mental Health Counselor | Sante & Medical | 0% |
| 101 | **22.2%** | Ambulancier / Paramedic | EMT / Paramedic | Sante & Medical | 5% |
| 102 | **21.7%** | Pompier | Firefighter | Gouvernement & Admin. publique | 2% |
| 103 | **21.6%** | Enseignant en education specialisee | Special Education Teacher | Education | 0% |

---

## Graphiques

### Distribution des scores d'automatisation

![Distribution des scores](output/01_distribution_scores.png)

### Scores moyens par secteur

![Scores par secteur](output/02_scores_par_secteur.png)

### Scores par categorie de tache

![Scores par categorie](output/03_scores_par_categorie_tache.png)

### Top 25 emplois (plus et moins automatisables)

![Top et bottom emplois](output/04_top_bottom_emplois.png)

### Score calcule vs Score de reference (Frey & Osborne)

![Calcule vs reference](output/05_calcule_vs_reference.png)

### Heatmap : composition en taches

![Heatmap](output/06_heatmap_taches_emplois.png)

---

## Installation et utilisation

### Prerequis

- Python 3.9+
- matplotlib (optionnel, pour les graphiques)
- numpy (optionnel, pour la heatmap)

### Installation

```bash
git clone https://github.com/simonpierreboucher02/AI-task-metrics.git
cd AI-task-metrics
pip install matplotlib numpy  # optionnel
```

### Commandes

```bash
# Rapport complet en console
python3 main.py

# Detail d'un emploi specifique
python3 main.py --job LAWYER
python3 main.py --job SOFTWARE_ENGINEER
python3 main.py --job NURSE

# Generer les graphiques PNG
python3 main.py --charts

# Exporter les donnees en CSV
python3 main.py --csv

# Creer un emploi personnalise (interactif)
python3 main.py --custom

# Tout generer (rapport + graphiques + CSV)
python3 main.py --all

# Afficher la taxonomie des taches
python3 main.py --tasks

# Valider l'integrite de la base de donnees
python3 main.py --validate

# Liste de tous les emplois disponibles
python3 main.py --help
```

### Exemple : detail d'un emploi

```
python3 main.py --job LAWYER
```

```
======================================================================
  Avocat (Lawyer)
  Secteur: Juridique
======================================================================

  SCORE D'AUTOMATISATION AI: 44.2%
  |██████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░|
  Niveau de risque: Modere
  Score de reference (F&O): 3.5%

  ------------------------------------------------------------------
  DECOMPOSITION PAR TACHE:
  ------------------------------------------------------------------
  Tache                                    Poids   AI%   Contrib
  ------------------------------------------------------------------
  Analyse juridique                          25%    62%    15.5pp
  Redaction de rapports et documents         15%    80%    12.0pp
  Communication verbale et presentations     15%    25%     3.8pp
  Persuasion, vente et negociation           10%    15%     1.5pp
  Gestion de la relation client              10%    20%     2.0pp
  ...
```

---

## Methodologie

### Formule de calcul

```
Score_emploi = SUM( poids_tache_i * score_AI_tache_i )
```

Ou :
- `poids_tache_i` = proportion du temps de travail consacre a cette tache (somme = 1.0)
- `score_AI_tache_i` = capacite actuelle de l'AI a realiser cette tache (0-100%)

### Attribution des scores AI

Chaque score AI est une synthese croisee de multiples sources :

1. **Donnees quantitatives directes** : Frey & Osborne (probabilite), GPTs are GPTs (alpha/beta/zeta), McKinsey (% automatisation par activite)
2. **Analyse qualitative** : etat de l'art des technologies AI (LLM, vision par ordinateur, robotique, etc.)
3. **Validation croisee** : comparaison entre sources independantes pour chaque tache

### Composition des emplois

Les poids des taches par emploi sont derives de :
- **O\*NET** : importance ratings des Generalized Work Activities par occupation
- **McKinsey** : temps passe par type d'activite par secteur
- **Autor-Levy-Murnane** : cadre theorique routine/non-routine, cognitif/manuel
- **Jugement d'expert** : calibrage final base sur la realite operationnelle

### Differences avec Frey & Osborne

Notre modele differe de F&O (2013) car :

1. **Post-IA generative** : F&O a ete publie avant ChatGPT, DALL-E, Copilot. Les taches cognitives (ecriture, analyse, code) sont beaucoup plus automatisables qu'en 2013
2. **Approche par taches vs emplois** : F&O score des emplois entiers; nous decomposons en taches, ce qui capture mieux la realite (un avocat fait de la recherche [automatisable] ET de la plaidoirie [non-automatisable])
3. **Robotique plus lente** : les taches physiques en environnement variable ont moins progresse que prevu par F&O

---

## Creer un emploi personnalise

Le mode `--custom` permet de definir n'importe quel emploi comme une composition de taches :

```bash
python3 main.py --custom
```

Ou par programmation :

```python
from automation_engine import create_custom_job

score = create_custom_job("Mon Emploi", {
    "SOFTWARE_DEV": 0.30,
    "DATA_ANALYSIS": 0.25,
    "CLIENT_RELATIONS": 0.15,
    "WRITING_REPORTS": 0.10,
    "VERBAL_COMM": 0.10,
    "TEAM_LEADERSHIP": 0.10,
})

print(f"Score: {score.ai_score:.1f}%")
print(f"Risque: {score.risk_level}")
```

### IDs des taches disponibles

<details>
<summary>Cliquez pour voir tous les IDs de taches</summary>

| ID | Tache | AI% |
|----|-------|-----|
| `DATA_ENTRY` | Saisie de donnees et transcription | 94% |
| `DATA_PROCESSING` | Traitement et transformation de donnees | 88% |
| `DATA_ANALYSIS` | Analyse de donnees et reconnaissance de patterns | 78% |
| `STATISTICAL_MODELING` | Modelisation statistique et predictive | 75% |
| `INFO_RETRIEVAL` | Recherche d'information et veille | 85% |
| `WRITING_REPORTS` | Redaction de rapports et documents | 80% |
| `TRANSLATION` | Traduction et interpretation | 76% |
| `VERBAL_COMM` | Communication verbale et presentations | 25% |
| `ACTIVE_LISTENING` | Ecoute active et comprehension contextuelle | 22% |
| `PERSUASION` | Persuasion, vente et negociation | 15% |
| `ROUTINE_DECISIONS` | Decisions routinieres basees sur des regles | 82% |
| `COMPLEX_JUDGMENT` | Jugement complexe et planification strategique | 25% |
| `RISK_ASSESSMENT` | Evaluation et gestion des risques | 68% |
| `CREATIVE_PROBLEM_SOLVING` | Resolution creative de problemes | 35% |
| `COMPLIANCE_EVAL` | Evaluation de conformite reglementaire | 72% |
| `VISUAL_DESIGN` | Design visuel et mise en page | 58% |
| `CONTENT_CREATION` | Creation de contenu et copywriting | 72% |
| `PRODUCT_DESIGN` | Conception de produits et architecture systeme | 32% |
| `ARTISTIC_CREATION` | Creation artistique et musicale | 48% |
| `INNOVATION` | Innovation et ideation | 30% |
| `SOFTWARE_DEV` | Developpement logiciel et programmation | 65% |
| `MATH_QUANTITATIVE` | Analyse mathematique et quantitative | 82% |
| `SCIENTIFIC_RESEARCH` | Recherche scientifique et experimentation | 30% |
| `MEDICAL_DIAGNOSIS` | Diagnostic medical et jugement clinique | 42% |
| `LEGAL_ANALYSIS` | Analyse juridique et recherche de jurisprudence | 62% |
| `PREDICTABLE_PHYSICAL` | Taches physiques previsibles et repetitives | 78% |
| `UNPREDICTABLE_PHYSICAL` | Taches physiques en environnement variable | 22% |
| `FINE_MOTOR` | Motricite fine et travail de precision | 35% |
| `VEHICLE_OPERATION` | Conduite de vehicules et equipement lourd | 55% |
| `MAINTENANCE_REPAIR` | Maintenance et reparation d'equipement | 30% |
| `TEACHING` | Enseignement et formation | 25% |
| `MENTORING` | Mentorat et developpement des personnes | 12% |
| `TEAM_LEADERSHIP` | Leadership d'equipe et gestion de personnel | 12% |
| `CONFLICT_RESOLUTION` | Resolution de conflits et mediation | 8% |
| `CLIENT_RELATIONS` | Gestion de la relation client/parties prenantes | 20% |
| `SCHEDULING` | Planification et gestion d'agenda | 90% |
| `FILING_RECORDS` | Classement, documentation et tenue de dossiers | 92% |
| `BOOKKEEPING` | Comptabilite courante et tenue de livres | 90% |
| `PROJECT_COORDINATION` | Coordination de projet et suivi | 58% |
| `PROCUREMENT` | Approvisionnement et achats | 72% |
| `PROCESS_MONITORING` | Surveillance de processus et supervision | 72% |
| `QUALITY_INSPECTION` | Inspection qualite et tests | 72% |
| `SAFETY_MONITORING` | Surveillance securite et conformite HSE | 52% |
| `CYBERSECURITY` | Surveillance de securite informatique | 60% |
| `PHYSICAL_CARE` | Soins physiques aux personnes | 12% |
| `EMOTIONAL_SUPPORT` | Soutien emotionnel et counseling | 8% |
| `CHILD_ELDER_CARE` | Garde d'enfants et soins aux aines | 10% |
| `EMERGENCY_RESPONSE` | Intervention d'urgence et premiers secours | 8% |
| `FOOD_PREPARATION` | Preparation alimentaire et service | 45% |

</details>

---

## Fichiers CSV disponibles

| Fichier | Description | Lignes |
|---------|-------------|--------|
| [`emplois_scores.csv`](output/emplois_scores.csv) | Score AI et niveau de risque pour chaque emploi | 103 |
| [`taches_taxonomie.csv`](output/taches_taxonomie.csv) | Taxonomie complete des taches avec scores et sources | 49 |
| [`emplois_composition.csv`](output/emplois_composition.csv) | Decomposition detaillee de chaque emploi en taches | ~700 |
| [`secteurs_scores.csv`](output/secteurs_scores.csv) | Scores agreges par secteur | 19 |

---

## License

MIT License - Libre d'utilisation, modification et distribution.

---

*Genere avec des donnees de recherche academique. Les scores representent les capacites technologiques actuelles (2024-2025) et evolueront avec les progres de l'IA.*
