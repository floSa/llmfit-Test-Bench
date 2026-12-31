# 07. Mesurer pour de vrai

> Ce chapitre apprend à vérifier la mémoire et la vitesse d'un modèle déjà téléchargé.
> **Point de départ** : un modèle déjà téléchargé, et un programme pour le lancer (llama.cpp, Ollama, LM Studio ou vLLM).
> **Durée** : 5 minutes.
> **Attention** : une mesure enregistrée change ensuite les vitesses annoncées pour **tous** les modèles. Voir plus bas.

<!-- sans-capture : tout se passe en ligne de commande -->

## Mesurer la mémoire

**Étape 1. Relever la mémoire occupée, modèle non chargé**

```bash
nvidia-smi --query-gpu=memory.used --format=csv
```

**Étape 2. Lancer le modèle**
Exemple avec llama.cpp, à adapter au fichier et au programme utilisés :

```text
llama-server -m Qwen3.5-4B-Q4_K_M.gguf -ngl 99 -c 16384 --port 8080
```

**Étape 3. Relever à nouveau la mémoire**, une fois le modèle chargé. Ouvrir un second terminal et relancer la commande de l'étape 1. La différence est la mémoire réelle du modèle.

## Mesurer la vitesse

**Étape 4. Lancer la mesure**, dans ce second terminal. Remplacer l'adresse et le nom par ceux du serveur :

```bash
LLMFIT_MAISON=$PWD/donnees/mesures service/llmfit.sh bench Qwen/Qwen3.5-4B --provider llamacpp --url http://127.0.0.1:8080 --runs 3
```

```text
  TPS:      72.2 avg  (70.0 min / 73.9 max)
  Latency:  4158 ms avg
  Output:   300 tokens avg
```

*Résultat* : 72 jetons par seconde. `plan`, réglé sur la même compression `Q4_K_M`, en annonçait 68.

- **`LLMFIT_MAISON`** range la mesure à part, pour ne pas fausser la suite.
- **Toujours donner `--url`.** Sans lui, llmfit interroge le premier serveur qu'il trouve sur la machine.
- Les noms possibles pour `--provider` sont donnés par `service/llmfit.sh bench --help`.

## Le piège : une mesure recale toutes les vitesses

Sans `LLMFIT_MAISON`, llmfit retient la mesure et corrige toutes les vitesses de la liste, **sans retenir la compression** du modèle mesuré. Après la seule mesure ci-dessus, faite en `Q4_K_M` :

| Modèle affiché dans la liste | Avant | Après | Ce qu'il faut en penser |
|---|---|---|---|
| Qwen3.5 4B en `Q8_0` | 34 | 72 | faux : 72 est la vitesse de `Q4_K_M`, deux fois plus léger |
| Gemma 4 26B en `IQ4_XS` | 24 | 52 | mieux : 60 mesurés |
| Un modèle de 8 milliards en `Q8_0` (8,6 Go) | 19 | 41 | impossible : chaque jeton relit tout le modèle, et cette carte lit 288 Go par seconde, donc 33 jetons au plus |

La commande `plan` n'est pas touchée : elle annonce toujours 68.

Pour oublier les mesures prises sans `LLMFIT_MAISON`, supprimer le dossier `donnees/maison/.local/share/llmfit/benchmarks`.

## Ne pas partager par erreur

`bench --share` publie sur GitHub les mesures **et la description de l'ordinateur**. Pour voir ce qui partirait, sans rien envoyer :

```bash
LLMFIT_MAISON=$PWD/donnees/mesures service/llmfit.sh bench --share --dry-run
```

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
