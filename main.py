#!/usr/bin/env python3
"""
=============================================================================
INDICE D'AUTOMATISATION AI DES EMPLOIS
=============================================================================

Système complet de mesure de l'automatisation AI par emploi, basé sur:
- Une taxonomie de 50 tâches professionnelles universelles
- Des scores AI fondés sur la recherche académique et industrielle
- 85+ emplois couvrant 19 secteurs économiques
- Un moteur de calcul par composition pondérée de tâches

Sources académiques:
- OpenAI/UPenn "GPTs are GPTs" (2023): Exposition LLM par occupation
- McKinsey Global Institute (2017, 2023): Potentiel d'automatisation par activité
- World Economic Forum Future of Jobs Report (2023, 2025)
- O*NET (US Dept of Labor): Taxonomie des activités de travail
- Frey & Osborne (Oxford, 2013): Probabilité de computerisation
- Brookings / Felten-Raj-Seamans AIOE (2021)
- OECD Employment Outlook (2023)
- Goldman Sachs (2023): Exposition AI par secteur
- PwC "Will Robots Really Steal Our Jobs?"

Usage:
    python main.py                  # Rapport complet
    python main.py --job LAWYER     # Détail d'un emploi
    python main.py --charts         # Générer les graphiques
    python main.py --csv            # Exporter en CSV
    python main.py --all            # Tout générer
    python main.py --tasks          # Afficher la taxonomie des tâches
    python main.py --custom         # Créer un emploi personnalisé
=============================================================================
"""

import sys
import os

# Ajouter le répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from task_taxonomy import print_taxonomy_summary, TASKS, TASK_CATEGORIES
from job_database import JOBS, SECTORS, validate_all_jobs
from automation_engine import (
    compute_all_scores, compute_job_score, get_job_detail,
    create_custom_job, get_top_automatable_jobs, get_least_automatable_jobs,
)
from report_generator import generate_console_report, generate_charts, export_csv


def print_usage():
    print(__doc__)
    print("\nEmplois disponibles (--job ID):")
    for sector_id, sector_name in SECTORS.items():
        jobs = [j for j in JOBS.values() if j.sector == sector_id]
        if jobs:
            print(f"\n  {sector_name}:")
            for j in jobs:
                print(f"    {j.id:<30} {j.name}")


def run_validation():
    """Valide l'intégrité de la base de données."""
    print("\n  Validation de la base de données...")
    errors = validate_all_jobs()
    if errors:
        print(f"\n  ERREURS ({len(errors)}):")
        for e in errors:
            print(f"    [x] {e}")
        return False
    else:
        print(f"  [OK] {len(JOBS)} emplois valides")
        print(f"  [OK] {len(TASKS)} taches dans la taxonomie")
        print(f"  [OK] {len(SECTORS)} secteurs")
        print(f"  [OK] {len(TASK_CATEGORIES)} categories de taches")
        return True


def run_custom_job_interactive():
    """Mode interactif pour créer un emploi personnalisé."""
    print("\n" + "=" * 70)
    print("  CRÉER UN EMPLOI PERSONNALISÉ")
    print("=" * 70)
    print("\n  Tâches disponibles:")
    print(f"  {'ID':<30} {'Tâche':<40} {'AI%':>5}")
    print(f"  {'─' * 78}")
    for cat_id, cat_name in TASK_CATEGORIES.items():
        print(f"\n  [{cat_name}]")
        for task in sorted(
            [t for t in TASKS.values() if t.category == cat_id],
            key=lambda t: t.ai_score, reverse=True
        ):
            print(f"  {task.id:<30} {task.name:<40} {task.ai_score:>5.0f}%")

    print(f"\n  {'─' * 78}")
    print("  Entrez les tâches et leurs poids (ex: SOFTWARE_DEV=40, DATA_ANALYSIS=30)")
    print("  Les poids seront normalisés automatiquement.")
    print("  Tapez 'done' quand vous avez terminé.\n")

    task_weights = {}
    while True:
        try:
            entry = input("  > ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if entry.lower() in ('done', 'quit', 'exit', ''):
            break

        parts = entry.replace(',', ' ').split()
        for part in parts:
            if '=' in part:
                tid, weight = part.split('=', 1)
                tid = tid.strip().upper()
                try:
                    w = float(weight.strip())
                    if tid in TASKS:
                        task_weights[tid] = w
                        print(f"    + {TASKS[tid].name}: {w}")
                    else:
                        print(f"    [!] Tâche inconnue: {tid}")
                except ValueError:
                    print(f"    [!] Poids invalide: {weight}")

    if task_weights:
        name = input("\n  Nom de l'emploi: ").strip() or "Emploi Personnalisé"
        score = create_custom_job(name, task_weights)

        print(f"\n{'=' * 70}")
        print(f"  {score.job_name}")
        print(f"{'=' * 70}")
        bar = "█" * int(score.ai_score / 2) + "░" * (50 - int(score.ai_score / 2))
        print(f"\n  SCORE D'AUTOMATISATION AI: {score.ai_score:.1f}%")
        print(f"  |{bar}|")
        print(f"  Niveau de risque: {score.risk_level}")

        # Comparer avec les emplois existants
        all_scores = sorted(compute_all_scores(), key=lambda s: s.ai_score)
        position = sum(1 for s in all_scores if s.ai_score < score.ai_score) + 1
        print(f"\n  Position dans le classement: {position}/{len(all_scores)+1}")
        print(f"  Plus automatisable que {(position-1)/len(all_scores)*100:.0f}% des emplois de la base")

        # Voisins les plus proches
        print(f"\n  Emplois avec un score similaire:")
        for s in all_scores:
            if abs(s.ai_score - score.ai_score) < 5:
                print(f"    {s.ai_score:5.1f}% - {s.job_name} ({s.sector_name})")


def main():
    args = sys.argv[1:]

    if not args:
        # Rapport par défaut
        if not run_validation():
            return
        generate_console_report()
        return

    if '--help' in args or '-h' in args:
        print_usage()
        return

    if '--validate' in args:
        run_validation()
        return

    if '--tasks' in args:
        print_taxonomy_summary()
        return

    if '--job' in args:
        idx = args.index('--job')
        if idx + 1 < len(args):
            job_id = args[idx + 1].upper()
            if job_id in JOBS:
                print(get_job_detail(job_id))
            else:
                print(f"  [!] Emploi inconnu: {job_id}")
                print("  Utilisez --help pour voir la liste des emplois disponibles.")
        else:
            print("  [!] Spécifiez un ID d'emploi après --job")
        return

    if '--charts' in args:
        print("\n  Génération des graphiques...")
        generate_charts()
        return

    if '--csv' in args:
        print("\n  Export CSV...")
        export_csv()
        return

    if '--custom' in args:
        run_custom_job_interactive()
        return

    if '--all' in args:
        if not run_validation():
            return
        generate_console_report()
        print("\n\n  Génération des graphiques...")
        generate_charts()
        print("\n  Export CSV...")
        export_csv()
        return

    print(f"  [!] Option inconnue: {' '.join(args)}")
    print("  Utilisez --help pour l'aide.")


if __name__ == "__main__":
    main()
