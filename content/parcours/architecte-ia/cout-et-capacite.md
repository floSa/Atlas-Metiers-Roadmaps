---
title: Coût et capacité
tags: [parcours, architecte-ia, cout, capacite, latence, hebergement]
date: 2026-12-24
statut: actif
---

Niveau attendu : **autonomie**. L'architecte sait faire et refaire le calcul ; la valeur du gain et le budget se tranchent avec les finances.

## Ce que l'architecte décide

- **Le coût maximal d'une demande**, inscrit dans le code comme une limite et pas dans un tableau de bord.
- **Louer ou héberger**, au volume réel, exploitation humaine comprise.
- **La charge qu'on accepte**, et ce qui arrive à la demande de trop : attendre, dégrader ou refuser.

## Deux calculs à savoir refaire

**Le coût.** Avec des prix d'exemple de 1 € le million de jetons en entrée et 5 € en sortie : une demande de 6 000 jetons lus et 500 écrits coûte 0,006 + 0,0025, soit 0,0085 €. À 20 000 demandes par mois, 170 €. Un agent qui fait six tours en relisant un historique qui grossit ne coûte pas six fois plus, mais davantage : mesurer, ne pas multiplier.

**La charge.** Demandes en cours en même temps = demandes par seconde × durée d'une demande. Dix personnes qui posent une question par minute, à 12 secondes la réponse : 10 ÷ 60 × 12 = 2 en moyenne. Le pic, lui, peut en mettre dix d'un coup.

## Ce qu'il faut savoir faire

- **Compter le coût complet** : modèle, machines, relecture humaine, reprise des échecs, mises à jour.
- **Donner une fourchette** et dire quelle hypothèse la fait bouger le plus.
- **Trouver le point de bascule** entre service loué et machine à soi, en incluant les heures de celui qui la fera tourner.
- **Mesurer au pic et regarder les plus lentes** : la médiane rassure, les 5 % de demandes les plus lentes font partir les gens.

## L'exercice

Sur un système réel, mesurer les jetons et la durée de cent demandes. En tirer le coût mensuel pour trois volumes (× 1, × 10, × 100) et deux hébergements. Puis lancer 1, 5, 10 et 20 demandes à la fois.

Terrain possible : [Data-Analyst-Agent](https://github.com/floSa/Data-Analyst-Agent), prévu pour 10 à 20 personnes et déjà mesuré de 1 à 16 (`docs/historique/concurrence.md`) : refaire l'essai sur sa propre machine, et ajouter le coût, qui manque.

**C'est réussi si** la feuille recalcule tout quand on change un prix ; si la prévision tombe à moins de 20 % près de cent nouvelles demandes mesurées ; et si le rapport dit à partir de combien de demandes simultanées l'exigence de délai n'est plus tenue, et ce que voit alors l'utilisateur.

> [!warning] Piège
> Écrire « gratuit » parce que le modèle est local. La carte graphique, l'électricité et surtout les soirées passées à la maintenir ont un prix ; s'il n'est pas dans le calcul, la comparaison est fausse.

## Les notions mobilisées

- [[notions/cout-et-latence-inference]] — cache, routage, taille du contexte : les leviers dans l'ordre où les essayer.
- [[notions/roi-des-projets-ia]] — le coût n'a de sens qu'à côté de ce que coûte la situation actuelle.
- [[notions/plateforme-de-deploiement]] — le mode de facturation est un choix d'architecture.

## Pour apprendre

- [vLLM](https://docs.vllm.ai/en/latest/) — servir un modèle à plusieurs personnes à la fois ; la documentation contient un outil de mesure de charge.
- [LiteLLM](https://docs.litellm.ai/docs/) — une porte d'entrée commune : clés, budgets et suivi de consommation par application.
- [Generative AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html) — la partie coût d'un référentiel de fournisseur : bonnes questions, réponses orientées AWS.
- [[parcours/forward-deployed-engineer/arbitrage-technologique/valeur-et-cout|Valeur et coût]] — le même calcul fait avec le contrôle de gestion d'un client.
