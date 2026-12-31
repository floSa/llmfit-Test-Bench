# Quand choisir llmfit

Ce qui concerne llmfit vient des essais de ce dépôt. **whichllm et gguf-parser n'ont pas été essayés** : ce qui
les concerne vient de leurs pages officielles, lues le 28 décembre 2026.

## La réponse courte

| Situation | Outil |
|---|---|
| « Quoi essayer sur cette machine ? », ou quelle carte acheter | **llmfit**, puis vérifier |
| Écarter les modèles bien trop gros avant de télécharger | **llmfit** (`plan`) |
| « Ce fichier précis tiendra-t-il, à ce contexte ? » | gguf-parser : il lit le fichier sans le télécharger |
| Un conseil classé sur des examens publics | whichllm |
| « Est-il assez bon pour mon application ? » | des questions à soi et un correcteur (socle, promptfoo, DeepEval) |
| « Combien d'utilisateurs ? » | un test de charge (EvalScope) |

## Peut-on lui faire confiance ?

| Pour | Confiance | Pourquoi |
|---|---|---|
| Reconnaître la carte et la mémoire | oui | exact ici, WSL compris |
| Taille du fichier | à 10 % près | de -11 % à +2 % sur quatre fichiers |
| Ordre de grandeur de la mémoire, modèle entier sur la carte | avec 2 à 3 Go de marge | de -21 % à +50 % |
| Mémoire avec des couches au processeur | non | -70 % |
| Vitesse | non, sauf comme plancher approximatif | de -60 % à 0 % |
| Choisir le meilleur modèle | non | classement inverse de nos mesures |

## Quand ne pas le choisir

- Le modèle est déjà sur la machine : le charger et regarder `nvidia-smi` répond mieux.
- La marge est faible (moins de 3 Go) : llmfit ne peut pas trancher.
- Plusieurs modèles partagent la carte.

## Face aux autres

| | llmfit | whichllm | gguf-parser |
|---|---|---|---|
| Essayé ici | oui | **non** | **non** |
| Détecte la machine | oui | oui | non |
| Point de départ | un catalogue de 23 254 modèles | des modèles classés sur Artificial Analysis et LiveBench | un fichier GGUF donné |
| Mémoire | paramètres multipliés par un poids moyen, plus le cache | cache couche par couche, fenêtres glissantes comprises, tampons (selon sa page) | métadonnées du fichier ; écart annoncé d'environ 100 Mio |
| Couches au processeur | experts utilisés seulement | experts laissés en mémoire vive comme `--n-cpu-moe` (selon sa page) | nombre de couches à donner |
| Mesure réelle | `bench`, sur un serveur démarré | `whichllm bench` | non, calcul d'un débit maximal |
| Interfaces | terminal, web, API, MCP | ligne de commande (selon sa page) | ligne de commande, bibliothèque Go |
| Licence | MIT | MIT | MIT |
| Étoiles, version | 42 057, v1.1.28 | 6 954, v0.6.11 | 325, v0.32.1 |

whichllm et gguf-parser répondent en principe aux deux faiblesses vues ici (cache de Gemma, couches au
processeur). Ce sont leurs annonces : à vérifier sur les mêmes trois modèles avant de les préférer.

## Ce que llmfit remplace, et ce qu'il ne remplace pas

Il remplace le calcul à la main « paramètres multipliés par octets » et la lecture de dizaines de fiches de
modèles. Il ne remplace ni un essai de chargement, ni une évaluation, ni un test de charge.

**Dans la chaîne des bancs** : llmfit propose des candidats, le chargement réel confirme la mémoire, les 60
questions jugent, le test de charge compte les utilisateurs.

## Sources

- llmfit : [dépôt](https://github.com/AlexsJones/llmfit), code de la version v1.1.28
- whichllm : [dépôt](https://github.com/Andyyyy64/whichllm), page d'accueil
- gguf-parser : [dépôt](https://github.com/gpustack/gguf-parser-go), page d'accueil
- Étoiles, licences et versions : interface de GitHub, le 28 décembre 2026
