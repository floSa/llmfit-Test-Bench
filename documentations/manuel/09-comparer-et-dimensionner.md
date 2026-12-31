# 09. Comparer et dimensionner

> Ce chapitre apprend à départager deux modèles, à compter les conversations possibles et à prévoir le disque.
> **Point de départ** : un terminal à la racine du dépôt.
> **Durée** : 5 minutes.

<!-- sans-capture : tout se passe en ligne de commande -->

## Comparer deux modèles

```bash
service/llmfit.sh --memory 16380M diff Qwen/Qwen3.5-4B google/gemma-4-E4B-it
```

```text
Metric                M1: Qwen/Qwen3.5-4B     M2: google/gemma-4-E4B-it
Score                 84.7                    85.4 (+0.7)
Baseline tok/s        34.0                    19.8 (-14.2)
Memory %              33.2%                   56.1% (+22.9)
Context               262144 tokens           131072 tokens
```

Vitesse et mémoire valent ici pour la compression choisie par llmfit, `Q8_0`. Pour une autre compression, utiliser [`plan`](04-savoir-si-un-modele-tient.md).

**Ne pas choisir sur le `Score`.** Il mélange la qualité supposée, la vitesse, la place restante et le contexte. Exemple avec trois modèles et 60 questions sur des documents : l'ordre des notes est l'inverse de celui des bonnes réponses.

| Modèle | Note de llmfit | Bonnes réponses sur 60 |
|---|---|---|
| Gemma 4 E4B | 85,4 | 43 |
| Qwen3.5 4B | 84,7 | 47 |
| Gemma 4 26B | 68,6 | **57** |

## Combien de conversations en même temps ?

```bash
service/llmfit.sh --memory 16380M concurrency google/gemma-4-26B-A4B-it --quant IQ4_XS --kv-quant q8_0
```

```text
    context  clamp     KV/session  sessions
         4k               0.50 GB         5
         8k               1.00 GB         2
        16k               1.99 GB         1
        32k               3.98 GB         0
```

Lecture : une seule conversation de 16 000 jetons, ou cinq de 4 000. `KV/session` est la mémoire d'une conversation ; `clamp` se remplit si le contexte demandé dépasse celui du modèle.

C'est ce qui **tient en mémoire**, pas ce qui reste rapide : les conversations simultanées se partagent la vitesse de la carte. Pour savoir combien de personnes servir, faire un test de charge.

## Quel disque ?

```bash
service/llmfit.sh storage --keep 3
```

*Résultat* : 17 Go pour les trois modèles les mieux notés. Le disque conseillé, 256 Go, vient surtout des 100 Go que llmfit réserve au système.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
