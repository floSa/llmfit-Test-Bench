# 03. Premiers pas

> Ce chapitre apprend à lire l'écran de llmfit, à chercher un modèle et à ouvrir sa fiche.
> **Point de départ** : llmfit est installé ([chapitre 02](02-installer-llmfit.md)).
> **Durée** : 5 minutes.

## Se repérer

**Étape 1. Ouvrir llmfit**
*Où* : terminal, à la racine du dépôt.

```bash
service/llmfit.sh
```

![Écran d'accueil de llmfit dans le terminal](../img/03-premiers-pas/01-accueil.png)
*Écran : accueil, liste des modèles triés par note.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | La machine | processeur, mémoire, carte graphique, et les programmes trouvés pour lancer un modèle |
| 2 | Les filtres | la lettre entre parenthèses ouvre le filtre : `U` pour l'usage, `P` pour l'éditeur |
| 3 | Les modèles | un par ligne, du mieux noté au moins bien noté |
| 4 | Les touches | `h` les affiche toutes, `q` quitte |

## Lire une ligne

| Colonne | Sens |
|---|---|
| `Params` | la taille du modèle, en milliards de paramètres (`8.2B`) |
| `Score` | la note de llmfit sur 100. **Elle ne dit pas si le modèle répond bien** |
| `tok/s*` | la vitesse estimée, en jetons par seconde |
| `Quant` | la compression que llmfit conseille ici. `AWQ`, `GPTQ` et `AutoRound` sont des formats pour le programme vLLM ; les noms en `Q` et `IQ` sont pour llama.cpp, Ollama et LM Studio |
| `Disk`, `Mode` | la taille du téléchargement ; `GPU` : tout sur la carte |
| `Mem %` | la part de la carte qui serait occupée |
| `Ctx` | le contexte maximal du modèle, puis celui qui tient sur cette machine |
| `Fit` | le verdict, repris par la pastille de couleur au début de la ligne |

Un losange devant la note signale un bon compromis entre note, vitesse et mémoire. `Inst` se remplit quand un modèle est déjà installé.

| Verdict | Ce qu'il faut en faire |
|---|---|
| `Perfect`, `Good` | tient avec de la marge |
| `Marginal` | tient de justesse : à vérifier par un essai |
| `Too Tight` | ne tient pas sur la carte |

## Chercher un modèle

**Étape 2. Taper un nom**
*Où* : liste des modèles. Appuyer sur `/`, taper `google/gemma-4-26B-A4B-it`, puis `Entrée`.

![Résultat d'une recherche](../img/03-premiers-pas/02-recherche.png)
*Écran : liste réduite à deux modèles.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `Search` | le texte cherché. Pour l'effacer : `/`, `Ctrl-U`, puis `Entrée` |
| 2 | La ligne choisie | les flèches haut et bas changent de ligne |

*Résultat* : la première ligne est le modèle d'origine, la seconde une variante préparée pour être compressée. Le premier occuperait 96 % de la carte, verdict `Marginal`.

**Étape 3. Ouvrir la fiche**
*Où* : liste, ligne choisie. Appuyer sur `Entrée`.

![Fiche d'un modèle](../img/03-premiers-pas/03-fiche.png)
*Écran : fiche de Gemma 4 26B.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `Best Quant` | la compression la moins forte qui tient encore sur la carte |
| 2 | `Score Breakdown` | la note, ses quatre parts, puis la vitesse estimée (`Baseline Est`) |
| 3 | `Notes` | les hypothèses du calcul. Ici, un contexte limité à 8 192 jetons |

*Résultat* : à droite, `GGUF Downloads` donne les adresses où télécharger le modèle. `Entrée` ramène à la liste.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
