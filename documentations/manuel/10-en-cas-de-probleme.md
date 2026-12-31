# 10. En cas de problème

> Ce chapitre part de ce qui surprend à l'écran et donne l'explication et le remède.
> **Point de départ** : le résultat ou le message qui étonne.
> **Durée** : 2 minutes par cas.

<!-- sans-capture : messages de la ligne de commande, cités tels quels -->

| Ce qu'on voit | Pourquoi | Que faire |
|---|---|---|
| Le résultat change d'une fois à l'autre | llmfit compte la mémoire libre du moment | ajouter [`--memory`](04-savoir-si-un-modele-tient.md#faire-un-plan-à-lécran) avec la taille de la carte |
| La liste est vide, ou un modèle connu a disparu | un filtre est resté actif depuis la dernière fois | [remettre les filtres à zéro](05-chercher-un-modele.md#filtrer-à-lécran) |
| Toutes les vitesses ont doublé, avec `calib` ou `calibrated` | une mesure enregistrée les a recalées | [oublier les mesures](07-mesurer-pour-de-vrai.md#le-piège--une-mesure-recale-toutes-les-vitesses) |
| `Unsupported quantization 'UD-IQ4_XS'` | llmfit ne connaît pas ce nom de compression | retirer le préfixe : `IQ4_XS` |
| `No feasible run path found for this configuration` | la vitesse demandée par `--target-tps` est hors de portée | baisser la vitesse, ou choisir un modèle plus petit |
| Le modèle « tient » mais ne se charge pas | d'autres modèles occupent déjà la carte | donner la place restante : `--memory 8.7G` |
| Un modèle partagé avec le processeur prend bien plus de carte que prévu | llmfit suppose un partage que llama.cpp ne fait pas | ne pas se fier au chiffre, faire un essai |
| La compression conseillée change sans raison | avec un partage, elle dépend de la mémoire vive libre | la fixer avec `plan --quant` |
| La carte graphique n'apparaît pas | le pilote n'est pas visible depuis Linux | lancer `nvidia-smi`, puis `service/llmfit.sh doctor --no-update-check` |
| `3860 models hidden` | des formats que cette machine ne peut pas lancer | rien : c'est normal |

---
*Version décrite : llmfit 1.1.28. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
