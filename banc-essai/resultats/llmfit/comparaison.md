## Même réglage que le serveur

| Modèle | Quantification | Mémoire prédite, Mio | Mesurée | Écart | Écart, sans module d'image | Vitesse prédite, jetons/s | Mesurée | Écart |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5 4B | Q4_K_M | 4 178 | 5 297 | -21 % | -6 % | 68.0 | 72.2 | -6 % |
| Gemma 4 E4B | Q4_K_M | 7 791 | 5 179 | +50 % | +91 % | 39.6 | 64.8 | -39 % |
| Gemma 4 26B | IQ4_XS | 15 842 | 13 465 | +18 % | pas de module | 24.3 | 59.6 | -59 % |
| Gemma 4 26B, partagé avec le processeur | Q4_K_M | 2 437 | 8 393 | -71 % | pas de module | 16.7 | 28.4 | -41 % |

## Sans rien régler (`llmfit info`)

| Modèle | Quantification choisie | Mémoire prédite, Mio | Écart | Vitesse prédite | Écart | Verdict |
|---|---|---|---|---|---|---|
| Qwen3.5 4B | Q8_0 | 5 437 | +3 % | 34.0 | -53 % | Perfect |
| Gemma 4 E4B | Q8_0 | 9 196 | +78 % | 19.8 | -69 % | Perfect |
| Gemma 4 26B | IQ4_XS | 15 718 | +17 % | 24.3 | -59 % | Marginal |

## Taille du fichier

| Modèle | Prédite, Go | Réelle, Go | Écart |
|---|---|---|---|
| Qwen3.5 4B, Q4_K_M | 2.70 | 2.74 | -1 % |
| Gemma 4 E4B, Q4_K_M | 4.64 | 4.98 | -7 % |
| Gemma 4 26B, IQ4_XS | 13.94 | 13.60 | +2 % |
| Gemma 4 26B, partagé avec le processeur, Q4_K_M | 14.97 | 16.80 | -11 % |
