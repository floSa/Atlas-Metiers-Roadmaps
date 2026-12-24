---
title: Conduite du changement
tags: [notion, conduite-du-changement, adoption, resistance, organisation]
date: 2026-09-16
statut: actif
appelee-par: [forward-deployed-engineer, bi-analyst, architecte-ia]
---

Travail visant à ce qu'un système nouveau soit réellement utilisé par ceux dont il modifie le travail — ce qui suppose de traiter les raisons pour lesquelles ils pourraient ne pas le faire.

## À quoi ça sert

Un outil juste que personne n'utilise ne vaut rien, et c'est le mode d'échec le plus fréquent des projets d'automatisation. La conduite du changement part d'un constat désagréable : la résistance est généralement **rationnelle**. Celui qui refuse a souvent raison de son point de vue — il perd une compétence qui le rendait utile, une marge d'appréciation, une raison d'être consulté, ou simplement du temps pendant l'apprentissage.

Le travail consiste donc à traiter ces raisons plutôt qu'à les qualifier de résistance. Ce qui fonctionne est étroit et connu : impliquer tôt ceux qui font, livrer petit et souvent, laisser la main sur les cas où le système se trompe, et rendre visible un gain qui bénéficie à l'utilisateur et pas seulement à sa hiérarchie.

## Ce qu'il faut savoir

- **La résistance est une information.** Elle signale un coût réel qu'on n'a pas vu : une étape supprimée servait à autre chose, un contrôle informel disparaissait, une compétence devenait inutile.
- **La preuve accumulée bat l'argumentation.** Une démonstration hebdomadaire, même minuscule, fait plus qu'une présentation de vision. Elle fait aussi remonter les objections tant qu'elles coûtent peu.
- **Impliquer ceux qui font, pas seulement ceux qui décident.** Les opérationnels associés tôt deviennent les meilleurs prescripteurs ; mis devant le fait accompli, ils deviennent l'obstacle principal.
- **Laisser la main.** Un système qu'on peut corriger, contourner ou désactiver est adopté plus vite qu'un système parfait qu'on subit. La possibilité de reprendre la main est une fonctionnalité d'adoption.
- **Identifier le porteur interne.** L'intervenant extérieur démontre et outille ; il n'impose rien. Sans relais interne légitime, l'adoption s'arrête à son départ.
- **La suppression pure est le gain le plus rentable et le plus difficile à obtenir** : elle n'appartient pas à celui qui construit, elle appartient au propriétaire du processus.
- **Former sur le cas dégradé**, pas seulement sur le cas nominal. Ce qui décide de la confiance est ce qui se passe quand le système se trompe.
- **La conduite du changement ne rattrape pas un mauvais cadrage.** Si le besoin a été mal compris, aucune communication ne fera adopter la solution.

## Selon le métier

### Forward Deployed Engineer

Le FDE n'a aucun pouvoir hiérarchique et une présence limitée dans le temps. Son seul levier est la preuve accumulée et la relation avec les opérationnels. Conséquence pratique : commencer par la simplification mesurable, qui achète la confiance nécessaire à la partie incertaine. Un FDE qui commence par la démonstration d'IA la plus impressionnante dépense son capital de confiance au lieu de le constituer.

### BI Analyst

Un modèle juste que personne n'utilise ne vaut rien, et un chiffre juste qu'on n'arrive pas à défendre est remplacé par celui d'un tableur. L'adoption d'un tableau de bord se joue moins sur son contenu que sur la confiance dans ses définitions : un chiffre dont on peut dire d'où il vient est adopté, un chiffre inexpliqué est contourné.

> [!warning] Piège
> Découvrir tard que la vraie demande était de ne rien changer au processus. Cela arrive : un commanditaire veut de l'IA sur son organisation actuelle, pas une remise en cause de son organisation. C'est une contrainte politique légitime qu'il vaut mieux nommer tôt, quitte à réduire le périmètre — pas une contrainte technique à contourner en silence.

## Pour aller plus loin

- [Stakeholder Management Guide](https://simplystakeholders.com/resources/guides/stakeholder-management/) — la cartographie préalable, sans laquelle l'adoption se pilote à l'aveugle.
- [Business acumen — Wikipédia](https://en.wikipedia.org/wiki/Business_acumen) — comprendre ce que le changement coûte à chacun, en termes d'entreprise.

## Appelée par

- [[parcours/forward-deployed-engineer/index|Forward Deployed Engineer]]
- [[parcours/bi-analyst/index|BI Analyst]]
- [[parcours/architecte-ia/index|Architecte IA]]

Voisines : [[notions/gestion-parties-prenantes]], [[notions/reingenierie-de-processus]], [[notions/transfert-de-competences]].
