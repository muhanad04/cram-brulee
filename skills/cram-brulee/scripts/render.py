#!/usr/bin/env python3
"""Turn Markdown or HTML notes into a PDF, then check how the pages came out.

    python render.py notes.md -o out/

Writes out/<name>.pdf, one PNG per page and a contact sheet, and prints a layout
report. Exit code 1 means a page has a real fault: a table, figure or question split
over two pages, a heading or lead-in line left alone at the foot of a page, or content
cut off, missing or running off the paper. Half-empty pages and a broken page budget are reported as warnings.

Front matter (all optional): title, subtitle, lang, dir, page, accent, font, size,
max_pages, css.
"""
from __future__ import annotations

import argparse
import base64
import html
import logging
import os
import re
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlsplit
from urllib.request import url2pathname

try:
    import pypdfium2 as pdfium
    import resvg_py
    import yaml
    import ziamath
    from bs4 import BeautifulSoup
    from markdown_it import MarkdownIt
    from mdit_py_plugins.attrs import attrs_block_plugin, attrs_plugin
    from mdit_py_plugins.dollarmath import dollarmath_plugin
    from mdit_py_plugins.front_matter import front_matter_plugin
    from PIL import Image
except ImportError as error:
    requirements = Path(__file__).with_name("requirements.txt")
    sys.exit(f"Missing library ({error.name}). Run: python -m pip install -r {requirements}")

ASSETS = Path(__file__).resolve().parent.parent / "assets"
PAGE_SIZES = {"a4": "A4", "a5": "A5", "letter": "Letter", "phone": "100mm 190mm"}
RTL_LETTERS = re.compile(r"[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]")
KEEP_WHOLE = "table, figure, pre, .question, .keep"
HEADINGS = "h1, h2, h3, h4"
CHECK_DPI = 50
EMPTY_PAGE = 0.30
EMPTY_BEFORE_BREAK = 0.60  # a page that ends early because the next one was started on purpose
RULER, RULER_MM = (250, 4, 6), 50  # a mark of known width, to notice a browser that shrinks the pages


# ---------------------------------------------------------------- building


def math_svg(tex: str, options: dict) -> str:
    """Draw LaTeX as an SVG image, so formulas look the same in every PDF engine."""
    display = options.get("display_mode", False)
    tex_source = re.sub(r"(^|[=<>(|,{])(\s*)-(?=\s*[\d.])", r"\1\2{-}", tex)  # a minus sign, not a subtraction
    drawing = ziamath.Latex(tex_source, size=19 if display else 16.5, inline=not display)
    data = base64.b64encode(drawing.svg().encode()).decode()
    drop = "" if display else f' style="vertical-align:{drawing.getyofst():.2f}px"'
    return f'<img class="math" alt="{html.escape(tex, quote=True)}" src="data:image/svg+xml;base64,{data}"{drop}>'


def markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "typographer": True})
    md.enable(["table", "strikethrough", "smartquotes"])
    md.use(front_matter_plugin).use(attrs_plugin).use(attrs_block_plugin)
    return md.use(dollarmath_plugin, allow_digits=False, double_inline=True, renderer=math_svg)


def read_source(path: Path) -> tuple[dict, str]:
    """Return the front matter and the body as HTML."""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\{width=(\d+%)\}", r'{width="\1"}', text)  # the quotes are easy to forget
    md = markdown()
    tokens = md.parse(text)
    meta = yaml.safe_load(tokens[0].content) if tokens and tokens[0].type == "front_matter" else {}
    if path.suffix.lower() in {".html", ".htm"}:
        if text.startswith("---"):
            text = text.split("---", 2)[2]
        return meta or {}, text
    return meta or {}, md.renderer.render(tokens, md.options, {})


def pictures_to_figures(soup: BeautifulSoup) -> None:
    """A paragraph holding only a picture becomes a figure captioned by the picture's title."""
    for img in soup.select("p > img:only-child:not(.math)"):
        paragraph = img.parent
        if paragraph.get_text(strip=True):
            continue
        paragraph.name = "figure"
        if width := img.attrs.pop("width", None):
            img["style"] = f"width:{width if str(width).endswith('%') else f'{width}px'}"
        caption = img.attrs.pop("title", None)
        if caption:
            tag = soup.new_tag("figcaption")
            tag.append(BeautifulSoup(markdown().renderInline(caption), "html.parser"))
            paragraph.append(tag)


def page_html(body: str, meta: dict, extra_css: str = "", stylesheet: str = "notes.css") -> str:
    soup = BeautifulSoup(body, "html.parser")
    pictures_to_figures(soup)
    for numbered in soup.select("ol[start]"):  # WeasyPrint does not read the start attribute
        first = int(numbered["start"]) - 1
        numbered["style"] = f"{numbered.get('style', '')};counter-reset:list-item {first}"
    for code in soup.select(":not(pre) > code"):
        if len(code.get_text()) <= 24:
            code["class"] = [*code.get("class", []), "short"]
    lang = str(meta.get("lang", "en"))
    direction = meta.get("dir") or ("rtl" if lang.split("-")[0] in {"ar", "fa", "he", "ur"} else "ltr")
    page = str(meta.get("page", "A4"))
    variables = {"--accent": meta.get("accent"), "--font": meta.get("font"), "--size": meta.get("size")}
    root = "".join(f"{name}:{value};" for name, value in variables.items() if value)
    css = (ASSETS / stylesheet).read_text(encoding="utf-8")
    css += f"\n@page {{ size: {PAGE_SIZES.get(page.lower(), page)} }}\n:root {{ {root} }}\n{extra_css}"
    title = html.escape(str(meta.get("title", "")))
    subtitle = html.escape(str(meta.get("subtitle", "")))
    header = f'<header><h1>{title}</h1>{f"<p>{subtitle}</p>" if subtitle else ""}</header>' if title else ""
    return (
        f'<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8">'
        f"<title>{title or html.escape(str(meta.get('name', 'Notes')))}</title><style>{css}</style></head>"
        f'<body class="page-{page.lower() if page.lower() in PAGE_SIZES else "custom"}">{header}{soup}</body></html>'
    )


def read_css(path: Path) -> str:
    """Read a stylesheet, with its font and picture paths made absolute."""

    def absolute(match):
        source = path.parent / match[1]
        return f'url("{source.resolve().as_uri()}")' if source.exists() else match[0]

    return re.sub(r"""url\(["']?([^"')]+)["']?\)""", absolute, path.read_text(encoding="utf-8"))


def join_letters(document: str, base: Path) -> str:
    """Replace SVG pictures that hold right-to-left text with PNGs drawn by resvg.

    WeasyPrint sets Arabic and Hebrew correctly in the text, but inside an SVG it draws
    the letters unjoined and from left to right.
    """
    from fontTools.ttLib import TTFont

    soup = BeautifulSoup(document, "html.parser")
    pictures = {}
    for img in soup.select('img[src$=".svg"]'):
        source = base / unquote(img["src"])
        if source.exists() and RTL_LETTERS.search(drawing := source.read_text(encoding="utf-8")):
            pictures[img] = drawing
    if not pictures:
        return document
    with tempfile.TemporaryDirectory() as folder:
        fonts = []
        for number, uri in enumerate(re.findall(r'url\("(file:[^"]+\.(?:woff2?|ttf|otf))"\)', document)):
            font = TTFont(url2pathname(urlsplit(uri).path))
            font.flavor = None  # resvg cannot read compressed fonts
            fonts.append(f"{folder}/{number}.ttf")
            font.save(fonts[-1])
        for img, drawing in pictures.items():
            png = bytes(resvg_py.svg_to_bytes(svg_string=drawing, zoom=3, font_files=fonts))
            img["src"] = "data:image/png;base64," + base64.b64encode(png).decode()
    return str(soup)


def weasyprint_pdf(document: str, base: Path, target: Path) -> None:
    from weasyprint import HTML

    logging.getLogger("weasyprint").setLevel(logging.ERROR)  # its warnings are about CSS we do not need
    document = join_letters(document, base)
    HTML(string=document, base_url=str(base)).write_pdf(target)


def chromium_pdf(document: str, base: Path, target: Path) -> None:
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        sys.exit(
            "No PDF engine. Install Pango, which WeasyPrint needs (macOS: brew install pango, "
            "Debian and Ubuntu: apt install libpango-1.0-0 libpangoft2-1.0-0), "
            "or run: python -m pip install playwright, to use Chrome or Edge."
        )

    source = base / f".{target.stem}.render.html"  # beside the notes, so relative pictures load
    source.write_text(document, encoding="utf-8")
    try:
        with sync_playwright() as play:
            for channel in (None, "chrome", "msedge"):
                try:
                    browser = play.chromium.launch(channel=channel)
                    break
                except Error:
                    continue
            else:
                raise RuntimeError("no Chromium, Chrome or Edge found; run: playwright install chromium")
            page = browser.new_page()
            page.goto(source.resolve().as_uri())
            page.evaluate("document.fonts.ready")
            page.pdf(path=str(target), print_background=True, prefer_css_page_size=True)
            browser.close()
    finally:
        source.unlink(missing_ok=True)


def pick_engine(name: str):
    if name == "chromium":
        return chromium_pdf
    if sys.platform == "darwin":  # Python does not look in Homebrew's folder by itself
        os.environ.setdefault("DYLD_FALLBACK_LIBRARY_PATH", "/opt/homebrew/lib:/usr/local/lib:/usr/lib")
    try:
        import weasyprint  # noqa: F401
    except (ImportError, OSError) as error:  # OSError: Pango is missing, which is common on Windows
        if name == "weasyprint":
            sys.exit(f"WeasyPrint does not work here: {error}")
        return chromium_pdf
    return weasyprint_pdf


# ---------------------------------------------------------------- checking


@dataclass
class Report:
    pages: int = 0
    faults: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def page_images(pdf: Path, dpi: int) -> list[Image.Image]:
    with pdfium.PdfDocument(pdf) as document:
        return [page.render(scale=dpi / 72).to_pil().convert("RGB") for page in document]


def label(tag) -> str:
    text = " ".join(tag.get_text(" ", strip=True).split()) or tag.find("img", alt=True)
    text = text if isinstance(text, str) else (text["alt"] if text else "")
    return f'{tag.name} "{text[:45]}"'


def paint_blocks(document: str) -> tuple[str, dict, list, list]:
    """Copy the page with the ink hidden and each block filled with a colour of its own.

    Backgrounds do not move anything, so finding a colour in the painted PDF tells us
    which pages that block landed on, whichever engine made the PDF.
    """
    soup = BeautifulSoup(document, "html.parser")
    names, colours = {}, {}

    def paint(tag):
        if id(tag) not in colours:
            step = len(colours) + 1
            colour = (40 + step % 13 * 16, 40 + step // 13 % 13 * 16, 40 + step // 169 % 13 * 16)
            colours[id(tag)] = colour
            tag["style"] = f"{tag.get('style', '')};background:rgb{colour}!important"
        return colours[id(tag)]

    for block in soup.select(KEEP_WHOLE):
        if not block.find_parent(["table", "figure", "pre"]) and not block.find_parent(class_=["question", "keep"]):
            names[paint(block)] = label(block)
    heads = []
    leads = [p for p in soup.select("body > p") if p.get_text(strip=True).endswith(":")]
    for lead in [*soup.select(HEADINGS), *leads]:  # both are useless without what comes next
        follower = lead.find_next_sibling()
        if follower is not None and not lead.find_parent(class_=["question", "keep"]):
            heads.append((label(lead), paint(lead), paint(follower)))
    openers = [paint(tag) for tag in soup.select(".new-page, .key")]
    hide = (
        "*{color:transparent!important;background:transparent;border-color:transparent!important;"
        "box-shadow:none!important}img,svg{visibility:hidden!important}::marker{color:transparent!important}"
        "@page{@bottom-center{content:none}@bottom-left{content:none}@bottom-right{content:none}}"
    )
    ruler = soup.new_tag("div")
    ruler["style"] = f"position:absolute;top:0;left:0;width:{RULER_MM}mm;height:2mm;background:rgb{RULER}!important"
    soup.body.insert(0, ruler)
    style = soup.new_tag("style")
    style.string = hide
    soup.head.append(style)
    return str(soup), names, heads, openers


def check_blocks(document: str, base: Path, engine, workdir: Path, report: Report) -> set[int]:
    """Report broken blocks and return the pages that were started on purpose."""
    painted, names, heads, openers = paint_blocks(document)
    target = workdir / ".blocks.pdf"
    engine(painted, base, target)
    images = page_images(target, CHECK_DPI)
    target.unlink()
    rows = [sum(first.getpixel((x, y)) == RULER for x in range(first.width)) for first in images[:1] for y in range(first.height)]
    if max(rows) < RULER_MM / 25.4 * CHECK_DPI * 0.96:
        report.faults.append("something is wider than the paper, so the browser shrank every page: look for a wide table or picture")
    where: dict[tuple, list[int]] = {}
    for number, image in enumerate(images, 1):
        for count, colour in image.getcolors(image.width * image.height):
            if count >= 12:
                where.setdefault(colour, []).append(number)
        edge = {image.getpixel((x, y)) for x in (0, image.width - 1) for y in range(image.height)}
        edge |= {image.getpixel((x, y)) for x in range(image.width) for y in (0, image.height - 1)}
        for colour in edge & names.keys():
            report.faults.append(f"page {number}: {names[colour]} runs off the paper")
    for colour, name in names.items():
        pages = where.get(colour, [])
        if len(pages) > 1:
            report.faults.append(f"pages {pages[0]}-{pages[-1]}: {name} is split")
        if not pages:
            report.faults.append(f"{name} is missing from the pages")
    for name, heading, follower in heads:
        if not where.get(heading):
            report.faults.append(f"{name} is missing from the pages")
        if where.get(heading) and where.get(follower) and where[heading][-1] < where[follower][0]:
            report.faults.append(f"page {where[heading][-1]}: {name} is alone at the foot of the page")
    return {where[colour][0] for colour in openers if colour in where}


def check_space(images: list[Image.Image], started: set[int], report: Report) -> None:
    for number, image in enumerate(images, 1):
        body = image.convert("L").crop((0, 0, image.width, int(image.height * 0.93)))
        box = body.point(lambda value: 255 if value < 235 else 0).getbbox()
        empty = 1 - (box[3] if box else 0) / body.height
        allowed = EMPTY_BEFORE_BREAK if number + 1 in started else EMPTY_PAGE
        if number < len(images) and empty > allowed:
            report.warnings.append(f"page {number}: the bottom {empty:.0%} is empty")
        if number == len(images) > 1 and number not in started and empty > 0.80:
            report.warnings.append(f"page {number}: the last page holds only a few lines")


def contact_sheet(images: list[Image.Image], target: Path, rtl: bool) -> None:
    columns = min(4, len(images))
    width = 440
    thumbs = [image.resize((width, round(image.height * width / image.width))) for image in images]
    height = max(thumb.height for thumb in thumbs)
    rows = -(-len(thumbs) // columns)
    sheet = Image.new("RGB", (columns * (width + 12) + 12, rows * (height + 12) + 12), "#8a8a8a")
    for index, thumb in enumerate(thumbs):
        column = index % columns
        column = columns - 1 - column if rtl else column
        sheet.paste(thumb, (12 + column * (width + 12), 12 + index // columns * (height + 12)))
    sheet.save(target)


def produce(document: str, base: Path, out: Path, name: str, engine, dpi: int = 110, max_pages=None) -> Report:
    """Write the PDF, its page pictures and a contact sheet, and return the layout report."""
    out.mkdir(parents=True, exist_ok=True)
    pdf = out / f"{name}.pdf"
    engine(document, base, pdf)
    pictures = out / f"{name}-pages"
    pictures.mkdir(exist_ok=True)
    for old in pictures.glob("page-*.png"):
        old.unlink()
    images = page_images(pdf, dpi)
    for number, image in enumerate(images, 1):
        image.save(pictures / f"page-{number:02}.png")
    contact_sheet(images, pictures / "all.png", 'dir="rtl"' in document[:200])
    report = Report(pages=len(images))
    started = check_blocks(document, base, engine, out, report)
    check_space(images, started, report)
    if max_pages and len(images) > int(max_pages):
        report.warnings.append(f"{len(images)} pages, over the budget of {max_pages}")
    return report


def print_report(pdf: Path, report: Report) -> None:
    print(f"{pdf}  ({report.pages} page{'s' if report.pages != 1 else ''})")
    for fault in report.faults:
        print(f"  FAULT    {fault}")
    for warning in report.warnings:
        print(f"  warning  {warning}")
    if not report.faults and not report.warnings:
        print("  layout is clean")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sources", nargs="+", type=Path, help="Markdown or HTML files")
    parser.add_argument("-o", "--out", type=Path, default=Path("out"))
    parser.add_argument("--engine", choices=["auto", "weasyprint", "chromium"], default="auto")
    parser.add_argument("--dpi", type=int, default=110, help="sharpness of the page pictures")
    args = parser.parse_args()
    engine = pick_engine(args.engine)
    failed = False
    for source in args.sources:
        meta, body = read_source(source)
        extra = read_css(source.parent / meta["css"]) if meta.get("css") else ""
        document = page_html(body, meta, extra)
        report = produce(document, source.parent, args.out, source.stem, engine, args.dpi, meta.get("max_pages"))
        print_report(args.out / f"{source.stem}.pdf", report)
        failed |= bool(report.faults)
    return int(failed)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
