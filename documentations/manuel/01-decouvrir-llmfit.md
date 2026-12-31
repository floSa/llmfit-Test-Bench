# 01. Découvrir llmfit

> Ce chapitre apprend à quoi sert llmfit, et ce qu'il ne faut pas lui demander.
> **Point de départ** : aucun. Rien n'est à installer pour lire ce chapitre.
> **Durée** : 5 minutes.

## Le problème

Un modèle de langage pèse de 2 à plus de 100 Go. Pour répondre vite, il doit tenir **en entier** dans la mémoire de la carte graphique. Or le poids du fichier ne suffit pas : la conversation prend aussi de la place. Sans calcul, on télécharge 15 Go pour découvrir que le modèle ne démarre pas, ou qu'il répond un mot par seconde.

llmfit fait ce calcul à l'avance, pour plus de 23 000 modèles, dont environ 19 000 qu'un ordinateur sous Linux avec une carte NVIDIA sait lancer.

```mermaid
flowchart LR
    A["La machine<br/>carte, mémoire, processeur"] --> C{llmfit}
    B["Le catalogue<br/>23 000 modèles"] --> C
    C --> D["Tient ou ne tient pas"]
    C --> E["Mémoire demandée"]
    C --> F["Vitesse probable"]
```

## Les mots à connaître

| Mot | Sens |
|---|---|
| Mémoire de la carte (VRAM) | la mémoire de la carte graphique, différente de celle de l'ordinateur |
| Quantification | la compression du modèle. `Q8_0` est peu compressé, `Q4_K_M` pèse environ deux fois moins et perd un peu en qualité |
| Contexte | la longueur de texte que le modèle garde en tête. Plus il est long, plus il prend de mémoire |
| Paramètres | la taille du modèle, en milliards : `8B` pour 8 milliards |
| Jeton | un morceau de mot. 50 jetons par seconde se lisent plus vite que la parole |

## Quand s'en servir

| Situation | llmfit ? |
|---|---|
| « Que puis-je essayer sur cette machine ? » | oui |
| « Ce modèle est-il bien trop gros ? » | oui |
| « Quelle carte graphique acheter ? » | oui, comme première indication |
| « Tient-il à 1 Go près ? » | non : le charger et regarder |
| « À quelle vitesse exacte répondra-t-il ? » | non : [mesurer](07-mesurer-pour-de-vrai.md) |
| « Est-il assez bon pour mon travail ? » | non : lui poser ses propres questions |

## Peut-on le croire ?

![Mémoire et vitesse annoncées par llmfit, et mesurées](../img/prediction-et-mesure.png)

*Compression `Q4_K_M` ou `IQ4_XS`, contexte de 65 536 jetons pour les deux premiers, 16 384 pour Gemma 4 26B, conversation compressée en `q8_0`. Plus la barre bleue et la barre orange se ressemblent, plus llmfit dit vrai.*

- **La mémoire** est un bon ordre de grandeur quand le modèle tient en entier sur la carte.
- **La vitesse** est juste pour Qwen3.5 4B, bien trop basse pour les Gemma.
- **Un modèle partagé** entre la carte et le processeur est très mal estimé.

Le bon usage : llmfit réduit une longue liste à deux ou trois candidats, puis un essai réel décide.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
