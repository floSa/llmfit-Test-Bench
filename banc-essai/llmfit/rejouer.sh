#!/usr/bin/env bash
# Rejoue tout le tour de l'outil, sans réseau ni carte graphique (llmfit la détecte, ne la charge pas).
cd "$(dirname "$0")/../.." || exit 1
mkdir -p banc-essai/resultats/llmfit
exec unshare -rn bash banc-essai/llmfit/tour.sh
