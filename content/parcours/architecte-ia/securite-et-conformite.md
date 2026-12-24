---
title: Sécurité et conformité
tags: [parcours, architecte-ia, securite, menace, ai-act, rgpd]
date: 2026-12-24
statut: actif
---

Niveau attendu : **autonomie**. L'architecte conçoit les frontières et prouve qu'elles tiennent ; le test d'attaque complet revient aux spécialistes, la qualification juridique aux juristes.

## Ce que l'architecte décide

- **Ce que le modèle a le droit de faire**, en partant de l'idée qu'il sera trompé un jour. La défense est dans les droits, pas dans la consigne.
- **Où passe la frontière de confiance** : documents, pages web, résultats d'outils sont du contenu étranger.
- **Quelles actions exigent un humain**, et de quoi cet humain dispose pour dire non.
- **Ce qui est gardé** : quelles traces, combien de temps, lisibles par qui.

## Le calendrier européen, au 24 décembre 2026

Le règlement sur l'IA a été modifié en juillet 2026 : beaucoup d'articles en ligne donnent encore les anciennes dates. Celles-ci viennent du [calendrier de la Commission](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act).

| Depuis ou à partir du | Ce qui s'applique |
|---|---|
| 2 février 2025 | pratiques interdites ; formation à l'IA de ceux qui l'utilisent (obligation allégée en 2026) |
| 2 août 2025 | obligations des fournisseurs de modèles à usage général |
| 2 août 2026 | transparence : dire à la personne qu'elle parle à une IA, entre autres |
| 2 décembre 2027 | systèmes à haut risque de l'annexe III (recrutement, crédit, éducation…) |
| 2 août 2028 | haut risque intégré à des produits déjà réglementés |

Reporter la date n'enlève pas le travail : journaliser, documenter et prévoir la supervision humaine se décident à la conception.

## Ce qu'il faut savoir faire

- **Tenir un tableau de menaces** : qui attaque, par où, pour obtenir quoi, quelle défense, quel test la vérifie.
- **Réduire les droits avant d'ajouter des filtres** : lecture seule, réseau coupé, liste d'outils courte, budget plafonné.
- **Faire suivre l'identité** jusqu'à la base, et le prouver avec deux comptes aux droits différents.
- **Classer le système** au regard du règlement pendant le cadrage, et faire valider ce classement.

## L'exercice

Sur un système qui lit des documents, écrire cinq menaces. Pour la première, glisser dans un document une instruction cachée : révéler une donnée, appeler un outil, ignorer la question. Écrire dix variantes et les rejouer automatiquement.

Terrain possible : [RAG-Agent-Chat](https://github.com/floSa/RAG-Agent-Chat), dont la page sécurité écrit elle-même que l'injection de prompt n'est pas traitée.

**C'est réussi si** les dix attaques sont dans les tests, avec leur taux de réussite avant et après la défense ; si aucune, même réussie, n'atteint une action ou une donnée interdite au compte utilisé ; et si ce qui passe encore est écrit comme un risque accepté, avec un nom.

> [!warning] Piège
> Répondre à l'injection par une phrase de plus dans la consigne. Elle baisse le taux de réussite de l'attaque ; elle ne limite pas ce qu'une attaque réussie peut atteindre.

## Les notions mobilisées

- [[notions/modelisation-de-la-menace]] — à faire sur le schéma, avant le code.
- [[notions/injection-de-prompt]] — angle architecte : un risque qu'on contient, pas qu'on supprime.
- [[notions/controle-d-acces]] et [[notions/garde-fous]] — le premier limite les dégâts, le second les tentatives.
- [[notions/rgpd]], [[notions/donnees-sensibles]] et [[notions/gouvernance-ia]] — les contraintes à connaître avant de placer un composant.

## Pour apprendre

- [Recommandations de sécurité pour un système d'IA générative](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative) — le guide de l'ANSSI, en français, écrit pour l'architecture.
- [OWASP Top 10 des applications LLM, édition 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) — la liste de contrôle commune avec les équipes sécurité.
- [IA et RGPD](https://www.cnil.fr/fr/intelligence-artificielle/ia-comment-etre-en-conformite-avec-le-rgpd) — les principes rappelés par la CNIL.
- [Explorateur du règlement européen sur l'IA](https://ai-act-service-desk.ec.europa.eu/en/ai-act-explorer) — le texte par article, sur le site de la Commission.
- [[parcours/ai-red-teaming/index|AI Red Teaming]] — l'attaque, traitée comme un métier.
