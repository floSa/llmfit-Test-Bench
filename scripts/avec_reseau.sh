#!/usr/bin/env bash
# Les deux usages qui interrogent Hugging Face. Ils lisent des fiches de modèles, aucun poids.
banc=$(cd "$(dirname "$0")/.." && pwd)
cd "$banc" || exit 1
L() { env -u HF_TOKEN -u HUGGING_FACE_HUB_TOKEN scripts/llmfit.sh "$@"; }
{ echo "\$ llmfit hf-search gemma-4-26B-A4B"; L hf-search gemma-4-26B-A4B 2>&1; echo "(code $?)"; } >sorties/19-recherche-huggingface.txt
{
  echo "\$ llmfit update --trending 2 --downloads 0"; L update --trending 2 --downloads 0 2>&1; echo "(code $?)"
  echo "\$ llmfit update --status"; L update --status 2>&1
  echo "\$ llmfit update --clear"; L update --clear 2>&1
} | sed "s#$banc#.#g" >sorties/19-mise-a-jour-catalogue.txt
