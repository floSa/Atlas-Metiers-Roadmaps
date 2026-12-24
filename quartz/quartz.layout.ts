import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

/**
 * Atlas Metiers Roadmaps -- disposition des pages.
 *
 * Recopie a la racine du clone Quartz par quartz/build.sh. Voir quartz.config.ts.
 *
 * Le parti pris : les retroliens et le graphe restent visibles sur toutes les
 * pages. C'est ce qui rend lisible le maillage entre un parcours metier et les
 * notions qu'il appelle -- une notion doit montrer qui la cite.
 */

// Le pied de page est le meme a toutes les profondeurs : un lien relatif n'y serait
// juste que depuis l'accueil. On part donc de la racine publique du site.
const racine = new URL(`https://${process.env.QUARTZ_BASE_URL ?? "localhost:8080"}/`).pathname

export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [Component.NavigationArbre()],
  footer: Component.Footer({
    links: {
      "Les roadmaps d'origine": "https://roadmap.sh",
      "Toutes les notions": `${racine.replace(/\/$/, "")}/notions/`,
    },
  }),
}

export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs({ rootName: "Accueil" }),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    // Ni date, ni temps de lecture, ni tags : ce sont des metadonnees de
    // fabrication, elles n'apprennent rien au lecteur d'une fiche metier.
  ],
  left: [
    // Le graphe prend la place du titre de site : il sert de reperage permanent,
    // et le liberer de la colonne de droite rend sa largeur au contenu.
    // Au telephone il occuperait un tiers de l'ecran avant le titre.
    Component.DesktopOnly(Component.Graph()),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        { Component: Component.Search(), grow: true },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer(),
  ],
  right: [],
}

export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs({ rootName: "Accueil" }), Component.ArticleTitle()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        { Component: Component.Search(), grow: true },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer(),
  ],
  right: [],
}
