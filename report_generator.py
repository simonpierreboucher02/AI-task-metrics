"""
Générateur de rapports et visualisations pour l'indice d'automatisation AI.

Produit:
- Tableau de bord complet en console
- Graphiques matplotlib (barres, heatmap, scatter)
- Export CSV des données
"""

import csv
import os
from automation_engine import (
    compute_all_scores, compute_sector_scores, compute_task_impact,
    get_top_automatable_jobs, get_least_automatable_jobs, get_job_detail,
    classify_risk, JobScore, SectorScore
)
from task_taxonomy import TASKS, TASK_CATEGORIES, get_category_avg_score
from job_database import JOBS, SECTORS


# =============================================================================
# RAPPORT CONSOLE
# =============================================================================

def print_header(title: str, width: int = 90):
    print(f"\n{'=' * width}")
    print(f"  {title}")
    print(f"{'=' * width}")


def print_subheader(title: str, width: int = 90):
    print(f"\n  {'─' * (width - 4)}")
    print(f"  {title}")
    print(f"  {'─' * (width - 4)}")


def generate_console_report():
    """Génère un rapport complet en console."""

    all_scores = compute_all_scores()
    sector_scores = compute_sector_scores()
    task_impacts = compute_task_impact()

    # --- EN-TÊTE ---
    print("\n" + "█" * 90)
    print("█" + " " * 88 + "█")
    print("█" + "INDICE D'AUTOMATISATION AI DES EMPLOIS".center(88) + "█")
    print("█" + "Basé sur la recherche académique et industrielle".center(88) + "█")
    print("█" + " " * 88 + "█")
    print("█" * 90)

    # --- STATISTIQUES GLOBALES ---
    print_header("STATISTIQUES GLOBALES")
    avg_all = sum(s.ai_score for s in all_scores) / len(all_scores)
    scores_sorted = sorted([s.ai_score for s in all_scores])
    n = len(scores_sorted)
    median = scores_sorted[n // 2] if n % 2 == 1 else (scores_sorted[n // 2 - 1] + scores_sorted[n // 2]) / 2

    risk_counts = {}
    for s in all_scores:
        risk_counts[s.risk_level] = risk_counts.get(s.risk_level, 0) + 1

    print(f"""
  Emplois analysés:          {len(all_scores)}
  Tâches dans la taxonomie:  {len(TASKS)}
  Secteurs couverts:         {len(SECTORS)}
  Catégories de tâches:      {len(TASK_CATEGORIES)}

  Score moyen d'automatisation:  {avg_all:.1f}%
  Score médian:                  {median:.1f}%
  Score minimum:                 {scores_sorted[0]:.1f}% ({[s.job_name for s in all_scores if s.ai_score == scores_sorted[0]][0]})
  Score maximum:                 {scores_sorted[-1]:.1f}% ({[s.job_name for s in all_scores if s.ai_score == scores_sorted[-1]][0]})

  Distribution par risque:
    Tres Eleve (>=75%): {risk_counts.get('Tres Eleve', 0):3} emplois  {'█' * risk_counts.get('Tres Eleve', 0)}
    Eleve (55-74%):     {risk_counts.get('Eleve', 0):3} emplois  {'█' * risk_counts.get('Eleve', 0)}
    Modere (35-54%):    {risk_counts.get('Modere', 0):3} emplois  {'█' * risk_counts.get('Modere', 0)}
    Bas (<35%):         {risk_counts.get('Bas', 0):3} emplois  {'█' * risk_counts.get('Bas', 0)}
""")

    # --- SCORES PAR CATÉGORIE DE TÂCHE ---
    print_header("SCORES AI PAR CATÉGORIE DE TÂCHE")
    cat_scores = [(cat_id, cat_name, get_category_avg_score(cat_id))
                  for cat_id, cat_name in TASK_CATEGORIES.items()]
    cat_scores.sort(key=lambda x: x[2], reverse=True)

    for cat_id, cat_name, avg in cat_scores:
        bar = "█" * int(avg / 2) + "░" * (50 - int(avg / 2))
        print(f"  {avg:5.1f}% |{bar}| {cat_name}")

    # --- CLASSEMENT PAR SECTEUR ---
    print_header("CLASSEMENT PAR SECTEUR (score moyen d'automatisation)")
    print(f"  {'Secteur':<40} {'Moy':>5} {'Min':>5} {'Med':>5} {'Max':>5} {'N':>3} {'Hi':>3} {'Lo':>3}")
    print(f"  {'─' * 80}")

    for ss in sector_scores:
        bar = "█" * int(ss.avg_score / 2.5) + "░" * (40 - int(ss.avg_score / 2.5))
        print(f"  {ss.sector_name:<40} {ss.avg_score:5.1f} {ss.min_score:5.1f} "
              f"{ss.median_score:5.1f} {ss.max_score:5.1f} {ss.job_count:3} "
              f"{ss.jobs_high_risk:3} {ss.jobs_low_risk:3}")

    # --- TOP 20 PLUS AUTOMATISABLES ---
    print_header("TOP 20 EMPLOIS LES PLUS AUTOMATISABLES")
    top = sorted(all_scores, key=lambda s: s.ai_score, reverse=True)[:20]
    for i, s in enumerate(top, 1):
        bar = "█" * int(s.ai_score / 2) + "░" * (50 - int(s.ai_score / 2))
        print(f"  {i:2}. {s.ai_score:5.1f}% |{bar}| {s.job_name}")
        print(f"      Secteur: {s.sector_name} | Risque: {s.risk_level}")

    # --- TOP 20 MOINS AUTOMATISABLES ---
    print_header("TOP 20 EMPLOIS LES MOINS AUTOMATISABLES")
    bottom = sorted(all_scores, key=lambda s: s.ai_score)[:20]
    for i, s in enumerate(bottom, 1):
        bar = "█" * int(s.ai_score / 2) + "░" * (50 - int(s.ai_score / 2))
        print(f"  {i:2}. {s.ai_score:5.1f}% |{bar}| {s.job_name}")
        print(f"      Secteur: {s.sector_name} | Risque: {s.risk_level}")

    # --- TÂCHES LES PLUS IMPACTANTES ---
    print_header("TOP 15 TÂCHES LES PLUS IMPACTANTES (contribution totale)")
    print(f"  {'Tâche':<45} {'AI%':>5} {'#Jobs':>6} {'PoidsMoy':>9} {'Contrib':>8}")
    print(f"  {'─' * 78}")
    for ti in task_impacts[:15]:
        print(f"  {ti.task_name:<45} {ti.task_ai_score:5.0f} {ti.jobs_using:6} "
              f"{ti.avg_weight:8.1%} {ti.total_contribution:8.1f}")

    # --- CLASSEMENT COMPLET ---
    print_header("CLASSEMENT COMPLET DE TOUS LES EMPLOIS")
    sorted_all = sorted(all_scores, key=lambda s: s.ai_score, reverse=True)
    print(f"  {'#':>3} {'Score':>6} {'Risque':<14} {'Emploi':<40} {'Secteur':<30}")
    print(f"  {'─' * 95}")
    for i, s in enumerate(sorted_all, 1):
        print(f"  {i:3} {s.ai_score:5.1f}% {s.risk_level:<14} {s.job_name:<40} {s.sector_name:<30}")


# =============================================================================
# GRAPHIQUES MATPLOTLIB
# =============================================================================

def generate_charts(output_dir: str = "output"):
    """Génère tous les graphiques et les sauvegarde."""
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches
    except ImportError:
        print("  [!] matplotlib non disponible. Installez avec: pip install matplotlib")
        return

    os.makedirs(output_dir, exist_ok=True)

    all_scores = compute_all_scores()
    sector_scores = compute_sector_scores()
    task_impacts = compute_task_impact()

    # Style
    plt.rcParams['figure.facecolor'] = '#0d1117'
    plt.rcParams['axes.facecolor'] = '#161b22'
    plt.rcParams['text.color'] = '#e6edf3'
    plt.rcParams['axes.labelcolor'] = '#e6edf3'
    plt.rcParams['xtick.color'] = '#8b949e'
    plt.rcParams['ytick.color'] = '#8b949e'
    plt.rcParams['font.size'] = 10

    def risk_color(score):
        if score >= 75:
            return '#f85149'
        elif score >= 55:
            return '#f0883e'
        elif score >= 35:
            return '#d29922'
        else:
            return '#3fb950'

    # --- 1. Distribution des scores (histogramme) ---
    fig, ax = plt.subplots(figsize=(14, 7))
    scores = [s.ai_score for s in all_scores]
    bins = range(0, 105, 5)
    n_vals, bin_edges, patches = ax.hist(scores, bins=bins, edgecolor='#30363d', linewidth=0.5)
    for patch, left_edge in zip(patches, bin_edges):
        patch.set_facecolor(risk_color(left_edge + 2.5))
    ax.set_xlabel("Score d'automatisation AI (%)", fontsize=12)
    ax.set_ylabel("Nombre d'emplois", fontsize=12)
    ax.set_title("Distribution des scores d'automatisation AI par emploi", fontsize=14, fontweight='bold')
    ax.axvline(x=sum(scores) / len(scores), color='#58a6ff', linestyle='--', linewidth=2, label=f'Moyenne: {sum(scores)/len(scores):.1f}%')
    legend_patches = [
        mpatches.Patch(color='#3fb950', label='Bas (<35%)'),
        mpatches.Patch(color='#d29922', label='Modere (35-54%)'),
        mpatches.Patch(color='#f0883e', label='Eleve (55-74%)'),
        mpatches.Patch(color='#f85149', label='Tres Eleve (>=75%)'),
    ]
    ax.legend(handles=legend_patches + [ax.get_lines()[0]], loc='upper right', facecolor='#21262d', edgecolor='#30363d')
    ax.grid(axis='y', alpha=0.2)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/01_distribution_scores.png", dpi=150)
    plt.close()
    print(f"  [+] 01_distribution_scores.png")

    # --- 2. Scores par secteur (barres horizontales) ---
    fig, ax = plt.subplots(figsize=(14, 10))
    sector_names = [ss.sector_name for ss in sector_scores]
    sector_avgs = [ss.avg_score for ss in sector_scores]
    sector_mins = [ss.min_score for ss in sector_scores]
    sector_maxs = [ss.max_score for ss in sector_scores]
    colors = [risk_color(avg) for avg in sector_avgs]

    y_pos = range(len(sector_names))
    bars = ax.barh(y_pos, sector_avgs, color=colors, edgecolor='#30363d', height=0.7)

    # Barres d'erreur (min-max)
    for i, (mn, mx) in enumerate(zip(sector_mins, sector_maxs)):
        ax.plot([mn, mx], [i, i], color='#8b949e', linewidth=1.5, zorder=5)
        ax.plot(mn, i, 'o', color='#3fb950', markersize=5, zorder=6)
        ax.plot(mx, i, 'o', color='#f85149', markersize=5, zorder=6)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(sector_names, fontsize=9)
    ax.set_xlabel("Score d'automatisation AI (%)", fontsize=12)
    ax.set_title("Score moyen d'automatisation par secteur (avec min-max)", fontsize=14, fontweight='bold')
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.2)

    for i, (bar, avg) in enumerate(zip(bars, sector_avgs)):
        ax.text(avg + 1, i, f'{avg:.1f}%', va='center', fontsize=9, color='#e6edf3')

    plt.tight_layout()
    plt.savefig(f"{output_dir}/02_scores_par_secteur.png", dpi=150)
    plt.close()
    print(f"  [+] 02_scores_par_secteur.png")

    # --- 3. Scores par catégorie de tâche ---
    fig, ax = plt.subplots(figsize=(14, 7))
    cat_data = [(cat_id, cat_name, get_category_avg_score(cat_id))
                for cat_id, cat_name in TASK_CATEGORIES.items()]
    cat_data.sort(key=lambda x: x[2], reverse=True)

    cat_names = [c[1] for c in cat_data]
    cat_avgs = [c[2] for c in cat_data]
    cat_colors = [risk_color(avg) for avg in cat_avgs]

    bars = ax.barh(range(len(cat_names)), cat_avgs, color=cat_colors, edgecolor='#30363d', height=0.7)
    ax.set_yticks(range(len(cat_names)))
    ax.set_yticklabels(cat_names, fontsize=10)
    ax.set_xlabel("Score moyen d'automatisation AI (%)", fontsize=12)
    ax.set_title("Automatisation AI par catégorie de tâche", fontsize=14, fontweight='bold')
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.2)

    for i, (bar, avg) in enumerate(zip(bars, cat_avgs)):
        ax.text(avg + 1, i, f'{avg:.1f}%', va='center', fontsize=10, color='#e6edf3')

    plt.tight_layout()
    plt.savefig(f"{output_dir}/03_scores_par_categorie_tache.png", dpi=150)
    plt.close()
    print(f"  [+] 03_scores_par_categorie_tache.png")

    # --- 4. Top 25 emplois (les plus et moins automatisables) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 12))

    # Plus automatisables
    top = sorted(all_scores, key=lambda s: s.ai_score, reverse=True)[:25]
    top_names = [f"{s.job_name}" for s in top]
    top_scores = [s.ai_score for s in top]
    top_colors = [risk_color(s) for s in top_scores]

    ax1.barh(range(len(top_names)), top_scores, color=top_colors, edgecolor='#30363d', height=0.7)
    ax1.set_yticks(range(len(top_names)))
    ax1.set_yticklabels(top_names, fontsize=8)
    ax1.set_xlabel("Score AI (%)")
    ax1.set_title("25 emplois les PLUS automatisables", fontsize=12, fontweight='bold')
    ax1.set_xlim(0, 100)
    ax1.invert_yaxis()
    ax1.grid(axis='x', alpha=0.2)
    for i, score in enumerate(top_scores):
        ax1.text(score + 0.5, i, f'{score:.1f}%', va='center', fontsize=7, color='#e6edf3')

    # Moins automatisables
    bottom = sorted(all_scores, key=lambda s: s.ai_score)[:25]
    bot_names = [f"{s.job_name}" for s in bottom]
    bot_scores = [s.ai_score for s in bottom]
    bot_colors = [risk_color(s) for s in bot_scores]

    ax2.barh(range(len(bot_names)), bot_scores, color=bot_colors, edgecolor='#30363d', height=0.7)
    ax2.set_yticks(range(len(bot_names)))
    ax2.set_yticklabels(bot_names, fontsize=8)
    ax2.set_xlabel("Score AI (%)")
    ax2.set_title("25 emplois les MOINS automatisables", fontsize=12, fontweight='bold')
    ax2.set_xlim(0, 100)
    ax2.invert_yaxis()
    ax2.grid(axis='x', alpha=0.2)
    for i, score in enumerate(bot_scores):
        ax2.text(score + 0.5, i, f'{score:.1f}%', va='center', fontsize=7, color='#e6edf3')

    plt.tight_layout()
    plt.savefig(f"{output_dir}/04_top_bottom_emplois.png", dpi=150)
    plt.close()
    print(f"  [+] 04_top_bottom_emplois.png")

    # --- 5. Scatter: Score calculé vs Score de référence (F&O) ---
    fig, ax = plt.subplots(figsize=(12, 10))
    ref_scores = [(s.ai_score, s.reference_score, s.job_name)
                  for s in all_scores if s.reference_score is not None]

    if ref_scores:
        calc = [r[0] for r in ref_scores]
        ref = [r[1] for r in ref_scores]
        names = [r[2] for r in ref_scores]

        ax.scatter(ref, calc, c=[risk_color(c) for c in calc], s=50, alpha=0.8, edgecolors='#30363d', linewidth=0.5)

        # Ligne de référence (y=x)
        ax.plot([0, 100], [0, 100], '--', color='#58a6ff', alpha=0.5, label='Ligne y=x (accord parfait)')

        ax.set_xlabel("Score de référence externe (Frey & Osborne, etc.) (%)", fontsize=12)
        ax.set_ylabel("Score calculé par notre modèle (%)", fontsize=12)
        ax.set_title("Comparaison: Score calculé vs Score de référence", fontsize=14, fontweight='bold')
        ax.set_xlim(-5, 105)
        ax.set_ylim(-5, 105)
        ax.legend(facecolor='#21262d', edgecolor='#30363d')
        ax.grid(alpha=0.2)

        # Annoter quelques points
        for x, y, name in ref_scores:
            if abs(x - y) > 30 or y > 85 or y < 20:
                ax.annotate(name, (y, x), fontsize=6, color='#8b949e',
                           ha='left', va='bottom', rotation=0)

    plt.tight_layout()
    plt.savefig(f"{output_dir}/05_calcule_vs_reference.png", dpi=150)
    plt.close()
    print(f"  [+] 05_calcule_vs_reference.png")

    # --- 6. Heatmap tâches par emploi (top 30 emplois) ---
    fig, ax = plt.subplots(figsize=(22, 14))

    sorted_jobs = sorted(all_scores, key=lambda s: s.ai_score, reverse=True)[:30]
    task_ids = sorted(TASKS.keys(), key=lambda t: TASKS[t].ai_score, reverse=True)

    # Construire la matrice
    matrix = []
    job_labels = []
    for js in sorted_jobs:
        job = JOBS[js.job_id]
        row = [job.task_weights.get(tid, 0) * 100 for tid in task_ids]
        matrix.append(row)
        job_labels.append(f"{js.job_name} ({js.ai_score:.0f}%)")

    import numpy as np
    matrix = np.array(matrix)

    # Filtrer les tâches qui ont au moins un emploi avec un poids > 0
    mask = matrix.sum(axis=0) > 0
    filtered_tasks = [tid for tid, m in zip(task_ids, mask) if m]
    filtered_matrix = matrix[:, mask]
    task_labels = [TASKS[tid].name[:25] for tid in filtered_tasks]

    im = ax.imshow(filtered_matrix, cmap='YlOrRd', aspect='auto', vmin=0, vmax=50)
    ax.set_xticks(range(len(task_labels)))
    ax.set_xticklabels(task_labels, rotation=90, fontsize=6)
    ax.set_yticks(range(len(job_labels)))
    ax.set_yticklabels(job_labels, fontsize=7)
    ax.set_title("Heatmap: Composition en tâches des 30 emplois les plus automatisables (%)", fontsize=13, fontweight='bold')

    cbar = plt.colorbar(im, ax=ax, shrink=0.6)
    cbar.set_label("Poids de la tâche (%)", fontsize=10)

    plt.tight_layout()
    plt.savefig(f"{output_dir}/06_heatmap_taches_emplois.png", dpi=150)
    plt.close()
    print(f"  [+] 06_heatmap_taches_emplois.png")

    print(f"\n  Tous les graphiques ont été sauvegardés dans '{output_dir}/'")


# =============================================================================
# EXPORT CSV
# =============================================================================

def export_csv(output_dir: str = "output"):
    """Exporte les données en fichiers CSV."""
    os.makedirs(output_dir, exist_ok=True)

    all_scores = compute_all_scores()
    sector_scores = compute_sector_scores()
    task_impacts = compute_task_impact()

    # --- 1. Scores des emplois ---
    with open(f"{output_dir}/emplois_scores.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "ID", "Emploi (FR)", "Emploi (EN)", "Secteur",
            "Score AI (%)", "Niveau de risque",
            "Score Reference (%)", "Source Reference"
        ])
        for s in sorted(all_scores, key=lambda x: x.ai_score, reverse=True):
            writer.writerow([
                s.job_id, s.job_name, s.job_name_en, s.sector_name,
                f"{s.ai_score:.1f}", s.risk_level,
                f"{s.reference_score:.1f}" if s.reference_score else "",
                s.reference_source
            ])
    print(f"  [+] emplois_scores.csv ({len(all_scores)} emplois)")

    # --- 2. Taxonomie des tâches ---
    with open(f"{output_dir}/taches_taxonomie.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "ID", "Tache (FR)", "Tache (EN)", "Categorie", "Score AI (%)", "Sources"
        ])
        for task in sorted(TASKS.values(), key=lambda t: t.ai_score, reverse=True):
            writer.writerow([
                task.id, task.name, task.name_en,
                TASK_CATEGORIES.get(task.category, task.category),
                f"{task.ai_score:.0f}", task.sources
            ])
    print(f"  [+] taches_taxonomie.csv ({len(TASKS)} taches)")

    # --- 3. Composition détaillée des emplois ---
    with open(f"{output_dir}/emplois_composition.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Emploi", "Secteur", "Tache", "Poids (%)",
            "AI Score Tache (%)", "Contribution (pp)"
        ])
        for s in sorted(all_scores, key=lambda x: x.ai_score, reverse=True):
            job = JOBS[s.job_id]
            for task_id, contrib in sorted(s.task_contributions.items(), key=lambda x: x[1], reverse=True):
                task = TASKS[task_id]
                writer.writerow([
                    s.job_name, s.sector_name, task.name,
                    f"{job.task_weights[task_id] * 100:.0f}",
                    f"{task.ai_score:.0f}", f"{contrib:.1f}"
                ])
    print(f"  [+] emplois_composition.csv")

    # --- 4. Scores par secteur ---
    with open(f"{output_dir}/secteurs_scores.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Secteur", "Score Moyen (%)", "Score Min (%)", "Score Median (%)",
            "Score Max (%)", "Nb Emplois", "Risque Eleve", "Risque Bas"
        ])
        for ss in sector_scores:
            writer.writerow([
                ss.sector_name, f"{ss.avg_score:.1f}", f"{ss.min_score:.1f}",
                f"{ss.median_score:.1f}", f"{ss.max_score:.1f}",
                ss.job_count, ss.jobs_high_risk, ss.jobs_low_risk
            ])
    print(f"  [+] secteurs_scores.csv ({len(sector_scores)} secteurs)")

    print(f"\n  Tous les CSV ont été exportés dans '{output_dir}/'")


if __name__ == "__main__":
    generate_console_report()
