# Fiche de sortie : llmfit, version 1.1.28, 28 décembre 2026

llmfit ne pose aucune question à un modèle : les lignes de qualité restent « non mesuré ».

## Règle de choix, écrite avant toute mesure

1. **Suffisant** : au moins **54 justes sur 60 (90 %) au moins bon de deux passages** complets.
2. **Choisi** : parmi les suffisants, celui qui prend le moins de mémoire sur la carte ; à moins de 500 Mio
   d'écart, le plus rapide (médiane des secondes par question).
3. Aucun suffisant : on le dit, on ne baisse pas le seuil.

## Conditions

| | |
|---|---|
| Application | version `979293b` / autre : aucune application interrogée |
| Questions | aucune |
| Réponses | aucune |
| Verdicts | aucun |
| Carte, autres modèles chargés | RTX 4060 Ti, 16 380 Mio ; llmfit réglé sur la carte entière (`--memory 16380M`) |
| Modèle juge utilisé, où il tourne, taux d'accord avec les verdicts connus | aucun |

## Résultats

| Mesure | `chat` | `gemma-4-e4b` | `gemma-4-26b-lite` | Origine |
|---|---|---|---|---|
| Justes sur 60, passage 1 | non mesuré | non mesuré | non mesuré | llmfit ne le mesure pas |
| Justes sur 60, passage 2 | non mesuré | non mesuré | non mesuré | llmfit ne le mesure pas |
| **Justes sur 60, au moins bon passage** | non mesuré | non mesuré | non mesuré | llmfit ne le mesure pas |
| Secondes par question, médiane, une question à la fois | non mesuré | non mesuré | non mesuré | llmfit ne le mesure pas |
| Jetons lus par question, moyenne | non mesuré | non mesuré | non mesuré | llmfit ne le mesure pas |
| Jetons écrits par question, moyenne | non mesuré | non mesuré | non mesuré | llmfit ne le mesure pas |
| Coût en dollars pour 60 questions (0 en local, hors électricité) | non mesuré | non mesuré | non mesuré | aucune question posée |
| Mémoire de la carte, modèle seul, Mio | non mesuré (prédit : 4 178) | non mesuré (prédit : 7 791) | non mesuré (prédit : 15 842) | donné par l'outil : une prédiction, pas une mesure |
| Utilisateurs simultanés | non mesuré | non mesuré | non mesuré | l'outil ne donne qu'un plafond de mémoire |
| Pannes, questions reposées | non mesuré | non mesuré | non mesuré | aucune question posée |

## Lecture

- Modèle choisi par la règle : aucun, llmfit ne mesure pas la qualité.
- L'outil retrouve-t-il 46 et 57 ? Sans objet. Son classement va à l'inverse (voir plus bas).
- Export des résultats : JSON et CSV, interface web et API, serveur MCP. Envoi vers MLflow : pas d'envoi tout
  fait trouvé, non essayé.
- Ce que l'outil ne sait pas faire : noter des réponses, mesurer sans serveur déjà démarré, tenir compte des
  autres modèles chargés.
- Non vérifié : voir la fin de cette page.

## Prédiction contre mesure

### Mémoire et vitesse, au réglage du service

`llmfit plan <modèle> --context <n> --quant <q> --kv-quant q8_0`, avec `--memory 16380M`.

| Modèle | Quantification, contexte | Mémoire prédite | Mesurée | Écart | Écart, module d'image retiré | Vitesse prédite | Mesurée | Écart |
|---|---|---|---|---|---|---|---|---|
| `chat` | Q4_K_M, 65 536 | 4 178 | 5 293 | -21 % | -10 % | 68,0 | 68,1 | 0 % |
| `gemma-4-e4b` | Q4_K_M, 65 536 | 7 791 | 5 180 | +50 % | +84 % | 39,6 | 63,2 | -37 % |
| `gemma-4-26b-lite` | UD-IQ4_XS (llmfit : IQ4_XS), 16 384 | 15 842 | 13 616 | +16 % | pas de module | 24,3 | 61 | -60 % |

Mémoire en Mio, vitesse en jetons écrits par seconde, une requête à la fois. 65 536 = 4 places de 16 384 jetons.

- **Module d'image** : `chat` et `gemma-4-e4b` chargent en plus un module pour lire les images, que llmfit ne
  compte pas. Sa mémoire n'a pas été mesurée à part : la colonne retire la taille de son fichier, à titre
  indicatif.
- **Vitesse** : llmfit annonce lui-même une marge d'environ 30 %. Elle n'est tenue que pour `chat`.

### Couches laissées au processeur

`gemma-4-26b-lite` est entièrement sur la carte (`--n-cpu-moe 0`). Le cas avec des couches au processeur est
`gemma-4-26b` (Q4_K_M, 18 couches d'experts sur 30 en mémoire vive).

`llmfit --memory 8.7G --ram 14G info google/gemma-4-26B-A4B-it` : 2 437 Mio prédits pour environ 8 057
mesurés (-70 %), 16,8 jetons/s prédits pour 28 mesurés (-40 %). La vitesse prédite bouge un peu d'un lancement
à l'autre (16 à 17), car llmfit mesure le débit de la mémoire vive à chaque fois. La mesure de mémoire est une différence entre
deux relevés de la carte (15 737 et 7 680 Mio) : ordre de grandeur.

llmfit suppose que seuls les 8 experts utilisés à chaque mot restent sur la carte. llama.cpp place des couches
entières une fois pour toutes : la prédiction décrit un réglage qui n'existe pas ici.

### Sans rien régler

`llmfit info <modèle>` : llmfit choisit la quantification (la plus grosse qui tient) et calcule sur 8 192 jetons.

| Modèle | Quantification choisie | Mémoire prédite | Écart avec la mesure | Vitesse prédite | Écart | Verdict de llmfit |
|---|---|---|---|---|---|---|
| `chat` | Q8_0 | 5 437 | +3 % | 34,0 | -50 % | Perfect |
| `gemma-4-e4b` | Q8_0 | 9 196 | +78 % | 19,8 | -69 % | Perfect |
| `gemma-4-26b-lite` | IQ4_XS | 15 718 | +15 % | 24,3 | -60 % | Marginal |

Le +3 % de `chat` est un hasard : deux erreurs (autre quantification, autre contexte) se compensent.

### Taille du fichier à télécharger

| Modèle | Prédite | Fichier présent | Écart |
|---|---|---|---|
| `chat`, Q4_K_M | 2,70 Go | 2,74 Go | -1 % |
| `gemma-4-e4b`, Q4_K_M | 4,64 Go | 4,98 Go | -7 % |
| `gemma-4-26b-lite`, IQ4_XS | 13,94 Go | 13,60 Go | +2 % |
| `gemma-4-26b`, Q4_K_M | 14,97 Go | 16,80 Go | -11 % |

llmfit multiplie le nombre de paramètres par un poids moyen par quantification : il ne lit pas le fichier.

### Classement contre qualité mesurée

| Modèle | Note de llmfit (sur 100) | Justes sur 60, mesurées |
|---|---|---|
| `gemma-4-e4b` | 85,4 | 43 |
| `chat` | 84,7 | 47 |
| `gemma-4-26b-lite` | 68,6 | 57 |

L'ordre est inverse. La note de llmfit mêle qualité supposée, vitesse, place restante et longueur de contexte.

## Sources des mesures

| Mesure | Valeur | Fichier |
|---|---|---|
| Mémoire, modèle seul | 5 293, 5 180, 13 616 Mio | MLflow-Test-Bench, `documentation/fiche-de-sortie.md` |
| Vitesse de `chat` et `gemma-4-e4b` | 68,1 et 63,2 jetons/s | LLM-Service, `documentation/manuel/2-annexes/A1-mesures.md`, sections 3 et 7 (14 novembre 2026) |
| Vitesse de `gemma-4-26b-lite` | 61 jetons/s | LLM-Service, `service/llama-swap/config.yaml` ; médiane de 61,7 sur 403 réponses dans les journaux du serveur, lus le 28 décembre |
| `gemma-4-26b` | 28 jetons/s, 15 737 et 7 680 Mio | LLM-Service, `documentation/routage.md` et `documentation/routage/mesures/resultats.md` |
| Réglages de chaque modèle | contexte, quantification, couches | LLM-Service, `service/llama-swap/config.yaml` et `service/.env.example` |
| Scores sur 60 | 47, 43, 57 | Socle-Bancs-Modeles, `README.md` |

Les mesures de mémoire de MLflow-Test-Bench ne précisent pas le contexte : celui du service est supposé.

## Non vérifié

- Aucune mesure refaite : la carte était prise par un autre banc.
- Les mesures de vitesse datent de deux campagnes différentes (14 novembre et 28 décembre).
- La cause des écarts sur Gemma (voir le [manuel](manuel.md#pièges)).
- Une autre machine, une autre famille de modèles : trois modèles ne font pas une règle.
