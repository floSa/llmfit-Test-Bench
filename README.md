# llmfit : service, banc d'essai et manuel utilisateur

**llmfit regarde l'ordinateur et dit quels modèles de langage y tiennent, avec quelle mémoire et à quelle vitesse, avant tout téléchargement.** Ce dépôt l'installe, apprend à s'en servir et compare ses prédictions à la réalité : il est bon pour trier, pas pour trancher.

![llmfit](https://img.shields.io/badge/llmfit-1.1.28-informational)
![Linux](https://img.shields.io/badge/linux-x86__64-informational)
![Python](https://img.shields.io/badge/python-uv-informational)
![Licence](https://img.shields.io/badge/licence-MIT-green)

Commencer par le **[manuel utilisateur](documentations/README.md)**. Le chapitre le plus utile est [Savoir si un modèle tient](documentations/manuel/04-savoir-si-un-modele-tient.md).

```text
llmfit-Test-Bench/
├── service/            installer et lancer llmfit
├── banc-essai/
│   ├── llmfit/         mesures, comparaison, captures d'écran
│   ├── communs/        outils partagés
│   └── resultats/      résultats bruts
└── documentations/
    ├── manuel/         11 chapitres
    ├── annexes/        mesures, outils voisins, automatisation, essais
    └── img/            captures annotées
```

## Lancer llmfit

Il faut Linux ou WSL2, et `curl`.

```bash
service/installer.sh
```

```bash
service/llmfit.sh
```

La liste des modèles s'affiche dans le terminal. `q` pour quitter. Rien n'est installé dans le système : tout reste dans `donnees/`, ignoré par git.

## Rejouer le banc

Après l'installation, avec [uv](https://docs.astral.sh/uv/). Comparer les prédictions aux mesures, sans charger de modèle :

```bash
uv run --no-project banc-essai/llmfit/comparer.py
```

Les autres essais sont décrits dans [banc-essai](banc-essai/README.md).

## Lire la documentation

| Besoin | Page |
|---|---|
| Utiliser llmfit pas à pas | [Manuel](documentations/README.md) |
| Savoir s'il convient | [Découvrir llmfit](documentations/manuel/01-decouvrir-llmfit.md) |
| Vérifier une prédiction | [Mesurer pour de vrai](documentations/manuel/07-mesurer-pour-de-vrai.md) |
| Le comparer à whichllm et gguf-parser | [Annexe A2](documentations/annexes/A2-outils-voisins.md) |
| Versions, réseau, licences | [Fiche technique](documentations/fiche-technique.md) |

## Résultats

![Mémoire et vitesse annoncées par llmfit, et mesurées, pour quatre réglages](documentations/img/prediction-et-mesure.png)

| Question | Réponse |
|---|---|
| Reconnaît-il la machine ? | oui, carte graphique et WSL compris |
| La mémoire annoncée est-elle juste ? | c'est un ordre de grandeur : de 21 % trop basse à 50 % trop haute |
| Et si le modèle est partagé avec le processeur ? | non, 71 % trop basse |
| La vitesse annoncée est-elle juste ? | pour Qwen3.5 4B, oui ; pour les Gemma, 40 à 60 % trop basse |
| Son classement désigne-t-il le meilleur modèle ? | non : sur les trois modèles essayés, l'ordre est l'inverse de leurs bonnes réponses à 60 questions |

Trois modèles, sur une carte NVIDIA RTX 4060 Ti de 16 Go. Détail : [annexe A1](documentations/annexes/A1-evaluation.md), [rapport d'essais](documentations/annexes/A6-rapport-d-essais.md).
