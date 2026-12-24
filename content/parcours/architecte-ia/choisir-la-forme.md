---
title: Choisir la forme
tags: [parcours, architecte-ia, rag, agents, modele, arbitrage]
date: 2026-12-24
statut: actif
---

Niveau attendu : **référence**. C'est le choix le plus cher à défaire, et celui où l'envie de construire quelque chose d'intéressant fausse le plus le jugement.

```mermaid
flowchart LR
  R["Règle ou recherche"] -->|"échoue au seuil"| A["Un appel au modèle"]
  A -->|"il manque un savoir"| G["RAG"]
  G -->|"il faut enchaîner des actions"| W["Étapes fixées par le code"]
  W -->|"l'ordre ne peut pas être prévu"| T["Agent borné"]
```

On ne passe à la forme suivante que lorsque la précédente a échoué **au test**, pas à l'intuition.

## Ce que l'architecte décide

- **La forme** : la plus simple qui passe le seuil fixé au cadrage.
- **Le modèle et son hébergement.** La contrainte la plus dure tranche en premier ; si les données ne peuvent pas sortir, la comparaison des services en ligne est close.
- **Acheter, assembler ou construire**, en comptant la maintenance et pas seulement la première version.
- **Ce qui reste du code ordinaire.** Un calcul, un contrôle de droit, une règle légale ne se confient pas à un modèle.

## Ce qu'il faut savoir faire

- **Construire le concurrent bête** : la version sans modèle, en une journée. S'il passe le seuil, le projet est fini.
- **Comparer à conditions égales** : mêmes cas, mêmes documents, même budget de temps.
- **Compter les pièces.** Chaque composant ajouté est à surveiller, à mettre à jour et à expliquer. Le citer avec ce qu'il rapporte.
- **Prévoir le changement de modèle** : un appel derrière une interface, des consignes hors du code, un jeu de cas prêt à rejouer.

## L'exercice

Prendre trente vraies questions sur un corpus. Les passer dans deux formes : une recherche par mots-clés qui rend le passage trouvé, puis le RAG. Noter les deux avec la même grille.

Terrain possible : [RAG-Evaluation](https://github.com/floSa/RAG-Evaluation), qui fournit corpus, questions et notation.

**C'est réussi si** un tableau donne, pour chaque forme, la justesse, le délai médian et le nombre de composants à exploiter, et si la conclusion nomme les questions précises que seule la forme la plus lourde réussit. S'il n'y en a pas, la bonne réponse est de garder la simple.

> [!warning] Piège
> Commencer par un agent parce qu'il sait tout faire, puis passer six mois à l'empêcher de faire n'importe quoi. Un enchaînement écrit en code se teste ; un agent se surveille.

## Les notions mobilisées

- [[notions/arbitrage-deterministe-probabiliste]] — à refaire étape par étape, jamais pour le système entier.
- [[notions/choix-de-modele]] — angle architecte : on choisit une contrainte dominante, puis un modèle.
- [[notions/rag]] et [[notions/agents-llm]] — deux réponses à deux manques différents : un savoir absent, un enchaînement imprévisible.
- [[notions/affinage-de-modele]] — en dernier, quand le format ou le vocabulaire résistent à tout le reste.

## Pour apprendre

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — la gradation entre enchaînement fixé et agent, avec le conseil de commencer simple.
- [Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html) — l'architecture montée pièce par pièce, chacune avec sa raison, par Chip Huyen.
- [Patterns for building LLM-based systems](https://martinfowler.com/articles/gen-ai-patterns/) — des formes éprouvées en mission, et quand ne pas les prendre.
- [[parcours/forward-deployed-engineer/arbitrage-technologique/choisir-l-architecture|Choisir l'architecture]] — le même choix quand c'est le client qui héritera du système.
