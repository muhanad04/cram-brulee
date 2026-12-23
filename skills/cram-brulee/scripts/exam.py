#!/usr/bin/env python3
"""Build a practice paper from one YAML file and test whether it can be guessed.

    python exam.py paper.yaml -o out/          check, then build the paper and its key
    python exam.py paper.yaml --check-only     only check

Questions and answers live together in the YAML, and the key is printed after the
paper (or in a second PDF with `key: separate`), so an answer never sits beside its
question and the key cannot drift away from the paper. See references/mock-exams.md
for the format.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from collections import Counter
from pathlib import Path

import yaml
from render import markdown, page_html, pick_engine, print_report, produce, read_css

LETTERS = "ABCDEFGH"  # how answers are written in the YAML
LABELS = {"letters": LETTERS, "true": "True", "false": "False", "footer": "Practice paper"}  # what is printed
TYPES = {"mcq", "truefalse", "gap", "open"}
ABSOLUTE = re.compile(r"\b(always|never|only|all|none|every|completely|must)\b", re.I)
MD = markdown()


def inline(text) -> str:
    return MD.renderInline(str(text).strip()).replace("____", '<span class="blank"></span>')


def visible(option) -> int:
    """Length as the reader sees it, without Markdown and LaTeX commands."""
    return len(re.sub(r"\\[A-Za-z]+|[\\${}*_^]", "", str(option)))


def block(text) -> str:
    return MD.render(str(text).strip()) if text else ""


# ---------------------------------------------------------------- checking


def problems(paper: dict) -> list[str]:
    """Mistakes that would make the paper wrong or impossible to build."""
    found = []
    for section in paper.get("sections", []):
        kind = section.get("type")
        if kind not in TYPES:
            found.append(f'section "{section.get("title")}": type must be one of {", ".join(sorted(TYPES))}')
            continue
        for number, item in enumerate(section["questions"], 1):
            where = f'{section["title"]} {number}'
            if item.get("answer") is None:
                found.append(f"{where}: no answer")
            if kind in {"mcq", "truefalse"} and not item.get("why"):
                found.append(f"{where}: no explanation (why)")
            if kind == "truefalse" and not isinstance(item.get("answer"), bool):
                found.append(f"{where}: answer must be true or false")
            if kind == "gap" and "____" not in str(item.get("q")):
                found.append(f"{where}: the question has no ____ to fill")
            if kind == "mcq":
                options = [str(option).strip().lower() for option in item.get("options", [])]
                if len(set(options)) < len(options):
                    found.append(f"{where}: two options are the same")
                if str(item.get("answer")) not in list(LETTERS[: len(options)]):
                    found.append(f"{where}: answer must be a letter from A to {LETTERS[len(options) - 1]}")
    return found if paper.get("sections") else ["the paper has no sections"]


def guess_report(paper: dict) -> list[str]:
    """What a student who knows nothing could score, compared with blind luck."""
    questions = [q for s in paper["sections"] if s["type"] == "mcq" for q in s["questions"]]
    notes = []
    if questions:
        total = len(questions)
        luck = sum(1 / len(q["options"]) for q in questions)
        spread = sum((1 / len(q["options"])) * (1 - 1 / len(q["options"])) for q in questions) ** 0.5

        def hits(best) -> list[int]:
            sizes = [[visible(option) for option in q["options"]] for q in questions]
            return [n for n, (q, z) in enumerate(zip(questions, sizes), 1) if z[LETTERS.index(q["answer"])] == best(z)]

        def score(best) -> float:
            points = 0.0
            for q in questions:
                sizes = [visible(option) for option in q["options"]]
                picks = [i for i, size in enumerate(sizes) if size == best(sizes)]
                points += (LETTERS.index(q["answer"]) in picks) / len(picks)
            return points

        for name, best in (("longest", max), ("shortest", min)):
            points = score(best)
            verdict = "GUESSABLE" if points > luck + max(1.0, spread) else "ok"
            line = f"{verdict:9} picking the {name} option scores {points:.1f}/{total} (luck is {luck:.1f})"
            if verdict == "GUESSABLE":
                line += "; it works in question " + ", ".join(map(str, hits(best)))
            notes.append(line)
        letters = Counter(q["answer"] for q in questions)
        used = LETTERS[: max(len(q["options"]) for q in questions)]
        verdict = "GUESSABLE" if max(letters.values()) > luck + max(1.0, spread) else "ok"
        notes.append(f"{verdict:9} right letters: " + "  ".join(f"{letter} {letters[letter]}" for letter in used))
        order = "".join(q["answer"] for q in questions)
        if run := re.search(r"(.)\1{3,}", order):
            notes.append(f"GUESSABLE {len(run[0])} answers in a row are {run[1]}")
        wrong = right = 0
        for q in questions:
            for letter, option in zip(LETTERS, q["options"]):
                if ABSOLUTE.search(str(option)):
                    right += letter == q["answer"]
                    wrong += letter != q["answer"]
        if wrong >= 4 and right == 0:
            notes.append(f"GUESSABLE words like always, never and only appear in {wrong} options and all are wrong")
    truths = [q["answer"] for s in paper["sections"] if s["type"] == "truefalse" for q in s["questions"]]
    if truths:
        share = sum(truths) / len(truths)
        verdict = "GUESSABLE" if len(truths) >= 5 and not 0.3 <= share <= 0.7 else "ok"
        notes.append(f"{verdict:9} true or false: {sum(truths)} true, {len(truths) - sum(truths)} false")
    return notes


# ---------------------------------------------------------------- building


def stop(text) -> str:
    """End a phrase with a full stop unless it already ends like a sentence."""
    return f"{text}" if str(text).endswith((".", "!", "?")) else f"{text}."


def marks(item: dict, section: dict) -> str:
    value = item.get("marks", section.get("marks_each"))
    return f' <span class="marks">[{value}]</span>' if value and "marks" in item else ""


def printed(paper: dict) -> dict:
    """The printed words, with the paper's own `labels` over the English ones."""
    own = {str(name).lower(): value for name, value in (paper.get("labels") or {}).items()}  # YAML reads true as a bool
    return {**LABELS, **own}


def figure(item: dict) -> str:
    if not item.get("figure"):
        return ""
    caption = f"<figcaption>{inline(item['caption'])}</figcaption>" if item.get("caption") else ""
    alt = html.escape(str(item.get("alt", item.get("caption", ""))), quote=True)
    return f'<figure><img src="{html.escape(str(item["figure"]), quote=True)}" alt="{alt}">{caption}</figure>'


def question(number: int, item: dict, section: dict, labels: dict) -> str:
    kind = section["type"]
    out = [f'<div class="question"><span class="n">{number}.</span><p>{inline(item["q"])}{marks(item, section)}</p>']
    out.append(figure(item))
    if kind == "mcq":
        options = [str(option) for option in item["options"]]
        short = " short" if max(map(visible, options)) <= 34 else ""
        rows = "".join(f"<div>{letter}.&ensp;{inline(option)}</div>" for letter, option in zip(labels["letters"], options))
        out.append(f'<div class="options{short}">{rows}</div>')
    elif kind == "truefalse":
        out[0] = out[0].replace("<p>", '<p><span class="tf"></span> ', 1)
    elif kind == "open":
        out.append('<div class="line"></div>' * int(item.get("lines", 4)))
    return "".join(out) + "</div>"


def answer(number: int, item: dict, section: dict, labels: dict) -> str:
    kind, value = section["type"], item["answer"]
    if kind == "truefalse":
        value = labels["true"] if value else labels["false"]
    if kind == "mcq":
        place = LETTERS.index(value)
        value = f"{labels['letters'][place]}. {inline(item['options'][place])}"
    text = block(value) if kind == "open" else f"<p><strong>{stop(value if kind != 'gap' else inline(value))}</strong> "
    text += inline(item["why"]) + "</p>" if item.get("why") and kind != "open" else ("" if kind == "open" else "</p>")
    for name in ("trap", "marking"):
        if item.get(name):
            text += f'<p class="note">{inline(item[name])}</p>'
    return f'<div class="question"><span class="n">{number}.</span>{text}</div>'


def letter_grid(section: dict, labels: dict) -> str:
    letters = [labels["letters"][LETTERS.index(q["answer"])] for q in section["questions"]]
    cells = [f"<td>{n}. <b>{letter}</b></td>" for n, letter in enumerate(letters, 1)]
    rows = [cells[start : start + 10] for start in range(0, len(cells), 10)]
    if len(rows) > 1:
        rows[-1] += ["<td></td>"] * (10 - len(rows[-1]))
    return '<table class="grid">' + "".join(f"<tr>{''.join(row)}</tr>" for row in rows) + "</table>"


def build(paper: dict) -> tuple[str, str]:
    """Return the HTML of the paper and of its key."""
    labels = printed(paper)
    head = "".join(f"<p>{inline(line)}</p>" for line in paper.get("header", []))
    details = " &nbsp;·&nbsp; ".join(inline(paper[k]) for k in ("course", "time", "total") if paper.get(k))
    fields = paper.get("fields", ["Name", "ID"])
    boxes = "<table><tr>" + "".join(f"<td>{inline(name)}:</td>" for name in fields) + "</tr></table>" if fields else ""
    body = [f'<div class="head">{head}<h1>{inline(paper["title"])}</h1><p>{details}</p></div>{boxes}']
    key = [f"<h1>{inline(paper.get('key_title', 'Answers'))}</h1>"]
    for section in paper["sections"]:
        body.append(f"<h2>{inline(section['title'])}</h2>")
        if section.get("instructions"):
            body.append(f'<p class="how">{inline(section["instructions"])}</p>')
        if section.get("passage"):
            body.append(f'<div class="passage">{block(section["passage"])}</div>')
        body.append(figure(section))
        key.append(f"<h2>{inline(section['title'])}</h2>")
        if section["type"] == "mcq":
            key.append(letter_grid(section, labels))
        for number, item in enumerate(section["questions"], 1):
            body.append(question(number, item, section, labels))
            key.append(answer(number, item, section, labels))
    return "".join(body), "".join(key)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paper", type=Path)
    parser.add_argument("-o", "--out", type=Path, default=Path("out"))
    parser.add_argument("--engine", choices=["auto", "weasyprint", "chromium"], default="auto")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    try:
        paper = yaml.safe_load(args.paper.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        sys.exit(f"{args.paper} is not valid YAML. Put quotes around text that holds a colon.\n{error}")
    if faults := problems(paper):
        print("\n".join(f"  FAULT    {fault}" for fault in faults))
        return 1
    notes = guess_report(paper)
    print("\n".join(f"  {note}" for note in notes))
    failed = any(note.startswith("GUESSABLE") for note in notes)
    if args.check_only:
        return int(failed)
    engine, stem, base = pick_engine(args.engine), args.paper.stem, args.paper.parent
    body, key = build(paper)
    meta = {"name": paper["title"], **{k: paper[k] for k in ("lang", "dir", "page") if k in paper}}
    if paper.get("key") == "separate":
        documents = {stem: body, f"{stem} - answers": key}
    else:
        documents = {stem: f'{body}<div class="key">{key}</div>'}
    footer = str(printed(paper)["footer"]).replace("\\", "").replace('"', "'")
    css = f'@page {{ @bottom-left {{ content: "{footer}" }} }}'
    css += read_css(base / paper["css"]) if paper.get("css") else ""
    for name, content in documents.items():
        report = produce(page_html(content, meta, css, stylesheet="exam.css"), base, args.out, name, engine)
        print_report(args.out / f"{name}.pdf", report)
        failed |= bool(report.faults)
    return int(failed)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
