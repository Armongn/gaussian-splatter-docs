"""The flag "dev": what only exists in the DEV version of splatVincent, taken out of the whole site with one switch.

    mkdocs.yml      extra: {dev: true}     flagged things are shown, with a DEV label
                    extra: {dev: false}    they are gone: pages, passages, menu, search, pictures

How to flag:
    a page          dev: true              in its front matter
    a passage       <!-- dev -->           on a line of its own, then <!-- /dev -->
    a line          {dev}                  anywhere in it, for the row of a table or a point of a list
    a picture       images/dev-*              its name

`python dev.py` lists everything flagged, `python dev.py --strict` also fails if a flag is not closed."""
import re
import sys
from pathlib import Path

PASSAGE = re.compile(r"^<!-- dev -->[ \t]*\n(.*?)^<!-- /dev -->[ \t]*\n?", re.M | re.S)
TAG = '<span class="dev-tag">DEV</span>'
NOTE = {"en": '!!! dev "DEV version"\n    What this page describes only exists in the DEV version of splatVincent for now: it is not in the download.\n\n',
        "fr": '!!! dev "Version DEV"\n    Ce que décrit cette page n\'existe pour le moment que dans la version DEV de splatVincent : ce n\'est pas dans le téléchargement.\n\n',
        "es": '!!! dev "Versión DEV"\n    Por ahora, lo que describe esta página solo existe en la versión DEV de splatVincent: no está en la descarga.\n\n',
        "ja": '!!! dev "DEV 版"\n    このページの内容は、今のところ splatVincent の DEV 版だけのものです。ダウンロード版には入っていません。\n\n'}


def flagged(text):
    head = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return bool(head and re.search(r"^dev: true$", head[1], re.M))


def apply(text, shown, note=""):
    """The page as it goes in the site. `note`: said under the title of a page flagged whole."""
    if shown:
        text = PASSAGE.sub(lambda m: f'<div class="dev" markdown>\n{TAG}\n\n{m[1]}\n</div>\n', text).replace("{dev}", TAG)
        return re.sub(r"^(# .*\n+)", lambda m: m[1] + note, text, count=1, flags=re.M) if note else text
    return "".join(line for line in PASSAGE.sub("", text).splitlines(True) if "{dev}" not in line)


def prune(nav, gone):
    """The menu without the pages taken out, nor the sections they leave empty."""
    kept = []
    for item in nav:
        if isinstance(item, dict):
            (title, value), = item.items()
            value = prune(value, gone) if isinstance(value, list) else value
            if value and (isinstance(value, list) or value not in gone):
                kept.append({title: value})
        elif item not in gone:
            kept.append(item)
    return kept


# ------------------------------------------------------------ called by MkDocs

def shown(config):
    return config.extra.get("dev", False) is True      # a forgotten or mistyped switch hides


def on_config(config):
    if not shown(config):
        docs = Path(config.docs_dir)
        gone = {p.relative_to(docs).as_posix() for p in docs.rglob("*.md") if flagged(p.read_text("utf-8"))}
        config.nav = prune(config.nav, gone)
    return config


def on_files(files, config):
    if not shown(config):
        for f in list(files):
            if f.src_uri.endswith(".md") and f.abs_src_path and flagged(Path(f.abs_src_path).read_text("utf-8")) or Path(f.src_uri).name.startswith("dev-"):
                files.remove(f)
    return files


def on_page_markdown(markdown, page, config, files):
    on = shown(config)
    if on and page.meta.get("dev"):
        page.meta.setdefault("status", "dev")
    return apply(markdown, on, NOTE[lang[1] if (lang := re.search(r"\.(\w\w)\.md$", page.file.src_uri)) else "en"] if page.meta.get("dev") else "")


if __name__ == "__main__":
    docs, bad = Path(__file__).parent / "docs", 0
    for p in sorted(docs.rglob("*.md")):
        text = p.read_text("utf-8")
        name = p.relative_to(docs).as_posix()
        opened, closed = len(re.findall(r"^<!-- dev -->", text, re.M)), len(re.findall(r"^<!-- /dev -->", text, re.M))
        if opened != closed or "<!-- dev" in PASSAGE.sub("", text) or "<!-- /dev" in PASSAGE.sub("", text):
            bad += 1
            print("NOT CLOSED ", name)
        what = ["the whole page"] * flagged(text) + [f"{len(PASSAGE.findall(text))} passage(s)"] * bool(PASSAGE.search(text)) + [f"{text.count('{dev}')} line(s)"] * ("{dev}" in text)
        if what:
            print(f"{name}: {', '.join(what)}")
    for p in sorted(docs.rglob("dev-*")):
        print("picture    ", p.relative_to(docs).as_posix())
    sys.exit(bool(bad and "--strict" in sys.argv))
