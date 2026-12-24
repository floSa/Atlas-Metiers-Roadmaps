# Les choix du projet

Pourquoi l'atlas est fait ainsi, et ce qui reste à faire. Commencé le 16 septembre 2026, relu le 24 décembre 2026.

## À qui il sert

À quelqu'un qui apprend un métier de l'IA ou de la donnée et veut savoir quoi apprendre, jusqu'où, et dans quel ordre. Hors périmètre : traduire roadmap.sh, produire des vidéos, gérer des comptes. La progression se coche dans le navigateur, sans serveur.

## Les décisions

| Question | Choix | Pourquoi | Limite |
|---|---|---|---|
| D'où partir ? | roadmap.sh, capturé par un outil et daté | une capture à la main ne se rejoue pas ; l'écart se mesure | l'amont est inégal : Forward Deployed Engineer n'y avait que 20 sujets |
| Et quand l'amont n'a pas le métier ? | des offres réelles et des référentiels publics, cités et datés | Architecte IA n'existe pas sur roadmap.sh | cinq offres ne font pas une statistique |
| Quelle forme ? | un arbre de cartes cliquables, puis des feuilles courtes | on voit d'abord le tout, puis on descend | cinq étages au plus |
| Où expliquer une notion commune ? | une seule fois, dans `content/notions/` | éviter treize explications du RAG qui divergent | chaque métier doit écrire son angle |
| Quel générateur ? | Quartz, cloné à une version fixe plutôt que copié dans le dépôt | le dépôt reste un dépôt de pages | des correctifs à revoir à chaque montée de version |
| Que garantit une ressource ? | elle a été ouverte et commentée | une adresse inventée ruine le reste | elle peut mourir ensuite : relancer le contrôle |

Le nom des notions est fixé dans [`content/notions/_registre.md`](content/notions/_registre.md). La forme des pages est dans [`prompts/_gabarit-metier.md`](prompts/_gabarit-metier.md), qui fait foi.

Les autres fichiers de `prompts/` sont les consignes des premiers chantiers, gardées comme trace. Ils décrivent un ancien format.

## Ce qu'on vérifie avant de publier

- Le site se construit, et aucun lien interne n'est mort : c'est automatique et bloquant.
- Aucune notion commune n'est expliquée deux fois.
- Un fait daté (loi, version, prix) porte sa source.

## Ce qui reste à faire

- 72 pages ont un schéma dont tout ou partie des cases n'est pas cliquable, surtout chez Data Analyst et BI Analyst. Beaucoup expliquent un mécanisme et sont corrects ; les autres sont à trier.
- Les parcours SQL, Python, R et Power BI, prévus au départ, ne sont pas écrits.
- Le parcours Architecte IA n'a pas été relu par un architecte en poste.
