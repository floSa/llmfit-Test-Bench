#!/usr/bin/env bash
# Installe llmfit dans donnees/bin : version figée, somme de contrôle vérifiée, rien dans le système.
set -euo pipefail
banc=$(cd "$(dirname "$0")/.." && pwd)
version=v1.1.28
nom=llmfit-$version-x86_64-unknown-linux-gnu
somme=83f12d0269c62d4b138d8479d10881c7294e78fbe11095037ba14e522eeed933
essai="$banc/donnees/maison/telechargement"
mkdir -p "$essai"
curl -fsSL -o "$essai/$nom.tar.gz" "https://github.com/AlexsJones/llmfit/releases/download/$version/$nom.tar.gz"
echo "$somme  $essai/$nom.tar.gz" | sha256sum -c -
tar -xzf "$essai/$nom.tar.gz" -C "$essai" "$nom/llmfit"
mkdir -p "$banc/donnees/bin"
install -m 755 "$essai/$nom/llmfit" "$banc/donnees/bin/llmfit"
"$banc/donnees/bin/llmfit" --version
