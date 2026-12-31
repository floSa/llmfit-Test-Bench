# 04. Savoir si un modèle tient

> Ce chapitre apprend à décider, avant de télécharger, si un modèle tiendra sur la carte **avec ses propres réglages**.
> **Point de départ** : un terminal à la racine du dépôt ; savoir chercher un modèle ([chapitre 03](03-premiers-pas.md)).
> **Durée** : 5 minutes.

## Pourquoi la liste ne suffit pas

La liste choisit elle-même la compression et suppose un contexte de 8 192 jetons. En service, le contexte est souvent plus long et la compression déjà choisie : la mémoire change. Le **plan** refait le calcul avec les vrais réglages.

## Faire un plan à l'écran

**Étape 1. Connaître la mémoire de sa carte**

```bash
nvidia-smi --query-gpu=memory.total --format=csv
```

*Résultat* : par exemple `16380 MiB`, qui s'écrira `16380M`.

**Étape 2. Ouvrir llmfit avec cette valeur**

```bash
service/llmfit.sh --memory 16380M
```

**Sans `--memory`, llmfit juge sur la mémoire libre à cet instant** : verdict et vitesse changent selon les programmes ouverts. Chercher ensuite `google/gemma-4-26B-A4B-it`, comme au chapitre 03.

**Étape 3. Ouvrir le plan et remplir les réglages**
*Où* : liste, ligne du modèle choisie. Appuyer sur `p`. Pour chaque champ : `Ctrl-U` le vide, taper la valeur, puis `Tab` passe au suivant. Saisir `16384`, `IQ4_XS`, puis `q8_0`.

![Plan de Gemma 4 26B](../img/04-savoir/01-plan.png)
*Écran : plan de Gemma 4 26B, contexte de 16 384 jetons.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `Context`, `Quant`, `KV Quant` | la longueur de texte, la compression du modèle, la compression de la mémoire de conversation |
| 2 | `Minimum Hardware` | `VRAM` : la mémoire de carte demandée. C'est le chiffre à retenir |
| 3 | `Run Paths` | les trois façons de le lancer : tout sur la carte, partagé, processeur seul |

*Résultat* : 15,5 Go demandés sur une carte de 16. Sur la ligne `GPU`, le verdict est `Marginal` : tout juste. La ligne `CPU offload` affiche `Good`, mais pour un modèle partagé avec le processeur, donc plus lent. `Échap` ferme le plan.

## Faire un plan en une commande

```bash
service/llmfit.sh --memory 16380M plan google/gemma-4-26B-A4B-it --context 16384 --quant IQ4_XS --kv-quant q8_0
```

Le plan en commande ajoute deux informations utiles :

```text
Upgrade Deltas:
  +2.2 GB VRAM -> Good

KV Cache Alternatives:
  fp16           3.75      17.23          -
  q8_0           1.99      15.47       -47%
```

Lecture : il manque 2,2 Go pour être à l'aise ; compresser la conversation en `q8_0` ramène le total de 17,2 à 15,5 Go.

## Décider

Pour un modèle **entier sur la carte**, comparer la mémoire annoncée à la mémoire libre :

| Mémoire annoncée | Décision |
|---|---|
| au moins 3 Go de moins que la mémoire libre | télécharger |
| plus que cela, jusqu'au double de la mémoire libre | faire un essai avant de compter dessus : llmfit se trompe dans les deux sens |
| plus du double | renoncer, ou choisir plus compressé |

Ces seuils viennent de trois modèles, sur une seule carte. Exemple, avec un contexte de 65 536 jetons et une conversation compressée en `q8_0` : Gemma 4 E4B, annoncé à 7,6 Go, en occupe 5,1. Qwen3.5 4B, annoncé à 4,1 Go, en occupe 5,2, en partie parce que llmfit ne compte pas le module qui lit les images.

## Bon à savoir

- Un modèle **partagé** avec le processeur (`CPU offload`) demande beaucoup plus de carte qu'annoncé : 8,2 Go au lieu de 2,4 pour Gemma 4 26B. Le tableau ci-dessus ne s'y applique pas.
- `--target-tps 40` demande une vitesse minimale. Si elle est hors de portée, la commande répond `No feasible run path found`.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
