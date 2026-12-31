# 11. Glossaire

> Ce chapitre définit les mots du manuel et de l'écran.
> **Point de départ** : un mot inconnu.

| Mot | Sens |
|---|---|
| AWQ, GPTQ, AutoRound | formats de compression lus par vLLM |
| `Baseline` | estimation calculée, sans mesure |
| Cache, `KV` | la mémoire de la conversation en cours. Elle grandit avec le contexte |
| Capacité, `Caps` | ce que le modèle sait faire en plus du texte : images, outils, son |
| Contexte, `Ctx` | la longueur de texte que le modèle garde en tête, en jetons |
| Experts, `MoE` | modèle découpé en parties spécialisées, dont quelques-unes seulement travaillent à chaque mot. Gemma 4 26B en est un |
| CUDA, `Backend` | la façon de parler à la carte graphique ; CUDA pour les cartes NVIDIA |
| Éditeur, `Provider` | la personne ou l'entreprise qui publie le modèle |
| GGUF | le format de fichier des modèles lus par llama.cpp |
| `GB` | llmfit écrit `GB` pour des gibioctets : une carte vendue 16 Go affiche `16.0 GB`. Les tailles de fichiers sont en gigaoctets ordinaires |
| Hugging Face | le site qui héberge la plupart des modèles |
| Jeton, `tok` | un morceau de mot ; `tok/s` et `TPS` : jetons par seconde |
| llama.cpp, Ollama, LM Studio, vLLM (`Runtime`) | les programmes qui font tourner un modèle |
| Mémoire vive, `RAM` | la mémoire de l'ordinateur, plus lente que celle de la carte |
| Module d'image | la partie qui lit les images, dans un fichier à part |
| Paramètres, `Params` | la taille du modèle, en milliards (`B`) |
| Partage avec le processeur, `CPU offload` | une partie du modèle reste en mémoire vive : plus lent, mais un plus gros modèle devient possible |
| Quantification, `Quant` | la compression du modèle : `Q8_0`, `Q6_K`, `Q4_K_M`, `IQ4_XS`, de la moins forte à la plus forte |
| Verdict, `Fit` | `Perfect`, `Good`, `Marginal` ou `Too Tight` |
| `VRAM` | la mémoire de la carte graphique |

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
