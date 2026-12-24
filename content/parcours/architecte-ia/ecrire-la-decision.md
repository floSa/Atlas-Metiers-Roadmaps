---
title: Écrire la décision
tags: [parcours, architecte-ia, adr, dossier-d-architecture, c4]
date: 2026-12-24
statut: actif
---

Niveau attendu : **référence**. C'est le livrable propre du métier : l'architecture est la somme de ses décisions, et une décision orale n'existe plus au troisième mois.

## Ce que l'architecte décide

- **Ce qui mérite une décision écrite** : ce qui change la structure, la sécurité, le coût, ou se défait mal. Le reste se règle dans la revue de code.
- **Le degré de confiance.** Une décision prise à l'aveugle reste une décision ; il faut l'écrire comme telle.
- **La condition qui la fait tomber** : un volume, un prix, un score. Sans elle, on défendra le choix par habitude.

## Le minimum qui tient sur une page

| Rubrique | La question à laquelle elle répond |
|---|---|
| Contexte | quel besoin chiffré, quelle contrainte ? |
| Options | au moins deux vraies, dont « ne rien faire » |
| Choix et raison | quelle mesure ou quelle source a tranché ? |
| Conséquences | qu'est-ce qui devient plus difficile ? |
| Ce qui ferait changer | à partir de quel chiffre rouvre-t-on le sujet ? |
| Statut | proposée, acceptée, ou remplacée par laquelle |

On n'efface pas une décision acceptée : on en écrit une nouvelle qui la remplace, et on relie les deux.

## Ce qu'il faut savoir faire

- **Dessiner deux niveaux de schéma, pas cinq** : le système parmi ses voisins, puis ses composants. Chaque flèche dit ce qui passe et dans quel sens.
- **Citer une mesure maison ou une source primaire** pour chaque argument décisif. Un classement public établit une liste courte, il ne tranche pas.
- **Séparer le mesuré du supposé**, à la ligne près.
- **Assembler le dossier d'architecture** à partir des décisions, au lieu d'écrire un gros document que personne ne tient à jour.

## L'exercice

Choisir la décision la plus lourde d'un projet déjà construit : la base vectorielle, l'hébergement du modèle, le découpage en services. L'écrire avec le tableau ci-dessus, puis la faire lire à quelqu'un qui ne connaît pas le projet.

Exemple public à critiquer : le [choix d'architecture de MCP-Agent-Test-Bench](https://github.com/floSa/MCP-Agent-Test-Bench/blob/main/docs/choix-architecture.md), qui a une colonne « ce qui ferait changer ».

**C'est réussi si** le lecteur, sans aide et en cinq minutes, retrouve l'option écartée la plus sérieuse, la raison du rejet et le chiffre qui rouvrirait le sujet.

> [!warning] Piège
> Écrire la décision après coup pour justifier ce qui est déjà fait. Cela se voit : les options écartées y sont toutes ridicules. Si c'est le cas, l'écrire franchement : « choisi par défaut, non comparé ».

## Les notions mobilisées

- [[notions/redaction-technique]] — angle architecte : une page lue vaut mieux que trente rangées.
- [[notions/gestion-parties-prenantes]] — une décision engage celui qui a le mandat, avec un nom et une date.

## Pour apprendre

- [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — le texte de Michael Nygard qui a lancé la pratique, en deux pages.
- [MADR](https://adr.github.io/madr/) — un gabarit prêt à copier, en version courte et longue.
- [Le registre de décisions vu par Microsoft](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record) — quoi consigner, et noter le degré de confiance.
- [C4 model](https://c4model.com/) — des schémas par niveau de zoom, qui se lisent sans légende.
- [arc42](https://arc42.org/overview) — le plan d'un dossier d'architecture, libre et éprouvé.
