# 05. Chercher un modèle

> Ce chapitre apprend à passer de 19 000 modèles à une courte liste de candidats sérieux.
> **Point de départ** : llmfit ouvert sur la liste, recherche effacée (`/`, `Ctrl-U`, `Entrée`).
> **Durée** : 10 minutes.

## Filtrer à l'écran

**Étape 1. Garder les modèles qui lisent les images**
*Où* : liste. Appuyer sur `C` (« Caps »), puis `a` pour tout décocher, `Espace` pour cocher `Vision`, `Échap` pour fermer.

![Fenêtre des capacités](../img/05-chercher/01-filtre.png)
*Écran : filtre « Capabilities », avant de décocher.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `Capabilities` | images (`Vision`), appel d'outils (`Tool Use`), son (`Audio`), voix (`Text-to-Speech`) |

*Résultat* : la liste passe d'environ 19 000 à 4 000 modèles.

**Étape 2. Écarter ceux qui ne tiennent pas**
*Où* : liste. Appuyer une fois sur `f` : le filtre `Fit` affiche `Runnable`.

*Résultat* : environ 3 400 modèles. Les appuis suivants passent par d'autres filtres, dont `Trade-off` : la cinquantaine de meilleurs compromis, puis reviennent à `All`.

| Touche | Effet |
|---|---|
| `U`, `P`, `L` | ouvrent une fenêtre : usage, éditeur, licence |
| `f`, `s` | changent de verdict ou d'ordre de tri à chaque appui |

**Étape 3. Remettre les filtres à zéro**
*Où* : liste. Appuyer sur `f` jusqu'à revoir `All`, puis `C`, `a`, `Échap`.

**llmfit garde les filtres même après avoir été fermé.** Une liste vide vient presque toujours de là.

## Obtenir une courte liste en une commande

La liste contient surtout des modèles retouchés par des particuliers, sans dire s'ils sont fiables. **Partir des éditeurs d'origine** évite l'essentiel du tri. Ici, Google et Alibaba (Qwen), avec appel d'outils, à l'aise sur la carte, les plus récents d'abord :

```bash
service/llmfit.sh --memory 16380M fit --providers Google,Alibaba --tool-use --perfect --sort date -n 5
```

```text
Status     Model                   Score  tok/s est.  Quant  Mem %
Perfect    google/gemma-4-E4B-it   85     19.8        Q8_0   56.1%
Perfect    google/gemma-4-E2B-it   84     30.9        Q8_0   36.2%
Perfect    Qwen/Qwen3.5-2B         80     69.7        Q8_0   17.6%
Perfect    Qwen/Qwen3.5-0.8B       73     181.4       Q8_0   9.1%
Perfect    Qwen/Qwen3.5-4B         85     34.0        Q8_0   33.2%
```

*Extrait : colonnes principales.* Voilà les candidats à passer au [plan](04-savoir-si-un-modele-tient.md), puis à essayer. **Sans `--sort date`, des modèles de 2024 arrivent en tête** : la note ne tient pas compte de l'âge. **`--perfect` écarte les modèles qui tiennent de justesse**, comme Gemma 4 26B, pourtant le meilleur des trois essayés dans ce manuel : le retirer pour les voir.

| Autre besoin | Commande |
|---|---|
| Les dix mieux notés, tous éditeurs | `service/llmfit.sh fit -n 10` |
| Un fichier pour un tableur | `service/llmfit.sh --csv fit -n 50 > modeles.csv` |
| Un conseil pour coder, licence libre | `service/llmfit.sh --csv recommend --license apache-2.0 --use-case coding -n 5` |

Sans `--csv`, `recommend` répond en JSON, un format pour programmes.

## Trouver un modèle plus récent

Le catalogue est livré avec llmfit. Pour chercher sur Hugging Face, le site qui héberge les modèles :

```bash
service/llmfit.sh hf-search gemma-4-26B-A4B
```

Pour ajouter les modèles du moment au catalogue, sans télécharger les modèles eux-mêmes :

```bash
service/llmfit.sh update --trending 20 --downloads 0
```

Pour retirer ces ajouts :

```bash
service/llmfit.sh update --clear
```

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
