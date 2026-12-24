# Rapport de verification des liens

> Produit par `tools/verifier_liens.py` le 2026-12-24.
> Perimetre : **corpus redige (content/)** — 652 URL uniques, 652 verifiees.
> Ce rapport ne modifie rien. Il liste ce qu'il y a a decider.

## Vue d'ensemble

| Statut | Nombre | Part | Ce que ca veut dire |
|---|---:|---:|---|
| `redirection` | 16 | 2.5 % | Atteignable, mais l'URL citee n'est plus l'URL reelle. A mettre a jour. |
| `erreur` | 1 | 0.2 % | Panne serveur ou defaut TLS au moment du test. A reverifier avant de conclure. |
| `delai` | 1 | 0.2 % | Aucune reponse dans le temps imparti. A reverifier. |
| `bloque` | 18 | 2.8 % | Le serveur refuse les robots. Ne veut pas dire mort : verification humaine requise. |
| `ok` | 616 | 94.5 % | Atteignable a l'URL citee. |

## redirection — 16

Atteignable, mais l'URL citee n'est plus l'URL reelle. A mettre a jour.

- `https://ann-benchmarks.com/` `200` — -> https://ann-benchmarks.com/index.html
  cite par : content/parcours/computer-science/index-et-arbres-de-recherche.md
- `https://community.tableau.com/s/` `200` — -> https://trailhead.salesforce.com/fr/trailblazer-community/neighborhoods/tableau
  cite par : content/notions/outils-decisionnels.md
- `https://docs.open-metadata.org/` `200` — -> https://docs.open-metadata.org/v2.1.x
  cite par : content/parcours/data-engineer/securite-et-gouvernance.md
- `https://modelcontextprotocol.io/` `200` — -> https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
  cite par : content/parcours/ai-engineer/agents-et-mcp.md, content/ressources/ia-generative.md, content/ressources/index.md
- `https://modelcontextprotocol.io/docs/develop/build-server` `200` — -> https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server
  cite par : content/parcours/ai-agents/outils-et-mcp.md, content/parcours/ai-engineer/agents-et-mcp.md, content/ressources/ia-generative.md
- `https://modelcontextprotocol.io/docs/develop/build-server#build-an-mcp-server` `200` — -> https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server
  cite par : content/notions/mcp.md
- `https://modelcontextprotocol.io/docs/develop/connect-remote-servers` `200` — -> https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-remote-servers
  cite par : content/notions/mcp.md
- `https://modelcontextprotocol.io/introduction` `200` — -> https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
  cite par : content/parcours/ai-agents/outils-et-mcp.md
- `https://modelcontextprotocol.io/specification/latest/basic/authorization` `200` — -> https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
  cite par : content/notions/controle-d-acces.md, content/notions/mcp.md, content/parcours/ai-agents/outils-et-mcp.md, content/parcours/ai-agents/securite.md
- `https://modelcontextprotocol.io/specification/latest/changelog` `200` — -> https://modelcontextprotocol.io/specification/2026-07-28/changelog
  cite par : content/notions/mcp.md
- `https://openai.com/api/pricing/` `200` — -> https://openai.com/business/pricing/#api
  cite par : content/parcours/ai-agents/socle-llm.md
- `https://projects.fivethirtyeight.com/p-hacking/` `200` — -> https://abcnews.com/politics
  cite par : content/parcours/data-analyst/analyser/la-multiplicite-des-tests.md
- `https://publications.europa.eu/resource/celex/32024R1689` `200` — -> http://publications.europa.eu/resource/cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1.0009.03/DOC_1
  cite par : content/ressources/conseil-et-terrain.md, content/ressources/ia-generative.md, content/ressources/index.md
- `https://pyo3.rs/` `200` — -> https://pyo3.rs/v0.30.1/
  cite par : content/parcours/computer-science/langages-et-structures-de-donnees.md
- `https://uxdesign.cc/how-to-scope-your-ai-product-5b9885ef3851` `200` — -> https://uxdesign.cc/how-to-scope-your-ai-product-5b9885ef3851?gi=66f74adb2ccb
  cite par : content/parcours/ai-product-builder/cadrage-et-arbitrage/definir-le-probleme.md
- `https://www.gnu.org/software/bash/manual/bashref.html` `200` — -> https://www.gnu.org/savannah-checkouts/gnu/bash/manual/bash.html
  cite par : content/parcours/data-engineer/socle-et-cycle-de-vie.md

## erreur — 1

Panne serveur ou defaut TLS au moment du test. A reverifier avant de conclure.

- `https://www.abs.gov.au/statistics/understanding-statistics/statistical-terms-and-concepts/measures-central-tendency` `503` — erreur serveur
  cite par : content/notions/statistiques-descriptives.md

## delai — 1

Aucune reponse dans le temps imparti. A reverifier.

- `https://15445.courses.cs.cmu.edu/` — pas de reponse
  cite par : content/parcours/data-engineer/stockage-et-modelisation.md

## bloque — 18

Le serveur refuse les robots. Ne veut pas dire mort : verification humaine requise.

- `https://ai-act-service-desk.ec.europa.eu/en/ai-act-explorer` `429` — a verifier a la main dans un navigateur
  cite par : content/parcours/architecte-ia/securite-et-conformite.md
- `https://community.fabric.microsoft.com/t5/Power-BI-forums/ct-p/powerbi` `403` — a verifier a la main dans un navigateur
  cite par : content/notions/outils-decisionnels.md
- `https://dev.mysql.com/doc/` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/ai-product-builder/mise-en-ligne/choisir-sa-base-de-donnees.md, content/ressources/donnees.md
- `https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/how-do-we-ensure-fairness-in-ai/what-about-fairness-bias-and-discrimination/` `403` — a verifier a la main dans un navigateur
  cite par : content/notions/donnees-sensibles.md, content/notions/rgpd.md
- `https://trymata.com/blog/what-is-user-testing/` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/ai-product-builder/prototypage/valider-aupres-des-utilisateurs.md
- `https://welcometothejungle.com/fr/companies/accenture-digital-1/jobs/architecte-infrastructure-ia-principal-et-lead_paris` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/architecte-ia/ce-que-le-poste-demande.md
- `https://www.datacamp.com/blog/supervised-machine-learning` `403` — a verifier a la main dans un navigateur
  cite par : content/notions/apprentissage-supervise.md
- `https://www.investopedia.com/terms/h/hypothesistesting.asp` `403` — a verifier a la main dans un navigateur
  cite par : content/notions/tests-hypotheses.md
- `https://www.iso.org/standard/81230.html` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/ai-red-teaming/restitution-et-gouvernance.md, content/ressources/ia-generative.md, content/ressources/index.md
- `https://www.kaggle.com/code/alexisbcook/data-leakage` `200` — interstitiel anti-robot, a verifier a la main
  cite par : content/parcours/data-scientist/exploration-des-donnees.md, content/parcours/machine-learning/protocole-d-evaluation.md
- `https://www.kaggle.com/learn/python` `200` — interstitiel anti-robot, a verifier a la main
  cite par : content/notions/python-pour-la-data.md
- `https://www.kaggle.com/whitepaper-prompt-engineering` `200` — interstitiel anti-robot, a verifier a la main
  cite par : content/parcours/prompt-engineering/configuration-du-modele.md, content/parcours/prompt-engineering/fondations-et-vocabulaire.md
- `https://www.morphllm.com/llm-cost-optimization` `429` — a verifier a la main dans un navigateur
  cite par : content/notions/cout-et-latence-inference.md
- `https://www.questionpro.com/blog/data-collection-methods/` `403` — a verifier a la main dans un navigateur
  cite par : content/notions/collecte-de-donnees.md
- `https://www.w3schools.com/sql/` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/data-engineer/socle-et-cycle-de-vie.md
- `https://www.welcometothejungle.com/en-GB/companies/polynom/jobs/ai-architect-cdi` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/architecte-ia/ce-que-le-poste-demande.md
- `https://www.welcometothejungle.com/en/companies/cs-group/jobs/architecte-ia-industrie-pau_pau_CS_YyzN9bg` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/architecte-ia/ce-que-le-poste-demande.md
- `https://www.welcometothejungle.com/fr/companies/rs2i/jobs/architecte-ia-generative-agentique-h-f_levallois-perret` `403` — a verifier a la main dans un navigateur
  cite par : content/parcours/architecte-ia/ce-que-le-poste-demande.md

## ok — 616

Non detaillees : la liste est dans `data/liens/cache.json`.
