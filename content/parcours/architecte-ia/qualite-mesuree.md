---
title: Qualité mesurée
tags: [parcours, architecte-ia, evaluation, seuil, mesure]
date: 2026-12-24
statut: actif
---

Niveau attendu : **référence**. Le seuil de mise en service est une décision d'architecture : il fixe le modèle, la forme, le coût et le repli.

## Ce que l'architecte décide

- **Ce qui est noté**, étage par étage : la recherche a-t-elle trouvé, la réponse est-elle fidèle, le refus est-il venu quand il fallait.
- **Le seuil et la marge d'erreur**, posés avant de voir les scores.
- **Ce qui bloque une livraison**, et qui a le droit de passer outre, par écrit.
- **Le partage** entre contrôle par le code, juge automatique et relecture humaine.

## Ce qu'il faut savoir faire

- **Lire un score avec sa marge.** 45 bonnes réponses sur 50 font 90 %, mais l'intervalle à 95 % (méthode de Wilson) va d'environ 79 à 96 %. Deux versions à 88 et 92 % sur cinquante cas ne sont pas départagées.
- **Compter les réponses fausses à part des refus.** Une moyenne les confond ; l'utilisateur, jamais.
- **Vérifier le juge** : le comparer à une notation humaine sur un échantillon avant de croire ses chiffres.
- **Garder des questions que l'équipe ne voit pas**, sinon on finit par régler le système sur son examen.

## L'exercice

Écrire le seuil d'abord. Constituer cinquante cas, dont au moins dix où la bonne réponse est « je ne sais pas ». Brancher l'évaluation sur la livraison, puis dégrader volontairement le système : retirer la moitié du contexte, ou changer de modèle.

Terrains possibles : [RAG-Eval-Bench](https://github.com/floSa/RAG-Eval-Bench) pour comparer deux réglages, [Traceable-Agent](https://github.com/floSa/Traceable-Agent), qui compte séparément juste, bloqué et faux.

**C'est réussi si** la version dégradée est refusée automatiquement, si la version normale passe deux fois de suite, et si le rapport donne trois nombres — juste, refusé, faux — avec leur marge.

> [!warning] Piège
> Fixer le seuil après avoir vu le score. On choisit alors toujours celui qu'on vient d'atteindre.

## Les notions mobilisées

- [[notions/evaluation-llm]] — angle architecte : le jeu de cas est la seule pièce qui survit à tous les changements de modèle.
- [[notions/metriques-evaluation-ml]] — la métrique suit le coût de l'erreur, pas l'habitude.
- [[notions/integration-continue]] — une évaluation lancée à la main ne l'est plus au bout d'un mois.
- [[notions/tests-hypotheses]] — de quoi dire « on ne sait pas encore » avec des chiffres.

## Pour apprendre

- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) — les trois niveaux d'évaluation sur un cas réel, par Hamel Husain.
- [LLM Evals: questions fréquentes](https://hamel.dev/blog/posts/evals-faq/) — combien de cas, quel juge, quand s'arrêter.
- [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — ce qui change quand le système agit au lieu de répondre.
- [[parcours/ai-engineer/mise-en-production|Mise en production]] — la mise en œuvre côté ingénieur.
