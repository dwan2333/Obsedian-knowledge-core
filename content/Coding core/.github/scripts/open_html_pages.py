"""Make standalone .html pages in the vault open on the website.

Quartz copies "My Page.html" to the site as "My-Page", with no extension, so
GitHub Pages sends it as a download. This runs after the Quartz build and
1. puts the .html back (both /My-Page and /My-Page.html then open), and
2. marks links to those pages so Quartz loads them as a normal page instead of
   swapping them into the current one, which would stop their scripts running.

Usage: python3 open_html_pages.py <content folder> <public folder> <site address>
"""

import re
import sys
from pathlib import Path


def slugify(path: str) -> str:
    """Same rules as sluggify() in Quartz's quartz/util/path.ts."""
    path = re.sub(r"\s", "-", path)
    path = path.replace("&", "-and-").replace("%", "-percent")
    return path.replace("?", "").replace("#", "")


def main(content: Path, public: Path, site: str) -> None:
    slugs = []
    for source in sorted(content.rglob("*.html")):
        slug = slugify(source.relative_to(content).with_suffix("").as_posix())
        built = public / slug
        if not built.is_file():
            continue
        target = public / f"{slug}.html"
        if target.exists():
            print(f"skipped {slug}: a note already uses this address")
            continue
        built.rename(target)
        slugs.append(slug)
        print(f"opens now: {slug}.html")

    if not slugs:
        return

    names = "|".join(re.escape(slug) for slug in slugs)
    link = re.compile(
        rf'(<a (?=[^>]*(?:data-slug="(?:{names})"|href="{re.escape(site)}/(?:{names})(?:\.html)?")))'
    )
    pages = {public / f"{slug}.html" for slug in slugs}
    for page in public.rglob("*.html"):
        if page in pages:
            continue
        text = page.read_text(encoding="utf-8")
        marked = link.sub(r'\1data-router-ignore="" ', text)
        if marked != text:
            page.write_text(marked, encoding="utf-8", newline="")
            print(f"links marked in: {page.relative_to(public).as_posix()}")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3].rstrip("/"))
