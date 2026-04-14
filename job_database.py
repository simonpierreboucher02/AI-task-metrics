"""
Base de données des emplois avec leur composition en tâches.

Chaque emploi est défini par:
- Un secteur d'industrie
- Une liste de tâches pondérées (les poids sommant à 1.0)
- Un score de référence externe (Frey & Osborne, Goldman Sachs, etc.)

Les compositions sont basées sur:
- O*NET task data et Generalized Work Activities
- McKinsey time-spent analysis par activité
- Cadre Autor-Levy-Murnane (routine/non-routine, cognitif/manuel)
- GPTs are GPTs exposure analysis
- Données sectorielles de Frey & Osborne, Goldman Sachs, PwC, WEF
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Job:
    """Un emploi défini par sa composition en tâches."""
    id: str
    name: str
    name_en: str
    sector: str
    task_weights: Dict[str, float]  # task_id -> proportion (somme = 1.0)
    reference_score: Optional[float] = None  # Score F&O ou autre source externe
    reference_source: str = ""


SECTORS = {
    "TECH": "Technologie & Informatique",
    "HEALTH": "Santé & Médical",
    "FINANCE": "Finance & Banque",
    "LEGAL": "Juridique",
    "EDUCATION": "Éducation",
    "MANUFACTURING": "Manufacturier & Industriel",
    "RETAIL": "Commerce & Vente au détail",
    "TRANSPORT": "Transport & Logistique",
    "CONSTRUCTION": "Construction & Métiers",
    "AGRICULTURE": "Agriculture",
    "GOVERNMENT": "Gouvernement & Administration publique",
    "CREATIVE": "Créatif & Médias",
    "HOSPITALITY": "Hôtellerie & Restauration",
    "REALESTATE": "Immobilier",
    "ENERGY": "Énergie & Services publics",
    "SCIENCE": "Science & Recherche",
    "HR": "Ressources Humaines",
    "MARKETING": "Marketing & Communication",
    "CUSTOMER": "Service Client & Support",
}

JOBS: dict[str, Job] = {}


def _reg(job: Job):
    JOBS[job.id] = job
    return job


# =============================================================================
# SECTEUR 1: TECHNOLOGIE & INFORMATIQUE
# =============================================================================

_reg(Job(
    id="SOFTWARE_ENGINEER",
    name="Ingénieur logiciel",
    name_en="Software Engineer",
    sector="TECH",
    task_weights={
        "SOFTWARE_DEV": 0.40,
        "CREATIVE_PROBLEM_SOLVING": 0.15,
        "PRODUCT_DESIGN": 0.10,
        "WRITING_REPORTS": 0.08,
        "DATA_ANALYSIS": 0.07,
        "VERBAL_COMM": 0.05,
        "PROJECT_COORDINATION": 0.05,
        "INFO_RETRIEVAL": 0.05,
        "CLIENT_RELATIONS": 0.05,
    },
    reference_score=4.2,
    reference_source="F&O"
))

_reg(Job(
    id="DATA_SCIENTIST",
    name="Scientifique des données",
    name_en="Data Scientist",
    sector="TECH",
    task_weights={
        "STATISTICAL_MODELING": 0.25,
        "DATA_ANALYSIS": 0.25,
        "SOFTWARE_DEV": 0.15,
        "DATA_PROCESSING": 0.10,
        "WRITING_REPORTS": 0.08,
        "CREATIVE_PROBLEM_SOLVING": 0.07,
        "VERBAL_COMM": 0.05,
        "INFO_RETRIEVAL": 0.05,
    },
    reference_score=5.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="DATA_ENTRY_CLERK",
    name="Commis à la saisie de données",
    name_en="Data Entry Clerk",
    sector="TECH",
    task_weights={
        "DATA_ENTRY": 0.70,
        "DATA_PROCESSING": 0.15,
        "FILING_RECORDS": 0.10,
        "QUALITY_INSPECTION": 0.05,
    },
    reference_score=98.5,
    reference_source="F&O"
))

_reg(Job(
    id="SYSADMIN",
    name="Administrateur systèmes",
    name_en="Systems Administrator",
    sector="TECH",
    task_weights={
        "PROCESS_MONITORING": 0.25,
        "CYBERSECURITY": 0.15,
        "MAINTENANCE_REPAIR": 0.15,
        "SOFTWARE_DEV": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.10,
        "FILING_RECORDS": 0.08,
        "WRITING_REPORTS": 0.07,
        "PROJECT_COORDINATION": 0.05,
        "VERBAL_COMM": 0.05,
    },
    reference_score=65.0,
    reference_source="F&O"
))

_reg(Job(
    id="IT_PROJECT_MANAGER",
    name="Chef de projet TI",
    name_en="IT Project Manager",
    sector="TECH",
    task_weights={
        "PROJECT_COORDINATION": 0.25,
        "TEAM_LEADERSHIP": 0.15,
        "VERBAL_COMM": 0.12,
        "CLIENT_RELATIONS": 0.12,
        "WRITING_REPORTS": 0.10,
        "SCHEDULING": 0.08,
        "COMPLEX_JUDGMENT": 0.08,
        "CONFLICT_RESOLUTION": 0.05,
        "RISK_ASSESSMENT": 0.05,
    },
    reference_score=12.0,
    reference_source="F&O"
))

_reg(Job(
    id="QA_ENGINEER",
    name="Ingénieur QA / Testeur",
    name_en="QA Engineer",
    sector="TECH",
    task_weights={
        "SOFTWARE_DEV": 0.25,
        "QUALITY_INSPECTION": 0.25,
        "DATA_ANALYSIS": 0.15,
        "WRITING_REPORTS": 0.10,
        "PROCESS_MONITORING": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "FILING_RECORDS": 0.07,
    },
    reference_score=57.0,
    reference_source="F&O"
))

_reg(Job(
    id="CYBERSECURITY_ANALYST",
    name="Analyste en cybersécurité",
    name_en="Cybersecurity Analyst",
    sector="TECH",
    task_weights={
        "CYBERSECURITY": 0.30,
        "PROCESS_MONITORING": 0.15,
        "DATA_ANALYSIS": 0.15,
        "CREATIVE_PROBLEM_SOLVING": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "WRITING_REPORTS": 0.08,
        "RISK_ASSESSMENT": 0.07,
        "VERBAL_COMM": 0.07,
    },
    reference_score=21.0,
    reference_source="F&O"
))

_reg(Job(
    id="TECHNICAL_WRITER",
    name="Rédacteur technique",
    name_en="Technical Writer",
    sector="TECH",
    task_weights={
        "WRITING_REPORTS": 0.40,
        "INFO_RETRIEVAL": 0.20,
        "CONTENT_CREATION": 0.15,
        "VISUAL_DESIGN": 0.08,
        "ACTIVE_LISTENING": 0.07,
        "VERBAL_COMM": 0.05,
        "FILING_RECORDS": 0.05,
    },
    reference_score=89.0,
    reference_source="F&O"
))

_reg(Job(
    id="UX_DESIGNER",
    name="Designer UX/UI",
    name_en="UX/UI Designer",
    sector="TECH",
    task_weights={
        "VISUAL_DESIGN": 0.30,
        "PRODUCT_DESIGN": 0.20,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "ACTIVE_LISTENING": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "VERBAL_COMM": 0.08,
        "CLIENT_RELATIONS": 0.07,
        "WRITING_REPORTS": 0.05,
    },
    reference_score=14.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="DEVOPS_ENGINEER",
    name="Ingénieur DevOps / Cloud",
    name_en="DevOps / Cloud Engineer",
    sector="TECH",
    task_weights={
        "SOFTWARE_DEV": 0.30,
        "PROCESS_MONITORING": 0.20,
        "CYBERSECURITY": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.10,
        "MAINTENANCE_REPAIR": 0.08,
        "PROJECT_COORDINATION": 0.07,
        "WRITING_REPORTS": 0.08,
        "VERBAL_COMM": 0.07,
    },
    reference_score=7.0,
    reference_source="F&O (est.)"
))

# =============================================================================
# SECTEUR 2: SANTÉ & MÉDICAL
# =============================================================================

_reg(Job(
    id="PHYSICIAN",
    name="Médecin généraliste",
    name_en="General Physician",
    sector="HEALTH",
    task_weights={
        "MEDICAL_DIAGNOSIS": 0.30,
        "PHYSICAL_CARE": 0.15,
        "ACTIVE_LISTENING": 0.12,
        "COMPLEX_JUDGMENT": 0.10,
        "WRITING_REPORTS": 0.08,
        "VERBAL_COMM": 0.08,
        "INFO_RETRIEVAL": 0.07,
        "EMOTIONAL_SUPPORT": 0.05,
        "MENTORING": 0.05,
    },
    reference_score=0.4,
    reference_source="F&O"
))

_reg(Job(
    id="NURSE",
    name="Infirmier/Infirmière",
    name_en="Registered Nurse",
    sector="HEALTH",
    task_weights={
        "PHYSICAL_CARE": 0.30,
        "PROCESS_MONITORING": 0.15,
        "EMOTIONAL_SUPPORT": 0.12,
        "FILING_RECORDS": 0.10,
        "MEDICAL_DIAGNOSIS": 0.08,
        "VERBAL_COMM": 0.08,
        "ACTIVE_LISTENING": 0.07,
        "EMERGENCY_RESPONSE": 0.05,
        "TEACHING": 0.05,
    },
    reference_score=0.9,
    reference_source="F&O"
))

_reg(Job(
    id="SURGEON",
    name="Chirurgien",
    name_en="Surgeon",
    sector="HEALTH",
    task_weights={
        "FINE_MOTOR": 0.30,
        "MEDICAL_DIAGNOSIS": 0.20,
        "COMPLEX_JUDGMENT": 0.15,
        "VERBAL_COMM": 0.08,
        "TEAM_LEADERSHIP": 0.07,
        "WRITING_REPORTS": 0.07,
        "INFO_RETRIEVAL": 0.05,
        "MENTORING": 0.05,
        "EMERGENCY_RESPONSE": 0.03,
    },
    reference_score=0.4,
    reference_source="F&O"
))

_reg(Job(
    id="PHARMACIST",
    name="Pharmacien",
    name_en="Pharmacist",
    sector="HEALTH",
    task_weights={
        "MEDICAL_DIAGNOSIS": 0.20,
        "COMPLIANCE_EVAL": 0.15,
        "VERBAL_COMM": 0.12,
        "DATA_PROCESSING": 0.12,
        "ACTIVE_LISTENING": 0.10,
        "QUALITY_INSPECTION": 0.10,
        "FILING_RECORDS": 0.08,
        "INFO_RETRIEVAL": 0.08,
        "TEACHING": 0.05,
    },
    reference_score=1.2,
    reference_source="F&O"
))

_reg(Job(
    id="MEDICAL_TRANSCRIPTIONIST",
    name="Transcripteur médical",
    name_en="Medical Transcriptionist",
    sector="HEALTH",
    task_weights={
        "DATA_ENTRY": 0.60,
        "ACTIVE_LISTENING": 0.15,
        "FILING_RECORDS": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "QUALITY_INSPECTION": 0.07,
    },
    reference_score=98.0,
    reference_source="F&O"
))

_reg(Job(
    id="RADIOLOGIST",
    name="Radiologue",
    name_en="Radiologist",
    sector="HEALTH",
    task_weights={
        "MEDICAL_DIAGNOSIS": 0.40,
        "DATA_ANALYSIS": 0.20,
        "COMPLEX_JUDGMENT": 0.10,
        "WRITING_REPORTS": 0.10,
        "VERBAL_COMM": 0.08,
        "INFO_RETRIEVAL": 0.07,
        "MENTORING": 0.05,
    },
    reference_score=4.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="PHYSICAL_THERAPIST",
    name="Physiothérapeute",
    name_en="Physical Therapist",
    sector="HEALTH",
    task_weights={
        "PHYSICAL_CARE": 0.30,
        "MEDICAL_DIAGNOSIS": 0.15,
        "TEACHING": 0.12,
        "ACTIVE_LISTENING": 0.10,
        "EMOTIONAL_SUPPORT": 0.10,
        "WRITING_REPORTS": 0.08,
        "FINE_MOTOR": 0.08,
        "VERBAL_COMM": 0.07,
    },
    reference_score=2.1,
    reference_source="F&O"
))

_reg(Job(
    id="MENTAL_HEALTH_COUNSELOR",
    name="Conseiller en santé mentale",
    name_en="Mental Health Counselor",
    sector="HEALTH",
    task_weights={
        "EMOTIONAL_SUPPORT": 0.35,
        "ACTIVE_LISTENING": 0.20,
        "COMPLEX_JUDGMENT": 0.10,
        "VERBAL_COMM": 0.10,
        "WRITING_REPORTS": 0.08,
        "TEACHING": 0.07,
        "INFO_RETRIEVAL": 0.05,
        "CONFLICT_RESOLUTION": 0.05,
    },
    reference_score=0.3,
    reference_source="F&O"
))

_reg(Job(
    id="MEDICAL_CODER",
    name="Codeur médical",
    name_en="Medical Coder/Biller",
    sector="HEALTH",
    task_weights={
        "DATA_PROCESSING": 0.30,
        "COMPLIANCE_EVAL": 0.20,
        "DATA_ENTRY": 0.20,
        "FILING_RECORDS": 0.15,
        "INFO_RETRIEVAL": 0.10,
        "QUALITY_INSPECTION": 0.05,
    },
    reference_score=84.0,
    reference_source="F&O"
))

_reg(Job(
    id="EMT_PARAMEDIC",
    name="Ambulancier / Paramédic",
    name_en="EMT / Paramedic",
    sector="HEALTH",
    task_weights={
        "EMERGENCY_RESPONSE": 0.30,
        "PHYSICAL_CARE": 0.25,
        "MEDICAL_DIAGNOSIS": 0.15,
        "UNPREDICTABLE_PHYSICAL": 0.10,
        "VERBAL_COMM": 0.08,
        "COMPLEX_JUDGMENT": 0.07,
        "FILING_RECORDS": 0.05,
    },
    reference_score=5.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 3: FINANCE & BANQUE
# =============================================================================

_reg(Job(
    id="BANK_TELLER",
    name="Caissier de banque",
    name_en="Bank Teller",
    sector="FINANCE",
    task_weights={
        "DATA_PROCESSING": 0.25,
        "ROUTINE_DECISIONS": 0.20,
        "DATA_ENTRY": 0.20,
        "VERBAL_COMM": 0.15,
        "COMPLIANCE_EVAL": 0.10,
        "FILING_RECORDS": 0.10,
    },
    reference_score=98.0,
    reference_source="F&O"
))

_reg(Job(
    id="FINANCIAL_ANALYST",
    name="Analyste financier",
    name_en="Financial Analyst",
    sector="FINANCE",
    task_weights={
        "DATA_ANALYSIS": 0.25,
        "STATISTICAL_MODELING": 0.15,
        "WRITING_REPORTS": 0.15,
        "INFO_RETRIEVAL": 0.12,
        "MATH_QUANTITATIVE": 0.10,
        "VERBAL_COMM": 0.08,
        "COMPLEX_JUDGMENT": 0.08,
        "DATA_PROCESSING": 0.07,
    },
    reference_score=23.0,
    reference_source="F&O"
))

_reg(Job(
    id="ACCOUNTANT",
    name="Comptable",
    name_en="Accountant / Auditor",
    sector="FINANCE",
    task_weights={
        "BOOKKEEPING": 0.25,
        "COMPLIANCE_EVAL": 0.15,
        "DATA_PROCESSING": 0.15,
        "DATA_ANALYSIS": 0.10,
        "WRITING_REPORTS": 0.10,
        "MATH_QUANTITATIVE": 0.08,
        "FILING_RECORDS": 0.07,
        "RISK_ASSESSMENT": 0.05,
        "CLIENT_RELATIONS": 0.05,
    },
    reference_score=94.0,
    reference_source="F&O"
))

_reg(Job(
    id="INSURANCE_UNDERWRITER",
    name="Souscripteur d'assurance",
    name_en="Insurance Underwriter",
    sector="FINANCE",
    task_weights={
        "RISK_ASSESSMENT": 0.30,
        "DATA_ANALYSIS": 0.20,
        "ROUTINE_DECISIONS": 0.15,
        "COMPLIANCE_EVAL": 0.10,
        "WRITING_REPORTS": 0.08,
        "DATA_PROCESSING": 0.07,
        "INFO_RETRIEVAL": 0.05,
        "MATH_QUANTITATIVE": 0.05,
    },
    reference_score=99.0,
    reference_source="F&O"
))

_reg(Job(
    id="FINANCIAL_ADVISOR",
    name="Conseiller financier",
    name_en="Financial Advisor",
    sector="FINANCE",
    task_weights={
        "CLIENT_RELATIONS": 0.25,
        "COMPLEX_JUDGMENT": 0.15,
        "DATA_ANALYSIS": 0.12,
        "VERBAL_COMM": 0.12,
        "PERSUASION": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "RISK_ASSESSMENT": 0.08,
        "COMPLIANCE_EVAL": 0.05,
        "WRITING_REPORTS": 0.05,
    },
    reference_score=58.0,
    reference_source="F&O"
))

_reg(Job(
    id="TAX_PREPARER",
    name="Préparateur d'impôts",
    name_en="Tax Preparer",
    sector="FINANCE",
    task_weights={
        "BOOKKEEPING": 0.25,
        "COMPLIANCE_EVAL": 0.25,
        "DATA_PROCESSING": 0.15,
        "MATH_QUANTITATIVE": 0.12,
        "DATA_ENTRY": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "CLIENT_RELATIONS": 0.05,
    },
    reference_score=99.0,
    reference_source="F&O"
))

_reg(Job(
    id="ACTUARY",
    name="Actuaire",
    name_en="Actuary",
    sector="FINANCE",
    task_weights={
        "STATISTICAL_MODELING": 0.30,
        "MATH_QUANTITATIVE": 0.20,
        "RISK_ASSESSMENT": 0.15,
        "DATA_ANALYSIS": 0.12,
        "WRITING_REPORTS": 0.08,
        "SOFTWARE_DEV": 0.05,
        "COMPLEX_JUDGMENT": 0.05,
        "VERBAL_COMM": 0.05,
    },
    reference_score=21.0,
    reference_source="F&O"
))

_reg(Job(
    id="INVESTMENT_BANKER",
    name="Banquier d'investissement",
    name_en="Investment Banker",
    sector="FINANCE",
    task_weights={
        "CLIENT_RELATIONS": 0.20,
        "COMPLEX_JUDGMENT": 0.15,
        "DATA_ANALYSIS": 0.15,
        "PERSUASION": 0.12,
        "WRITING_REPORTS": 0.10,
        "VERBAL_COMM": 0.10,
        "MATH_QUANTITATIVE": 0.08,
        "RISK_ASSESSMENT": 0.05,
        "SCHEDULING": 0.05,
    },
    reference_score=10.0,
    reference_source="F&O (est.)"
))

# =============================================================================
# SECTEUR 4: JURIDIQUE
# =============================================================================

_reg(Job(
    id="LAWYER",
    name="Avocat",
    name_en="Lawyer",
    sector="LEGAL",
    task_weights={
        "LEGAL_ANALYSIS": 0.25,
        "VERBAL_COMM": 0.15,
        "WRITING_REPORTS": 0.15,
        "PERSUASION": 0.10,
        "CLIENT_RELATIONS": 0.10,
        "COMPLEX_JUDGMENT": 0.08,
        "INFO_RETRIEVAL": 0.07,
        "ACTIVE_LISTENING": 0.05,
        "CONFLICT_RESOLUTION": 0.05,
    },
    reference_score=3.5,
    reference_source="F&O"
))

_reg(Job(
    id="PARALEGAL",
    name="Parajuriste / Assistant juridique",
    name_en="Paralegal / Legal Assistant",
    sector="LEGAL",
    task_weights={
        "LEGAL_ANALYSIS": 0.25,
        "INFO_RETRIEVAL": 0.20,
        "FILING_RECORDS": 0.15,
        "WRITING_REPORTS": 0.15,
        "DATA_PROCESSING": 0.10,
        "SCHEDULING": 0.05,
        "DATA_ENTRY": 0.05,
        "COMPLIANCE_EVAL": 0.05,
    },
    reference_score=94.0,
    reference_source="F&O"
))

_reg(Job(
    id="JUDGE",
    name="Juge",
    name_en="Judge / Magistrate",
    sector="LEGAL",
    task_weights={
        "COMPLEX_JUDGMENT": 0.30,
        "LEGAL_ANALYSIS": 0.20,
        "ACTIVE_LISTENING": 0.12,
        "WRITING_REPORTS": 0.10,
        "VERBAL_COMM": 0.10,
        "CONFLICT_RESOLUTION": 0.08,
        "INFO_RETRIEVAL": 0.05,
        "TEAM_LEADERSHIP": 0.05,
    },
    reference_score=1.4,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="LEGAL_SECRETARY",
    name="Secrétaire juridique",
    name_en="Legal Secretary",
    sector="LEGAL",
    task_weights={
        "FILING_RECORDS": 0.25,
        "SCHEDULING": 0.20,
        "DATA_ENTRY": 0.15,
        "WRITING_REPORTS": 0.12,
        "VERBAL_COMM": 0.10,
        "DATA_PROCESSING": 0.10,
        "INFO_RETRIEVAL": 0.08,
    },
    reference_score=98.0,
    reference_source="F&O"
))

_reg(Job(
    id="MEDIATOR",
    name="Médiateur / Arbitre",
    name_en="Mediator / Arbitrator",
    sector="LEGAL",
    task_weights={
        "CONFLICT_RESOLUTION": 0.30,
        "ACTIVE_LISTENING": 0.20,
        "VERBAL_COMM": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "PERSUASION": 0.08,
        "LEGAL_ANALYSIS": 0.08,
        "WRITING_REPORTS": 0.07,
    },
    reference_score=2.0,
    reference_source="F&O (est.)"
))

# =============================================================================
# SECTEUR 5: ÉDUCATION
# =============================================================================

_reg(Job(
    id="ELEMENTARY_TEACHER",
    name="Enseignant du primaire",
    name_en="Elementary School Teacher",
    sector="EDUCATION",
    task_weights={
        "TEACHING": 0.35,
        "CHILD_ELDER_CARE": 0.15,
        "MENTORING": 0.10,
        "VERBAL_COMM": 0.10,
        "EMOTIONAL_SUPPORT": 0.08,
        "CONTENT_CREATION": 0.07,
        "WRITING_REPORTS": 0.05,
        "CONFLICT_RESOLUTION": 0.05,
        "SCHEDULING": 0.05,
    },
    reference_score=0.4,
    reference_source="F&O"
))

_reg(Job(
    id="UNIVERSITY_PROFESSOR",
    name="Professeur d'université",
    name_en="University Professor",
    sector="EDUCATION",
    task_weights={
        "TEACHING": 0.20,
        "SCIENTIFIC_RESEARCH": 0.20,
        "WRITING_REPORTS": 0.15,
        "INFO_RETRIEVAL": 0.10,
        "MENTORING": 0.10,
        "VERBAL_COMM": 0.08,
        "CONTENT_CREATION": 0.07,
        "COMPLEX_JUDGMENT": 0.05,
        "INNOVATION": 0.05,
    },
    reference_score=3.2,
    reference_source="F&O"
))

_reg(Job(
    id="SCHOOL_COUNSELOR",
    name="Conseiller scolaire",
    name_en="School Counselor",
    sector="EDUCATION",
    task_weights={
        "EMOTIONAL_SUPPORT": 0.25,
        "ACTIVE_LISTENING": 0.20,
        "MENTORING": 0.15,
        "VERBAL_COMM": 0.12,
        "CONFLICT_RESOLUTION": 0.08,
        "WRITING_REPORTS": 0.07,
        "FILING_RECORDS": 0.07,
        "TEACHING": 0.06,
    },
    reference_score=0.5,
    reference_source="F&O"
))

_reg(Job(
    id="LIBRARIAN",
    name="Bibliothécaire",
    name_en="Librarian",
    sector="EDUCATION",
    task_weights={
        "INFO_RETRIEVAL": 0.30,
        "FILING_RECORDS": 0.20,
        "TEACHING": 0.10,
        "VERBAL_COMM": 0.10,
        "DATA_PROCESSING": 0.08,
        "CONTENT_CREATION": 0.07,
        "ACTIVE_LISTENING": 0.08,
        "SCHEDULING": 0.07,
    },
    reference_score=65.0,
    reference_source="F&O"
))

_reg(Job(
    id="SPECIAL_ED_TEACHER",
    name="Enseignant en éducation spécialisée",
    name_en="Special Education Teacher",
    sector="EDUCATION",
    task_weights={
        "TEACHING": 0.25,
        "EMOTIONAL_SUPPORT": 0.15,
        "CHILD_ELDER_CARE": 0.15,
        "MENTORING": 0.12,
        "ACTIVE_LISTENING": 0.10,
        "WRITING_REPORTS": 0.08,
        "VERBAL_COMM": 0.08,
        "CONFLICT_RESOLUTION": 0.07,
    },
    reference_score=0.2,
    reference_source="F&O (est.)"
))

# =============================================================================
# SECTEUR 6: MANUFACTURIER & INDUSTRIEL
# =============================================================================

_reg(Job(
    id="ASSEMBLY_WORKER",
    name="Ouvrier d'assemblage",
    name_en="Assembly Line Worker",
    sector="MANUFACTURING",
    task_weights={
        "PREDICTABLE_PHYSICAL": 0.60,
        "QUALITY_INSPECTION": 0.15,
        "PROCESS_MONITORING": 0.10,
        "MAINTENANCE_REPAIR": 0.08,
        "SAFETY_MONITORING": 0.07,
    },
    reference_score=97.0,
    reference_source="F&O"
))

_reg(Job(
    id="INDUSTRIAL_ENGINEER",
    name="Ingénieur industriel",
    name_en="Industrial Engineer",
    sector="MANUFACTURING",
    task_weights={
        "DATA_ANALYSIS": 0.20,
        "CREATIVE_PROBLEM_SOLVING": 0.15,
        "PRODUCT_DESIGN": 0.15,
        "PROCESS_MONITORING": 0.10,
        "WRITING_REPORTS": 0.08,
        "STATISTICAL_MODELING": 0.08,
        "PROJECT_COORDINATION": 0.08,
        "VERBAL_COMM": 0.08,
        "COMPLEX_JUDGMENT": 0.08,
    },
    reference_score=2.1,
    reference_source="F&O"
))

_reg(Job(
    id="QUALITY_INSPECTOR",
    name="Inspecteur qualité",
    name_en="Quality Control Inspector",
    sector="MANUFACTURING",
    task_weights={
        "QUALITY_INSPECTION": 0.40,
        "PROCESS_MONITORING": 0.15,
        "COMPLIANCE_EVAL": 0.12,
        "WRITING_REPORTS": 0.10,
        "DATA_ANALYSIS": 0.08,
        "FILING_RECORDS": 0.08,
        "SAFETY_MONITORING": 0.07,
    },
    reference_score=81.0,
    reference_source="F&O"
))

_reg(Job(
    id="PLANT_MANAGER",
    name="Directeur d'usine",
    name_en="Plant / Factory Manager",
    sector="MANUFACTURING",
    task_weights={
        "TEAM_LEADERSHIP": 0.20,
        "COMPLEX_JUDGMENT": 0.15,
        "PROCESS_MONITORING": 0.12,
        "PROJECT_COORDINATION": 0.10,
        "VERBAL_COMM": 0.10,
        "SAFETY_MONITORING": 0.08,
        "RISK_ASSESSMENT": 0.08,
        "CONFLICT_RESOLUTION": 0.07,
        "WRITING_REPORTS": 0.05,
        "PROCUREMENT": 0.05,
    },
    reference_score=5.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="MAINTENANCE_TECH",
    name="Technicien de maintenance",
    name_en="Maintenance Technician",
    sector="MANUFACTURING",
    task_weights={
        "MAINTENANCE_REPAIR": 0.35,
        "UNPREDICTABLE_PHYSICAL": 0.15,
        "PROCESS_MONITORING": 0.15,
        "CREATIVE_PROBLEM_SOLVING": 0.10,
        "SAFETY_MONITORING": 0.08,
        "FILING_RECORDS": 0.07,
        "QUALITY_INSPECTION": 0.05,
        "VERBAL_COMM": 0.05,
    },
    reference_score=64.0,
    reference_source="F&O"
))

_reg(Job(
    id="WELDER",
    name="Soudeur",
    name_en="Welder",
    sector="MANUFACTURING",
    task_weights={
        "FINE_MOTOR": 0.35,
        "PREDICTABLE_PHYSICAL": 0.25,
        "QUALITY_INSPECTION": 0.10,
        "SAFETY_MONITORING": 0.10,
        "MAINTENANCE_REPAIR": 0.10,
        "PROCESS_MONITORING": 0.05,
        "FILING_RECORDS": 0.05,
    },
    reference_score=94.0,
    reference_source="F&O"
))

_reg(Job(
    id="SUPPLY_CHAIN_COORD",
    name="Coordinateur chaîne d'approvisionnement",
    name_en="Supply Chain Coordinator",
    sector="MANUFACTURING",
    task_weights={
        "PROJECT_COORDINATION": 0.20,
        "DATA_ANALYSIS": 0.15,
        "PROCUREMENT": 0.15,
        "DATA_PROCESSING": 0.12,
        "VERBAL_COMM": 0.10,
        "SCHEDULING": 0.08,
        "WRITING_REPORTS": 0.08,
        "RISK_ASSESSMENT": 0.07,
        "CLIENT_RELATIONS": 0.05,
    },
    reference_score=59.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 7: COMMERCE & VENTE AU DÉTAIL
# =============================================================================

_reg(Job(
    id="CASHIER",
    name="Caissier",
    name_en="Cashier",
    sector="RETAIL",
    task_weights={
        "DATA_PROCESSING": 0.25,
        "ROUTINE_DECISIONS": 0.20,
        "VERBAL_COMM": 0.20,
        "PREDICTABLE_PHYSICAL": 0.15,
        "DATA_ENTRY": 0.10,
        "ACTIVE_LISTENING": 0.10,
    },
    reference_score=97.0,
    reference_source="F&O"
))

_reg(Job(
    id="RETAIL_SALESPERSON",
    name="Vendeur au détail",
    name_en="Retail Salesperson",
    sector="RETAIL",
    task_weights={
        "VERBAL_COMM": 0.20,
        "PERSUASION": 0.20,
        "ACTIVE_LISTENING": 0.15,
        "PREDICTABLE_PHYSICAL": 0.12,
        "CLIENT_RELATIONS": 0.10,
        "DATA_PROCESSING": 0.08,
        "ROUTINE_DECISIONS": 0.08,
        "FILING_RECORDS": 0.07,
    },
    reference_score=92.0,
    reference_source="F&O"
))

_reg(Job(
    id="STORE_MANAGER",
    name="Gérant de magasin",
    name_en="Store Manager",
    sector="RETAIL",
    task_weights={
        "TEAM_LEADERSHIP": 0.20,
        "CLIENT_RELATIONS": 0.12,
        "VERBAL_COMM": 0.12,
        "COMPLEX_JUDGMENT": 0.10,
        "SCHEDULING": 0.08,
        "CONFLICT_RESOLUTION": 0.08,
        "DATA_ANALYSIS": 0.08,
        "PROCUREMENT": 0.07,
        "WRITING_REPORTS": 0.05,
        "MENTORING": 0.05,
        "SAFETY_MONITORING": 0.05,
    },
    reference_score=18.0,
    reference_source="F&O"
))

_reg(Job(
    id="ECOMMERCE_MANAGER",
    name="Gestionnaire e-commerce",
    name_en="E-commerce Manager",
    sector="RETAIL",
    task_weights={
        "DATA_ANALYSIS": 0.20,
        "CONTENT_CREATION": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "PROJECT_COORDINATION": 0.10,
        "VISUAL_DESIGN": 0.10,
        "CLIENT_RELATIONS": 0.08,
        "WRITING_REPORTS": 0.08,
        "VERBAL_COMM": 0.07,
        "PROCUREMENT": 0.05,
        "SOFTWARE_DEV": 0.05,
    },
    reference_score=10.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="WAREHOUSE_WORKER",
    name="Manutentionnaire / Magasinier",
    name_en="Warehouse Worker",
    sector="RETAIL",
    task_weights={
        "PREDICTABLE_PHYSICAL": 0.45,
        "PROCESS_MONITORING": 0.12,
        "DATA_ENTRY": 0.10,
        "VEHICLE_OPERATION": 0.10,
        "QUALITY_INSPECTION": 0.08,
        "FILING_RECORDS": 0.08,
        "SAFETY_MONITORING": 0.07,
    },
    reference_score=85.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 8: TRANSPORT & LOGISTIQUE
# =============================================================================

_reg(Job(
    id="TRUCK_DRIVER",
    name="Camionneur (longue distance)",
    name_en="Truck Driver (Long-haul)",
    sector="TRANSPORT",
    task_weights={
        "VEHICLE_OPERATION": 0.50,
        "PROCESS_MONITORING": 0.12,
        "SAFETY_MONITORING": 0.10,
        "FILING_RECORDS": 0.08,
        "UNPREDICTABLE_PHYSICAL": 0.08,
        "ROUTINE_DECISIONS": 0.07,
        "MAINTENANCE_REPAIR": 0.05,
    },
    reference_score=79.0,
    reference_source="F&O"
))

_reg(Job(
    id="DISPATCHER",
    name="Répartiteur / Dispatcher",
    name_en="Dispatcher",
    sector="TRANSPORT",
    task_weights={
        "SCHEDULING": 0.25,
        "ROUTINE_DECISIONS": 0.20,
        "VERBAL_COMM": 0.15,
        "DATA_PROCESSING": 0.12,
        "PROCESS_MONITORING": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "EMERGENCY_RESPONSE": 0.05,
        "FILING_RECORDS": 0.05,
    },
    reference_score=78.0,
    reference_source="F&O"
))

_reg(Job(
    id="AIR_TRAFFIC_CONTROLLER",
    name="Contrôleur aérien",
    name_en="Air Traffic Controller",
    sector="TRANSPORT",
    task_weights={
        "COMPLEX_JUDGMENT": 0.25,
        "PROCESS_MONITORING": 0.20,
        "VERBAL_COMM": 0.15,
        "EMERGENCY_RESPONSE": 0.10,
        "ROUTINE_DECISIONS": 0.10,
        "ACTIVE_LISTENING": 0.10,
        "SAFETY_MONITORING": 0.10,
    },
    reference_score=1.4,
    reference_source="F&O"
))

_reg(Job(
    id="COMMERCIAL_PILOT",
    name="Pilote commercial",
    name_en="Commercial Pilot",
    sector="TRANSPORT",
    task_weights={
        "VEHICLE_OPERATION": 0.30,
        "PROCESS_MONITORING": 0.20,
        "COMPLEX_JUDGMENT": 0.15,
        "EMERGENCY_RESPONSE": 0.10,
        "VERBAL_COMM": 0.10,
        "SAFETY_MONITORING": 0.08,
        "TEAM_LEADERSHIP": 0.07,
    },
    reference_score=18.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="LOGISTICS_ANALYST",
    name="Analyste logistique",
    name_en="Logistics Analyst",
    sector="TRANSPORT",
    task_weights={
        "DATA_ANALYSIS": 0.25,
        "DATA_PROCESSING": 0.15,
        "STATISTICAL_MODELING": 0.12,
        "WRITING_REPORTS": 0.10,
        "SCHEDULING": 0.10,
        "PROJECT_COORDINATION": 0.10,
        "VERBAL_COMM": 0.08,
        "RISK_ASSESSMENT": 0.05,
        "PROCUREMENT": 0.05,
    },
    reference_score=59.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 9: CONSTRUCTION & MÉTIERS
# =============================================================================

_reg(Job(
    id="ELECTRICIAN",
    name="Électricien",
    name_en="Electrician",
    sector="CONSTRUCTION",
    task_weights={
        "UNPREDICTABLE_PHYSICAL": 0.30,
        "FINE_MOTOR": 0.20,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "SAFETY_MONITORING": 0.10,
        "MAINTENANCE_REPAIR": 0.10,
        "COMPLIANCE_EVAL": 0.05,
        "QUALITY_INSPECTION": 0.05,
        "VERBAL_COMM": 0.05,
        "FILING_RECORDS": 0.03,
    },
    reference_score=15.0,
    reference_source="F&O"
))

_reg(Job(
    id="PLUMBER",
    name="Plombier",
    name_en="Plumber",
    sector="CONSTRUCTION",
    task_weights={
        "UNPREDICTABLE_PHYSICAL": 0.30,
        "MAINTENANCE_REPAIR": 0.20,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "FINE_MOTOR": 0.10,
        "SAFETY_MONITORING": 0.08,
        "CLIENT_RELATIONS": 0.08,
        "VERBAL_COMM": 0.07,
        "COMPLIANCE_EVAL": 0.05,
    },
    reference_score=7.3,
    reference_source="F&O"
))

_reg(Job(
    id="CIVIL_ENGINEER",
    name="Ingénieur civil",
    name_en="Civil Engineer",
    sector="CONSTRUCTION",
    task_weights={
        "PRODUCT_DESIGN": 0.20,
        "MATH_QUANTITATIVE": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "WRITING_REPORTS": 0.10,
        "DATA_ANALYSIS": 0.10,
        "PROJECT_COORDINATION": 0.08,
        "COMPLIANCE_EVAL": 0.08,
        "VERBAL_COMM": 0.07,
        "SAFETY_MONITORING": 0.05,
        "CREATIVE_PROBLEM_SOLVING": 0.05,
    },
    reference_score=1.9,
    reference_source="F&O"
))

_reg(Job(
    id="CONSTRUCTION_MANAGER",
    name="Directeur de construction",
    name_en="Construction Manager",
    sector="CONSTRUCTION",
    task_weights={
        "PROJECT_COORDINATION": 0.20,
        "TEAM_LEADERSHIP": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "VERBAL_COMM": 0.10,
        "SAFETY_MONITORING": 0.10,
        "SCHEDULING": 0.08,
        "RISK_ASSESSMENT": 0.08,
        "CLIENT_RELATIONS": 0.07,
        "CONFLICT_RESOLUTION": 0.05,
        "WRITING_REPORTS": 0.05,
    },
    reference_score=8.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="ARCHITECT",
    name="Architecte",
    name_en="Architect",
    sector="CONSTRUCTION",
    task_weights={
        "PRODUCT_DESIGN": 0.25,
        "VISUAL_DESIGN": 0.15,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "CLIENT_RELATIONS": 0.10,
        "VERBAL_COMM": 0.08,
        "WRITING_REPORTS": 0.08,
        "COMPLEX_JUDGMENT": 0.07,
        "COMPLIANCE_EVAL": 0.05,
        "PROJECT_COORDINATION": 0.05,
        "INNOVATION": 0.05,
    },
    reference_score=1.8,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 10: AGRICULTURE
# =============================================================================

_reg(Job(
    id="FARM_WORKER",
    name="Ouvrier agricole",
    name_en="Farm Worker / Laborer",
    sector="AGRICULTURE",
    task_weights={
        "PREDICTABLE_PHYSICAL": 0.35,
        "UNPREDICTABLE_PHYSICAL": 0.25,
        "VEHICLE_OPERATION": 0.15,
        "PROCESS_MONITORING": 0.08,
        "MAINTENANCE_REPAIR": 0.07,
        "SAFETY_MONITORING": 0.05,
        "QUALITY_INSPECTION": 0.05,
    },
    reference_score=87.0,
    reference_source="F&O"
))

_reg(Job(
    id="AGRONOMIST",
    name="Agronome / Scientifique agricole",
    name_en="Crop Scientist / Agronomist",
    sector="AGRICULTURE",
    task_weights={
        "SCIENTIFIC_RESEARCH": 0.25,
        "DATA_ANALYSIS": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "WRITING_REPORTS": 0.10,
        "INFO_RETRIEVAL": 0.10,
        "PROCESS_MONITORING": 0.08,
        "UNPREDICTABLE_PHYSICAL": 0.07,
        "VERBAL_COMM": 0.07,
        "TEACHING": 0.06,
    },
    reference_score=2.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="VETERINARIAN",
    name="Vétérinaire",
    name_en="Veterinarian",
    sector="AGRICULTURE",
    task_weights={
        "MEDICAL_DIAGNOSIS": 0.25,
        "PHYSICAL_CARE": 0.20,
        "FINE_MOTOR": 0.12,
        "COMPLEX_JUDGMENT": 0.10,
        "VERBAL_COMM": 0.08,
        "ACTIVE_LISTENING": 0.08,
        "WRITING_REPORTS": 0.07,
        "EMERGENCY_RESPONSE": 0.05,
        "TEACHING": 0.05,
    },
    reference_score=0.4,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 11: GOUVERNEMENT & ADMINISTRATION PUBLIQUE
# =============================================================================

_reg(Job(
    id="POLICE_OFFICER",
    name="Policier",
    name_en="Police Officer",
    sector="GOVERNMENT",
    task_weights={
        "UNPREDICTABLE_PHYSICAL": 0.15,
        "COMPLEX_JUDGMENT": 0.15,
        "VERBAL_COMM": 0.12,
        "EMERGENCY_RESPONSE": 0.12,
        "CONFLICT_RESOLUTION": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "WRITING_REPORTS": 0.08,
        "FILING_RECORDS": 0.07,
        "PROCESS_MONITORING": 0.07,
        "SAFETY_MONITORING": 0.06,
    },
    reference_score=9.8,
    reference_source="F&O"
))

_reg(Job(
    id="FIREFIGHTER",
    name="Pompier",
    name_en="Firefighter",
    sector="GOVERNMENT",
    task_weights={
        "EMERGENCY_RESPONSE": 0.30,
        "UNPREDICTABLE_PHYSICAL": 0.25,
        "TEAM_LEADERSHIP": 0.10,
        "PHYSICAL_CARE": 0.08,
        "SAFETY_MONITORING": 0.08,
        "MAINTENANCE_REPAIR": 0.07,
        "PROCESS_MONITORING": 0.05,
        "VERBAL_COMM": 0.04,
        "TEACHING": 0.03,
    },
    reference_score=1.7,
    reference_source="F&O"
))

_reg(Job(
    id="SOCIAL_WORKER",
    name="Travailleur social",
    name_en="Social Worker",
    sector="GOVERNMENT",
    task_weights={
        "EMOTIONAL_SUPPORT": 0.25,
        "ACTIVE_LISTENING": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "VERBAL_COMM": 0.10,
        "CONFLICT_RESOLUTION": 0.08,
        "WRITING_REPORTS": 0.08,
        "CLIENT_RELATIONS": 0.07,
        "INFO_RETRIEVAL": 0.05,
        "FILING_RECORDS": 0.05,
        "MENTORING": 0.05,
    },
    reference_score=0.3,
    reference_source="F&O"
))

_reg(Job(
    id="TAX_EXAMINER",
    name="Examinateur fiscal",
    name_en="Tax Examiner / Revenue Agent",
    sector="GOVERNMENT",
    task_weights={
        "COMPLIANCE_EVAL": 0.25,
        "DATA_ANALYSIS": 0.20,
        "ROUTINE_DECISIONS": 0.15,
        "DATA_PROCESSING": 0.12,
        "WRITING_REPORTS": 0.08,
        "INFO_RETRIEVAL": 0.08,
        "FILING_RECORDS": 0.07,
        "VERBAL_COMM": 0.05,
    },
    reference_score=93.0,
    reference_source="F&O"
))

_reg(Job(
    id="CITY_PLANNER",
    name="Urbaniste",
    name_en="City / Town Planner",
    sector="GOVERNMENT",
    task_weights={
        "COMPLEX_JUDGMENT": 0.15,
        "DATA_ANALYSIS": 0.12,
        "VERBAL_COMM": 0.12,
        "WRITING_REPORTS": 0.12,
        "CLIENT_RELATIONS": 0.10,
        "PRODUCT_DESIGN": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "COMPLIANCE_EVAL": 0.08,
        "VISUAL_DESIGN": 0.08,
        "PROJECT_COORDINATION": 0.05,
    },
    reference_score=14.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 12: CRÉATIF & MÉDIAS
# =============================================================================

_reg(Job(
    id="GRAPHIC_DESIGNER",
    name="Designer graphique",
    name_en="Graphic Designer",
    sector="CREATIVE",
    task_weights={
        "VISUAL_DESIGN": 0.40,
        "CONTENT_CREATION": 0.15,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "CLIENT_RELATIONS": 0.08,
        "ACTIVE_LISTENING": 0.08,
        "SOFTWARE_DEV": 0.05,
        "VERBAL_COMM": 0.07,
        "INFO_RETRIEVAL": 0.05,
    },
    reference_score=8.2,
    reference_source="F&O"
))

_reg(Job(
    id="JOURNALIST",
    name="Journaliste",
    name_en="Journalist / Reporter",
    sector="CREATIVE",
    task_weights={
        "WRITING_REPORTS": 0.25,
        "INFO_RETRIEVAL": 0.20,
        "ACTIVE_LISTENING": 0.12,
        "VERBAL_COMM": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "CONTENT_CREATION": 0.08,
        "PERSUASION": 0.05,
        "DATA_ANALYSIS": 0.05,
        "CLIENT_RELATIONS": 0.07,
    },
    reference_score=11.0,
    reference_source="F&O"
))

_reg(Job(
    id="COPYWRITER",
    name="Rédacteur publicitaire",
    name_en="Copywriter",
    sector="CREATIVE",
    task_weights={
        "CONTENT_CREATION": 0.35,
        "WRITING_REPORTS": 0.20,
        "INFO_RETRIEVAL": 0.12,
        "CREATIVE_PROBLEM_SOLVING": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "CLIENT_RELATIONS": 0.08,
        "VERBAL_COMM": 0.07,
    },
    reference_score=65.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="TRANSLATOR",
    name="Traducteur / Interprète",
    name_en="Translator / Interpreter",
    sector="CREATIVE",
    task_weights={
        "TRANSLATION": 0.50,
        "WRITING_REPORTS": 0.15,
        "INFO_RETRIEVAL": 0.10,
        "ACTIVE_LISTENING": 0.10,
        "CONTENT_CREATION": 0.08,
        "QUALITY_INSPECTION": 0.07,
    },
    reference_score=38.0,
    reference_source="F&O"
))

_reg(Job(
    id="VIDEO_EDITOR",
    name="Monteur vidéo",
    name_en="Video / Film Editor",
    sector="CREATIVE",
    task_weights={
        "ARTISTIC_CREATION": 0.30,
        "SOFTWARE_DEV": 0.15,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "CONTENT_CREATION": 0.12,
        "ACTIVE_LISTENING": 0.08,
        "VISUAL_DESIGN": 0.08,
        "CLIENT_RELATIONS": 0.08,
        "PROJECT_COORDINATION": 0.07,
    },
    reference_score=18.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="MUSICIAN",
    name="Musicien / Compositeur",
    name_en="Musician / Composer",
    sector="CREATIVE",
    task_weights={
        "ARTISTIC_CREATION": 0.45,
        "CREATIVE_PROBLEM_SOLVING": 0.15,
        "FINE_MOTOR": 0.12,
        "VERBAL_COMM": 0.08,
        "CONTENT_CREATION": 0.08,
        "TEACHING": 0.07,
        "CLIENT_RELATIONS": 0.05,
    },
    reference_score=7.4,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 13: HÔTELLERIE & RESTAURATION
# =============================================================================

_reg(Job(
    id="CHEF",
    name="Chef cuisinier",
    name_en="Chef / Head Cook",
    sector="HOSPITALITY",
    task_weights={
        "FOOD_PREPARATION": 0.30,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "TEAM_LEADERSHIP": 0.12,
        "QUALITY_INSPECTION": 0.10,
        "PROCUREMENT": 0.08,
        "UNPREDICTABLE_PHYSICAL": 0.08,
        "MENTORING": 0.07,
        "SAFETY_MONITORING": 0.05,
        "VERBAL_COMM": 0.05,
        "INNOVATION": 0.03,
    },
    reference_score=10.0,
    reference_source="F&O"
))

_reg(Job(
    id="WAITER",
    name="Serveur",
    name_en="Waiter / Waitress",
    sector="HOSPITALITY",
    task_weights={
        "VERBAL_COMM": 0.20,
        "FOOD_PREPARATION": 0.15,
        "ACTIVE_LISTENING": 0.15,
        "PREDICTABLE_PHYSICAL": 0.15,
        "PERSUASION": 0.10,
        "ROUTINE_DECISIONS": 0.08,
        "DATA_ENTRY": 0.07,
        "EMOTIONAL_SUPPORT": 0.05,
        "CONFLICT_RESOLUTION": 0.05,
    },
    reference_score=94.0,
    reference_source="F&O"
))

_reg(Job(
    id="HOTEL_MANAGER",
    name="Directeur d'hôtel",
    name_en="Hotel Manager",
    sector="HOSPITALITY",
    task_weights={
        "TEAM_LEADERSHIP": 0.18,
        "CLIENT_RELATIONS": 0.15,
        "COMPLEX_JUDGMENT": 0.12,
        "VERBAL_COMM": 0.10,
        "CONFLICT_RESOLUTION": 0.08,
        "PROJECT_COORDINATION": 0.08,
        "DATA_ANALYSIS": 0.07,
        "WRITING_REPORTS": 0.07,
        "SCHEDULING": 0.05,
        "SAFETY_MONITORING": 0.05,
        "MENTORING": 0.05,
    },
    reference_score=7.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="HOTEL_FRONT_DESK",
    name="Réceptionniste d'hôtel",
    name_en="Hotel Front Desk Clerk",
    sector="HOSPITALITY",
    task_weights={
        "VERBAL_COMM": 0.20,
        "DATA_ENTRY": 0.15,
        "SCHEDULING": 0.15,
        "ACTIVE_LISTENING": 0.12,
        "ROUTINE_DECISIONS": 0.10,
        "CLIENT_RELATIONS": 0.10,
        "FILING_RECORDS": 0.08,
        "CONFLICT_RESOLUTION": 0.05,
        "DATA_PROCESSING": 0.05,
    },
    reference_score=94.0,
    reference_source="F&O"
))

_reg(Job(
    id="EVENT_PLANNER",
    name="Organisateur d'événements",
    name_en="Event / Meeting Planner",
    sector="HOSPITALITY",
    task_weights={
        "PROJECT_COORDINATION": 0.20,
        "CLIENT_RELATIONS": 0.15,
        "VERBAL_COMM": 0.12,
        "SCHEDULING": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.10,
        "PROCUREMENT": 0.08,
        "PERSUASION": 0.08,
        "WRITING_REPORTS": 0.07,
        "COMPLEX_JUDGMENT": 0.05,
        "RISK_ASSESSMENT": 0.05,
    },
    reference_score=7.4,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 14: IMMOBILIER
# =============================================================================

_reg(Job(
    id="REAL_ESTATE_AGENT",
    name="Agent immobilier",
    name_en="Real Estate Agent / Broker",
    sector="REALESTATE",
    task_weights={
        "CLIENT_RELATIONS": 0.20,
        "PERSUASION": 0.18,
        "VERBAL_COMM": 0.15,
        "DATA_ANALYSIS": 0.10,
        "ACTIVE_LISTENING": 0.10,
        "WRITING_REPORTS": 0.07,
        "INFO_RETRIEVAL": 0.07,
        "SCHEDULING": 0.05,
        "FILING_RECORDS": 0.05,
        "COMPLEX_JUDGMENT": 0.03,
    },
    reference_score=86.0,
    reference_source="F&O"
))

_reg(Job(
    id="APPRAISER",
    name="Évaluateur immobilier",
    name_en="Appraiser / Assessor",
    sector="REALESTATE",
    task_weights={
        "DATA_ANALYSIS": 0.25,
        "MATH_QUANTITATIVE": 0.15,
        "WRITING_REPORTS": 0.15,
        "COMPLIANCE_EVAL": 0.10,
        "UNPREDICTABLE_PHYSICAL": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "QUALITY_INSPECTION": 0.08,
        "FILING_RECORDS": 0.05,
        "COMPLEX_JUDGMENT": 0.04,
    },
    reference_score=90.0,
    reference_source="F&O"
))

_reg(Job(
    id="PROPERTY_MANAGER",
    name="Gestionnaire immobilier",
    name_en="Property Manager",
    sector="REALESTATE",
    task_weights={
        "CLIENT_RELATIONS": 0.18,
        "CONFLICT_RESOLUTION": 0.12,
        "MAINTENANCE_REPAIR": 0.10,
        "VERBAL_COMM": 0.10,
        "SCHEDULING": 0.08,
        "BOOKKEEPING": 0.08,
        "COMPLEX_JUDGMENT": 0.08,
        "FILING_RECORDS": 0.07,
        "COMPLIANCE_EVAL": 0.07,
        "PROCUREMENT": 0.07,
        "WRITING_REPORTS": 0.05,
    },
    reference_score=36.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 15: ÉNERGIE & SERVICES PUBLICS
# =============================================================================

_reg(Job(
    id="POWER_PLANT_OPERATOR",
    name="Opérateur de centrale électrique",
    name_en="Power Plant Operator",
    sector="ENERGY",
    task_weights={
        "PROCESS_MONITORING": 0.30,
        "ROUTINE_DECISIONS": 0.15,
        "SAFETY_MONITORING": 0.15,
        "MAINTENANCE_REPAIR": 0.12,
        "PREDICTABLE_PHYSICAL": 0.08,
        "FILING_RECORDS": 0.08,
        "COMPLEX_JUDGMENT": 0.07,
        "EMERGENCY_RESPONSE": 0.05,
    },
    reference_score=85.0,
    reference_source="F&O"
))

_reg(Job(
    id="WIND_TURBINE_TECH",
    name="Technicien éolien",
    name_en="Wind Turbine Technician",
    sector="ENERGY",
    task_weights={
        "MAINTENANCE_REPAIR": 0.30,
        "UNPREDICTABLE_PHYSICAL": 0.25,
        "SAFETY_MONITORING": 0.12,
        "PROCESS_MONITORING": 0.10,
        "QUALITY_INSPECTION": 0.08,
        "CREATIVE_PROBLEM_SOLVING": 0.05,
        "FILING_RECORDS": 0.05,
        "VERBAL_COMM": 0.05,
    },
    reference_score=10.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="PETROLEUM_ENGINEER",
    name="Ingénieur pétrolier",
    name_en="Petroleum Engineer",
    sector="ENERGY",
    task_weights={
        "COMPLEX_JUDGMENT": 0.15,
        "DATA_ANALYSIS": 0.15,
        "SCIENTIFIC_RESEARCH": 0.12,
        "MATH_QUANTITATIVE": 0.12,
        "PRODUCT_DESIGN": 0.10,
        "WRITING_REPORTS": 0.10,
        "PROJECT_COORDINATION": 0.08,
        "RISK_ASSESSMENT": 0.08,
        "VERBAL_COMM": 0.05,
        "SAFETY_MONITORING": 0.05,
    },
    reference_score=2.2,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 16: SCIENCE & RECHERCHE
# =============================================================================

_reg(Job(
    id="RESEARCH_SCIENTIST",
    name="Chercheur scientifique",
    name_en="Research Scientist",
    sector="SCIENCE",
    task_weights={
        "SCIENTIFIC_RESEARCH": 0.30,
        "DATA_ANALYSIS": 0.15,
        "WRITING_REPORTS": 0.12,
        "INFO_RETRIEVAL": 0.10,
        "STATISTICAL_MODELING": 0.08,
        "COMPLEX_JUDGMENT": 0.08,
        "INNOVATION": 0.07,
        "VERBAL_COMM": 0.05,
        "MENTORING": 0.05,
    },
    reference_score=7.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="LAB_TECHNICIAN",
    name="Technicien de laboratoire",
    name_en="Lab Technician",
    sector="SCIENCE",
    task_weights={
        "PREDICTABLE_PHYSICAL": 0.20,
        "QUALITY_INSPECTION": 0.15,
        "DATA_ENTRY": 0.15,
        "PROCESS_MONITORING": 0.12,
        "DATA_PROCESSING": 0.10,
        "FILING_RECORDS": 0.10,
        "SAFETY_MONITORING": 0.08,
        "FINE_MOTOR": 0.05,
        "MAINTENANCE_REPAIR": 0.05,
    },
    reference_score=91.0,
    reference_source="F&O"
))

_reg(Job(
    id="BIOMEDICAL_ENGINEER",
    name="Ingénieur biomédical",
    name_en="Biomedical Engineer",
    sector="SCIENCE",
    task_weights={
        "PRODUCT_DESIGN": 0.20,
        "SCIENTIFIC_RESEARCH": 0.15,
        "SOFTWARE_DEV": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "DATA_ANALYSIS": 0.10,
        "WRITING_REPORTS": 0.08,
        "COMPLEX_JUDGMENT": 0.08,
        "MATH_QUANTITATIVE": 0.07,
        "INNOVATION": 0.05,
        "VERBAL_COMM": 0.05,
    },
    reference_score=4.1,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 17: RESSOURCES HUMAINES
# =============================================================================

_reg(Job(
    id="HR_MANAGER",
    name="Directeur des ressources humaines",
    name_en="HR Manager",
    sector="HR",
    task_weights={
        "TEAM_LEADERSHIP": 0.15,
        "CONFLICT_RESOLUTION": 0.12,
        "COMPLEX_JUDGMENT": 0.12,
        "VERBAL_COMM": 0.10,
        "MENTORING": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "COMPLIANCE_EVAL": 0.08,
        "WRITING_REPORTS": 0.08,
        "CLIENT_RELATIONS": 0.07,
        "SCHEDULING": 0.05,
        "PROJECT_COORDINATION": 0.05,
    },
    reference_score=10.0,
    reference_source="F&O"
))

_reg(Job(
    id="RECRUITER",
    name="Recruteur",
    name_en="Recruiter / Talent Acquisition",
    sector="HR",
    task_weights={
        "ACTIVE_LISTENING": 0.15,
        "VERBAL_COMM": 0.15,
        "INFO_RETRIEVAL": 0.12,
        "PERSUASION": 0.12,
        "CLIENT_RELATIONS": 0.10,
        "DATA_PROCESSING": 0.08,
        "WRITING_REPORTS": 0.08,
        "SCHEDULING": 0.08,
        "COMPLEX_JUDGMENT": 0.07,
        "FILING_RECORDS": 0.05,
    },
    reference_score=40.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="PAYROLL_CLERK",
    name="Commis à la paie",
    name_en="Payroll Clerk",
    sector="HR",
    task_weights={
        "BOOKKEEPING": 0.30,
        "DATA_PROCESSING": 0.25,
        "DATA_ENTRY": 0.15,
        "COMPLIANCE_EVAL": 0.12,
        "FILING_RECORDS": 0.10,
        "ROUTINE_DECISIONS": 0.08,
    },
    reference_score=97.0,
    reference_source="F&O"
))

_reg(Job(
    id="TRAINING_SPECIALIST",
    name="Spécialiste en formation",
    name_en="Training / L&D Specialist",
    sector="HR",
    task_weights={
        "TEACHING": 0.25,
        "CONTENT_CREATION": 0.15,
        "VERBAL_COMM": 0.12,
        "MENTORING": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "WRITING_REPORTS": 0.07,
        "PROJECT_COORDINATION": 0.07,
        "INFO_RETRIEVAL": 0.05,
        "DATA_ANALYSIS": 0.03,
    },
    reference_score=12.0,
    reference_source="F&O"
))

# =============================================================================
# SECTEUR 18: MARKETING & COMMUNICATION
# =============================================================================

_reg(Job(
    id="MARKETING_MANAGER",
    name="Directeur marketing",
    name_en="Marketing Manager",
    sector="MARKETING",
    task_weights={
        "COMPLEX_JUDGMENT": 0.15,
        "CLIENT_RELATIONS": 0.12,
        "DATA_ANALYSIS": 0.10,
        "TEAM_LEADERSHIP": 0.10,
        "VERBAL_COMM": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "CONTENT_CREATION": 0.08,
        "PROJECT_COORDINATION": 0.08,
        "WRITING_REPORTS": 0.07,
        "PERSUASION": 0.07,
        "INNOVATION": 0.05,
    },
    reference_score=1.4,
    reference_source="F&O"
))

_reg(Job(
    id="MARKET_RESEARCH_ANALYST",
    name="Analyste d'études de marché",
    name_en="Market Research Analyst",
    sector="MARKETING",
    task_weights={
        "DATA_ANALYSIS": 0.25,
        "INFO_RETRIEVAL": 0.15,
        "STATISTICAL_MODELING": 0.12,
        "WRITING_REPORTS": 0.12,
        "DATA_PROCESSING": 0.10,
        "VERBAL_COMM": 0.08,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "COMPLEX_JUDGMENT": 0.05,
        "ACTIVE_LISTENING": 0.05,
    },
    reference_score=61.0,
    reference_source="F&O"
))

_reg(Job(
    id="SEO_SPECIALIST",
    name="Spécialiste SEO/SEM",
    name_en="SEO / SEM Specialist",
    sector="MARKETING",
    task_weights={
        "DATA_ANALYSIS": 0.25,
        "CONTENT_CREATION": 0.15,
        "SOFTWARE_DEV": 0.12,
        "INFO_RETRIEVAL": 0.10,
        "WRITING_REPORTS": 0.10,
        "STATISTICAL_MODELING": 0.08,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "DATA_PROCESSING": 0.07,
        "VERBAL_COMM": 0.05,
    },
    reference_score=50.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="PR_SPECIALIST",
    name="Spécialiste en relations publiques",
    name_en="Public Relations Specialist",
    sector="MARKETING",
    task_weights={
        "WRITING_REPORTS": 0.20,
        "CLIENT_RELATIONS": 0.15,
        "VERBAL_COMM": 0.12,
        "CONTENT_CREATION": 0.12,
        "PERSUASION": 0.10,
        "ACTIVE_LISTENING": 0.08,
        "CONFLICT_RESOLUTION": 0.08,
        "INFO_RETRIEVAL": 0.08,
        "COMPLEX_JUDGMENT": 0.07,
    },
    reference_score=18.0,
    reference_source="F&O"
))

_reg(Job(
    id="SOCIAL_MEDIA_MANAGER",
    name="Gestionnaire de médias sociaux",
    name_en="Social Media Manager",
    sector="MARKETING",
    task_weights={
        "CONTENT_CREATION": 0.25,
        "DATA_ANALYSIS": 0.15,
        "VISUAL_DESIGN": 0.12,
        "WRITING_REPORTS": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "CLIENT_RELATIONS": 0.08,
        "VERBAL_COMM": 0.07,
        "ACTIVE_LISTENING": 0.07,
        "SCHEDULING": 0.05,
        "INFO_RETRIEVAL": 0.03,
    },
    reference_score=20.0,
    reference_source="F&O (est.)"
))

# =============================================================================
# SECTEUR 19: SERVICE CLIENT & SUPPORT
# =============================================================================

_reg(Job(
    id="CUSTOMER_SERVICE_REP",
    name="Représentant du service à la clientèle",
    name_en="Customer Service Representative",
    sector="CUSTOMER",
    task_weights={
        "VERBAL_COMM": 0.20,
        "ACTIVE_LISTENING": 0.15,
        "ROUTINE_DECISIONS": 0.15,
        "DATA_ENTRY": 0.12,
        "CONFLICT_RESOLUTION": 0.10,
        "DATA_PROCESSING": 0.08,
        "EMOTIONAL_SUPPORT": 0.07,
        "INFO_RETRIEVAL": 0.07,
        "FILING_RECORDS": 0.06,
    },
    reference_score=55.0,
    reference_source="F&O"
))

_reg(Job(
    id="CALL_CENTER_AGENT",
    name="Agent de centre d'appels",
    name_en="Call Center Agent",
    sector="CUSTOMER",
    task_weights={
        "VERBAL_COMM": 0.20,
        "ACTIVE_LISTENING": 0.15,
        "ROUTINE_DECISIONS": 0.15,
        "DATA_ENTRY": 0.15,
        "DATA_PROCESSING": 0.10,
        "INFO_RETRIEVAL": 0.08,
        "CONFLICT_RESOLUTION": 0.07,
        "EMOTIONAL_SUPPORT": 0.05,
        "FILING_RECORDS": 0.05,
    },
    reference_score=85.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="HELP_DESK_TIER1",
    name="Support technique (Niveau 1)",
    name_en="Help Desk / Tech Support (Tier 1)",
    sector="CUSTOMER",
    task_weights={
        "ROUTINE_DECISIONS": 0.20,
        "VERBAL_COMM": 0.15,
        "INFO_RETRIEVAL": 0.15,
        "ACTIVE_LISTENING": 0.12,
        "DATA_ENTRY": 0.10,
        "CREATIVE_PROBLEM_SOLVING": 0.08,
        "FILING_RECORDS": 0.08,
        "PROCESS_MONITORING": 0.07,
        "DATA_PROCESSING": 0.05,
    },
    reference_score=65.0,
    reference_source="F&O"
))

_reg(Job(
    id="CUSTOMER_SUCCESS_MGR",
    name="Gestionnaire de la réussite client",
    name_en="Customer Success Manager",
    sector="CUSTOMER",
    task_weights={
        "CLIENT_RELATIONS": 0.25,
        "ACTIVE_LISTENING": 0.15,
        "VERBAL_COMM": 0.12,
        "COMPLEX_JUDGMENT": 0.10,
        "DATA_ANALYSIS": 0.08,
        "WRITING_REPORTS": 0.08,
        "PERSUASION": 0.07,
        "MENTORING": 0.05,
        "CONFLICT_RESOLUTION": 0.05,
        "PROJECT_COORDINATION": 0.05,
    },
    reference_score=10.0,
    reference_source="F&O (est.)"
))

_reg(Job(
    id="RECEPTIONIST",
    name="Réceptionniste",
    name_en="Receptionist",
    sector="CUSTOMER",
    task_weights={
        "SCHEDULING": 0.20,
        "VERBAL_COMM": 0.18,
        "DATA_ENTRY": 0.15,
        "ACTIVE_LISTENING": 0.12,
        "FILING_RECORDS": 0.12,
        "ROUTINE_DECISIONS": 0.10,
        "DATA_PROCESSING": 0.08,
        "CLIENT_RELATIONS": 0.05,
    },
    reference_score=96.0,
    reference_source="F&O"
))

_reg(Job(
    id="FIELD_SERVICE_TECH",
    name="Technicien de service sur le terrain",
    name_en="Field Service Technician",
    sector="CUSTOMER",
    task_weights={
        "MAINTENANCE_REPAIR": 0.25,
        "UNPREDICTABLE_PHYSICAL": 0.15,
        "CREATIVE_PROBLEM_SOLVING": 0.12,
        "CLIENT_RELATIONS": 0.10,
        "VERBAL_COMM": 0.08,
        "PROCESS_MONITORING": 0.08,
        "SAFETY_MONITORING": 0.07,
        "FILING_RECORDS": 0.07,
        "QUALITY_INSPECTION": 0.05,
        "WRITING_REPORTS": 0.03,
    },
    reference_score=12.0,
    reference_source="F&O (est.)"
))


# =============================================================================
# FONCTIONS UTILITAIRES
# =============================================================================

def get_jobs_by_sector(sector: str) -> List[Job]:
    """Retourne tous les emplois d'un secteur donné."""
    return [j for j in JOBS.values() if j.sector == sector]


def get_all_jobs() -> List[Job]:
    """Retourne tous les emplois."""
    return list(JOBS.values())


def get_job(job_id: str) -> Job:
    """Retourne un emploi par son ID."""
    return JOBS[job_id]


def validate_all_jobs():
    """Vérifie que tous les poids de tâches somment à 1.0 et que les tâches existent."""
    from task_taxonomy import TASKS
    errors = []
    for job_id, job in JOBS.items():
        total = sum(job.task_weights.values())
        if abs(total - 1.0) > 0.01:
            errors.append(f"{job_id}: poids total = {total:.3f} (devrait être 1.0)")
        for task_id in job.task_weights:
            if task_id not in TASKS:
                errors.append(f"{job_id}: tâche inconnue '{task_id}'")
    return errors


if __name__ == "__main__":
    errors = validate_all_jobs()
    if errors:
        print("ERREURS DE VALIDATION:")
        for e in errors:
            print(f"  ✗ {e}")
    else:
        print(f"✓ {len(JOBS)} emplois validés dans {len(SECTORS)} secteurs")

    for sector_id, sector_name in SECTORS.items():
        jobs = get_jobs_by_sector(sector_id)
        if jobs:
            print(f"\n{sector_name}: {len(jobs)} emplois")
            for j in jobs:
                print(f"  - {j.name} ({len(j.task_weights)} tâches)")
