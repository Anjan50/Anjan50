"""Checks that keep the profile README trustworthy.

Fails when an image is missing, unused, unsafe or has no alt text, or when a
link to one of the public repositories stops working.
Run locally with: python scripts/check_profile.py [--links]
"""

import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = re.compile(r"<img\b[^>]*>")
SOURCE = re.compile(r'<source\b[^>]*srcset="(assets/[^"]+)"')
ATTR = re.compile(r'(\w+)="([^"]*)"')
REPO_LINK = re.compile(r"https://github\.com/Anjan50/[\w.-]+")


def check_images(readme: str) -> list[str]:
    errors, used = [], set()
    for tag in IMG.findall(readme):
        attrs = dict(ATTR.findall(tag))
        src = attrs.get("src", "")
        if "alt" not in attrs:
            errors.append(f"{src}: no alt attribute")
        if src.startswith("assets/"):
            used.add(src)
            if not (ROOT / src).is_file():
                errors.append(f"{src}: file is missing")
    for src in SOURCE.findall(readme):  # light-theme versions
        used.add(src)
        if not (ROOT / src).is_file():
            errors.append(f"{src}: file is missing")
    for path in (ROOT / "assets").rglob("*.svg"):
        name = path.relative_to(ROOT).as_posix()
        if name not in used:
            errors.append(f"{name}: not used in the README")
    return errors


def check_svgs() -> list[str]:
    errors = []
    for path in (ROOT / "assets").rglob("*.svg"):
        name = path.relative_to(ROOT).as_posix()
        try:
            tree = ET.parse(path)
        except ET.ParseError as exc:
            errors.append(f"{name}: invalid XML ({exc})")
            continue
        tags = {element.tag.rsplit("}", 1)[-1] for element in tree.iter()}
        if tags & {"script", "foreignObject"}:
            errors.append(f"{name}: contains active content")
        if "title" not in tags:
            errors.append(f"{name}: no title for screen readers")
        text = path.read_text(encoding="utf-8")
        if "animation:" in text and "prefers-reduced-motion" not in text:
            errors.append(f"{name}: animation ignores reduced-motion settings")
    return errors


def check_links(readme: str) -> list[str]:
    errors = []
    for url in sorted(set(REPO_LINK.findall(readme))):
        request = urllib.request.Request(
            url, method="HEAD", headers={"User-Agent": "profile-check"}
        )
        try:
            urllib.request.urlopen(request, timeout=20).close()
        except (urllib.error.URLError, TimeoutError) as exc:
            errors.append(f"{url}: {exc}")
    return errors


def main() -> int:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    errors = check_images(readme) + check_svgs()
    if "--links" in sys.argv:
        errors += check_links(readme)
    for error in errors:
        print(f"::error::{error}")
    print(f"{len(errors)} problem(s) found")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
