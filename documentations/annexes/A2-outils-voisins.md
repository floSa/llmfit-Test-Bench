# A2. Outils voisins

> **Objet** : choisir entre llmfit, whichllm et gguf-parser.
> **Prérequis** : chapitre 01.
> **Version décrite** : llmfit 1.1.28.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation ou le code officiels ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : seul llmfit a été utilisé ici. Ce qui concerne les deux autres vient de leurs pages officielles. [Source]

## Sommaire

- [1. Lequel choisir](#1-lequel-choisir)
- [2. Comparaison](#2-comparaison)
- [3. Ce qu'aucun ne remplace](#3-ce-quaucun-ne-remplace)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Lequel choisir

| Question | Outil |
|---|---|
| Que puis-je essayer sur cette machine ? Quelle carte acheter ? | **llmfit** |
| Ce fichier précis tiendra-t-il, avec ce contexte ? | **gguf-parser** : il lit le fichier à distance, sans le télécharger |
| Quel modèle est le mieux classé aux examens publics, parmi ceux qui tiennent ? | **whichllm** |

## 2. Comparaison

| | llmfit | whichllm | gguf-parser |
|---|---|---|---|
| Détecte la machine | oui | oui | non |
| Part de | un catalogue de 23 000 modèles | des modèles classés sur Artificial Analysis et LiveBench | un fichier GGUF donné |
| Calcul de la mémoire | paramètres multipliés par un poids moyen, plus la conversation | conversation comptée couche par couche | données lues dans le fichier ; écart annoncé d'environ 100 Mio |
| Partage avec le processeur | seuls les experts utilisés comptent | experts laissés en mémoire vive | nombre de couches à donner |
| Mesure réelle | `bench` | `whichllm bench` | non |
| Interfaces | terminal, web, API, agent | ligne de commande | ligne de commande, bibliothèque Go |
| Licence | MIT | MIT | MIT |

whichllm et gguf-parser annoncent traiter les deux faiblesses de llmfit : la mémoire de Gemma et les modèles partagés. [À tester]

## 3. Ce qu'aucun ne remplace

| Besoin | Moyen |
|---|---|
| Savoir si le modèle est assez bon | lui poser ses propres questions et compter les bonnes réponses |
| Savoir combien de personnes il peut servir | un test de charge |
| Être sûr qu'il tient | le charger |

## Dépannage

Deux outils donnent des chiffres différents : comparer d'abord le contexte et la compression supposés, ce sont eux qui changent le plus le résultat.

## Sources

- llmfit : <https://github.com/AlexsJones/llmfit>
- whichllm : <https://github.com/Andyyyy64/whichllm>
- gguf-parser : <https://github.com/gpustack/gguf-parser-go>
