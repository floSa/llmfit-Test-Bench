#!/usr/bin/env bash
# Charge un modèle à la fois dans llama.cpp, relève la mémoire de la carte et lance `llmfit bench`.
# Usage : MODELES=<dossier des fichiers GGUF> banc-essai/llmfit/mesurer.sh chat|chat-texte|e4b|e4b-texte|26b-lite|26b
# Il faut une carte NVIDIA libre et Docker. Le serveur est retiré à la fin.
set -euo pipefail
cd "$(dirname "$0")/../.."
# à part : une mesure enregistrée change ensuite toutes les vitesses annoncées (voir recalage.sh)
export LLMFIT_MAISON=$PWD/donnees/mesures
image=${IMAGE:-ghcr.io/mostlygeek/llama-swap:v272-cuda-b12282}
modeles=${MODELES:-$HOME/modeles-ia}
port=18791
conteneur=banc-llmfit-serveur
U=unsloth
cache=(-ctk q8_0 -ctv q8_0 -fa on --jinja)
quatre=(-np 4 --kv-unified --kv-unified-per-slot 16384)
gros=(-np 1 -c 16384 -ub 512 --threads 4)
case ${1:?modèle à donner} in
  chat)       nom=Qwen/Qwen3.5-4B; o=(-m /m/$U/Qwen3.5-4B-GGUF/Qwen3.5-4B-Q4_K_M.gguf --mmproj /m/$U/Qwen3.5-4B-GGUF/mmproj-F16.gguf "${quatre[@]}") ;;
  chat-texte) nom=Qwen/Qwen3.5-4B; o=(-m /m/$U/Qwen3.5-4B-GGUF/Qwen3.5-4B-Q4_K_M.gguf "${quatre[@]}") ;;
  e4b)        nom=google/gemma-4-E4B-it; o=(-m /m/$U/gemma-4-E4B-it-GGUF/gemma-4-E4B-it-Q4_K_M.gguf --mmproj /m/$U/gemma-4-E4B-it-GGUF/mmproj-F16.gguf "${quatre[@]}") ;;
  e4b-texte)  nom=google/gemma-4-E4B-it; o=(-m /m/$U/gemma-4-E4B-it-GGUF/gemma-4-E4B-it-Q4_K_M.gguf "${quatre[@]}") ;;
  26b-lite)   nom=google/gemma-4-26B-A4B-it; o=(-m /m/$U/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-UD-IQ4_XS.gguf --n-cpu-moe 0 "${gros[@]}") ;;
  26b)        nom=google/gemma-4-26B-A4B-it; o=(-m /m/lmstudio-community/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-Q4_K_M.gguf --n-cpu-moe 18 "${gros[@]}") ;;
  *) echo "modèle inconnu : $1" >&2; exit 2 ;;
esac
carte() { nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits; }
trap 'docker rm -f $conteneur >/dev/null 2>&1 || true' EXIT
avant=$(carte)
docker run -d --name $conteneur --gpus all --pull never -v "$modeles:/m:ro" -p 127.0.0.1:$port:8080 \
  --entrypoint /app/llama-server "$image" --host 0.0.0.0 --port 8080 -ngl 99 --alias $nom "${o[@]}" "${cache[@]}" >/dev/null
for _ in $(seq 150); do curl -sf http://127.0.0.1:$port/health >/dev/null && break; sleep 1; done
charge=$(carte)
echo "\$ llmfit bench $nom --provider llamacpp --url http://127.0.0.1:$port --runs ${PASSAGES:-3}"
service/llmfit.sh bench $nom --provider llamacpp --url http://127.0.0.1:$port --runs ${PASSAGES:-3} 2>&1 || true
echo "modèle $1 ; carte avant $avant Mio ; chargé +$((charge - avant)) Mio ; après la mesure +$(($(carte) - avant)) Mio"
docker logs $conteneur 2>&1 | grep -iE "offloaded|buffer size" | sort -u | cut -c1-150 || true
