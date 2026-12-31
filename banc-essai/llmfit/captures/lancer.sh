#!/usr/bin/env bash
# Refait les images du manuel dans un espace sans réseau. Il faut tmux et un Chromium de Playwright.
cd "$(dirname "$0")/../../.." || exit 1
CHROME=${CHROME:-$(ls -d "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | tail -1)}
LLMFIT_MAISON=$(mktemp -d) # dossier neuf : llmfit garde les filtres d'une fois à l'autre
trap 'rm -rf "$LLMFIT_MAISON"' EXIT
export LLMFIT_MAISON CHROME UV=$(command -v uv)
unshare -rn bash -c 'ip link set lo up; exec "$UV" run --offline --no-project --with playwright python banc-essai/llmfit/captures/manuel.py "$@"' _ "$@"
