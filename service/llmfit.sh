#!/usr/bin/env bash
# Lance llmfit : ses fichiers restent dans donnees/maison, et l'interface web ne démarre pas toute seule.
# LLMFIT_MAISON=<dossier> : ranger les fichiers ailleurs, pour garder des mesures à part.
banc=$(cd "$(dirname "$0")/.." && pwd)
maison=${LLMFIT_MAISON:-$banc/donnees/maison}
mkdir -p "$maison"
HOME="$maison" XDG_CONFIG_HOME="$maison/.config" XDG_CACHE_HOME="$maison/.cache" XDG_DATA_HOME="$maison/.local/share" \
  exec "$banc/donnees/bin/llmfit" --no-dashboard "$@"
