#!/usr/bin/env bash
# Exécute chaque usage de llmfit et garde les sorties dans sorties/.
# Lancer par scripts/rejouer.sh : tout se passe dans un espace sans réseau, donc ni le service de
# modèles de la machine ni Internet ne sont joignables.
set -u
banc=$(cd "$(dirname "$0")/.." && pwd)
cd "$banc" || exit 1
ip link set lo up
L=scripts/llmfit.sh
C="--memory 16380M" # carte entière : résultat indépendant des modèles chargés
S=sorties
# Un modèle du catalogue porte le nom d'un assistant commercial : masqué. Le chemin du banc est retiré.
net() { sed -e 's/[Cc]laude/[masqué]/g' -e "s#$banc#.#g"; }
chat=Qwen/Qwen3.5-4B
e4b=google/gemma-4-E4B-it
gros=google/gemma-4-26B-A4B-it

garder() { # nom_de_fichier commande...
  local f=$S/$1
  shift
  { echo "\$ llmfit ${*:2}"; "$@" 2>&1; echo "(code $?)"; } | net >"$f"
}

garder 01-systeme.txt $L system
garder 01-systeme.json.txt $L --json system
garder 02-diagnostic.txt $L doctor --no-update-check
$L list 2>/dev/null | head -20 >$S/03-liste.txt
echo "lignes : $($L list 2>/dev/null | wc -l)" >>$S/03-liste.txt
garder 04-tiennent.txt $L $C fit -n 10
garder 04-parfaits.txt $L $C fit --perfect -n 10
garder 04-outils.txt $L $C fit --tool-use -n 10
garder 04-par-vitesse.txt $L $C fit --sort tps -n 10
garder 04-editeurs.txt $L $C fit --providers unsloth,ggml-org -n 10
garder 04-sans-censure.txt $L $C --uncensored fit -n 5
garder 04-tableur.csv.txt $L $C --csv fit -n 5
garder 05-recherche.txt $L $C search gemma-4-26B-A4B
for m in $chat $e4b $gros; do garder "06-fiche-${m##*/}.txt" $L $C info $m; done
garder 06-fiche.json.txt $L $C --json info $gros
garder 07-conseil.txt $L $C --csv recommend -n 8
garder 07-conseil-vision.txt $L $C --csv recommend --capability vision -n 5
garder 07-conseil-licence.txt $L $C --csv recommend --license apache-2.0 --use-case coding -n 5
garder 07-conseil-nos-trois.txt $L $C --csv recommend --models $chat,$e4b,$gros
garder 07-commande-llamacpp.json.txt $L $C recommend --runtime llamacpp --output-llamacpp -n 2
garder 08-plan.txt $L $C plan $gros --context 16384 --quant IQ4_XS --kv-quant q8_0
garder 08-plan.json.txt $L $C --json --codes plan $gros --context 16384 --quant IQ4_XS --kv-quant q8_0
garder 08-plan-vitesse-visee.txt $L $C plan $gros --context 4096 --quant Q4_K_M --target-tps 40
garder 08-plan-quant-inconnue.txt $L $C plan $gros --context 16384 --quant UD-IQ4_XS
garder 09-carte-8G.txt $L --memory 8G fit -n 5
garder 09-carte-24G.txt $L --memory 24G fit -n 5
garder 09-reste-8.7G.txt $L --memory 8.7G info $gros
garder 09-ram-64G.txt $L $C --ram 64G --cpu-cores 16 info $gros
garder 09-contexte-32k.txt $L $C --max-context 32768 info $gros
garder 09-agent.txt $L $C --agent-turns 10 --agent-turn-tokens 2000 info $chat
garder 09-profils.txt $L hardware list
garder 09-profil-detail.txt $L hardware show "$($L --json hardware list 2>/dev/null | python3 -I -c 'import json,sys; d=json.load(sys.stdin); d=d if isinstance(d,list) else d.get("profiles",d); print(d[0]["name"])')"
garder 09-profil-applique.txt $L --profile "$($L --json hardware list 2>/dev/null | python3 -I -c 'import json,sys; d=json.load(sys.stdin); d=d if isinstance(d,list) else d.get("profiles",d); print(d[0]["name"])')" info $gros
garder 10-face-a-face.txt $L $C diff $chat $e4b
garder 11-simultanes.txt $L $C concurrency $chat --quant Q4_K_M --kv-quant q8_0 --context 16384 --users 4
garder 11-simultanes-gros.txt $L $C concurrency $gros --quant IQ4_XS --kv-quant q8_0 --users 4
garder 12-disque.txt $L $C storage --keep 3
garder 13-kubernetes.yaml.txt $L claim $chat

# 14. Interface web et API, puis capture d'écran de la page
$L serve --host 127.0.0.1 --port 18787 >/dev/null 2>&1 &
serveur=$!
sleep 4
A=http://127.0.0.1:18787
{
  for u in /health "/api/v1/system" "/api/v1/models/top?limit=2" "/api/v1/runtimes" "/api/v1/installed" \
    "/api/v1/storage" "/api/v1/concurrency?model=$chat&context=16384"; do
    echo "GET $u"
    curl -s -m 30 "$A$u" | head -c 900
    echo; echo
  done
  echo "POST /api/v1/plan"
  curl -s -m 30 -H 'Content-Type: application/json' -d "{\"model\":\"$gros\",\"context\":16384,\"quant\":\"IQ4_XS\"}" "$A/api/v1/plan" | head -c 900
  echo
} | net >$S/14-api.txt
chrome=${CHROME:-$(ls -d "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | tail -1)}
if [ -x "$chrome" ]; then
  timeout 60 "$chrome" --no-sandbox --disable-gpu --hide-scrollbars --window-size=1500,950 --virtual-time-budget=15000 \
    --user-data-dir="$banc/.maison/chrome" --screenshot="$banc/documentation/img/interface-web.png" $A/ >/dev/null 2>&1
fi
kill $serveur

# 15. Serveur MCP (pour un agent), sur l'entrée standard
{
  echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"banc","version":"1"}}}'
  echo '{"jsonrpc":"2.0","method":"notifications/initialized"}'
  echo '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
  sleep 3
} | timeout 20 $L serve --mcp 2>/dev/null | python3 -I -c '
import json, sys
for ligne in sys.stdin:
    r = json.loads(ligne).get("result", {})
    for o in r.get("tools", []):
        print(o["name"], ":", o.get("description", "").split(".")[0])
' >$S/15-mcp.txt

# 16. Interface en terminal, pilotée par tmux (serveur tmux à part, à nous seuls)
# dossier court : le chemin d'une prise tmux est limité à une centaine de caractères
TMUX_TMPDIR=$(mktemp -d)
export TMUX_TMPDIR
T="tmux -L bancllmfit"
ecran() { sleep "$2"; $T capture-pane -p -t t | net >"$S/$1"; }
$T new-session -d -s t -x 170 -y 42 "$L $C"
ecran 16-tui-accueil.txt 6
$T send-keys -t t /; sleep 1; $T send-keys -t t -l "google/gemma-4-26B-A4B-it"; sleep 2; $T send-keys -t t Enter
ecran 16-tui-recherche.txt 3
$T send-keys -t t Enter; ecran 16-tui-detail.txt 2
$T send-keys -t t Enter; sleep 1
$T send-keys -t t p; ecran 16-tui-plan.txt 3
$T send-keys -t t Escape; sleep 1
$T send-keys -t t S; ecran 16-tui-simulation.txt 2
$T send-keys -t t Escape; sleep 1
$T send-keys -t t h; ecran 16-tui-aide.txt 2
$T kill-server
rm -f "$TMUX_TMPDIR"/tmux-*/bancllmfit
rmdir "$TMUX_TMPDIR"/tmux-* "$TMUX_TMPDIR"

# 17. Mesure réelle : la mécanique seulement, contre un faux serveur
python3 scripts/faux_serveur.py &
faux=$!
sleep 1
F() { HOME="$banc/.maison/faux" bin/llmfit --no-dashboard "$@"; }
garder 17-mesure-faux-serveur.txt F bench faux-modele --provider llamacpp --url http://127.0.0.1:18790 --runs 2
garder 17-partage-a-blanc.txt F bench --share --dry-run
kill $faux

# 18. Usages non couverts : l'aide seule
for c in download run cluster update hf-search; do garder "18-aide-$c.txt" $L $c --help; done
