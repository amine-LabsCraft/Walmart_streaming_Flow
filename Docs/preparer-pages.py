"""Assemble le site public hors du dépôt de travail, sans lancer la plateforme."""
from html import unescape
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "Docs"
REPORT = ROOT / "powerbi/rapport"
SITE = Path(sys.argv[1]).resolve()
SITE.mkdir(parents=True, exist_ok=False)
catalogue = (DOCS / "lecteurs/catalogue.js").read_text(encoding="utf-8")
library = json.loads(catalogue.split("window.mediatheque=", 1)[1].strip().removesuffix(";"))
entries = library["items"]


def copy(source):
    path = source.resolve()
    relative = path.relative_to(ROOT)
    if not path.is_file():
        raise FileNotFoundError(relative)
    dest = SITE / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, dest)


def resolve(url):
    part = urlsplit(url)
    if part.scheme or part.netloc:
        raise ValueError(url)
    return (DOCS / unquote(part.path)).resolve()


# Seuls les médias du catalogue, les pages publiques et leurs ressources sont servis.
for entry in entries:
    path = resolve(entry["path"])
    if path.suffix in {".png", ".svg", ".mp3", ".mp4", ".pdf", ".zip", ".html"}:
        copy(path)
# Le lecteur affiche aussi les captures des guides qu'il contient.
for text in library["texts"].values():
    for link in map(unescape, re.findall(r'(?:src|href)="([^"]+)"', text)):
        if re.search(r"^(?!https?:).+\.(?:png|svg)$", link):
            copy(resolve(link))
for pattern in ("*.vtt", "films/*.vtt", "lecteurs/*.js", "lecteurs/*.css"):
    for item in DOCS.glob(pattern):
        copy(item)
for name in ("index.html", "film.html", "visite.html", "pipeline_interactif.html"):
    page = DOCS / name
    copy(page)
    target = SITE / "Docs" / name
    source = page.read_text(encoding="utf-8")
    target.write_text(source.replace("</body>", '<script src="lecteurs/en-ligne.js"></script></body>'),
                      encoding="utf-8")
    for payload in re.findall(r'<script type="application/json" id="(?:guides|filmData)">(.*?)</script>', source, re.S):
        for scene in json.loads(payload):
            for frame in [scene, *scene.get("cues", [])]:
                if frame.get("image"):
                    image = resolve(frame["image"])
                    if image.suffix not in {".svg", ".png"}:
                        raise ValueError(image)
                    copy(image)
for name in ("partage/Walmart_Streaming_Flow.pdf", "partage/Walmart_Streaming_Flow.zip"):
    copy(REPORT / name)
for folder in ("captures", "ressources"):
    for path in (REPORT / folder).glob("*.png"):
        copy(path)

# Les adresses déjà partagées ouvrent le rapport, sur la page demandée. Elles n'existent que sur le site.
SIGNPOST = """<!doctype html><html lang="fr"><meta charset="utf-8"><title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{{margin:15vh auto;padding:0 1.5rem;max-width:34rem;font:1.1rem/1.5 "Segoe UI",system-ui,sans-serif;color:#081946}}a{{color:#134cd2;font-weight:600}}</style>
<h1>{title}</h1><p>{text}</p><p><a id="lien" href="{link}">{action}</a></p>
<script>{script}</script></html>"""
for former, link in (("Walmart_Streaming_Flow_V2.html", "Walmart_Streaming_Flow.html"),
                     ("sept-pages/Walmart_Streaming_Flow_sept_pages.html", "../Walmart_Streaming_Flow.html"),
                     ("v2/maquette-alertes/Alertes.html", "../../Walmart_Streaming_Flow.html#alertes")):
    page = SITE / "powerbi/rapport" / former
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(SIGNPOST.format(
        title="Le rapport a changé d’adresse", text="Les sept pages sont réunies dans un seul fichier.",
        link=link, action="Ouvrir le rapport",
        script="const lien=document.getElementById('lien');"
               "location.replace(location.hash?lien.href.split('#')[0]+location.hash:lien.href)"), encoding="utf-8")
# GitHub Pages sert ce fichier pour toute adresse absente. Il retrouve les images et documents déplacés.
(SITE / "404.html").write_text(SIGNPOST.format(
    title="Cette page n’existe pas", text="Le document a peut-être été déplacé. La médiathèque donne accès à tous les contenus.",
    link="/Walmart_streaming_Flow/Docs/", action="Ouvrir la médiathèque",
    script="const p=location.pathname,n=p.replace('/rapport/v2/maquette-alertes/','/rapport/alertes/')"
           ".replace('/rapport/v2/','/rapport/').replace('/rapport/sept-pages/','/rapport/').replace('Flow_V2.','Flow.');"
           "if(n!==p)location.replace(n+location.search+location.hash)"), encoding="utf-8")

(SITE / "index.html").write_text(
    '<!doctype html><html lang="fr"><meta charset="utf-8"><title>Walmart Streaming Flow</title>'
    '<meta http-equiv="refresh" content="0; url=Docs/"><a href="Docs/">Ouvrir la médiathèque</a></html>',
    encoding="utf-8")
for entry in entries:
    if entry["group"] in {"videos", "audios"}:
        media = SITE / resolve(entry["path"]).relative_to(ROOT)
        if media.stat().st_size < 1024:
            raise ValueError(media)
print(f"{sum(f.is_file() for f in SITE.rglob('*'))} fichiers publics pour GitHub Pages.")
