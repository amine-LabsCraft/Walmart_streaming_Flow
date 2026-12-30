"""Static checks: files are read, nothing is executed.

YAML, JSON and SVG files open, local links lead to an existing file and
section, and every picture shown in a guide exists.
"""

from __future__ import annotations

import json
import os
import re
import unicodedata
from functools import cache
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
from xml.etree import ElementTree

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
# Generated, downloaded or private folders.
SKIPPED = {
    ".git", ".venv", ".claude", ".pytest_cache", "__pycache__", "node_modules",
    "logs", "target", "dbt_packages", "Rapport",
}


@cache
def files(*suffixes: str) -> list[str]:
    found = []
    for folder, folders, names in os.walk(ROOT):
        folders[:] = [name for name in folders if name not in SKIPPED]
        found += [
            Path(folder, name).relative_to(ROOT).as_posix() for name in names
            if name.endswith(suffixes) and not name.startswith((".env", "PROMPT"))
        ]
    return sorted(found)


def test_github_media_links_open_the_player():
    """GitHub cannot show these files: films open in the player, PDF files on the public site, the rest is downloaded."""
    source = (ROOT / "Docs/lecteurs/catalogue.js").read_text(encoding="utf-8")
    catalog = json.loads(source.split("window.mediatheque=", 1)[1].strip().removesuffix(";"))
    media = {entry["path"] for entry in catalog["items"] if entry["group"] in ("audios", "videos")}
    linked = set()
    for name in files(".md"):
        text = (ROOT / name).read_text(encoding="utf-8-sig")
        for href in re.findall(r'(?:\]\(|href=")([^)"\n]+)[)"]', text):
            link = urlsplit(href)
            assert not link.path.lower().endswith((".mp3", ".mp4")), (name, href)
            if not link.scheme and link.path:
                file = (ROOT / name).parent / unquote(link.path)
                assert file.suffix != ".pdf" or "sources" in file.parts, (name, href)
                if file.suffix == ".zip" or file.suffix == ".csv" and file.stat().st_size > 2_000_000:
                    assert link.query == "raw=true", (name, href)
            query = parse_qs(link.query)
            if "media" in query:
                assert link.netloc == "amine-labscraft.github.io"
                assert link.path == "/Walmart_streaming_Flow/Docs/"
                file, = query["media"]
                assert file in media and (ROOT / "Docs" / file).is_file(), (name, href)
                assert not link.fragment or re.fullmatch(r"t=\d+", link.fragment)
                linked.add(file)
    assert media == linked
    assert {"ticket-42.mp4", "ticket-42-parcours.mp4", "films/presentation.mp4"} <= linked


@pytest.mark.parametrize("name", files(".yml", ".yaml"))
def test_yaml_file_opens(name):
    documents = list(yaml.safe_load_all((ROOT / name).read_bytes()))
    assert any(document is not None for document in documents)


@pytest.mark.parametrize("name", files(".json"))
def test_json_file_opens(name):
    json.loads((ROOT / name).read_text(encoding="utf-8-sig"))


@pytest.mark.parametrize("name", files(".svg"))
def test_picture_opens(name):
    root = ElementTree.fromstring((ROOT / name).read_bytes())
    assert root.tag == "{http://www.w3.org/2000/svg}svg"
    assert len(root)


# -- Links of the guides ----------------------------------------------------

PUBLIC = "https://amine-labscraft.github.io/Walmart_streaming_Flow/"
DIRECT = "https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/"
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)|(?:src|href|srcset)=\"([^\"]+)\"")
CODE = re.compile(r"^(```|~~~).*?^\1", re.MULTILINE | re.DOTALL)


@cache
def markdown(name: str) -> str:
    return CODE.sub("", (ROOT / name).read_text(encoding="utf-8-sig"))


@cache
def anchors(name: str) -> set[str]:
    """Anchors GitHub gives to the headings, plus the ones written by hand."""
    text = markdown(name)
    found: dict[str, int] = {}
    result = set(re.findall(r"<[^>]+\b(?:id|name)=\"([^\"]+)\"", text))
    for heading in re.findall(r"^#{1,6} +(.+?) *#*$", text, re.MULTILINE):
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)|<[^>]+>|[`*]", lambda m: m[1] or "", heading)
        slug = "".join(
            character for character in title.strip().lower().replace(" ", "-")
            if character in "-_" or unicodedata.category(character)[0] in "LN"
            or unicodedata.category(character) == "Mn"
        )
        count = found.get(slug, 0)
        found[slug] = count + 1
        result.add(f"{slug}-{count}" if count else slug)
    return result


@pytest.mark.parametrize("name", files(".md"))
def test_links_lead_somewhere(name):
    broken = []
    for first, second in LINK.findall(re.sub(r"`[^`\n]*`", "", markdown(name))):
        target, folder = first or second, (ROOT / name).parent
        if target.startswith(PUBLIC):
            target, folder = target.removeprefix(PUBLIC), ROOT
        elif target.startswith(DIRECT):
            target, folder = target.removeprefix(DIRECT), ROOT
        elif re.match(r"[a-z][a-z0-9+.-]*:|//", target, re.IGNORECASE):
            continue
        path, _, anchor = unquote(target).partition("#")
        path = path.partition("?")[0]
        file = folder / path if path else ROOT / name
        if not file.exists():
            broken.append(target)
        elif anchor and file.suffix == ".md":
            relative = Path(os.path.relpath(file, ROOT)).as_posix()
            if anchor.lower() not in anchors(relative):
                broken.append(target)
    assert broken == []
