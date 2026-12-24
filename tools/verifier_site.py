#!/usr/bin/env python3
"""Verifie le site construit : chaque lien interne mene a une page qui existe.

    python3 tools/verifier_site.py [public/] [--base /Atlas-Metiers-Roadmaps]

Le Markdown ne suffit pas a juger : un lien juste dans content/ peut partir en 404
une fois le site publie sous /<depot>/. On lit donc le HTML produit, liens et cases
de schema, et on resout chaque adresse comme le fait GitHub Pages.

--base est le sous-chemin du site publie ; par defaut, celui de QUARTZ_BASE_URL.
Sortie 1 s'il y a au moins un lien mort.
"""
import argparse
import html
import os
import pathlib
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

RACINE = pathlib.Path(__file__).resolve().parent.parent
HREF = re.compile(r'<a\b[^>]*?\shref="([^"]*)"')
CLIC = re.compile(r'^\s*click \w+ "([^"]+)"', re.M)


def existe(site: pathlib.Path, chemin: str) -> bool:
    cible = site / chemin.lstrip("/")
    return cible.is_file() or (cible / "index.html").is_file() or cible.with_name(cible.name + ".html").is_file()


def liens_morts(site: pathlib.Path, base: str) -> tuple[int, dict[str, list[str]]]:
    base = "/" + base.strip("/") if base.strip("/") else ""
    total, morts = 0, {}
    for page in sorted(site.rglob("*.html")):
        if page.name == "404.html":
            continue  # servie a n'importe quelle adresse : ses liens relatifs n'ont pas de sens ici
        relatif = page.relative_to(site).as_posix()
        adresse = f"{base}/" + relatif.removesuffix("index.html").removesuffix(".html")
        texte = html.unescape(page.read_text(encoding="utf-8"))
        for lien in HREF.findall(texte) + CLIC.findall(re.sub(r"<[^>]+>", "", texte)):
            if urlsplit(lien).scheme or lien.startswith(("//", "#")):
                continue
            total += 1
            chemin = unquote(urlsplit(urljoin(adresse, lien)).path)
            if not (chemin + "/").startswith(base + "/") or not existe(site, chemin[len(base):]):
                morts.setdefault(chemin, []).append(relatif)
    return total, morts


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("site", nargs="?", type=pathlib.Path, default=RACINE / "public")
    a.add_argument("--base", default=urlsplit("//" + os.environ.get("QUARTZ_BASE_URL", "").split("://")[-1]).path)
    args = a.parse_args()
    if not (args.site / "index.html").is_file():
        print(f"{args.site} : site non construit, lancer d'abord bash quartz/build.sh", file=sys.stderr)
        return 2
    total, morts = liens_morts(args.site, args.base)
    for chemin, pages in sorted(morts.items(), key=lambda x: -len(x[1])):
        print(f"MORT {chemin}  <- {len(pages)} fois, dont {pages[0]}")
    print(f"{total} liens internes verifies, {sum(map(len, morts.values()))} morts")
    return 1 if morts else 0


if __name__ == "__main__":
    raise SystemExit(main())
