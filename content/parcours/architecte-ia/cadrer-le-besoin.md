---
title: Cadrer le besoin
tags: [parcours, architecte-ia, besoin, exigences]
date: 2026-12-24
statut: actif
---

Niveau attendu : **référence**. Une exigence mal posée rend juste une mauvaise architecture ; personne après l'architecte n'est placé pour la rattraper.

## Ce que l'architecte décide

- **Si le projet mérite de l'IA.** Une règle, un formulaire ou un moteur de recherche suffisent souvent. Le dire tôt est la décision la moins chère du projet.
- **Ce que « bien » veut dire**, en chiffres, avant toute démonstration.
- **Quelle contrainte l'emporte** quand deux s'opposent : confidentialité, délai, coût, qualité. Un ordre, pas une liste.
- **Ce que le système ne fera pas**, et qui prend le relais.

## Ce qu'il faut savoir faire

- **Mesurer l'existant** : combien de demandes, combien de temps, combien d'erreurs aujourd'hui. Sans ce point de départ, aucun gain ne se démontre.
- **Écrire une exigence qui se vérifie.** « Rapide » ne se vérifie pas. « 95 % des réponses en moins de 8 secondes avec 10 personnes connectées » se vérifie.
- **Chiffrer le coût d'une erreur**, en séparant la réponse fausse et l'absence de réponse. Les deux n'ont presque jamais le même prix, et ce rapport décide du seuil et du repli.
- **Faire signer les exigences** par la personne qui a le mandat, avant le premier choix technique.

## L'exercice

Pour un système existant, écrire une page : l'utilisateur, la situation actuelle chiffrée, puis sept exigences — justesse, refus, délai, charge, coût par demande, confidentialité, reprise après panne. Terminer par deux choses hors périmètre.

Terrain possible : [Data-Analyst-Agent](https://github.com/floSa/Data-Analyst-Agent), dont le cahier des charges vise 10 à 20 utilisateurs sur site.

**C'est réussi si** chacune des sept lignes porte un nombre, une unité et la commande ou la méthode qui le mesure, et si une autre personne, sans explication, sait dire pour chaque ligne « tenu » ou « pas tenu ».

> [!warning] Piège
> Accepter « il nous faut un agent » comme besoin. C'est déjà une solution. Demander ce qui se passe aujourd'hui quand personne ne traite la demande.

## Les notions mobilisées

- [[notions/cadrage-besoin]] — angle architecte : le cadrage produit des contraintes d'architecture, pas un compte rendu.
- [[notions/roi-des-projets-ia]] — le gain se compte en unités du métier, supervision comprise.
- [[notions/gestion-parties-prenantes]] — savoir qui a le pouvoir de dire oui, et qui a celui de bloquer.

## Pour apprendre

- [arc42 Quality Model](https://quality.arc42.org/) — des centaines d'exemples d'exigences de qualité formulées pour être vérifiées.
- [Azure Well-Architected, charges de travail IA](https://learn.microsoft.com/en-us/azure/well-architected/ai/get-started) — quand un service tout fait suffit, quand il faut le sien.
- [[parcours/forward-deployed-engineer/audit-et-cartographie/index|Audit et cartographie]] — comment mesurer l'existant sur le terrain.
