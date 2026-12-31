# Fiche technique

## Le dépôt

| Élément | Rôle |
|---|---|
| `service/installer.sh` | télécharge la version figée, vérifie sa somme de contrôle, l'installe dans `donnees/bin` |
| `service/llmfit.sh` | lance llmfit avec ses fichiers dans `donnees/maison` et sans serveur web |
| `LLMFIT_MAISON` | variable : autre dossier pour les fichiers de llmfit, mesures comprises |
| `banc-essai/` | essais, mesures et captures : voir [banc-essai](../banc-essai/README.md) |

## Versions et licences

| Composant | Version | Licence |
|---|---|---|
| llmfit | 1.1.28, programme Linux x86_64 de 51 Mo | MIT |
| llama.cpp, pour les mesures | b12282, dans l'image llama-swap v272 | MIT |
| Ce dépôt | | MIT, Copyright (c) 2026 floSa |

## Ports, tous sur 127.0.0.1

| Port | Usage |
|---|---|
| 18787 | page web et API de llmfit |
| 18791 | llama.cpp, le temps d'une mesure |

## Ce qui sort de la machine

| Action | Vers | Pour l'éviter |
|---|---|---|
| `update`, `hf-search`, `download` | Hugging Face | ne pas les lancer |
| `doctor` | GitHub, pour la dernière version | `--no-update-check` |
| Touche `b` de l'interface en terminal | localmaxxing.com | ne pas l'ouvrir |
| `bench --share` | GitHub : mesures et description de la machine | `--dry-run` montre le contenu sans l'envoyer |

Sans `--url`, `bench` interroge les serveurs de modèles de la machine : Ollama, LM Studio, vLLM, llama.cpp.
