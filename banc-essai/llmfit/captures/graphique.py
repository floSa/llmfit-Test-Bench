"""Graphique « prédit contre mesuré » du README, à partir de comparer.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comparer import comparaison  # noqa: E402

PREDIT, MESURE, ENCRE, GRIS = "#257de0", "#f47230", "#191919", "#666666"
NOMS = {"chat": ["Qwen3.5 4B"], "e4b": ["Gemma 4 E4B"], "26b-lite": ["Gemma 4 26B"],
        "26b": ["Gemma 4 26B", "partagé avec le processeur"]}


def barre(x, y, largeur, couleur, valeur):
    d = f"M{x},{y} h{largeur - 4:.1f} q4,0 4,4 v10 q0,4 -4,4 h-{largeur - 4:.1f} z"
    return f'<path d="{d}" fill="{couleur}"/><text x="{x + largeur + 7:.1f}" y="{y + 14}" fill="{ENCRE}">{valeur}</text>'


def page_graphique():
    lignes, s = comparaison(), []
    panneaux = [(250, "Mémoire de la carte (Go)", 300 / 16, lambda m, c: m["memoire_predite" if c else "memoire_mio"] / 1024),
                (650, "Vitesse (jetons par seconde)", 290 / 75, lambda m, c: m["vitesse_predite" if c else "vitesse"])]
    s.append(f'<text x="24" y="38" font-size="20" font-weight="700" fill="{ENCRE}">Ce que llmfit annonce, ce que la carte montre</text>')
    for x, couleur, nom in ((24, PREDIT, "annoncé par llmfit"), (190, MESURE, "mesuré")):
        s.append(f'<rect x="{x}" y="56" width="14" height="14" rx="3" fill="{couleur}"/>'
                 f'<text x="{x + 21}" y="68" fill="{GRIS}">{nom}</text>')
    for x, titre, echelle, valeur in panneaux:
        s.append(f'<text x="{x}" y="106" font-weight="700" fill="{ENCRE}">{titre}</text>'
                 f'<line x1="{x}" y1="118" x2="{x}" y2="410" stroke="#c9c9c9"/>')
        for i, m in enumerate(lignes):
            y = 130 + i * 72
            for j, (couleur, predit) in enumerate(((PREDIT, True), (MESURE, False))):
                v = valeur(m, predit)
                texte = f"{v:.1f}" if "Go" in titre else f"{v:.0f}"
                s.append(barre(x, y + j * 20, v * echelle, couleur, texte.replace(".", ",")))
    for i, m in enumerate(lignes):
        for j, t in enumerate(NOMS[m["essai"]]):
            s.append(f'<text x="236" y="{154 + i * 72 + j * 18}" text-anchor="end" fill="{ENCRE if j == 0 else GRIS}"'
                     f' font-size="{15 if j == 0 else 13}">{t}</text>')
    return ('<body style="margin:0"><svg width="1000" height="424" style="background:#fff;display:block" '
            f'font-family="DejaVu Sans, sans-serif" font-size="15">{"".join(s)}</svg></body>')
