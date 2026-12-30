"""Construit la médiathèque hors ligne depuis Docs, sans lancer le pipeline."""
from argparse import ArgumentParser
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote, quote, parse_qs
import json
import os
import re
import xml.etree.ElementTree as ET

from markdown_it import MarkdownIt

DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
OUT = DOCS / 'lecteurs/catalogue.js'
SITE = 'https://amine-labscraft.github.io/Walmart_streaming_Flow/'
MD = MarkdownIt('commonmark').enable('table')


def read(p):
    return p.read_text(encoding='utf-8-sig')


def local(p):
    return Path(os.path.relpath(p, DOCS)).as_posix()


def url(p):
    return quote(local(p), safe='/-_.')


def destination(base, link, image=False):
    """Les liens du lecteur partent de Docs et restent dans le projet."""
    parts = urlsplit(link)
    if link.startswith(SITE) and not image:
        # Même chapitre et même média dans la médiathèque sans accès Internet.
        parts = urlsplit(link[len(SITE):])
        params = parse_qs(parts.query)
        if parts.path == 'Docs/' and 'media' in params:
            target = (DOCS / params['media'][0]).resolve()
            if target.suffix not in ('.mp3', '.mp4') or not target.is_relative_to(DOCS):
                raise ValueError(link)
            parts = parts._replace(query='')
        else:
            target = (ROOT / unquote(parts.path)).resolve()
        if not target.is_relative_to(ROOT) or not target.is_file():
            raise ValueError(link)
        return url(target) + ('?' + parts.query if parts.query else '') + ('#' + parts.fragment if parts.fragment else '')
    if parts.scheme in ('https', 'http') and not image:
        return link
    if parts.scheme or parts.netloc:
        return ''
    target = (base.parent / unquote(parts.path)).resolve() if parts.path else base
    if not target.is_relative_to(ROOT) or not target.exists():
        raise ValueError(f'{local(base)} → {link}')
    return url(target) + ('?' + parts.query if parts.query else '') + ('#' + parts.fragment if parts.fragment else '')


class Reader(HTMLParser):
    """Ne conserve que le balisage de lecture des documents Markdown."""
    tags = set('a b br blockquote code del details em hr i img kbd li ol p pre s small strong sub summary sup table tbody td th thead tr ul h1 h2 h3 h4 h5 h6'.split())

    def __init__(self, path):
        super().__init__()
        self.path = path
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag not in self.tags:
            return
        self.out.append('<' + tag)
        for key, v in attrs:
            if not v:
                continue
            if (tag, key) in [('a', 'href'), ('img', 'src')]:
                v = destination(self.path, v, tag == 'img')
                if not v:
                    continue
            elif key not in ('alt', 'title', 'colspan', 'rowspan', 'id', 'name'):
                continue
            if key in ('id', 'name'):
                key = 'data-id'
            self.out.append(' ' + key + '="' + escape(v, quote=True) + '"')
        self.out.append(' loading="lazy">' if tag == 'img' else '>')

    def handle_endtag(self, tag):
        if tag in self.tags and tag not in ('br', 'hr', 'img'):
            self.out.append('</' + tag + '>')

    def handle_data(self, data):
        self.out.append(escape(data, quote=False))


items = []
texts = {}


def add(group, file, title, note='', **kwargs):
    if not (DOCS / file.split('#')[0]).is_file():
        raise FileNotFoundError(file)
    items.append(dict(group=group, path=file, title=title, note=note, **kwargs))


def document(path, group='guides', label=None, note=''):
    p = DOCS / path
    raw = read(p)
    heading = re.search(r'^# (.+)$', raw, re.M)
    title = label or (heading[1] if heading else p.stem.replace('_', ' '))
    parser = Reader(p)
    parser.feed(MD.render(raw))
    parser.close()
    texts[url(p)] = ''.join(parser.out)
    add(group, url(p), title, note or local(p))


def excerpt(vtt, start, length):
    """Recale les sous-titres du film sur un extrait sans dupliquer les fichiers."""
    def millis(value):
        hh, mm, ss, ms = map(int, re.split(r'[:.]', value))
        return ((hh * 60 + mm) * 60 + ss) * 1000 + ms

    def stamp(value):
        seconds, ms = divmod(value, 1000)
        return f'00:{seconds // 60:02}:{seconds % 60:02}.{ms:03}'

    lo = millis('00:' + start + '.000')
    hi = lo + int(length.split()[0]) * 1000
    result = ['WEBVTT']
    for block in vtt.strip().split('\n\n')[1:]:
        times, text = block.split('\n', 1)
        left, right = map(millis, times.split(' --> '))
        if left < hi and right > lo:
            result.append(f'{stamp(max(lo, left)-lo)} --> {stamp(min(hi, right)-lo)}\n{text}')
    if len(result) == 1:
        raise ValueError(f'Pas de réplique à {start}')
    return '\n\n'.join(result) + '\n'


def build():
    data = re.search(r'id="guides">(.+?)</script>', read(DOCS / 'visite.html'), re.S)
    guides = json.loads(data[1])
    add('rapports', 'Rapport/Professionnel/a-remettre/rapport.pdf', 'Rapport professionnel', '96 pages · De la caisse aux alertes')
    add('rapports', '../powerbi/rapport/Walmart_Streaming_Flow.html', 'Power BI · Sept pages', 'Copie web · Les 25 magasins sont visibles')
    add('rapports', 'Rapport/Sources_professionnelles.zip', 'Sources du rapport professionnel', 'LuaLaTeX · Guide de compilation inclus')
    document('../powerbi/rapport/alertes/demonstration.md', 'rapports', 'Démonstration des trois rôles', 'Sécurité par ligne · Power BI Desktop')
    for p in sorted((DOCS / 'Rapport').rglob('*')):
        if p.suffix.lower() == '.md':
            document(local(p), 'soutenance' if 'Final' in p.parts else 'rapports')
        elif 'Final' in p.parts and p.suffix == '.pdf':
            name = 'Soutenance · 27 diapositives' if 'Presentation' in p.parts else 'Mémoire de soutenance · 75 pages'
            add('rapports', url(p), name, local(p))
    document('../README.md', label='Le ticket de 42 $', note='Prologue · README de la racine')
    # Garder le parcours de vérification lisible hors ligne, y compris le ticket témoin.
    for guide in guides:
        if guide['id'] in ('scripts', 'locaux', 'fixtures'):
            document(unquote(guide['readme']), label=guide['title'], note=guide['steps'])
    for path in ['ARCHITECTURE.md', 'BUSINESS_RULES.md', 'DATA_MODEL.md', 'POWER_BI.md', 'ALERTES_MAGASINS.md', 'RUNBOOK.md', 'MONITORING.md', 'ORGANISATION.md']:
        document(path)
    for p in sorted(DOCS.rglob('*.md')):
        if 'Rapport' not in p.relative_to(DOCS).parts and url(p) not in texts:
            document(local(p))
    add('parcours', 'film.html#prologue', 'Le film continu', 'Du prologue à la soutenance · Enchaînement automatique')
    add('parcours', 'visite.html#source', 'Visite libre', f'{len(guides)} dossiers · Schémas, explications et questions')
    add('parcours', 'pipeline_interactif.html', 'Le pipeline interactif', 'Suivre la commande entre les systèmes')
    for ch in sorted({g['chapter'] for g in guides}):
        part = [g for g in guides if g['chapter'] == ch]
        add('parcours', 'film.html#' + part[0]['id'], f"{ch:02} · {part[0]['chapterTitle']}", f"Chapitre {ch} · {len(part)} étapes", tags=' '.join(g['title'] for g in part))
    clips = re.findall(r'^\| (\d\d:\d\d) \| \[(.+?)\]\(#(.+?)\) \| (\d+ s) \|', read(DOCS / 'films/README.md'), re.M)
    add('videos', 'films/presentation.mp4', 'De la caisse aux alertes',
        '5 min · Architecture, rapport et démarrage', track='films/presentation.vtt',
        transcript='films/presentation.md', poster='films/presentation.png')
    for group, ext in [('videos', 'mp4'), ('audios', 'mp3')]:
        add(group, 'ticket-42-parcours.' + ext, 'Le ticket de 42 $', '2 min 26 · Les treize scènes', track='ticket-42-parcours.vtt')
        for time, title, key, duration in clips:
            add(group, f'films/{key}.{ext}', title, f'{duration} · À {time} dans le film',
                guide='film.html#' + key, track=key)
        add(group, 'ticket-42.' + ext, 'Le ticket en huit scènes', '1 min 04 · Version courte', track='ticket-42.vtt')
    add('audios', 'ticket-42-instrumental.mp3', 'Version instrumentale', '1 min 04 · Musique et bruitages, sans voix')
    by_image = {g['image']: g for g in guides}
    names = {'star_schema': 'Schéma en étoile', 'airflow_dag': 'Ordre des tâches Airflow', 'dbt_lineage': 'Dépendances des modèles dbt',
             'architecture': 'Architecture du projet', 'order_pulse': 'Caisse Order Pulse', 'overview': 'Vue d’ensemble du pipeline',
             'presentation': 'De la caisse aux alertes · Affiche du film',
             'essai-avant-apres': 'Une vente réelle, avant et après', 'essai-airflow': 'Les dix tâches d’un lot réel',
             'essai-databricks': 'Une commande dans quatre couches', 'essai-journal-dbt': 'Les contrôles dbt dans les journaux',
             'essai-grafana-1-plateforme': 'Grafana · Les services', 'essai-grafana-2-pipeline': 'Grafana · Le pipeline Airflow',
             'essai-grafana-3-generateur': 'Grafana · Le générateur et la source', 'essai-grafana-4-fraicheur': 'Grafana · La fraîcheur des données',
             'ticket-42': 'Le ticket de Camille', 'pipeline_anime': 'Le pipeline animé', 'signature': 'Signature'}
    figures = [p for p in DOCS.rglob('*') if p.suffix.lower() in ('.svg', '.png')
               and not ('Rapport' in p.parts and p.parent.name == 'figures' and p.name != 'parcours.svg')]
    for p in sorted(figures, key=lambda p: (len(p.parts), p.stem.startswith('visite-'), p.as_posix())):
        g = by_image.get(url(p), {})
        title = g.get('title') or names.get(p.stem)
        if p.suffix == '.svg':
            root = ET.parse(p).getroot()
            title = title or root.findtext('{*}title')
        name = p.stem.replace('_', ' ').replace('-', ' ')
        note = g.get('steps') or local(p)
        add('images', url(p), title or name[0].upper() + name[1:], note, guide=('visite.html#' + g['id'] if g else ''))
    covered = {unquote(d['path'].split('#')[0]) for d in items}
    for p in DOCS.rglob('*'):
        if p.suffix.lower() in ('.md', '.mp4', '.mp3', '.png', '.svg', '.pdf', '.zip', '.pptx'):
            if p.suffix in ('.png', '.svg', '.pdf') and 'Rapport' in p.parts and p.parent.name == 'figures':
                continue  # Les illustrations internes sont intégrées aux rapports.
            if local(p) not in covered:
                raise ValueError('Ressource non classée : ' + local(p))
    # Sous file://, un lecteur vidéo ne peut pas toujours ouvrir un VTT voisin.
    tracks = {file: read(DOCS / file) for file in ['ticket-42.vtt', 'ticket-42-parcours.vtt', 'films/presentation.vtt']}
    for start, _, key, duration in clips:
        tracks[key] = excerpt(tracks['ticket-42-parcours.vtt'], start, duration)
    content = json.dumps(dict(items=items, texts=texts, tracks=tracks), ensure_ascii=False, separators=(',', ':'))
    return '// Généré par actualiser-catalogue.py\nwindow.mediatheque=' + content.replace('<', '\\u003c') + ';\n'


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--check', action='store_true', help='Contrôler sans écrire')
    check = cli.parse_args().check
    result = build()
    if not OUT.exists() or read(OUT) != result:
        if check:
            raise SystemExit('Relancer python Docs/actualiser-catalogue.py')
        OUT.write_text(result, encoding='utf-8', newline='\n')
    print(f'{len(items)} entrées, dont {len(texts)} textes. Catalogue synchronisé.')
