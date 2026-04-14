"""
Moteur de calcul de l'indice d'automatisation AI des emplois.

Formule principale:
    Job_AI_Score = SUM(task_weight_i * task_ai_score_i) pour toutes les tâches de l'emploi

Le score résultant (0-100%) représente la proportion théorique du travail
d'un emploi qui peut être réalisée par l'IA avec les technologies actuelles (2024-2025).
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
from task_taxonomy import TASKS, TASK_CATEGORIES, get_tasks_by_category, get_category_avg_score
from job_database import JOBS, SECTORS, get_jobs_by_sector


@dataclass
class JobScore:
    """Score d'automatisation calculé pour un emploi."""
    job_id: str
    job_name: str
    job_name_en: str
    sector: str
    sector_name: str
    ai_score: float  # Score calculé 0-100
    reference_score: Optional[float]  # Score de référence externe
    reference_source: str
    task_contributions: Dict[str, float]  # task_id -> contribution au score
    risk_level: str  # Bas, Modéré, Élevé, Très Élevé


@dataclass
class SectorScore:
    """Score d'automatisation agrégé pour un secteur."""
    sector_id: str
    sector_name: str
    avg_score: float
    min_score: float
    max_score: float
    median_score: float
    job_count: int
    jobs_high_risk: int  # Score >= 70
    jobs_low_risk: int   # Score < 30


@dataclass
class TaskImpact:
    """Impact d'une tâche sur l'ensemble des emplois."""
    task_id: str
    task_name: str
    task_ai_score: float
    jobs_using: int
    avg_weight: float
    total_contribution: float  # Somme des contributions à tous les emplois


def classify_risk(score: float) -> str:
    """Classifie le niveau de risque d'automatisation."""
    if score >= 75:
        return "Tres Eleve"
    elif score >= 55:
        return "Eleve"
    elif score >= 35:
        return "Modere"
    else:
        return "Bas"


def compute_job_score(job_id: str) -> JobScore:
    """Calcule le score d'automatisation AI d'un emploi."""
    job = JOBS[job_id]
    task_contributions = {}
    total_score = 0.0

    for task_id, weight in job.task_weights.items():
        task = TASKS[task_id]
        contribution = weight * task.ai_score
        task_contributions[task_id] = contribution
        total_score += contribution

    return JobScore(
        job_id=job.id,
        job_name=job.name,
        job_name_en=job.name_en,
        sector=job.sector,
        sector_name=SECTORS.get(job.sector, job.sector),
        ai_score=total_score,
        reference_score=job.reference_score,
        reference_source=job.reference_source,
        task_contributions=task_contributions,
        risk_level=classify_risk(total_score),
    )


def compute_all_scores() -> List[JobScore]:
    """Calcule les scores pour tous les emplois."""
    return [compute_job_score(job_id) for job_id in JOBS]


def compute_sector_scores() -> List[SectorScore]:
    """Calcule les scores agrégés par secteur."""
    all_scores = compute_all_scores()
    sector_scores = []

    for sector_id, sector_name in SECTORS.items():
        sector_jobs = [s for s in all_scores if s.sector == sector_id]
        if not sector_jobs:
            continue

        scores = sorted([j.ai_score for j in sector_jobs])
        n = len(scores)
        median = scores[n // 2] if n % 2 == 1 else (scores[n // 2 - 1] + scores[n // 2]) / 2

        sector_scores.append(SectorScore(
            sector_id=sector_id,
            sector_name=sector_name,
            avg_score=sum(scores) / n,
            min_score=min(scores),
            max_score=max(scores),
            median_score=median,
            job_count=n,
            jobs_high_risk=sum(1 for s in scores if s >= 70),
            jobs_low_risk=sum(1 for s in scores if s < 30),
        ))

    return sorted(sector_scores, key=lambda s: s.avg_score, reverse=True)


def compute_task_impact() -> List[TaskImpact]:
    """Analyse l'impact de chaque tâche sur l'ensemble des emplois."""
    all_scores = compute_all_scores()
    task_impacts = {}

    for task_id, task in TASKS.items():
        jobs_using = 0
        total_weight = 0.0
        total_contrib = 0.0

        for score in all_scores:
            if task_id in score.task_contributions:
                jobs_using += 1
                job = JOBS[score.job_id]
                total_weight += job.task_weights[task_id]
                total_contrib += score.task_contributions[task_id]

        if jobs_using > 0:
            task_impacts[task_id] = TaskImpact(
                task_id=task_id,
                task_name=task.name,
                task_ai_score=task.ai_score,
                jobs_using=jobs_using,
                avg_weight=total_weight / jobs_using,
                total_contribution=total_contrib,
            )

    return sorted(task_impacts.values(), key=lambda t: t.total_contribution, reverse=True)


def get_top_automatable_jobs(n: int = 10) -> List[JobScore]:
    """Retourne les N emplois les plus automatisables."""
    return sorted(compute_all_scores(), key=lambda s: s.ai_score, reverse=True)[:n]


def get_least_automatable_jobs(n: int = 10) -> List[JobScore]:
    """Retourne les N emplois les moins automatisables."""
    return sorted(compute_all_scores(), key=lambda s: s.ai_score)[:n]


def get_job_detail(job_id: str) -> str:
    """Retourne une analyse détaillée d'un emploi."""
    score = compute_job_score(job_id)
    job = JOBS[job_id]

    lines = []
    lines.append(f"\n{'=' * 70}")
    lines.append(f"  {score.job_name} ({score.job_name_en})")
    lines.append(f"  Secteur: {score.sector_name}")
    lines.append(f"{'=' * 70}")

    # Score principal
    bar = "█" * int(score.ai_score / 2) + "░" * (50 - int(score.ai_score / 2))
    lines.append(f"\n  SCORE D'AUTOMATISATION AI: {score.ai_score:.1f}%")
    lines.append(f"  |{bar}|")
    lines.append(f"  Niveau de risque: {score.risk_level}")

    if score.reference_score is not None:
        lines.append(f"  Score de référence ({score.reference_source}): {score.reference_score:.1f}%")

    # Décomposition par tâche
    lines.append(f"\n  {'─' * 66}")
    lines.append(f"  DÉCOMPOSITION PAR TÂCHE:")
    lines.append(f"  {'─' * 66}")
    lines.append(f"  {'Tâche':<40} {'Poids':>6} {'AI%':>5} {'Contrib':>8}")
    lines.append(f"  {'─' * 66}")

    sorted_tasks = sorted(
        score.task_contributions.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for task_id, contrib in sorted_tasks:
        task = TASKS[task_id]
        weight = job.task_weights[task_id]
        lines.append(
            f"  {task.name:<40} {weight:>5.0%} {task.ai_score:>5.0f}% {contrib:>7.1f}pp"
        )

    lines.append(f"  {'─' * 66}")
    lines.append(f"  {'TOTAL':<40} {'100%':>6} {'':>5} {score.ai_score:>7.1f}%")

    return "\n".join(lines)


def create_custom_job(name: str, task_weights: Dict[str, float]) -> JobScore:
    """Permet de créer un emploi personnalisé et d'obtenir son score."""
    total_weight = sum(task_weights.values())
    if abs(total_weight - 1.0) > 0.01:
        # Normaliser les poids
        task_weights = {k: v / total_weight for k, v in task_weights.items()}

    # Créer un job temporaire
    temp_job = type('Job', (), {
        'id': 'CUSTOM',
        'name': name,
        'name_en': name,
        'sector': 'CUSTOM',
        'task_weights': task_weights,
        'reference_score': None,
        'reference_source': '',
    })()

    task_contributions = {}
    total_score = 0.0

    for task_id, weight in task_weights.items():
        if task_id not in TASKS:
            raise ValueError(f"Tâche inconnue: {task_id}")
        task = TASKS[task_id]
        contribution = weight * task.ai_score
        task_contributions[task_id] = contribution
        total_score += contribution

    return JobScore(
        job_id='CUSTOM',
        job_name=name,
        job_name_en=name,
        sector='CUSTOM',
        sector_name='Personnalisé',
        ai_score=total_score,
        reference_score=None,
        reference_source='',
        task_contributions=task_contributions,
        risk_level=classify_risk(total_score),
    )


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("  TOP 15 EMPLOIS LES PLUS AUTOMATISABLES")
    print("=" * 70)
    for i, s in enumerate(get_top_automatable_jobs(15), 1):
        bar = "█" * int(s.ai_score / 2.5) + "░" * (40 - int(s.ai_score / 2.5))
        ref = f" (Réf {s.reference_source}: {s.reference_score:.0f}%)" if s.reference_score else ""
        print(f"  {i:2}. {s.ai_score:5.1f}% |{bar}| {s.job_name}{ref}")

    print("\n" + "=" * 70)
    print("  TOP 15 EMPLOIS LES MOINS AUTOMATISABLES")
    print("=" * 70)
    for i, s in enumerate(get_least_automatable_jobs(15), 1):
        bar = "█" * int(s.ai_score / 2.5) + "░" * (40 - int(s.ai_score / 2.5))
        ref = f" (Réf {s.reference_source}: {s.reference_score:.0f}%)" if s.reference_score else ""
        print(f"  {i:2}. {s.ai_score:5.1f}% |{bar}| {s.job_name}{ref}")
