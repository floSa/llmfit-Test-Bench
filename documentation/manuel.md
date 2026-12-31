# Manuel de llmfit 1.1.28

Tout ce qui suit a été exécuté le 28 décembre 2026, sauf mention contraire. Chaque commande a sa sortie dans
`sorties/`. Dans les exemples, `llmfit` désigne `scripts/llmfit.sh`.

Mots utiles : la **quantification** est la compression d'un modèle (Q8_0 pèse plus que Q4_K_M). Le
**contexte** est la longueur de texte que le modèle garde en tête, et le **cache** (« KV ») la mémoire que ce
texte occupe. Un **jeton** est un morceau de mot.

## 1. Installer

`scripts/installer.sh` prend la version v1.1.28 (publiée le 27 décembre 2026) dans les
[publications officielles](https://github.com/AlexsJones/llmfit/releases/tag/v1.1.28).

| | |
|---|---|
| Archive | `llmfit-v1.1.28-x86_64-unknown-linux-gnu.tar.gz`, 9 253 386 octets |
| Somme SHA-256 | `83f12d0269c62d4b138d8479d10881c7294e78fbe11095037ba14e522eeed933`, identique au fichier publié |
| Programme | un seul fichier de 51 Mo, dans `bin/` |

Rien n'est installé dans le système. `scripts/llmfit.sh` range les fichiers de llmfit dans `.maison/` et ajoute
`--no-dashboard` : sans lui, l'interface en terminal **démarre aussi un serveur web** sur 127.0.0.1:8787.

## 2. Statistiques et réseau

Aucun envoi de statistiques n'a été trouvé dans le code de cette version : il n'y a donc aucun réglage à
couper. Les accès au réseau lus dans le code, tous liés à une action :

| Action | Vers | Comment l'éviter |
|---|---|---|
| `update`, `hf-search`, `download` | Hugging Face | ne pas les lancer |
| `doctor` | GitHub, pour la dernière version | `--no-update-check` |
| Vue des mesures d'autres utilisateurs (touche `b`) | localmaxxing.com | ne pas l'ouvrir |
| `bench --share` | GitHub : publie les mesures **avec la description de la machine** | ne pas l'utiliser ; `--dry-run` montre le contenu |

llmfit interroge aussi les serveurs de modèles de la machine (Ollama, LM Studio, vLLM, llama.cpp sur le port
8080 par défaut). Hors recherche et mise à jour du catalogue, le tour de l'outil a tourné sans aucun réseau
(`unshare -rn`), et tout a répondu. Aucune capture des échanges réseau n'a été faite.

## 3. Détecter la machine

```bash
llmfit system          # ou : llmfit --json system
llmfit doctor --no-update-check
```

Vérification sous WSL ([sortie](../sorties/01-systeme.txt)) :

| Élément | llmfit | Vérifié par | Verdict |
|---|---|---|---|
| Carte | RTX 4060 Ti, 16,00 « GB » | `nvidia-smi` : 16 380 Mio | juste |
| Mémoire libre de la carte | 8,46 | `nvidia-smi` : 8 661 Mio au même moment (les valeurs bougent ensuite) | juste, affichage de Windows compris dans l'occupé |
| Mémoire vive | 31,35 | `free` et `.wslconfig` (32 Go) | c'est la part donnée à WSL ; Windows en a 61,6 |
| Processeur | 12 cœurs | Ryzen 5 9600X, 6 cœurs et 12 fils | ce sont les fils |

Les « GB » de mémoire de llmfit sont des Gio (1 024 Mio). llmfit reconnaît WSL et l'affiche.

`doctor` ([sortie](../sorties/02-diagnostic.txt)) ajoute les réponses brutes de `nvidia-smi` et des autres
outils : c'est la commande à lancer si la carte est mal vue.

## 4. Voir ce qui tient

```bash
llmfit list                                   # tout le catalogue : 23 254 modèles
llmfit fit -n 10                              # ceux qui tiennent, les mieux notés d'abord
llmfit search gemma-4-26B-A4B
llmfit info google/gemma-4-26B-A4B-it         # la fiche d'un modèle
```

| Filtre | Commande | Sortie |
|---|---|---|
| Confortables seulement | `fit --perfect` | [04-parfaits](../sorties/04-parfaits.txt) |
| Appel d'outils | `fit --tool-use` | [04-outils](../sorties/04-outils.txt) |
| Tri par vitesse | `fit --sort tps` | [04-par-vitesse](../sorties/04-par-vitesse.txt) |
| Éditeurs choisis | `fit --providers unsloth,ggml-org` | [04-editeurs](../sorties/04-editeurs.txt) |
| Modèles sans censure | `--uncensored fit` | [04-sans-censure](../sorties/04-sans-censure.txt) |
| Tableur | `--csv fit` | [04-tableur](../sorties/04-tableur.csv.txt) |

`list` montre tout ; `fit` juge la tenue (`Perfect`, `Good`, `Marginal`, `Too Tight`) et cache 3 860 modèles
d'un format que cette machine ne sait pas lancer.

## 5. Demander un conseil

```bash
llmfit recommend -n 8
llmfit recommend --capability vision
llmfit recommend --license apache-2.0 --use-case coding
llmfit recommend --models Qwen/Qwen3.5-4B,google/gemma-4-E4B-it,google/gemma-4-26B-A4B-it
```

Les trois premiers conseils généraux ([sortie](../sorties/07-conseil.txt)) sont des dépôts de particuliers :
des mélanges ou des retouches de Qwen, en AWQ, AutoRound ou Q8_0. Pour un choix sérieux, **donner sa propre liste avec
`--models`**. L'option `--output-llamacpp` n'a ajouté ici aucune commande de lancement, seulement une commande
de vérification `llama-bench`.

## 6. Préparer un modèle précis

```bash
llmfit plan google/gemma-4-26B-A4B-it --context 16384 --quant IQ4_XS --kv-quant q8_0
```

C'est la commande la plus utile avant un téléchargement : mémoire demandée à ce contexte, vitesse par chemin
(carte, partage avec le processeur, processeur seul), mémoire à ajouter pour monter d'un cran, et effet de la
compression du cache ([sortie](../sorties/08-plan.txt), [JSON](../sorties/08-plan.json.txt)).

`--target-tps 40` demande une vitesse : ici « aucun chemin possible », code d'erreur 1. La quantification
`UD-IQ4_XS`, celle du fichier présent, est refusée : prendre `IQ4_XS`.

## 7. Simuler une autre machine

| Question | Commande |
|---|---|
| Avec une carte de 8 ou 24 Go ? | `--memory 8G`, `--memory 24G` |
| Avec ce qu'il reste à côté d'un autre service ? | `--memory 8.7G` |
| Avec plus de mémoire vive ou de cœurs ? | `--ram 64G --cpu-cores 16` |
| Avec un contexte plus long ? | `--max-context 32768` : 96 % devient 97 % pour le 26B |
| Pour un agent à 10 allers-retours ? | `--agent-turns 10 --agent-turn-tokens 2000` |
| Sur une machine type ? | `hardware list`, `hardware show <nom>`, `--profile <nom>` |

Trois profils sont fournis (`apple-m3-max-128gb`, `nvidia-rtx-4090`, `ryzen-ai-max-plus-395`) ;
`hardware validate` contrôle un profil écrit soi-même (non essayé).

## 8. Comparer, dimensionner

| Usage | Commande | Ce qui sort |
|---|---|---|
| Deux modèles face à face | `diff A B` | [notes, vitesse, place, côte à côte](../sorties/10-face-a-face.txt) |
| Plusieurs conversations | `concurrency <modèle> --context 16384 --users 4` | [42 pour Qwen3.5 4B](../sorties/11-simultanes.txt) ; [1 seule à 16 000 jetons pour le 26B](../sorties/11-simultanes-gros.txt) |
| Taille du disque | `storage --keep 3` | [SSD conseillé](../sorties/12-disque.txt) |
| Grappe Kubernetes | `claim <modèle>` | [une demande de ressource en YAML](../sorties/13-kubernetes.yaml.txt), non appliquée |

`concurrency` compte ce qui **tient en mémoire**, pas la vitesse de chacun. Sur cette machine, quatre requêtes
simultanées à `chat` descendent chacune de 68 à 46 jetons/s (LLM-Service, annexe A1) : llmfit ne le dit pas.

## 9. Interfaces

**Terminal** (`llmfit` sans argument) : tableau filtrable. Essayés : recherche `/`
([écran](../sorties/16-tui-recherche.txt)), fiche `Entrée` ([écran](../sorties/16-tui-detail.txt)), plan `p`
([écran](../sorties/16-tui-plan.txt)), simulation `S` ([écran](../sorties/16-tui-simulation.txt)), aide `h`
([écran](../sorties/16-tui-aide.txt)). L'aide liste d'autres touches (thèmes, filtres, comparaison) non
essayées.

**Web et API** : `llmfit serve --host 127.0.0.1 --port 18787` ([réponses de l'API](../sorties/14-api.txt)).

![Page web de llmfit](img/interface-web.png)

L'API a une adresse qui lance un téléchargement (`POST /api/v1/download`), refusée hors de la machine d'après
le code. Elle n'a pas été appelée. Garder l'écoute sur 127.0.0.1.

**Agent** : `llmfit serve --mcp` propose [9 outils](../sorties/15-mcp.txt) ; la liste a été demandée, aucun
outil n'a été appelé depuis un agent.

## 10. Mesurer pour de vrai

```bash
llmfit bench <modèle> --provider llamacpp --url http://<serveur>
```

llmfit ne charge rien lui-même : il interroge un serveur déjà démarré. La carte étant prise, la mécanique
seule a été essayée contre un faux serveur ([sortie](../sorties/17-mesure-faux-serveur.txt)) : les « 99,8
jetons/s » ne mesurent rien.

- **Toujours donner `--url`.** Sans lui, llmfit cherche les serveurs de la machine, ici le service partagé :
  la mesure y chargerait un modèle.
- La mesure est gardée sur le disque. Dans l'essai, la fiche du modèle ne l'a pas reprise à la place de son
  estimation ; avec un vrai serveur, ce n'est pas vérifié.
- `--quality`, `--routing`, `--tool-calls` : notes par des questions à l'outil, non essayées.

## 11. Catalogue

```bash
llmfit hf-search gemma-4-26B-A4B                  # chercher des dépôts GGUF
llmfit update --trending 2 --downloads 0          # ajouter des modèles récents au catalogue
llmfit update --status ; llmfit update --clear
```

Essayés ([recherche](../sorties/19-recherche-huggingface.txt), [mise à jour](../sorties/19-mise-a-jour-catalogue.txt)).
`update` lit la fiche (`config.json`) de chaque modèle ajouté, aucun poids.

## Usages non couverts

| Usage | Raison |
|---|---|
| `download` (et le téléchargement depuis l'interface) | télécharge des poids : interdit par les règles du banc (13,9 Go pour le 26B) |
| `run` | charge un modèle sur la carte, prise par un autre banc ; aucun llama.cpp installé hors Docker |
| `bench` sur un vrai modèle | même raison |
| `bench --share` pour de vrai | publierait des données sur GitHub |
| `cluster`, `--cluster`, `claim` appliqué | pas de grappe |
| `serve --send-events` (NATS), `--unix-socket` | pas de serveur NATS, sans intérêt ici |
| `hardware validate`, `bench --quality/--routing/--tool-calls`, outils MCP appelés | non essayés |
| Application de bureau, paquet Python | hors du besoin |

## Pièges

1. **Le verdict de `plan` change avec ce qui est chargé.** Sans `--memory`, il juge sur la mémoire libre du
   moment. Carte occupée par un autre banc, le même `chat` passe de 68 à 24 jetons/s, « partagé avec le
   processeur » dans la réponse JSON ; le texte, lui, ne montre que la mention de la mémoire libre
   ([sortie](../sorties/plan-carte-occupee.txt)). Fixer `--memory 16380M` pour comparer.
2. **Avec des couches au processeur, le conseil change avec la mémoire vive libre.** Même modèle, même carte :
   Q3_K_M avec 12 Gio, Q4_K_M avec 14, Q8_0 avec 31, et de 8 à 22 jetons/s
   ([sortie](../sorties/processeur-selon-memoire-vive.txt)). llmfit prend la plus grosse quantification qui
   entre.
3. **Gemma est mal estimée.** Sur `gemma-4-e4b`, llmfit compte 2,8 Gio de cache en gardant tout le contexte
   dans toutes les couches. Explication probable, non vérifiée : llama.cpp n'en garde qu'une fenêtre pour la
   plupart des couches de Gemma. De plus, le fichier et son module d'image (5 692 Mio) dépassent la mémoire
   mesurée (5 180 Mio) : tout le modèle n'est pas sur la carte.
4. **La vitesse est calculée, pas mesurée** : débit mémoire de la carte, multiplié par 0,55, divisé par la
   taille du modèle. Elle est tombée juste pour `chat` et trop basse de 37 à 60 % pour les Gemma.
5. **Le module d'image n'est pas compté.**
6. **La note ne vaut pas une évaluation** : sur nos questions, l'ordre est inverse.
7. **Les autres modèles chargés sont ignorés.** `gemma-4-26b-lite` « tient », mais seulement en déchargeant
   `chat`.

## Ce que llmfit ne sait pas

- **La qualité sur vos questions** : sa note vient du nombre de paramètres, de la famille et de la
  compression. Ici, il faut les 60 questions du socle.
- **Plusieurs utilisateurs** : un plafond de mémoire, aucun délai.
- **Plusieurs modèles ensemble** : `chat`, `embed` et `rerank` occupent environ 7 Go en permanence sur cette
  machine. Seul moyen : réduire soi-même la carte avec `--memory`.
