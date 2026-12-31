# A3. Automatiser

> **Objet** : utiliser llmfit depuis un programme, une API ou un agent.
> **Prérequis** : chapitres 02 et 04.
> **Version décrite** : llmfit 1.1.28.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation ou le code officiels ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : garder l'adresse `127.0.0.1`. L'API sait lancer un téléchargement.

## Sommaire

- [1. Sortie JSON](#1-sortie-json)
- [2. API web](#2-api-web)
- [3. Agent, par MCP](#3-agent-par-mcp)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Sortie JSON

`--json` se place avant la commande. `--codes` remplace les libellés par des mots stables, à préférer dans un programme.

```bash
service/llmfit.sh --memory 16380M --json --codes plan google/gemma-4-26B-A4B-it --context 16384 --quant IQ4_XS --kv-quant q8_0
```

[Vérifié] [`sortie`](../../banc-essai/resultats/llmfit/08-plan.json.txt). Code de retour : 0 si le calcul aboutit, 1 sinon. `banc-essai/llmfit/comparer.py` montre comment lire le résultat en Python.

## 2. API web

```bash
service/llmfit.sh serve --host 127.0.0.1 --port 18787
```

| Adresse | Réponse |
|---|---|
| `GET /health` | le serveur répond |
| `GET /api/v1/system` | la machine |
| `GET /api/v1/models/top?limit=2` | les modèles les mieux notés |
| `GET /api/v1/concurrency?model=…&context=16384` | les conversations possibles |
| `GET /api/v1/storage` | le disque conseillé |
| `POST /api/v1/plan` | le plan d'un modèle |

```bash
curl -s -H 'Content-Type: application/json' -d '{"model":"google/gemma-4-26B-A4B-it","context":16384,"quant":"IQ4_XS"}' http://127.0.0.1:18787/api/v1/plan
```

[Vérifié] [`réponses`](../../banc-essai/resultats/llmfit/14-api.txt). `POST /api/v1/download` lance un téléchargement ; d'après le code, il est refusé depuis une autre machine. [Source]

## 3. Agent, par MCP

MCP est le protocole qui donne des outils à un agent. La commande à déclarer dans l'agent, avec le chemin complet du dépôt :

```text
<chemin du dépôt>/service/llmfit.sh serve --mcp
```

Neuf outils sont proposés : machine, recherche, fiche, plan, conseil, conversations possibles, disque, modèles installés, programmes trouvés. [Vérifié] pour la [`liste`](../../banc-essai/resultats/llmfit/15-mcp.txt), [À tester] pour leur usage par un agent.

## Dépannage

Le port 18787 est pris : en choisir un autre avec `--port`.

## Sources

- `service/llmfit.sh serve --help` et code de la version 1.1.28 : <https://github.com/AlexsJones/llmfit/tree/v1.1.28>
