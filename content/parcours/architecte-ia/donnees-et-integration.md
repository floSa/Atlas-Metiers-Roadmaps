---
title: Données et intégration
tags: [parcours, architecte-ia, integration, donnees, reversibilite, api]
date: 2026-12-24
statut: actif
---

Niveau attendu : **autonomie**. L'architecte place les frontières et les contrats ; il s'appuie sur ceux qui exploitent chaque système existant.

## Ce que l'architecte décide

- **Qui fait foi.** Pour chaque donnée, un seul système d'origine ; l'index du RAG n'est qu'une copie, qu'on doit pouvoir reconstruire.
- **Qui écrit où.** Un composant qui n'a pas besoin d'écrire n'en a pas le droit.
- **La fraîcheur promise** : une heure, un jour, et ce qui se passe quand elle n'est pas tenue.
- **Le prix de la sortie** : ce qu'il faudrait refaire pour changer de modèle, de base ou de fournisseur.

## Ce qu'il faut savoir faire

- **Écrire le contrat entre deux composants** avant leur code : entrées, sorties, erreurs, délai, version.
- **Faire suivre l'identité de l'utilisateur** jusqu'à la donnée. Une recherche faite avec un compte unique montre à chacun ce que voit tout le monde.
- **Prévoir l'effacement** : supprimer un document à la source doit le faire disparaître de l'index, des caches et des traces.
- **Garder ce qui rend la sortie possible** : les documents d'origine, le découpage rejouable, les questions de test. Les vecteurs, eux, se recalculent.

## L'exercice

Dans un système fait de deux services, l'un qui ingère et l'autre qui répond, changer une pièce de fond : le modèle d'embedding ou la base vectorielle. Avant de commencer, écrire le nombre de fichiers qu'on pense devoir toucher.

Terrain possible : [RAG-Ingestion-Pipeline](https://github.com/floSa/RAG-Ingestion-Pipeline), qui écrit, et [RAG-Agent-Chat](https://github.com/floSa/RAG-Agent-Chat), qui lit.

**C'est réussi si** les mêmes questions repassent après le changement, avec le score avant et après ; si un document supprimé à la source ne sort plus dans aucune réponse ; et si l'écart entre fichiers prévus et fichiers touchés est expliqué. Cet écart est la mesure du couplage.

> [!warning] Piège
> Croire l'intégration finie quand la démonstration marche avec un export déposé à la main. Le travail est dans la mise à jour, les droits et les suppressions.

## Les notions mobilisées

- [[notions/conception-d-api]] — le contrat survit aux deux équipes qui l'ont signé.
- [[notions/controle-d-acces]] — le droit se vérifie au plus près de la donnée, pas à l'écran.
- [[notions/systemes-patrimoniaux]] — l'ancien système impose son rythme et ses fenêtres d'arrêt.
- [[notions/lignage-des-donnees]] — savoir d'où vient un passage cité, et dans quelle version.
- [[notions/embeddings-et-bases-vectorielles]] — changer de modèle d'embedding oblige à tout réindexer.
- [[notions/mcp]] — un contrat commun pour les outils ; il n'apporte pas les droits à votre place.

## Pour apprendre

- [Conception et évaluation d'un RAG](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide) — chaque étape avec ses choix et la façon de les tester.
- [Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html) — remplacer un vieux système morceau par morceau, sans grand soir.
- [[parcours/data-engineer/index|Data Engineer]] — la partie ingestion et stockage, en détail.
