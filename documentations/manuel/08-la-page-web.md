# 08. La page web

> Ce chapitre apprend à utiliser llmfit dans un navigateur.
> **Point de départ** : un terminal à la racine du dépôt.
> **Durée** : 5 minutes.

## Ouvrir la page

**Étape 1. Démarrer le serveur**
*Où* : terminal. Laisser la commande tourner, puis ouvrir `http://127.0.0.1:18787` dans le navigateur.

```bash
service/llmfit.sh --memory 16380M serve --host 127.0.0.1 --port 18787
```

Remplacer `16380M` par la mémoire de sa propre carte ([comment la connaître](04-savoir-si-un-modele-tient.md#faire-un-plan-à-lécran)). `127.0.0.1` réserve la page à cet ordinateur : ne pas la changer, car la page permet aussi de lancer un téléchargement.

![Page d'accueil](../img/08-page-web/01-accueil.png)
*Écran : page d'accueil, « Model Fit Explorer ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `VRAM (GB)` | simuler une autre carte, puis `Apply simulation` |
| 2 | `Search` | chercher un nom de modèle |
| 3 | `Fit filter` | choisir les verdicts affichés |
| 4 | Un modèle | un clic ouvre sa fiche à droite |

## Faire un plan

**Étape 2. Ouvrir la fiche d'un modèle**
*Où* : `Search`. Taper `google/gemma-4-26B-A4B-it`, puis cliquer sur la première ligne de la liste.

**Étape 3. Remplir le plan**
*Où* : fiche du modèle, à droite, partie `Planning`. Taper `q8_0` dans `KV quant`, puis cliquer sur `Estimate plan`.

![Plan dans la page web](../img/08-page-web/02-fiche.png)
*Écran : fiche de Gemma 4 26B, partie « Planning ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | `Context` | la longueur de texte voulue |
| 2 | `Estimate plan` | lance le calcul |
| 3 | `Minimum hardware` | la mémoire de carte demandée (`VRAM`) |

*Résultat* : 14,5 Go avec 8 192 jetons de contexte. `Current status` montre le partage avec le processeur (`CPU Offload`), que llmfit juge plus confortable mais plus lent ; le cas « tout sur la carte » est juste en dessous, sous `Run paths`.

## Arrêter

*Où* : terminal. Appuyer sur `Ctrl-C`.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
