# Atlas Métiers Roadmaps

**Un site de parcours d'apprentissage, en français, pour quatorze métiers de l'IA et de la donnée : <https://flosa.github.io/Atlas-Metiers-Roadmaps/>**

![Quartz](https://img.shields.io/badge/quartz-4.5.2-284b63)
![Node](https://img.shields.io/badge/node-22-339933)
![Licence](https://img.shields.io/badge/licence-MIT-green)

Pour chaque métier : une roadmap cliquable, ce qu'il faut savoir faire et **à quel niveau on l'attend chez un profil confirmé**, et des ressources choisies. La plupart sont gratuites ; celles qui demandent un abonnement sont signalées quand on l'a constaté.

## Architecture

```text
Accueil          les quatorze métiers
 └── Métier      la roadmap du métier
      └── Domaine        la carte des sous-domaines
           └── Sous-domaine   la carte des notions
                └── Notion    la feuille : explication et ressources
```

Une branche peut être moins profonde. Deux règles :

- **Une case cliquable mène toujours à une page.** Un sujet sans page reste dans le texte. Les schémas qui expliquent un mécanisme n'ont pas de cases cliquables.
- **Une notion commune est expliquée une seule fois**, sous `content/notions/`. Un métier y renvoie et ajoute ce qu'elle signifie pour lui.

Le contenu au 24 décembre 2026 :

| | |
|---|---|
| Métiers | **14** |
| Pages | **374** |
| Notions communes | **65** |
| Feuilles de parcours avec un niveau attendu | **251** |

Les métiers : Architecte IA, Forward Deployed Engineer, Data Scientist, Data Engineer, AI Engineer, Data Analyst, BI Analyst, MLOps, Machine Learning, AI Agents, AI Product Builder, AI Red Teaming, Prompt Engineering, Computer Science.

Quatre niveaux : **notion** (reconnaître le sujet, savoir qui appeler), **usage** (s'en servir sur un chemin balisé), **autonomie** (concevoir, déboguer sous pression, arbitrer), **référence** (faire autorité dans la salle).

## Documentation

| Document | Contenu |
|---|---|
| [PROJET.md](PROJET.md) | les choix du projet et ce qui reste à faire |
| [quartz/README.md](quartz/README.md) | la construction du site, les correctifs, la publication |
| [prompts/_gabarit-metier.md](prompts/_gabarit-metier.md) | la forme d'une page : à lire avant d'écrire |
| [content/ressources/sources.md](content/ressources/sources.md) | d'où viennent les ressources, et comment on les vérifie |

## Démarrage

Il faut git, Node 22 ou plus et Python 3.

```sh
bash quartz/build.sh      # construit le site dans public/
python3 tools/servir.py   # l'ouvre sur http://localhost:8080
```

`python -m http.server` ne convient pas : il ne connaît pas les adresses sans extension et répond 404.

Pour changer une page : modifier son Markdown dans `content/`, puis relancer la construction. `public/` n'est jamais modifié à la main.

## Contrôles

```sh
python3 tools/verifier_site.py                       # liens internes du site construit
python3 tools/verifier_liens.py --corpus             # liens externes des pages
```

Le premier tourne aussi avant chaque publication et la bloque au moindre lien mort. Le second se lance à la main : il dépend du réseau, et certains sites refusent les robots.

## Suivre roadmap.sh

Treize des quatorze parcours partent de [roadmap.sh](https://roadmap.sh) ; ce ne sont pas des traductions. Architecte IA n'y existe pas : il part d'offres d'emploi et de référentiels, cités dans ses pages.

```sh
python3 tools/roadmap_extract.py --sync --all-known   # capture datée dans data/raw/
python3 tools/roadmap_diff.py                          # écart avec les pages
```

## Limites connues

- Les offres et les prix changent vite : chaque page porte sa date.
- Aucun contrôle automatique ne dit si un lien vivant parle encore du même sujet.
- Sur téléphone, un grand schéma se lit en le faisant défiler.

## Structure du projet

```text
content/    les pages, source unique, modifiables dans Obsidian
quartz/     configuration, thème et correctifs du générateur de site
tools/      extraction, écarts, contrôle des liens, serveur local
data/       captures datées de roadmap.sh et rapports
prompts/    gabarit de rédaction et consignes des premiers chantiers
```

## Licences

| Composant | Rôle | Licence |
|---|---|---|
| Ce dépôt | pages et outils | [MIT](LICENSE) |
| [Quartz](https://github.com/jackyzha0/quartz) | générateur du site | MIT |
| Captures de roadmap.sh (`data/`) | matière de départ | celle de leurs auteurs |

Les ressources citées restent la propriété de leurs auteurs.
