# Journal

## 28 décembre 2026

- llmfit 1.1.28 installé dans `bin/` ; tour de l'outil et comparaison aux mesures faits.
- Carte graphique prise par un autre banc : aucun modèle chargé, aucune mesure refaite.
- Décisions prises : comparer au réglage du service (`--context`, `--quant`, `--kv-quant q8_0`) avec
  `--memory 16380M` ; montrer aussi la réponse sans réglage ; dans les sorties, masquer un mot d'un nom de
  dépôt du catalogue et retirer le chemin local.
- Dépôt local, rien n'est publié.

**Prochaine étape, si la carte est libre** : charger chacun des trois modèles seul, relever `nvidia-smi`
(mémoire et module d'image à part) et la vitesse avec `llmfit bench --url`, puis essayer gguf-parser et
whichllm sur les mêmes trois modèles.

**En attente** : rien.
