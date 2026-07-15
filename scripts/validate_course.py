#!/usr/bin/env python3
"""Validace kurzu MkDocs bez změn souborů."""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


def source_chapters(scope: int | None) -> list[Path]:
    result = []
    for path in ROOT.iterdir():
        match = re.match(r"^(\d+)-", path.name)
        if path.is_dir() and match and (scope is None or int(match.group(1)) == scope):
            result.append(path)
    return sorted(result, key=lambda path: int(path.name.split("-", 1)[0]))


def nav_files(value: object) -> set[str]:
    files: set[str] = set()
    if isinstance(value, str) and value.endswith(".md"):
        files.add(value.replace("\\", "/"))
    elif isinstance(value, list):
        for item in value:
            files.update(nav_files(item))
    elif isinstance(value, dict):
        for item in value.values():
            files.update(nav_files(item))
    return files


def image_candidates(directory: Path, number: int) -> list[Path]:
    return sorted(
        [
            path
            for path in directory.iterdir()
            if path.suffix.lower() in IMAGE_EXTENSIONS
            and (match := re.match(r"^(\d+)", path.stem))
            and int(match.group(1)) == number
        ],
        key=lambda path: path.name.casefold(),
    )


def without_fenced_code(text: str) -> str:
    lines: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            lines.append("BLOK_KODU" if in_fence else "")
        elif in_fence:
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int, help="Validovat jen pilotní kapitolu")
    args = parser.parse_args()
    errors: list[str] = []
    warnings: list[str] = []

    config_path = ROOT / "mkdocs.yml"
    if not config_path.exists():
        errors.append("Chybí mkdocs.yml.")
        config: dict = {}
    else:
        config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    navigation = nav_files(config.get("nav", []))

    chapter_dirs = source_chapters(args.chapter)
    expected_article_count = 0
    assigned_sources: set[Path] = set()
    target_names: dict[str, list[Path]] = defaultdict(list)

    for source_dir in chapter_dirs:
        chapter_number = int(source_dir.name.split("-", 1)[0])
        source_articles = sorted(
            [path for path in source_dir.glob("*.md") if re.match(r"^\d+-", path.name)],
            key=lambda path: int(path.name.split("-", 1)[0]),
        )
        expected_article_count += len(source_articles)
        for article in source_articles:
            article_number = int(article.name.split("-", 1)[0])
            candidates = image_candidates(source_dir, article_number)
            exact = [path for path in candidates if path.stem == str(article_number)]
            if len(candidates) > 1:
                warnings.append(
                    f"Konflikt obrázků {source_dir.name}/{article_number}: "
                    + ", ".join(path.name for path in candidates)
                )
            selected = exact[0] if len(exact) == 1 else candidates[0] if len(candidates) == 1 else None
            if selected:
                assigned_sources.add(selected.resolve())
            else:
                warnings.append(f"Článek bez jednoznačného obrázku: {source_dir.name}/{article.name}")

    article_files = sorted(DOCS.glob("kapitoly/*/*.md"))
    article_files = [path for path in article_files if path.name != "index.md"]
    if args.chapter is not None:
        article_files = [path for path in article_files if path.parent.name.startswith(f"{args.chapter:02d}-")]
    if len(article_files) != expected_article_count:
        errors.append(f"Počet zpracovaných článků je {len(article_files)}, očekáváno {expected_article_count}.")

    for path in article_files:
        relative = path.relative_to(DOCS).as_posix()
        target_names[relative.casefold()].append(path)
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            errors.append(f"Prázdný článek: {relative}")
            continue
        prose = without_fenced_code(text)
        headings = [(len(match.group(1)), match.group(2)) for match in re.finditer(r"^(#{1,6})\s+(.+)$", prose, re.MULTILINE)]
        h1_count = sum(level == 1 for level, _ in headings)
        if h1_count != 1:
            errors.append(f"{relative}: počet H1 je {h1_count}, očekáváno 1.")
        previous = 0
        for level, title in headings:
            if previous and level > previous + 1:
                errors.append(f"{relative}: nadpis „{title}“ přeskakuje z H{previous} na H{level}.")
            previous = level
        images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
        if not images:
            warnings.append(f"Článek bez vloženého obrázku: {relative}")
        for image in images:
            if re.match(r"^(?:[A-Za-z]:[\\/]|/home/)", image):
                errors.append(f"{relative}: absolutní lokální cesta {image}")
                continue
            target = (path.parent / unquote(image.split("#", 1)[0])).resolve()
            if not target.is_file():
                errors.append(f"{relative}: neexistující obrázek {image}")
        if re.search(r"(?:[A-Za-z]:\\(?:[^\\\s{}]+\\)+|/home/)[^\s)]+", text):
            errors.append(f"{relative}: obsahuje absolutní lokální cestu.")
        if relative not in navigation:
            errors.append(f"Článek chybí v navigaci: {relative}")

        lines = prose.splitlines()
        for index, line in enumerate(lines):
            if not re.match(r"^#{2,6}\s+", line):
                continue
            end = index + 1
            while end < len(lines) and not re.match(r"^#{1,6}\s+", lines[end]):
                end += 1
            content = [item.strip() for item in lines[index + 1 : end] if item.strip() and item.strip() != "---"]
            if not content:
                errors.append(f"{relative}: prázdná sekce „{line.lstrip('# ').strip()}“.")

    for key, paths in target_names.items():
        if len(paths) > 1:
            errors.append("Duplicitní cílový název: " + ", ".join(str(path) for path in paths))

    for entry in sorted(navigation):
        if args.chapter is not None and entry != "index.md" and not entry.startswith(f"kapitoly/{args.chapter:02d}-"):
            continue
        if not (DOCS / entry).is_file():
            errors.append(f"Navigační položka bez souboru: {entry}")

    for source_dir in chapter_dirs:
        for image in source_dir.iterdir():
            if image.suffix.lower() in IMAGE_EXTENSIONS and image.resolve() not in assigned_sources:
                warnings.append(f"Nepřiřazený obrázek: {image.relative_to(ROOT)}")

    print(f"Validováno kapitol: {len(chapter_dirs)}, článků: {len(article_files)}")
    for warning in warnings:
        print(f"VAROVÁNÍ: {warning}")
    for error in errors:
        print(f"CHYBA: {error}")
    print(f"Souhrn: {len(errors)} chyb, {len(warnings)} varování")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
