# Banc d'essai

À lancer depuis la racine du dépôt, après `service/installer.sh`. Les sorties de référence sont dans `resultats/llmfit/`.

| Script | Ce qu'il fait | Il faut |
|---|---|---|
| `llmfit/comparer.py` | compare prédictions et mesures | [uv](https://docs.astral.sh/uv/) |
| `llmfit/rejouer.sh` | lance chaque commande du manuel, sans réseau, et garde les sorties ; environ 40 secondes | `unshare`, `curl` |
| `llmfit/avec_reseau.sh` | cherche sur Hugging Face et met à jour le catalogue | un accès à Internet |
| `llmfit/mesurer.sh chat` | charge un modèle et mesure sa mémoire et sa vitesse ; environ 40 secondes | Docker, une carte NVIDIA libre, les fichiers GGUF |
| `llmfit/recalage.sh` | montre l'effet d'une mesure sur toutes les vitesses | avoir lancé `mesurer.sh chat` |
| `llmfit/captures/lancer.sh` | refait les images du manuel | `tmux`, uv, un Chromium de Playwright |
| `communs/verifier_docs.py` | contrôle les liens, le ton et la présentation | Python |

Mesurer un modèle :

```bash
MODELES=$HOME/modeles-ia banc-essai/llmfit/mesurer.sh chat
```

Après une nouvelle mesure, reporter la mémoire et la vitesse dans `llmfit/mesures.json`, puis relancer `comparer.py` et `captures/lancer.sh graphique`.
