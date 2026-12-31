# 02. Installer llmfit

> Ce chapitre apprend à installer llmfit et à vérifier qu'il reconnaît la machine.
> **Point de départ** : un terminal Linux ou WSL2, à la racine de ce dépôt.
> **Durée** : 2 minutes.

<!-- sans-capture : tout se passe en ligne de commande -->

## Installer

```bash
service/installer.sh
```

*Résultat* : la dernière ligne affiche `llmfit 1.1.28`.

Le script télécharge 9 Mo, vérifie que le fichier est authentique et le range dans `donnees/bin`. Aucun droit d'administrateur, rien dans le système.

## Vérifier que la machine est reconnue

```bash
service/llmfit.sh system
```

```text
=== System Specifications ===
CPU: AMD Ryzen 5 9600X 6-Core Processor (12 cores)
Total RAM: 31.35 GB
Backend: CUDA
GPU: NVIDIA GeForce RTX 4060 Ti (16.00 GB VRAM, 8.40 GB free, CUDA)
```

| Ligne | À vérifier |
|---|---|
| `GPU` | le nom de la carte et sa mémoire. Absente : voir [En cas de problème](10-en-cas-de-probleme.md) |
| `free` | ce qui reste libre maintenant. D'autres programmes occupent le reste |
| `Total RAM` | sous WSL2, seulement la part donnée à Linux |
| `cores` | llmfit compte les fils d'exécution : 12 pour un processeur de 6 cœurs |

## Désinstaller

Supprimer le dossier `donnees/` du dépôt.

## Bon à savoir

Lancé sans `service/llmfit.sh`, le programme ouvre aussi un serveur web à chaque démarrage. Le script du dépôt l'en empêche.

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
