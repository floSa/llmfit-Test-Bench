# A1. Évaluation : prédictions et mesures

> **Objet** : dire de combien llmfit se trompe, modèle par modèle.
> **Prérequis** : chapitres 01 et 04.
> **Version décrite** : llmfit 1.1.28.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation ou le code officiels ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : une seule carte (RTX 4060 Ti, 16 380 Mio) et trois modèles. Ce n'est pas une règle générale.

## Sommaire

- [1. Mémoire et vitesse](#1-mémoire-et-vitesse)
- [2. Sans rien régler](#2-sans-rien-régler)
- [3. Taille des fichiers](#3-taille-des-fichiers)
- [4. Pourquoi ces écarts](#4-pourquoi-ces-écarts)
- [5. Note de llmfit et qualité](#5-note-de-llmfit-et-qualité)
- [6. Effet d'une mesure enregistrée](#6-effet-dune-mesure-enregistrée)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Mémoire et vitesse

Prédictions de `llmfit plan`, avec le même contexte et la même compression que le serveur mesuré. Mémoire en Mio, vitesse en jetons par seconde. [Vérifié] [`comparaison`](../../banc-essai/resultats/llmfit/comparaison.md)

| Modèle | Réglage | Mémoire prédite | Mesurée | Écart | Vitesse prédite | Mesurée | Écart |
|---|---|---|---|---|---|---|---|
| Qwen3.5 4B | Q4_K_M, 65 536 jetons | 4 178 | 5 297 | -21 % | 68,0 | 72,2 | -6 % |
| Gemma 4 E4B | Q4_K_M, 65 536 jetons | 7 791 | 5 179 | +50 % | 39,6 | 64,8 | -39 % |
| Gemma 4 26B | UD-IQ4_XS, 16 384 jetons | 15 842 | 13 465 | +18 % | 24,3 | 59,6 | -59 % |
| Gemma 4 26B partagé, 18 couches d'experts sur 30 au processeur | Q4_K_M, 16 384 jetons | 2 437 | 8 393 | -71 % | 16,7 | 28,4 | -41 % |

65 536 jetons : quatre conversations de 16 384. Pour le modèle partagé, la prédiction vient de `llmfit --memory 8.7G --ram 14G info`, réglage qui lui fait retenir la même compression ; elle suppose 8 192 jetons de contexte.

Sans le module d'image, la mémoire mesurée tombe à 4 433 Mio pour Qwen3.5 4B (écart de -6 %) et à 4 082 Mio pour Gemma 4 E4B (+91 %). [Vérifié] [`Qwen`](../../banc-essai/resultats/llmfit/20-mesure-chat-texte.txt), [`Gemma`](../../banc-essai/resultats/llmfit/20-mesure-e4b-texte.txt)

llmfit annonce lui-même une marge d'environ 30 % sur la vitesse. Elle n'est tenue que pour Qwen.

## 2. Sans rien régler

`llmfit info` choisit la compression la moins forte qui tient, et suppose 8 192 jetons de contexte.

| Modèle | Compression choisie | Mémoire prédite | Vitesse prédite | Verdict |
|---|---|---|---|---|
| Qwen3.5 4B | Q8_0 | 5 437 | 34,0 | Perfect |
| Gemma 4 E4B | Q8_0 | 9 196 | 19,8 | Perfect |
| Gemma 4 26B | IQ4_XS | 15 718 | 24,3 | Marginal |

Ces chiffres ne se comparent pas aux mesures : la compression n'est pas la même. D'où l'intérêt de `plan`.

## 3. Taille des fichiers

| Modèle | Prédite | Réelle | Écart |
|---|---|---|---|
| Qwen3.5 4B, Q4_K_M | 2,70 Go | 2,74 Go | -1 % |
| Gemma 4 E4B, Q4_K_M | 4,64 Go | 4,98 Go | -7 % |
| Gemma 4 26B, IQ4_XS | 13,94 Go | 13,60 Go | +2 % |
| Gemma 4 26B, Q4_K_M | 14,97 Go | 16,80 Go | -11 % |

llmfit multiplie le nombre de paramètres par un poids moyen : il ne lit pas le fichier. [Source]

## 4. Pourquoi ces écarts

| Écart | Explication | Statut |
|---|---|---|
| Qwen trop bas | le module d'image, environ 860 Mio, n'est pas compté | [Vérifié] par la mesure sans module |
| Gemma E4B trop haut | llmfit garde tout le contexte dans toutes les couches ; llama.cpp n'en garderait qu'une partie. De plus, la mémoire mesurée est plus petite que le fichier : une partie du modèle n'est pas sur la carte | [Estimation] |
| Modèle partagé trop bas | llmfit suppose que seuls les experts utilisés restent sur la carte ; llama.cpp y place des couches entières | [Source] pour llmfit, [Vérifié] pour l'écart |
| Vitesse trop basse | elle est calculée : débit de la carte (288 Go/s) multiplié par 0,55, divisé par la taille du modèle. Gemma 4 26B ne lit qu'une partie de ses poids à chaque mot | [Source] pour le calcul, [Estimation] pour la cause |

## 5. Note de llmfit et qualité

| Modèle | Note de llmfit | Bonnes réponses sur 60 |
|---|---|---|
| Gemma 4 E4B | 85,4 | 43 |
| Qwen3.5 4B | 84,7 | 47 |
| Gemma 4 26B | 68,6 | 57 |

Les bonnes réponses viennent d'un autre banc, avec les mêmes fichiers de modèles : 60 questions sur des documents, moins bon de deux passages. [Vérifié] ailleurs, non rejoué ici.

## 6. Effet d'une mesure enregistrée

Une seule mesure de Qwen3.5 4B en Q4_K_M multiplie par 2,12 les vitesses annoncées pour tous les modèles : 72,2 mesurés divisés par 34,0 annoncés pour la version Q8_0. Le fichier enregistré contient le nom du modèle, pas sa compression. [Vérifié] [`recalage`](../../banc-essai/resultats/llmfit/21-recalage.txt)

## Dépannage

La comparaison échoue si llmfit n'est pas installé (`service/installer.sh`). Les chiffres du modèle partagé bougent un peu d'un passage à l'autre : llmfit mesure le débit de la mémoire vive à chaque lancement.

## Sources

- Résultats bruts : `banc-essai/resultats/llmfit/`, scripts : `banc-essai/llmfit/`.
- Code de llmfit, version 1.1.28 : <https://github.com/AlexsJones/llmfit/tree/v1.1.28>
