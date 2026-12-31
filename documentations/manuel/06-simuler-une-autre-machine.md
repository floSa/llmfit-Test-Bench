# 06. Simuler une autre machine

> Ce chapitre apprend à savoir ce que changerait une autre carte graphique, avant de l'acheter.
> **Point de départ** : llmfit ouvert, aucun filtre actif ([les remettre à zéro](05-chercher-un-modele.md#filtrer-à-lécran)), la recherche du [chapitre 03](03-premiers-pas.md) à l'écran.
> **Durée** : 5 minutes.

## Essayer une carte de 24 Go

**Étape 1. Changer la mémoire de la carte**
*Où* : liste. Appuyer sur `S`, puis `Tab` pour atteindre `VRAM/GPU`, `Ctrl-U`, et taper `24`.

![Fenêtre de simulation](../img/06-simuler/01-fenetre.png)
*Écran : fenêtre « Hardware Simulation ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `VRAM/GPU (GB)` | la mémoire de la carte imaginée |

**Étape 2. Appliquer**
*Où* : même fenêtre. Appuyer sur `Entrée`.

![Liste recalculée pour 24 Go](../img/06-simuler/02-resultat.png)
*Écran : liste recalculée, marque « SIM » en haut à gauche.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | La carte simulée | 24 Go au lieu de 16 |
| 2 | Le nouveau résultat | 90 % de la carte, contexte de 16 000 jetons au lieu de 9 000 |

*Résultat* : le même modèle passe de la compression `IQ4_XS` à `Q6_K`, moins forte. La vitesse ne monte pas, car **llmfit garde la rapidité de la carte actuelle** : seule la mémoire change. Pour revenir à la vraie machine : `S`, puis `Ctrl-R`.

## Simuler en une commande

| Question | Option à ajouter |
|---|---|
| Et avec une carte de 8 ou 24 Go ? | `--memory 8G`, `--memory 24G` |
| Et s'il ne reste que 8,7 Go à côté d'un autre programme ? | `--memory 8.7G` |
| Et avec plus de mémoire vive ? | `--ram 64G` |
| Et avec un contexte de 32 000 jetons ? | `--max-context 32768` |

L'option se place avant la commande :

```bash
service/llmfit.sh --memory 24G info google/gemma-4-26B-A4B-it
```

*Résultat* : la fiche donne `Best Quant: Q6_K`, comme à l'écran.

## Partir d'une machine connue

Un profil décrit une machine complète, rapidité comprise. Trois sont fournis :

```bash
service/llmfit.sh hardware list
```

```text
NAME                             RAM  UNIFIED      GPU BW
apple-m3-max-128gb            128 GB      yes    400 GB/s
nvidia-rtx-4090                64 GB       no   1008 GB/s
ryzen-ai-max-plus-395         128 GB      yes    256 GB/s
```

`RAM` est la mémoire de l'ordinateur, pas celle de la carte. `UNIFIED` : la carte et l'ordinateur partagent la même mémoire. `GPU BW` : la rapidité de la carte.

```bash
service/llmfit.sh --profile nvidia-rtx-4090 info google/gemma-4-26B-A4B-it
```

*Résultat* : avec cette carte, 83 jetons par seconde annoncés pour Gemma 4 26B, contre 24 sur la machine d'essai.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
