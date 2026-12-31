#!/usr/bin/env bash
# llmfit du banc : ses fichiers restent dans .maison/, et l'interface web ne démarre pas toute seule.
banc=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$banc/.maison"
HOME="$banc/.maison" XDG_CONFIG_HOME="$banc/.maison/.config" XDG_CACHE_HOME="$banc/.maison/.cache" \
  exec "$banc/bin/llmfit" --no-dashboard "$@"
