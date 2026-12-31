"""Compare les prédictions de llmfit aux mesures de mesurer.sh, résumées dans mesures.json.

    uv run --no-project banc-essai/llmfit/comparer.py

Ne charge aucun modèle : llmfit calcule à partir de son catalogue.
"""

import json
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
LLMFIT = ICI.parents[1] / "service/llmfit.sh"
CARTE = ["--memory", "16380M"]  # carte entière : sinon llmfit juge sur la mémoire libre du moment


def llmfit(*arguments, reglages=CARTE):
    sortie = subprocess.run([str(LLMFIT), *reglages, "--json", *arguments], capture_output=True, text=True, check=True)
    return json.loads(sortie.stdout)


def ecart(predit, mesure):
    return f"{(predit - mesure) / mesure * 100:+.0f} %"


def nombre(x):
    return f"{x:,.0f}".replace(",", " ")


def comparaison():
    """Une ligne par modèle : mesures, puis mémoire (Mio) et vitesse (jetons/s) prédites au même réglage."""
    lignes = []
    for m in json.loads((ICI / "mesures.json").read_text()):
        if "partage" in m:  # couches au processeur : --ram choisi pour que llmfit retienne la même quantification
            info = llmfit("info", m["modele"], reglages=m["partage"])["models"][0]
            assert info["best_quant"] == m["quant"]
            memoire, vitesse = info["memory_required_gb"], info["estimated_tps"]
        else:
            plan = llmfit("plan", m["modele"], "--context", str(m["contexte"]), "--quant", m["quant"], "--kv-quant", "q8_0")
            memoire = plan["minimum"]["vram_gb"]
            vitesse = next(p for p in plan["run_paths"] if p["path"] == "gpu")["estimated_tps"]
        lignes.append({**m, "memoire_predite": memoire * 1024, "vitesse_predite": vitesse})  # les « GB » sont des Gio
    return lignes


def main():
    lignes = comparaison()
    print("## Même réglage que le serveur\n")
    print("| Modèle | Quantification | Mémoire prédite, Mio | Mesurée | Écart | Écart, sans module d'image "
          "| Vitesse prédite, jetons/s | Mesurée | Écart |")
    print("|---|---|---|---|---|---|---|---|---|")
    for m in lignes:
        p, v, texte = m["memoire_predite"], m["vitesse_predite"], m.get("memoire_texte_mio")
        print(f"| {m['nom']} | {m['quant']} | {nombre(p)} | {nombre(m['memoire_mio'])} | {ecart(p, m['memoire_mio'])} "
              f"| {ecart(p, texte) if texte else 'pas de module'} | {v:.1f} | {m['vitesse']} | {ecart(v, m['vitesse'])} |")

    print("\n## Sans rien régler (`llmfit info`)\n")
    print("| Modèle | Quantification choisie | Mémoire prédite, Mio | Écart | Vitesse prédite | Écart | Verdict |")
    print("|---|---|---|---|---|---|---|")
    for m in lignes[:3]:
        i = llmfit("info", m["modele"])["models"][0]
        p = i["memory_required_gb"] * 1024
        print(f"| {m['nom']} | {i['best_quant']} | {nombre(p)} | {ecart(p, m['memoire_mio'])} | {i['estimated_tps']:.1f} "
              f"| {ecart(i['estimated_tps'], m['vitesse'])} | {i['fit_level']} |")

    print("\n## Taille du fichier\n")
    print("| Modèle | Prédite, Go | Réelle, Go | Écart |")
    print("|---|---|---|---|")
    for m in lignes:
        d = llmfit("plan", m["modele"], "--context", "4096", "--quant", m["quant"])["disk_size_gb"]
        reel = m["fichier_octets"] / 1e9
        print(f"| {m['nom']}, {m['quant']} | {d:.2f} | {reel:.2f} | {ecart(d, reel)} |")


if __name__ == "__main__":
    main()
