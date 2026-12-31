"""Compare les prédictions de llmfit aux mesures déjà faites sur cette machine (mesures.json).

    python3 scripts/comparer.py

Ne charge aucun modèle : llmfit calcule à partir de son catalogue.
"""

import json
import subprocess
from pathlib import Path

ICI = Path(__file__).parent


# La carte entière, fixée : sinon llmfit juge sur la mémoire libre du moment (autres modèles chargés).
CARTE = ["--memory", "16380M"]


def llmfit(*arguments):
    sortie = subprocess.run([str(ICI / "llmfit.sh"), *CARTE, "--json", *arguments], capture_output=True, text=True, check=True)
    return json.loads(sortie.stdout)


def ecart(predit, mesure):
    return f"{(predit - mesure) / mesure * 100:+.0f} %"


def nombre(x):
    return f"{x:,.0f}".replace(",", " ")


def main():
    mesures = json.loads((ICI / "mesures.json").read_text())
    print("## Même réglage que le service (quantification, contexte, cache en q8_0)\n")
    print("| Modèle | Mémoire prédite, Mio | Mesurée, Mio | Écart | Écart, module d'image retiré "
          "| Vitesse prédite, jetons/s | Mesurée | Écart |")
    print("|---|---|---|---|---|---|---|---|")
    for m in mesures:
        plan = llmfit("plan", m["modele"], "--context", str(m["contexte"]), "--quant", m["quant"], "--kv-quant", "q8_0")
        memoire = plan["minimum"]["vram_gb"] * 1024  # les « GB » de mémoire de llmfit sont des Gio
        vitesse = next(p for p in plan["run_paths"] if p["path"] == "gpu")["estimated_tps"]
        module = m["module_image_octets"] / 2**20
        sans_module = ecart(memoire, m["memoire_mio"] - module) if module else "pas de module"
        print(f"| {m['nom']} | {nombre(memoire)} | {nombre(m['memoire_mio'])} | {ecart(memoire, m['memoire_mio'])} "
              f"| {sans_module} | {vitesse:.1f} | {m['vitesse']} | {ecart(vitesse, m['vitesse'])} |")

    print("\n## Sans rien régler (`llmfit info`)\n")
    print("| Modèle | Quantification choisie par llmfit | Mémoire prédite, Mio | Écart "
          "| Vitesse prédite | Écart | Verdict |")
    print("|---|---|---|---|---|---|---|")
    for m in mesures:
        info = llmfit("info", m["modele"])["models"][0]
        memoire = info["memory_required_gb"] * 1024
        print(f"| {m['nom']} | {info['best_quant']} | {nombre(memoire)} | {ecart(memoire, m['memoire_mio'])} "
              f"| {info['estimated_tps']:.1f} | {ecart(info['estimated_tps'], m['vitesse'])} | {info['fit_level']} |")

    print("\n## Taille du fichier (vérifiable sans carte)\n")
    print("| Modèle | Prédite, Go | Fichier présent, Go | Écart |")
    print("|---|---|---|---|")
    gros = {"nom": "gemma-4-26b (Q4_K_M)", "modele": "google/gemma-4-26B-A4B-it", "quant": "Q4_K_M",
            "fichier_octets": 16796010624}
    for m in [*mesures, gros]:
        plan = llmfit("plan", m["modele"], "--context", "4096", "--quant", m["quant"])
        reel = m["fichier_octets"] / 1e9
        print(f"| {m['nom']} | {plan['disk_size_gb']:.2f} | {reel:.2f} | {ecart(plan['disk_size_gb'], reel)} |")

    # gemma-4-26b : 18 couches d'experts sur 30 au processeur (--n-cpu-moe 18), 8,7 Gio libres sur la carte.
    # --ram 14G : llmfit choisit alors Q4_K_M, la quantification réellement servie.
    # Mesures : LLM-Service, documentation/routage.md et routage/mesures/resultats.md (15 737 - 7 680 Mio).
    info = json.loads(subprocess.run(
        [str(ICI / "llmfit.sh"), "--memory", "8.7G", "--ram", "14G", "--json", "info", "google/gemma-4-26B-A4B-it"],
        capture_output=True, text=True, check=True).stdout)["models"][0]
    memoire = info["memory_required_gb"] * 1024
    print("\n## Couches laissées au processeur (gemma-4-26b, 8,7 Gio libres, --ram 14G pour obtenir la même quantification)\n")
    print("| Grandeur | Prédite | Mesurée | Écart |")
    print("|---|---|---|---|")
    print(f"| Mémoire de la carte, Mio ({info['best_quant']}) | {nombre(memoire)} | environ 8 057 | {ecart(memoire, 8057)} |")
    print(f"| Vitesse, jetons/s | {info['estimated_tps']:.1f} | 28 | {ecart(info['estimated_tps'], 28)} |")


if __name__ == "__main__":
    main()
