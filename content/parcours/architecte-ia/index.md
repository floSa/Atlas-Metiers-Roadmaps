---
title: Architecte IA
tags: [parcours, architecte-ia, architecture, decision, cout, qualite, securite]
date: 2026-12-24
statut: actif
---

Décider de la forme d'un système à base d'IA avant qu'il soit construit, l'écrire, le prouver par des mesures, et en répondre quand il tourne.

## La roadmap

Chaque case mène à sa page, et porte en deuxième ligne le niveau attendu chez un profil confirmé — **notion** (reconnaître le sujet, savoir qui appeler), **usage** (s'en servir sur un chemin balisé), **autonomie** (concevoir, déboguer sous pression, arbitrer et défendre), **référence** (faire autorité dans la salle). Chaque étape se termine par un exercice dont on peut vérifier qu'il est réussi. Cochez les étapes acquises en bas de page pour suivre votre progression.

```mermaid
flowchart TD
  P["Ce que le poste demande<br/>Notion<br/>offres et référentiels"] --> B["Cadrer le besoin<br/>Référence<br/>exigences chiffrées"]
  B --> F["Choisir la forme<br/>Référence<br/>règle, appel, RAG, agent"]
  F --> E["Écrire la décision<br/>Référence<br/>options, motif, limite"]
  E --> I["Données et intégration<br/>Autonomie<br/>contrats, droits, sortie"]
  I --> Q["Qualité mesurée<br/>Référence<br/>le seuil avant le code"]
  Q --> C["Coût et capacité<br/>Autonomie<br/>par demande, au pic"]
  C --> S["Sécurité et conformité<br/>Autonomie<br/>menaces, droits, AI Act"]
  S --> X["Exploitation<br/>Autonomie<br/>panne, repli, retour"]
  X --> D["Défendre et faire vivre<br/>Autonomie<br/>revue, trajectoire, équipe"]

  click P "/parcours/architecte-ia/ce-que-le-poste-demande"
  click B "/parcours/architecte-ia/cadrer-le-besoin"
  click F "/parcours/architecte-ia/choisir-la-forme"
  click E "/parcours/architecte-ia/ecrire-la-decision"
  click I "/parcours/architecte-ia/donnees-et-integration"
  click Q "/parcours/architecte-ia/qualite-mesuree"
  click C "/parcours/architecte-ia/cout-et-capacite"
  click S "/parcours/architecte-ia/securite-et-conformite"
  click X "/parcours/architecte-ia/exploitation"
  click D "/parcours/architecte-ia/defendre-et-faire-vivre"
```

## Ma progression

- [ ] [[parcours/architecte-ia/ce-que-le-poste-demande|Ce que le poste demande]] — cinq offres lues, et ce que l'architecte décide
- [ ] [[parcours/architecte-ia/cadrer-le-besoin|Cadrer le besoin]] — une page d'exigences dont chaque ligne se vérifie
- [ ] [[parcours/architecte-ia/choisir-la-forme|Choisir la forme]] — la plus simple qui passe le seuil, preuve à l'appui
- [ ] [[parcours/architecte-ia/ecrire-la-decision|Écrire la décision]] — ce qui est retenu, écarté, et ce qui ferait changer d'avis
- [ ] [[parcours/architecte-ia/donnees-et-integration|Données et intégration]] — qui possède quoi, et comment on en sort
- [ ] [[parcours/architecte-ia/qualite-mesuree|Qualité mesurée]] — un seuil, une marge d'erreur, une porte qui bloque
- [ ] [[parcours/architecte-ia/cout-et-capacite|Coût et capacité]] — le prix d'une demande et la tenue au pic
- [ ] [[parcours/architecte-ia/securite-et-conformite|Sécurité et conformité]] — les menaces, les droits, le calendrier du règlement européen
- [ ] [[parcours/architecte-ia/exploitation|Exploitation]] — ce qui se passe quand ça casse, essayé pour de vrai
- [ ] [[parcours/architecte-ia/defendre-et-faire-vivre|Défendre et faire vivre]] — la revue, la trajectoire, la reprise par d'autres
