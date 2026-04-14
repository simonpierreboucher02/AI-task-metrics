"""
Taxonomie exhaustive des tâches professionnelles avec scores d'automatisation AI.

Sources:
- McKinsey Global Institute (2017, 2023): 7 types d'activités avec potentiel d'automatisation
- OpenAI/UPenn "GPTs are GPTs" (2023): Exposition LLM par tâche (alpha/beta/zeta)
- World Economic Forum Future of Jobs Report (2023, 2025)
- O*NET (US Dept of Labor): 41 Generalized Work Activities
- Frey & Osborne (Oxford, 2013): Probabilité de computerisation
- Brookings Institution / Felten-Raj-Seamans AIOE (2021)
- OECD Employment Outlook (2023)
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Task:
    """Une tâche professionnelle avec son score d'automatisation AI."""
    id: str
    name: str
    name_en: str
    category: str
    ai_score: float  # 0-100, % d'automatisation AI actuel (2024-2025)
    description: str
    sources: str  # Justification des scores basée sur la recherche


# =============================================================================
# TAXONOMIE COMPLÈTE DES TÂCHES
# Organisée en 10 catégories, 50 tâches
# Scores basés sur synthèse croisée de toutes les sources académiques
# =============================================================================

TASK_CATEGORIES = {
    "DATA": "Traitement & Analyse de Données",
    "COMM": "Communication & Langage",
    "DECISION": "Décision & Stratégie",
    "CREATIVE": "Création & Design",
    "TECH": "Technique & Spécialisé",
    "PHYSICAL": "Physique & Manuel",
    "INTERPERSONAL": "Interpersonnel & Management",
    "ADMIN": "Administratif & Organisation",
    "MONITOR": "Surveillance & Qualité",
    "CARE": "Soins & Services à la Personne",
}

TASKS: Dict[str, Task] = {}


def _register(task: Task):
    TASKS[task.id] = task
    return task


# ---------------------------------------------------------------------------
# CATÉGORIE 1: TRAITEMENT & ANALYSE DE DONNÉES
# McKinsey 2017: Data processing=69%, Data collection=64%
# McKinsey 2023: +34pp pour expertise analytique avec IA générative
# GPTs are GPTs: Très haute exposition (beta >0.7) pour tâches cognitives structurées
# ---------------------------------------------------------------------------

_register(Task(
    id="DATA_ENTRY",
    name="Saisie de données et transcription",
    name_en="Data entry and transcription",
    category="DATA",
    ai_score=94,
    description="Saisie manuelle de données, numérisation de documents, transcription audio/vidéo",
    sources="F&O: Data Entry Keyers 98.5%. McKinsey: processing data 69% (2017). "
            "Medical transcription 98% F&O. OCR+LLM rendent la tâche quasi-automatisable."
))

_register(Task(
    id="DATA_PROCESSING",
    name="Traitement et transformation de données",
    name_en="Data processing and transformation",
    category="DATA",
    ai_score=88,
    description="Nettoyage, formatage, agrégation, ETL, transformation de jeux de données",
    sources="McKinsey: data processing 69% (2017), +20pp avec gen AI (2023). "
            "WEF 2023: Info/data processing projeté 65% d'ici 2027. ETL largement automatisé."
))

_register(Task(
    id="DATA_ANALYSIS",
    name="Analyse de données et reconnaissance de patterns",
    name_en="Data analysis and pattern recognition",
    category="DATA",
    ai_score=78,
    description="Analyse exploratoire, détection d'anomalies, corrélations, insights statistiques",
    sources="McKinsey 2023: applying expertise +34pp avec gen AI (18%→52%). "
            "GPTs are GPTs: Financial Analysts beta ~0.50. GS: 50% task exposure pour analysts."
))

_register(Task(
    id="STATISTICAL_MODELING",
    name="Modélisation statistique et prédictive",
    name_en="Statistical and predictive modeling",
    category="DATA",
    ai_score=75,
    description="Régressions, ML, séries temporelles, modèles prédictifs, scoring",
    sources="GPTs are GPTs: Mathematicians zeta=100%. Statisticians F&O 22%. "
            "AutoML et outils no-code augmentent l'accessibilité mais l'expertise reste nécessaire."
))

_register(Task(
    id="INFO_RETRIEVAL",
    name="Recherche d'information et veille",
    name_en="Information retrieval and research",
    category="DATA",
    ai_score=85,
    description="Recherche documentaire, veille concurrentielle, synthèse de littérature, fact-checking",
    sources="GPTs are GPTs: Survey Researchers beta=84.4%. Legal research ~87%. "
            "RAG et agents de recherche automatisent largement cette tâche."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 2: COMMUNICATION & LANGAGE
# GPTs are GPTs: Writing +0.467 corrélation avec exposition beta
# McKinsey 2023: stakeholder interaction augmente significativement avec gen AI
# ---------------------------------------------------------------------------

_register(Task(
    id="WRITING_REPORTS",
    name="Rédaction de rapports et documents",
    name_en="Report writing and documentation",
    category="COMM",
    ai_score=80,
    description="Rédaction de rapports, memos, documentation technique, correspondance formelle",
    sources="GPTs are GPTs: Writers/Authors beta=82.5%. Technical Writers F&O 89%. "
            "LLMs excellent pour la rédaction structurée. Révision humaine reste nécessaire."
))

_register(Task(
    id="TRANSLATION",
    name="Traduction et interprétation",
    name_en="Translation and interpretation",
    category="COMM",
    ai_score=76,
    description="Traduction écrite entre langues, interprétation simultanée, localisation",
    sources="GPTs are GPTs: Interpreters/Translators alpha=76.5% (plus haut score humain alpha). "
            "F&O: 38%. Traduction écrite très automatisée; interprétation simultanée reste difficile."
))

_register(Task(
    id="VERBAL_COMM",
    name="Communication verbale et présentations",
    name_en="Verbal communication and presentations",
    category="COMM",
    ai_score=25,
    description="Présentations orales, pitchs, exposés, communication en réunion",
    sources="McKinsey: stakeholder interaction 20% (2017). La présence physique, "
            "l'improvisation et la lecture de l'audience restent très humaines."
))

_register(Task(
    id="ACTIVE_LISTENING",
    name="Écoute active et compréhension contextuelle",
    name_en="Active listening and contextual comprehension",
    category="COMM",
    ai_score=22,
    description="Écouter et comprendre les besoins, interpréter le non-verbal, reformuler",
    sources="GPTs are GPTs: Active Listening +0.449 corrélation avec zeta, "
            "mais la compréhension empathique contextuelle reste largement humaine."
))

_register(Task(
    id="PERSUASION",
    name="Persuasion, vente et négociation",
    name_en="Persuasion, sales and negotiation",
    category="COMM",
    ai_score=15,
    description="Convaincre, influencer, négocier des accords, vente consultative",
    sources="McKinsey: stakeholder interaction 20%. F&O: Sales Managers 1.3%. "
            "La confiance interpersonnelle et l'adaptation en temps réel restent critiques."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 3: DÉCISION & STRATÉGIE
# McKinsey 2023: Applying expertise 18%→52% avec gen AI
# GPTs are GPTs: Critical Thinking -0.264 corrélation avec alpha
# ---------------------------------------------------------------------------

_register(Task(
    id="ROUTINE_DECISIONS",
    name="Décisions routinières basées sur des règles",
    name_en="Routine rule-based decisions",
    category="DECISION",
    ai_score=82,
    description="Décisions suivant des procédures établies, approbations standards, triage basique",
    sources="McKinsey: data processing 69% inclut décisions routinières. "
            "F&O: Insurance Underwriters 99%, Loan Officers 98%. Algorithmes de règles très efficaces."
))

_register(Task(
    id="COMPLEX_JUDGMENT",
    name="Jugement complexe et planification stratégique",
    name_en="Complex judgment and strategic planning",
    category="DECISION",
    ai_score=25,
    description="Décisions multi-facteurs avec incertitude, vision long terme, trade-offs stratégiques",
    sources="McKinsey 2017: expertise application 18%. Même en 2023 (+34pp→52%), "
            "les décisions à haute incertitude restent humaines. GPTs: Critical Thinking -0.264."
))

_register(Task(
    id="RISK_ASSESSMENT",
    name="Évaluation et gestion des risques",
    name_en="Risk assessment and management",
    category="DECISION",
    ai_score=68,
    description="Identification des risques, scoring de probabilité, plans de mitigation",
    sources="F&O: Actuaries 21%, Credit Analysts 98%. Les modèles de risque quantitatifs "
            "sont très automatisés; le jugement qualitatif sur risques émergents reste humain."
))

_register(Task(
    id="CREATIVE_PROBLEM_SOLVING",
    name="Résolution créative de problèmes",
    name_en="Creative problem solving",
    category="DECISION",
    ai_score=35,
    description="Trouver des solutions innovantes à des problèmes non-structurés, pensée latérale",
    sources="GPTs are GPTs: Thinking Creatively est une GWA O*NET peu exposée. "
            "Science -0.346 corrélation avec zeta. L'IA assiste mais ne remplace pas l'insight créatif."
))

_register(Task(
    id="COMPLIANCE_EVAL",
    name="Évaluation de conformité réglementaire",
    name_en="Regulatory compliance evaluation",
    category="DECISION",
    ai_score=72,
    description="Vérification de conformité aux normes, lois, standards industriels",
    sources="GPTs are GPTs: E2 exposure pour legal research aggregation. "
            "GS: Compliance Officers 40% task exposure. RegTech automatise le monitoring."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 4: CRÉATION & DESIGN
# GPTs are GPTs: Image capability exposure (E3) ajoute une couche
# Post-2023: Generative AI (DALL-E, Midjourney, Sora) change la donne
# ---------------------------------------------------------------------------

_register(Task(
    id="VISUAL_DESIGN",
    name="Design visuel et mise en page",
    name_en="Visual design and layout",
    category="CREATIVE",
    ai_score=58,
    description="Design graphique, UI/UX, mise en page, branding visuel, infographies",
    sources="F&O: Graphic Designers 8.2% (2013, pré-gen AI). GS: 40% task exposure. "
            "Midjourney/DALL-E transforment le domaine. Direction artistique reste humaine."
))

_register(Task(
    id="CONTENT_CREATION",
    name="Création de contenu et copywriting",
    name_en="Content creation and copywriting",
    category="CREATIVE",
    ai_score=72,
    description="Rédaction marketing, articles de blog, scripts, contenu social media",
    sources="GPTs are GPTs: Creative Writers alpha=68.8%. F&O: Copywriters 60-70%. "
            "GS: high exposure. LLMs produisent du contenu de qualité; voix unique reste humaine."
))

_register(Task(
    id="PRODUCT_DESIGN",
    name="Conception de produits et architecture système",
    name_en="Product design and system architecture",
    category="CREATIVE",
    ai_score=32,
    description="Design de produits, architecture logicielle/système, conception fonctionnelle",
    sources="F&O: Industrial Engineers 2.1%, Architects 1.8%. L'IA assiste la génération "
            "d'options mais la vision systémique et les trade-offs restent humains."
))

_register(Task(
    id="ARTISTIC_CREATION",
    name="Création artistique et musicale",
    name_en="Artistic and musical creation",
    category="CREATIVE",
    ai_score=48,
    description="Composition musicale, arts visuels, animation, production audiovisuelle",
    sources="F&O: Musicians 7.4%, Actors 37%. Gen AI (Suno, Udio, Sora) progresse rapidement. "
            "La création authentique et l'expression personnelle restent distinctives."
))

_register(Task(
    id="INNOVATION",
    name="Innovation et idéation",
    name_en="Innovation and ideation",
    category="CREATIVE",
    ai_score=30,
    description="Brainstorming, R&D exploratoire, développement de nouveaux concepts",
    sources="McKinsey 2023: R&D est l'une des 4 fonctions où gen AI a le plus de valeur, "
            "mais comme augmentation. GPTs: Science -0.346. L'IA augmente la créativité, ne la remplace pas."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 5: TECHNIQUE & SPÉCIALISÉ
# GPTs are GPTs: Programming +0.637 corrélation avec alpha (la plus haute)
# McKinsey 2023: Software engineering parmi les 4 top fonctions impactées
# ---------------------------------------------------------------------------

_register(Task(
    id="SOFTWARE_DEV",
    name="Développement logiciel et programmation",
    name_en="Software development and programming",
    category="TECH",
    ai_score=65,
    description="Écriture de code, debugging, tests unitaires, revue de code, DevOps",
    sources="GPTs are GPTs: Programming +0.637 (plus haute corrélation alpha). "
            "F&O: Software Devs 4.2%, Computer Programmers 48%. GS: 30-50% task exposure. "
            "McKinsey 2023: software engineering top 4 fonction. Copilot augmente productivité 30-55%."
))

_register(Task(
    id="MATH_QUANTITATIVE",
    name="Analyse mathématique et quantitative",
    name_en="Mathematical and quantitative analysis",
    category="TECH",
    ai_score=82,
    description="Calculs complexes, optimisation, analyse financière quantitative, actuariat",
    sources="GPTs are GPTs: Mathematicians zeta=100%. Tax Preparers zeta=100%. "
            "Financial Quant Analysts zeta=100%. Les calculs structurés sont très automatisés."
))

_register(Task(
    id="SCIENTIFIC_RESEARCH",
    name="Recherche scientifique et expérimentation",
    name_en="Scientific research and experimentation",
    category="TECH",
    ai_score=30,
    description="Conception d'expériences, travail de laboratoire, interprétation de résultats",
    sources="F&O: Research Scientists 5-10%. GPTs: Science -0.346. "
            "L'IA accélère certaines phases (revue littérature, analyse) mais l'expérimentation reste physique."
))

_register(Task(
    id="MEDICAL_DIAGNOSIS",
    name="Diagnostic médical et jugement clinique",
    name_en="Medical diagnosis and clinical judgment",
    category="TECH",
    ai_score=42,
    description="Diagnostic de maladies, interprétation d'imagerie, plans de traitement",
    sources="F&O: Physicians 0.4%. McKinsey: applying expertise 18%→52%. "
            "AI radiology progresse mais la responsabilité clinique reste humaine. FDA approvals limités."
))

_register(Task(
    id="LEGAL_ANALYSIS",
    name="Analyse juridique et recherche de jurisprudence",
    name_en="Legal analysis and case research",
    category="TECH",
    ai_score=62,
    description="Recherche de cas, analyse de contrats, due diligence, rédaction juridique",
    sources="F&O: Paralegals 94%, Lawyers 3.5%. GS: Lawyers 44% task exposure. "
            "La recherche et révision de documents très automatisée; plaidoirie et conseil restent humains."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 6: PHYSIQUE & MANUEL
# McKinsey 2017: Predictable physical 81%, Unpredictable 25%
# McKinsey 2023: Très peu de changement avec gen AI (+0.5-1pp seulement)
# ---------------------------------------------------------------------------

_register(Task(
    id="PREDICTABLE_PHYSICAL",
    name="Tâches physiques prévisibles et répétitives",
    name_en="Predictable and repetitive physical tasks",
    category="PHYSICAL",
    ai_score=78,
    description="Assemblage en chaîne, emballage, tri, opérations d'usine standardisées",
    sources="McKinsey 2017: 81% automation potential. F&O: Assembly 97%, Packaging 98%. "
            "Robotique industrielle bien établie. McKinsey 2023: 72.5%→73% (quasi-inchangé avec gen AI)."
))

_register(Task(
    id="UNPREDICTABLE_PHYSICAL",
    name="Tâches physiques en environnement variable",
    name_en="Physical tasks in variable environments",
    category="PHYSICAL",
    ai_score=22,
    description="Travail sur chantier, réparations sur site, intervention d'urgence, environnements non-structurés",
    sources="McKinsey 2017: 25% automation potential. McKinsey 2023: 45%→46% (quasi-inchangé). "
            "F&O: Plumbers 7.3%, Electricians 15%, Firefighters 1.7%. Environnements variables résistent."
))

_register(Task(
    id="FINE_MOTOR",
    name="Motricité fine et travail de précision",
    name_en="Fine motor skills and precision work",
    category="PHYSICAL",
    ai_score=35,
    description="Chirurgie, travail dentaire, soudure de précision, réparation d'électronique",
    sources="F&O: Surgeons 0.4%, Dentists 0.4%. Robotique chirurgicale assistée mais contrôlée "
            "par humain. Felten: Physical dexterity = least exposed ability."
))

_register(Task(
    id="VEHICLE_OPERATION",
    name="Conduite de véhicules et opération d'équipement lourd",
    name_en="Vehicle operation and heavy equipment",
    category="PHYSICAL",
    ai_score=55,
    description="Conduite de camions, opération de grue, pilotage, conduite de bus",
    sources="F&O: Truck Drivers 79%, Taxi 89%, Bus 89%. Véhicules autonomes en développement "
            "mais régulation lente. Waymo opérationnel mais limité géographiquement."
))

_register(Task(
    id="MAINTENANCE_REPAIR",
    name="Maintenance et réparation d'équipement",
    name_en="Equipment maintenance and repair",
    category="PHYSICAL",
    ai_score=30,
    description="Diagnostic de pannes, réparation mécanique/électronique, maintenance préventive",
    sources="F&O: Maintenance Techs 64%. McKinsey: ~40%. Maintenance prédictive (IoT) avance "
            "mais la réparation physique reste manuelle. O*NET GWAs 22-23."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 7: INTERPERSONNEL & MANAGEMENT
# McKinsey 2017: Managing people 9% (le plus bas)
# McKinsey 2023: Managing people monte à 49% (le plus grand bond relatif)
# ---------------------------------------------------------------------------

_register(Task(
    id="TEACHING",
    name="Enseignement et formation",
    name_en="Teaching and training",
    category="INTERPERSONAL",
    ai_score=25,
    description="Instruction en classe, formation professionnelle, tutorat, facilitation d'apprentissage",
    sources="F&O: Elementary Teachers 0.4%, Secondary 0.8%, University 3.2%. "
            "AI tutoring (Khan Academy) progresse mais la présence humaine reste essentielle pour l'éducation."
))

_register(Task(
    id="MENTORING",
    name="Mentorat et développement des personnes",
    name_en="Mentoring and people development",
    category="INTERPERSONAL",
    ai_score=12,
    description="Coaching individuel, développement de carrière, feedback personnalisé, sponsorship",
    sources="McKinsey 2017: managing/developing people 9%. La relation de confiance, "
            "l'expérience vécue et le jugement contextuel sont profondément humains."
))

_register(Task(
    id="TEAM_LEADERSHIP",
    name="Leadership d'équipe et gestion de personnel",
    name_en="Team leadership and people management",
    category="INTERPERSONAL",
    ai_score=12,
    description="Direction d'équipe, motivation, évaluations de performance, gestion de conflits internes",
    sources="McKinsey 2017: 9%. F&O: HR Managers 10%, Plant Managers 3-7%. "
            "Le leadership authentique et la gestion humaine restent très résistants à l'automatisation."
))

_register(Task(
    id="CONFLICT_RESOLUTION",
    name="Résolution de conflits et médiation",
    name_en="Conflict resolution and mediation",
    category="INTERPERSONAL",
    ai_score=8,
    description="Médiation entre parties, gestion de crises interpersonnelles, arbitrage",
    sources="F&O: Mediators 2%. La lecture des émotions, la diplomatie et la confiance "
            "sont des compétences profondément humaines."
))

_register(Task(
    id="CLIENT_RELATIONS",
    name="Gestion de la relation client/parties prenantes",
    name_en="Client and stakeholder relationship management",
    category="INTERPERSONAL",
    ai_score=20,
    description="Gestion de comptes, relation client à long terme, networking professionnel",
    sources="McKinsey: stakeholder interaction 20%. F&O: Client Relationship Managers 8%. "
            "La confiance et la relation personnelle restent des avantages humains clés."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 8: ADMINISTRATIF & ORGANISATION
# McKinsey: data processing (qui inclut admin) 69%
# GPTs: Administrative assistants, secretaries très exposés
# ---------------------------------------------------------------------------

_register(Task(
    id="SCHEDULING",
    name="Planification et gestion d'agenda",
    name_en="Scheduling and calendar management",
    category="ADMIN",
    ai_score=90,
    description="Prise de rendez-vous, coordination de calendriers, planification de réunions",
    sources="F&O: Receptionists 96%, Administrative Assistants >90%. "
            "Calendly, AI scheduling assistants, auto-booking largement déployés."
))

_register(Task(
    id="FILING_RECORDS",
    name="Classement, documentation et tenue de dossiers",
    name_en="Filing, documentation and record keeping",
    category="ADMIN",
    ai_score=92,
    description="Archivage, classement de documents, gestion de dossiers, mise à jour de bases de données",
    sources="F&O: Filing Clerks 97%, Records Clerks >90%. McKinsey: data processing 69%. "
            "GED et systèmes automatisés de classification rendent cette tâche quasi-obsolète."
))

_register(Task(
    id="BOOKKEEPING",
    name="Comptabilité courante et tenue de livres",
    name_en="Bookkeeping and routine accounting",
    category="ADMIN",
    ai_score=90,
    description="Saisie comptable, rapprochement bancaire, facturation, paie",
    sources="F&O: Accountants 94%, Bookkeepers 98%, Payroll Clerks 97%. "
            "QuickBooks, Xero, automatisation comptable très avancée."
))

_register(Task(
    id="PROJECT_COORDINATION",
    name="Coordination de projet et suivi",
    name_en="Project coordination and tracking",
    category="ADMIN",
    ai_score=58,
    description="Suivi d'avancement, coordination entre équipes, gestion de timeline, reporting",
    sources="F&O: IT Project Managers 12%. Les outils de gestion de projet (Jira, Asana) "
            "automatisent le tracking; la coordination humaine reste nécessaire."
))

_register(Task(
    id="PROCUREMENT",
    name="Approvisionnement et achats",
    name_en="Procurement and purchasing",
    category="ADMIN",
    ai_score=72,
    description="Gestion des fournisseurs, commandes, comparaison d'offres, gestion des stocks",
    sources="F&O: Procurement Specialists 77%. Plateformes d'e-procurement automatisent "
            "le sourcing et la comparaison. Relations fournisseurs stratégiques restent humaines."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 9: SURVEILLANCE & QUALITÉ
# McKinsey: monitoring est un sous-ensemble de data collection (64%)
# O*NET GWAs: Monitoring Processes, Inspecting Equipment
# ---------------------------------------------------------------------------

_register(Task(
    id="PROCESS_MONITORING",
    name="Surveillance de processus et supervision",
    name_en="Process monitoring and supervision",
    category="MONITOR",
    ai_score=72,
    description="Monitoring de systèmes, surveillance de production, alertes et dashboards",
    sources="McKinsey: data collection 64%. IoT, SCADA, monitoring automatisé très avancé. "
            "L'intervention sur anomalies complexes reste humaine."
))

_register(Task(
    id="QUALITY_INSPECTION",
    name="Inspection qualité et tests",
    name_en="Quality inspection and testing",
    category="MONITOR",
    ai_score=72,
    description="Contrôle qualité, tests de conformité, inspection visuelle, audits de processus",
    sources="F&O: QC Inspectors 81%. McKinsey: ~70%. Computer vision pour inspection visuelle. "
            "Contexte physique complexe réduit l'automatisation effective."
))

_register(Task(
    id="SAFETY_MONITORING",
    name="Surveillance sécurité et conformité HSE",
    name_en="Safety monitoring and HSE compliance",
    category="MONITOR",
    ai_score=52,
    description="Inspections de sécurité, conformité HSE, évaluation des risques sur site",
    sources="F&O: Safety Inspectors 15%, Building Inspectors 29%. Capteurs IoT et drones "
            "aident mais l'évaluation physique sur site et le jugement contextuel restent nécessaires."
))

_register(Task(
    id="CYBERSECURITY",
    name="Surveillance de sécurité informatique",
    name_en="Cybersecurity monitoring",
    category="MONITOR",
    ai_score=60,
    description="Détection d'intrusions, analyse de menaces, réponse aux incidents, audit de sécurité",
    sources="F&O: Info Security Analysts 21%. SIEM et AI threat detection automatisent la détection; "
            "la réponse stratégique aux incidents reste humaine. WEF: growing demand."
))

# ---------------------------------------------------------------------------
# CATÉGORIE 10: SOINS & SERVICES À LA PERSONNE
# F&O et toutes sources: Les soins physiques et émotionnels sont les moins automatisables
# Brookings: Healthcare support, personal care = least exposed
# ---------------------------------------------------------------------------

_register(Task(
    id="PHYSICAL_CARE",
    name="Soins physiques aux personnes",
    name_en="Physical care of people",
    category="CARE",
    ai_score=12,
    description="Soins infirmiers, aide à la mobilité, hygiène, alimentation des patients/résidents",
    sources="F&O: Registered Nurses 0.9%, Home Health Aides 39%. PwC: very low. "
            "Le contact humain physique et l'empathie sont essentiels et résistent à l'automatisation."
))

_register(Task(
    id="EMOTIONAL_SUPPORT",
    name="Soutien émotionnel et counseling",
    name_en="Emotional support and counseling",
    category="CARE",
    ai_score=8,
    description="Psychothérapie, soutien en deuil, counseling de crise, accompagnement émotionnel",
    sources="F&O: Mental Health Counselors 0.3%, Social Workers 0.3%. "
            "La connexion humaine authentique et l'empathie profonde sont irremplaçables."
))

_register(Task(
    id="CHILD_ELDER_CARE",
    name="Garde d'enfants et soins aux aînés",
    name_en="Childcare and elder care",
    category="CARE",
    ai_score=10,
    description="Éducation préscolaire, garde d'enfants, soins gériatriques, accompagnement quotidien",
    sources="F&O: Preschool Teachers 0.7%, Special Ed 0.2%. "
            "Le développement de l'enfant et l'accompagnement des aînés nécessitent une présence humaine."
))

_register(Task(
    id="EMERGENCY_RESPONSE",
    name="Intervention d'urgence et premiers secours",
    name_en="Emergency response and first aid",
    category="CARE",
    ai_score=8,
    description="Réponse aux urgences médicales, incendies, catastrophes, sauvetage",
    sources="F&O: Firefighters 1.7%, EMTs 5%, Police 9.8%. "
            "Environnements imprévisibles, décisions sous pression extrême, actions physiques critiques."
))

_register(Task(
    id="FOOD_PREPARATION",
    name="Préparation alimentaire et service",
    name_en="Food preparation and service",
    category="CARE",
    ai_score=45,
    description="Cuisine, préparation de repas, service en restauration, bartending",
    sources="F&O: Fast Food Cooks 81%, Chefs 10%, Bartenders 77%. "
            "Fast food automatisable (Flippy); cuisine créative et service personnalisé restent humains."
))


# ---------------------------------------------------------------------------
# FONCTIONS UTILITAIRES
# ---------------------------------------------------------------------------

def get_tasks_by_category(category: str) -> List[Task]:
    """Retourne toutes les tâches d'une catégorie donnée."""
    return [t for t in TASKS.values() if t.category == category]


def get_all_tasks() -> List[Task]:
    """Retourne toutes les tâches."""
    return list(TASKS.values())


def get_task(task_id: str) -> Task:
    """Retourne une tâche par son ID."""
    return TASKS[task_id]


def get_category_avg_score(category: str) -> float:
    """Score moyen d'automatisation AI pour une catégorie."""
    tasks = get_tasks_by_category(category)
    if not tasks:
        return 0.0
    return sum(t.ai_score for t in tasks) / len(tasks)


def print_taxonomy_summary():
    """Affiche un résumé de la taxonomie complète."""
    print("=" * 90)
    print("TAXONOMIE DES TÂCHES PROFESSIONNELLES — SCORES D'AUTOMATISATION AI")
    print("=" * 90)
    for cat_id, cat_name in TASK_CATEGORIES.items():
        tasks = get_tasks_by_category(cat_id)
        avg = get_category_avg_score(cat_id)
        print(f"\n{'─' * 90}")
        print(f"  {cat_name.upper()} (moyenne: {avg:.0f}%)")
        print(f"{'─' * 90}")
        for t in tasks:
            bar = "█" * int(t.ai_score / 2) + "░" * (50 - int(t.ai_score / 2))
            print(f"  {t.ai_score:5.0f}% |{bar}| {t.name}")
    print(f"\n{'=' * 90}")
    total_avg = sum(t.ai_score for t in TASKS.values()) / len(TASKS)
    print(f"  SCORE MOYEN GLOBAL: {total_avg:.1f}%  ({len(TASKS)} tâches, "
          f"{len(TASK_CATEGORIES)} catégories)")
    print("=" * 90)


if __name__ == "__main__":
    print_taxonomy_summary()
