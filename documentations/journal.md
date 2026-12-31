# Journal

## 28 décembre 2026

- llmfit 1.1.28 installé dans `bin/` ; tour de l'outil et comparaison aux mesures faits.
- Carte graphique prise par un autre banc : aucun modèle chargé, aucune mesure refaite.
- Décisions prises : comparer au réglage du service (`--context`, `--quant`, `--kv-quant q8_0`) avec
  `--memory 16380M` ; montrer aussi la réponse sans réglage ; dans les sorties, masquer un mot d'un nom de
  dépôt du catalogue et retirer le chemin local.
- Dépôt local, rien n'est publié.

Étape prévue alors, si la carte était libre : charger chacun des trois modèles seul, relever `nvidia-smi`
(mémoire et module d'image à part) et la vitesse avec `llmfit bench --url`, puis essayer gguf-parser et
whichllm sur les mêmes trois modèles.

**En attente** : rien.

## 31 décembre 2026

- Dépôt réorganisé comme les autres bancs : `service/`, `banc-essai/`, `documentations/`. Manuel découpé en onze chapitres, captures ajoutées, dates et récit retirés de l'accueil et du manuel.
- Carte libre : quatre réglages mesurés avec llama.cpp et `llmfit bench`. Les anciennes mesures, reprises d'autres dépôts, sont remplacées.
- Correction : l'ancien manuel disait qu'une mesure n'était pas reprise par la fiche. Elle l'est, et elle recale les vitesses de tous les modèles.
- Le faux serveur de mesure est retiré : il ne sert plus.

**Prochaine étape** : essayer gguf-parser et whichllm sur les mêmes trois modèles.
