#!/usr/bin/env python3
"""Reprodukovatelný převod zdrojových materiálů do projektu MkDocs."""

from __future__ import annotations

import argparse
import re
import shutil
import unicodedata
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


@dataclass(frozen=True)
class Article:
    number: int
    source: Path
    title: str
    slug: str
    image: Path | None


@dataclass(frozen=True)
class Chapter:
    number: int
    source: Path
    title: str
    slug: str
    articles: tuple[Article, ...]


def numbered_prefix(name: str) -> int | None:
    match = re.match(r"^(\d+)(?:-|(?=[^\d]))", name)
    return int(match.group(1)) if match else None


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(char for char in value if not unicodedata.combining(char))
    value = value.lower().replace("_", "-")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or "polozka"


def clean_heading(value: str) -> str:
    value = value.strip()
    while value.startswith("**") and value.endswith("**") and len(value) >= 4:
        value = value[2:-2].strip()
    value = value.replace(r"\_", "_")
    value = re.sub(r"(\d)\\\.", r"\1.", value)
    return value.strip()


def source_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8-sig")
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if match:
            title = clean_heading(match.group(1))
            if title != "---" and not title.lower().startswith("podtitul:"):
                return title
    return re.sub(r"^\d+-", "", path.stem).replace("_", ":")


def choose_image(directory: Path, number: int) -> Path | None:
    images = [path for path in directory.iterdir() if path.suffix.lower() in IMAGE_EXTENSIONS]
    exact = sorted(
        [path for path in images if path.stem == str(number)],
        key=lambda path: path.suffix.lower(),
    )
    if len(exact) == 1:
        return exact[0]
    candidates = sorted(
        [path for path in images if numbered_prefix(path.stem) == number],
        key=lambda path: path.name.casefold(),
    )
    return candidates[0] if len(candidates) == 1 else None


def discover(chapter_filter: int | None = None) -> list[Chapter]:
    chapters: list[Chapter] = []
    directories = [path for path in ROOT.iterdir() if path.is_dir() and re.match(r"^\d+-", path.name)]
    for directory in sorted(directories, key=lambda path: int(path.name.split("-", 1)[0])):
        chapter_number = int(directory.name.split("-", 1)[0])
        if chapter_filter is not None and chapter_number != chapter_filter:
            continue
        chapter_title = directory.name.split("-", 1)[1]
        chapter_slug = f"{chapter_number:02d}-{slugify(chapter_title)}"
        article_paths = [path for path in directory.glob("*.md") if re.match(r"^\d+-", path.name)]
        articles: list[Article] = []
        for path in sorted(article_paths, key=lambda item: int(item.name.split("-", 1)[0])):
            number = int(path.name.split("-", 1)[0])
            title = source_title(path)
            articles.append(
                Article(
                    number=number,
                    source=path,
                    title=title,
                    slug=f"{number:02d}-{slugify(title)}",
                    image=choose_image(directory, number),
                )
            )
        chapters.append(
            Chapter(
                number=chapter_number,
                source=directory,
                title=chapter_title,
                slug=chapter_slug,
                articles=tuple(articles),
            )
        )
    return chapters


def extract_title_and_subtitle(lines: list[str], fallback_title: str) -> tuple[str, str | None, list[str]]:
    title = fallback_title
    title_index: int | None = None
    for index, line in enumerate(lines):
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if match and clean_heading(match.group(1)) != "---":
            title = clean_heading(match.group(1))
            title_index = index
            break
    if title_index is None:
        return title, None, lines

    remaining = lines[:title_index] + lines[title_index + 1 :]
    subtitle: str | None = None
    for index, line in enumerate(remaining[:8]):
        if not line.strip():
            continue
        heading = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if heading and clean_heading(heading.group(1)).lower().startswith("podtitul:"):
            subtitle = clean_heading(heading.group(1)).split(":", 1)[1].strip()
            del remaining[index]
        else:
            bold = re.fullmatch(r"\*\*(.+?)\*\*", line.strip())
            if bold:
                subtitle = bold.group(1).strip()
                del remaining[index]
        break
    return title, subtitle, remaining


def code_line(line: str) -> str | None:
    stripped = line.rstrip().removesuffix("  ").strip()
    match = re.fullmatch(r"\*?`(.*)`\*?", stripped)
    return match.group(1) if match else None


def fence_code_runs(lines: list[str]) -> list[str]:
    result: list[str] = []
    index = 0
    while index < len(lines):
        first = code_line(lines[index])
        if first is None:
            result.append(lines[index])
            index += 1
            continue
        run = [first]
        end = index + 1
        while end < len(lines):
            value = code_line(lines[end])
            if value is None:
                break
            run.append(value)
            end += 1
        if len(run) < 2:
            result.append(lines[index])
            index += 1
            continue
        joined = "\n".join(run)
        if re.search(r"^(?:from |import |def |class |#|client\s*=|[A-Z_]+\s*=)", joined, re.MULTILINE):
            language = "python"
        elif re.search(r"^(?:const |let |var |function |import .* from )", joined, re.MULTILINE):
            language = "javascript"
        elif joined.lstrip().startswith(("{", "[")):
            language = "json"
        else:
            language = "text"
        result.extend([f"```{language}", *run, "```"])
        index = end
    return result


def remove_empty_sections(lines: list[str]) -> list[str]:
    changed = True
    while changed:
        changed = False
        for index, line in enumerate(lines):
            if not re.match(r"^#{2,6}\s+", line):
                continue
            end = index + 1
            while end < len(lines) and not re.match(r"^#{1,6}\s+", lines[end]):
                end += 1
            payload = [item.strip() for item in lines[index + 1 : end] if item.strip() and item.strip() != "---"]
            if not payload:
                del lines[index:end]
                changed = True
                break
    return lines


def convert_markdown(article: Article, chapter: Chapter) -> str:
    source_lines = article.source.read_text(encoding="utf-8-sig").replace("\r\n", "\n").splitlines()
    title, subtitle, body = extract_title_and_subtitle(source_lines, article.title)

    heading_levels: list[int] = []
    for line in body:
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            cleaned = clean_heading(match.group(2))
            if cleaned != "---" and not cleaned.lower().startswith("podtitul:"):
                heading_levels.append(len(match.group(1)))
    minimum_body_level = min(heading_levels, default=2)

    normalized: list[str] = []
    for line in body:
        line = line.rstrip().replace(r"\[", "[").replace(r"\]", "]")
        line = re.sub(r"(\d)\\\.", r"\1.", line)
        if line.startswith("* "):
            line = "- " + line[2:]
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if heading:
            cleaned = clean_heading(heading.group(2)).rstrip()
            if cleaned == "---":
                normalized.append("---")
                continue
            if cleaned.lower().startswith("podtitul:"):
                continue
            if re.match(r"^použit[ée] zdroje informací:?$", cleaned, re.IGNORECASE):
                normalized.append("## Použité zdroje informací")
                continue
            level = min(3, max(2, len(heading.group(1)) - minimum_body_level + 2))
            normalized.append(f"{'#' * level} {cleaned}")
            continue
        normalized.append(line)

    normalized = fence_code_runs(normalized)

    # Zdroje bývají v některých podkladech uvedeny bez nadpisu.
    if not any(line == "## Použité zdroje informací" for line in normalized):
        reference_indexes = [index for index, line in enumerate(normalized) if re.match(r"^\[\d+\]\s+\[", line.strip())]
        if reference_indexes:
            first = reference_indexes[0]
            normalized[first:first] = ["## Použité zdroje informací", ""]

    normalized = remove_empty_sections(normalized)
    if any(line.startswith("### ") for line in normalized) and not any(line.startswith("## ") for line in normalized):
        normalized = ["## " + line[4:] if line.startswith("### ") else line for line in normalized]
    while normalized and not normalized[0].strip():
        normalized.pop(0)
    while normalized and not normalized[-1].strip():
        normalized.pop()

    header = [f"# {title}", ""]
    if subtitle:
        header.extend([f"**{subtitle}**", ""])
    if article.image:
        image_name = f"{article.number:02d}{article.image.suffix.lower()}"
        header.extend(
            [
                f"![Prezentační snímek: {title}](../../assets/slides/{chapter.number:02d}/{image_name})",
                "",
            ]
        )
    return "\n".join(header + normalized).rstrip() + "\n"


def write_chapter(chapter: Chapter) -> None:
    chapter_directory = DOCS / "kapitoly" / chapter.slug
    slides_directory = DOCS / "assets" / "slides" / f"{chapter.number:02d}"
    chapter_directory.mkdir(parents=True, exist_ok=True)
    slides_directory.mkdir(parents=True, exist_ok=True)
    for article in chapter.articles:
        target = chapter_directory / f"{article.slug}.md"
        target.write_text(convert_markdown(article, chapter), encoding="utf-8", newline="\n")
        if article.image:
            image_target = slides_directory / f"{article.number:02d}{article.image.suffix.lower()}"
            shutil.copyfile(article.image, image_target)

    index_lines = [f"# {chapter.number}. {chapter.title}", "", "## Články", ""]
    for article in chapter.articles:
        index_lines.append(f"- [{article.title}]({article.slug}.md)")
    (chapter_directory / "index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8", newline="\n")


def write_index(chapters: list[Chapter]) -> None:
    lines = [
        "# Praktické využití umělé inteligence",
        "",
        "Český výukový kurz postupuje od principů generativní AI přes prompting a práci s daty až k agentním systémům.",
        "",
        "## Kapitoly",
        "",
    ]
    for chapter in chapters:
        lines.append(f"- [{chapter.number}. {chapter.title}](kapitoly/{chapter.slug}/index.md)")
    (DOCS / "index.md").parent.mkdir(parents=True, exist_ok=True)
    (DOCS / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def yaml_quote(value: str) -> str:
    return '"' + value.replace('"', '\\"') + '"'


def write_mkdocs(chapters: list[Chapter]) -> None:
    lines = [
        "site_name: Praktické využití umělé inteligence",
        "site_description: Výukový kurz od pokročilého promptování po agentní systémy",
        "",
        "theme:",
        "  name: material",
        "  language: cs",
        "",
        "markdown_extensions:",
        "  - admonition",
        "  - attr_list",
        "  - md_in_html",
        "  - pymdownx.details",
        "  - pymdownx.superfences",
        "  - pymdownx.highlight",
        "  - pymdownx.tabbed:",
        "      alternate_style: true",
        "",
        "nav:",
        "  - Úvod: index.md",
    ]
    for chapter in chapters:
        lines.append(f"  - {yaml_quote(f'{chapter.number}. {chapter.title}') }:")
        lines.append(f"      - Přehled kapitoly: kapitoly/{chapter.slug}/index.md")
        for article in chapter.articles:
            lines.append(f"      - {yaml_quote(article.title)}: kapitoly/{chapter.slug}/{article.slug}.md")
    (ROOT / "mkdocs.yml").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int, help="Převést pouze jednu pilotní kapitolu")
    args = parser.parse_args()
    chapters = discover(args.chapter)
    if not chapters:
        raise SystemExit("Nebyly nalezeny žádné kapitoly.")
    for chapter in chapters:
        write_chapter(chapter)
    write_index(chapters)
    write_mkdocs(chapters)
    article_count = sum(len(chapter.articles) for chapter in chapters)
    image_count = sum(article.image is not None for chapter in chapters for article in chapter.articles)
    print(f"Převedeno kapitol: {len(chapters)}, článků: {article_count}, přiřazených obrázků: {image_count}")


if __name__ == "__main__":
    main()
