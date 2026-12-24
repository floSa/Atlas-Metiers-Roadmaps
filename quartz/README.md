# Le site

Le corpus est un ensemble de notes Markdown dans `content/`. Ce dossier contient de
quoi en faire un site : la configuration de Quartz, le thème, les correctifs, et le
script qui assemble le tout.

**Le Markdown reste la source unique.** Le site en est le rendu — jamais l'inverse.

---

## Construire

```sh
./quartz/build.sh            # construit dans public/
./quartz/build.sh --servir   # aperçu local avec rechargement, sur http://localhost:8080
```

La première exécution clone Quartz et installe ses dépendances : comptez deux à trois
minutes. Les suivantes, une dizaine de secondes.

Il faut Node 22 ou plus, et git.

---

## Pourquoi Quartz n'est pas dans le dépôt

L'installation habituelle de Quartz consiste à forker son dépôt et à y déposer son
contenu. Ici c'est l'inverse : le dépôt est un dépôt de contenu, et Quartz est un outil
qu'on va chercher.

`build.sh` clone Quartz au commit épinglé dans [`VERSION`](VERSION), y applique les
correctifs de `correctifs/`, y recopie `quartz.config.ts`, `quartz.layout.ts`,
`styles/custom.scss` et `composants/`, puis construit `content/` par-dessus. Le clone vit dans
`quartz/.build/`, qui n'est pas versionné.

Ce que ça coûte : la construction a besoin du réseau pour son premier clone.
Ce que ça rapporte : le dépôt garde 289 fichiers amont hors de ses diffs, la
configuration du site tient en quelques fichiers lisibles, et monter de version de Quartz
est un changement d'une ligne, visible en revue.

---

## Ce qu'il y a dedans

| Chemin | Rôle |
|---|---|
| `VERSION` | le commit Quartz épinglé |
| `build.sh` | clone, correctifs, configuration, construction |
| `quartz.config.ts` | greffons, thème, URL publique, résolution des liens |
| `quartz.layout.ts` | disposition des pages — rétroliens et graphe partout |
| `styles/custom.scss` | liens orphelins, cadres de carte, lisibilité |
| `composants/` | la navigation précédent / niveau supérieur / suivant, en bas de page |
| `correctifs/` | les rustines appliquées à Quartz, une par fichier |
| `essai-carte-cliquable/` | l'essai qui a tranché la carte cliquable — [le verdict](essai-carte-cliquable/VERDICT.md) |

---

## Les correctifs

Cinq rustines sur des fichiers internes de Quartz. Elles s'appliquent avec `git apply`,
donc **elles échouent bruyamment** si l'amont a bougé : mieux vaut une construction qui
s'arrête qu'un correctif silencieusement perdu.

### `recherche-francaise.patch`

L'index de recherche de Quartz ne coupe que sur les blancs et conserve les accents. Sur
un corpus français, « cout » ne trouve pas « coût », et « évaluation » ne trouve pas
« l'évaluation » — le jeton indexé est `l'évaluation` en entier, et la recherche par
préfixe cale sur l'apostrophe.

Le correctif replie les diacritiques et coupe sur l'apostrophe et la ponctuation, des
deux côtés — documents et requête. Ainsi « cout », « donnees » ou « deploiement » trouvent
les pages accentuées.

### `liens-orphelins-forme-courte.patch`

`disableBrokenWikilinks` ignore la stratégie `shortest` de `CrawlLinks` et grise à tort
les liens écrits sous leur forme courte. Le correctif reprend le critère de
`transformLink` : le dernier segment du slug, s'il est unique. Il donne aussi un nom au
bouton « Agrandir le schéma », pour les lecteurs d'écran.

### Les trois autres

| Correctif | Ce qu'il corrige |
|---|---|
| `explorateur-sans-defilement.patch` | la page s'ouvrait déjà défilée, titre hors de l'écran |
| `schemas-taille-naturelle.patch` | sur téléphone, les schémas étaient réduits jusqu'à être illisibles ; ils défilent |
| `cases-nommees.patch` | cases à cocher et menu sans nom pour les lecteurs d'écran |

`build.sh` repart d'un clone propre dès que les correctifs changent.

---

## Les liens

Le site est publié sous `/<depot>/`. Quartz convertit les liens du texte, pas les `click`
des schémas Mermaid : le greffon `LiensDesSchemas`, dans `quartz.config.ts`, ajoute ce
sous-chemin. Sans lui, chaque case mène à une page introuvable une fois en ligne, alors
que tout marche en local.

Pour contrôler un site construit comme en production :

```sh
QUARTZ_BASE_URL=https://flosa.github.io/Atlas-Metiers-Roadmaps bash quartz/build.sh
python3 tools/verifier_site.py public --base /Atlas-Metiers-Roadmaps
```

Un wikilink dont la page n'existe pas encore est rendu inerte, gris et suivi d'un `◦`.
Au 24 décembre 2026, il n'y en a aucun.

---

## Monter de version de Quartz

1. Changer la ligne `commit=` de [`VERSION`](VERSION).
2. `rm -rf quartz/.build && ./quartz/build.sh`. Si un correctif ne s'applique plus, la
   construction s'arrête et le nomme : le refaire avant d'aller plus loin.
3. **Rejouer l'essai de la carte cliquable** — voir
   [`essai-carte-cliquable/README.md`](essai-carte-cliquable/README.md). Le choix du SVG
   tient à deux détails d'implémentation amont qui peuvent bouger : le résolveur de liens
   de Quartz passe-t-il toujours dans le HTML brut d'un `<svg>`, et Mermaid est-il
   toujours chargé depuis un CDN au moment de l'affichage.
4. Contrôler les liens (ci-dessus), puis ouvrir une roadmap sur ordinateur et sur
   téléphone et cliquer une case.

---

## Publier

Un `push` sur `main` lance
[`.github/workflows/deploiement.yml`](../.github/workflows/deploiement.yml) :
construction, contrôle des liens internes, puis mise en ligne sur GitHub Pages. Un seul
lien interne mort arrête la publication. L'adresse du site vient de GitHub
(`QUARTZ_BASE_URL`) : rien n'est écrit en dur.

> [!note] Si le site doit vivre sous un domaine propre
> Ajouter `content/CNAME` contenant le domaine, et le déclarer dans *Settings → Pages*.
> `Plugin.Assets` recopie tel quel tout fichier non Markdown de `content/`.
