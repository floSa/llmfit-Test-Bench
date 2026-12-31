#!/usr/bin/env bash
# Montre comment une mesure enregistrée par `llmfit bench` change les vitesses annoncées pour tous les modèles.
# À lancer après mesurer.sh : reprend la mesure la plus ancienne de donnees/mesures (celle de `chat`).
set -euo pipefail
cd "$(dirname "$0")/../.."
P=.local/share/llmfit/benchmarks/pending
essai=$(mktemp -d)
trap 'rm -rf "$essai"' EXIT
mkdir -p "$essai/vide" "$essai/une/$P"
grep -l '"Qwen/Qwen3.5-4B"' donnees/mesures/$P/*.json | head -1 | xargs -I{} cp {} "$essai/une/$P/"
for cas in vide une; do
  echo "== mesures enregistrées : $([ $cas = vide ] && echo aucune || echo "une, Qwen3.5 4B en Q4_K_M")"
  export LLMFIT_MAISON=$essai/$cas
  service/llmfit.sh --memory 16380M --json recommend --models \
    Qwen/Qwen3.5-4B,google/gemma-4-E4B-it,google/gemma-4-26B-A4B-it,saidutta69/DeepSeek-R1-Qwen3-8B-heretic | python3 -I -c '
import json, sys
for m in json.load(sys.stdin)["models"]:
    print(m["name"], "|", m["best_quant"], "|", m["estimated_tps"], "jetons/s |", m["estimate_confidence_label"])'
  echo "plan de Qwen3.5 4B en Q4_K_M :$(service/llmfit.sh --memory 16380M plan Qwen/Qwen3.5-4B --context 16384 --quant Q4_K_M | grep -m1 'est speed')"
done
