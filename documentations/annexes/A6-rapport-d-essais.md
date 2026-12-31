# A6. Rapport d'essais

> **Objet** : dire comment les essais ont été faits, et ce qui manque.
> **Prérequis** : aucun.
> **Version décrite** : llmfit 1.1.28.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation ou le code officiels ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : une seule machine, trois modèles.

## Sommaire

- [1. Conditions](#1-conditions)
- [2. Méthode](#2-méthode)
- [3. Pièges](#3-pièges)
- [4. Réseau](#4-réseau)
- [5. Non testé](#5-non-testé)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Conditions

| | |
|---|---|
| Dates | commandes et mesures : 28 et 31 décembre 2026 |
| Machine | AMD Ryzen 5 9600X, 64 Go dont 32 pour WSL2, NVIDIA RTX 4060 Ti 16 Go |
| Serveur mesuré | llama.cpp, image `ghcr.io/mostlygeek/llama-swap:v272-cuda-b12282` |
| Fichiers | `unsloth/Qwen3.5-4B-GGUF`, `unsloth/gemma-4-E4B-it-GGUF`, `unsloth/gemma-4-26B-A4B-it-GGUF`, `lmstudio-community/gemma-4-26B-A4B-it-GGUF` |

## 2. Méthode

- **Commandes** : `rejouer.sh` lance chaque usage dans un espace sans réseau et garde la sortie.
- **Mémoire** : `nvidia-smi` avant le chargement et après la mesure. Un seul modèle à la fois.
- **Vitesse** : `llmfit bench`, trois passages (huit pour Gemma 4 E4B), une demande à la fois.
- **Prédiction** : `--memory 16380M`, pour ne pas dépendre des programmes ouverts.
- **Contrôle** : les mémoires mesurées le 31 décembre retrouvent celles d'un relevé antérieur à 151 Mio près au plus, pour les trois modèles entiers sur la carte.

## 3. Pièges

| N° | Piège | Preuve | Chapitre |
|---|---|---|---|
| 1 | Sans `--memory`, le calcul suit la mémoire libre du moment : le partage passe de 68 à 24 jetons par seconde | [`carte occupée`](../../banc-essai/resultats/llmfit/plan-carte-occupee.txt) | 04 |
| 2 | Avec un partage, la compression conseillée suit la mémoire vive libre : Q3_K_M avec 12 Go, Q8_0 avec 31 | [`mémoire vive`](../../banc-essai/resultats/llmfit/processeur-selon-memoire-vive.txt) | 10 |
| 3 | Une mesure enregistrée recale toutes les vitesses, sans tenir compte de la compression | [`recalage`](../../banc-essai/resultats/llmfit/21-recalage.txt) | 07 |
| 4 | `plan` et le texte d'`info` gardent l'ancienne vitesse, la liste écrit la nouvelle | même fichier | 07 |
| 5 | Le module d'image n'est pas compté | [A1](A1-evaluation.md#1-mémoire-et-vitesse) | 04 |
| 6 | Un modèle partagé demande trois fois plus de carte qu'annoncé | [`mesure`](../../banc-essai/resultats/llmfit/20-mesure-26b.txt) | 04 |
| 7 | La note classe les modèles à l'inverse de leurs bonnes réponses | [A1](A1-evaluation.md#5-note-de-llmfit-et-qualité) | 09 |

## 4. Réseau

Aucun envoi de statistiques n'a été trouvé dans le code de cette version. [Source] Les commandes du manuel, hors recherche et mise à jour du catalogue, fonctionnent sans réseau. [Vérifié] Les échanges réseau n'ont pas été enregistrés.

## 5. Non testé

| Point | Raison |
|---|---|
| `download`, `run` | plusieurs gigaoctets à télécharger ; llama.cpp n'est installé que dans Docker |
| `bench --share` réel | publierait des données sur GitHub |
| `bench --quality`, `--routing`, `--tool-calls` | questions de l'outil, pas celles de l'utilisateur |
| `cluster`, `claim` appliqué | aucune grappe de machines |
| Outils MCP appelés par un agent | seule la liste a été demandée |
| Profils de machine comparés à de vraies machines | matériel absent |
| Ollama, LM Studio et vLLM comme serveurs de mesure | seul llama.cpp a servi |
| Autre carte, autres familles de modèles | matériel et téléchargements |

## Dépannage

Une mesure interrompue peut laisser le conteneur `banc-llmfit-serveur`. Le retirer : `docker rm -f banc-llmfit-serveur`.

## Sources

- Résultats bruts : `banc-essai/resultats/llmfit/`.
- Publication utilisée : <https://github.com/AlexsJones/llmfit/releases/tag/v1.1.28>
