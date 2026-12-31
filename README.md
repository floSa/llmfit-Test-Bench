# llmfit : tutoriel court et banc d'essai

**llmfit regarde la machine et dit, sans rien télécharger, quels modèles de langage y tiennent, avec quelle
mémoire et à quelle vitesse.** La question de ce banc : **peut-on le croire avant de télécharger un modèle ?**

llmfit 1.1.28, WSL2, une carte NVIDIA RTX 4060 Ti de 16 Go. Aucun modèle téléchargé ni chargé pour ce banc :
les prédictions sont comparées à des mesures déjà faites sur cette machine.

## Réponse courte

**Pour trier, oui. Pour décider qu'un modèle tient ou pour annoncer une vitesse, non.**

| Modèle | Mémoire : prédite / mesurée (Mio) | Écart | Vitesse : prédite / mesurée (jetons/s) | Écart |
|---|---|---|---|---|
| `chat` (Qwen3.5 4B) | 4 178 / 5 293 | -21 % | 68,0 / 68,1 | 0 % |
| `gemma-4-e4b` | 7 791 / 5 180 | +50 % | 39,6 / 63,2 | -37 % |
| `gemma-4-26b-lite` | 15 842 / 13 616 | +16 % | 24,3 / 61 | -60 % |
| `gemma-4-26b`, une partie au processeur | 2 437 / environ 8 057 | -70 % | 16,8 / 28 | -40 % |

Réglages identiques à ceux du service (quantification, contexte). Détail et sources :
[fiche de résultats](documentation/fiche-de-sortie.md).

## Commencer à lire

| Temps | Lire |
|---|---|
| 5 minutes | [Quand choisir llmfit](documentation/quand-choisir.md) |
| 10 minutes | [Fiche de résultats](documentation/fiche-de-sortie.md) |
| 20 minutes | [Manuel](documentation/manuel.md) : chaque usage, puis les pièges |

## Rejouer

Prérequis : Linux x86_64, `curl`, `unshare`, `tmux`, `uv`, et pour la comparaison une carte NVIDIA.

```bash
scripts/installer.sh                        # 9,3 Mo, somme de contrôle vérifiée, installé dans bin/
uv run --no-project scripts/comparer.py     # les tableaux de prédiction contre mesure
scripts/rejouer.sh                          # tous les usages, sans réseau, sorties dans sorties/
scripts/avec_reseau.sh                      # les deux usages qui interrogent Hugging Face
scripts/llmfit.sh                           # l'interface en terminal
```

| Dossier | Contenu |
|---|---|
| `scripts/` | installation, lancement isolé, comparaison, tour de l'outil, mesures de référence (`mesures.json`) |
| `sorties/` | ce que chaque commande a rendu le 28 décembre 2026 |
| `documentation/` | manuel, quand choisir, fiche de résultats, journal |

Licence du dépôt : MIT. llmfit : MIT ([dépôt officiel](https://github.com/AlexsJones/llmfit)).
