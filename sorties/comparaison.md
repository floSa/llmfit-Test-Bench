## Même réglage que le service (quantification, contexte, cache en q8_0)

| Modèle | Mémoire prédite, Mio | Mesurée, Mio | Écart | Écart, module d'image retiré | Vitesse prédite, jetons/s | Mesurée | Écart |
|---|---|---|---|---|---|---|---|
| chat (Qwen3.5 4B) | 4 178 | 5 293 | -21 % | -10 % | 68.0 | 68.1 | -0 % |
| gemma-4-e4b | 7 791 | 5 180 | +50 % | +84 % | 39.6 | 63.2 | -37 % |
| gemma-4-26b-lite | 15 842 | 13 616 | +16 % | pas de module | 24.3 | 61 | -60 % |

## Sans rien régler (`llmfit info`)

| Modèle | Quantification choisie par llmfit | Mémoire prédite, Mio | Écart | Vitesse prédite | Écart | Verdict |
|---|---|---|---|---|---|---|
| chat (Qwen3.5 4B) | Q8_0 | 5 437 | +3 % | 34.0 | -50 % | Perfect |
| gemma-4-e4b | Q8_0 | 9 196 | +78 % | 19.8 | -69 % | Perfect |
| gemma-4-26b-lite | IQ4_XS | 15 718 | +15 % | 24.3 | -60 % | Marginal |

## Taille du fichier (vérifiable sans carte)

| Modèle | Prédite, Go | Fichier présent, Go | Écart |
|---|---|---|---|
| chat (Qwen3.5 4B) | 2.70 | 2.74 | -1 % |
| gemma-4-e4b | 4.64 | 4.98 | -7 % |
| gemma-4-26b-lite | 13.94 | 13.60 | +2 % |
| gemma-4-26b (Q4_K_M) | 14.97 | 16.80 | -11 % |

## Couches laissées au processeur (gemma-4-26b, 8,7 Gio libres, --ram 14G pour obtenir la même quantification)

| Grandeur | Prédite | Mesurée | Écart |
|---|---|---|---|
| Mémoire de la carte, Mio (Q4_K_M) | 2 437 | environ 8 057 | -70 % |
| Vitesse, jetons/s | 16.8 | 28 | -40 % |
