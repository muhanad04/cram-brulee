#!/usr/bin/env python3
"""Point at sentences in the notes that are worth a second look.

    python lint.py notes.md
    python lint.py notes.md --first-mentions   list names, terms and abbreviations
                                               with the sentence that introduces them

These are hints for an editor and never a verdict: a long sentence can be right, and a
clean run says nothing about whether the explanation is good. Wording checks know
English only; length checks work in any language. Use --skip tone when the reader asked
for notes that tell them what to do.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATTERNS = {
    "vague": (
        r"\b(and so on|etc\.?|things like|some (?:scholars|people|experts|studies)|as mentioned|as we saw|see above|"
        r"in some ways|various (?:factors|reasons|ways)|plays an? (?:key|important|vital|crucial|major) role|"
        r"a number of|in terms of)\b"
    ),
    "tone": (
        r"\b(memori[sz]e|don't forget|do not forget|remember (?:that|to)|make sure|pay attention|you (?:must|need to|should) "
        r"(?:know|learn|remember|revise)|be careful|exam tip|pro tip)\b"
    ),
    "label": (
        r"\b(in simple (?:words|terms)|simply put|in a nutshell|key takeaways?|the bottom line|tl;?dr|fun fact|in essence|"
        r"in conclusion|to put it simply|let's (?:dive|break|explore|unpack)|dive into|think of it (?:as|like))\b"
    ),
    "advert": (
        r"\b(delve|tapestry|testament to|crucial|pivotal|game.?changer|unlock|unleash|master(?:ing)? the|ultimate|"
        r"everything you need|secret (?:to|of)|seamless(?:ly)?|landscape of|journey (?:into|through)|powerhouse)\b"
    ),
    "contrast": r"\b(?:not (?:just|only|merely|simply)|isn't (?:just|only|merely)|is not (?:just|only|merely))\b",
}
ADVICE = {
    "vague": "say the exact thing, or finish the list",
    "tone": "the notes give an order here; explain the idea instead",
    "label": "drop the label and just say it",
    "advert": "sounds like an advert",
    "contrast": "check that both halves say something",
}
COMMON = set("a an and but for how i if in it no not now of on or so that the then there this what when where which who why yes you".split())
LONG_SENTENCE, LONG_PARAGRAPH, LONG_ITEM, LONG_HEADING = 34, 85, 60, 10
SENTENCE_END = re.compile(r"(?<=[.!?؟。])[\"”’)»]*\s+")


def words(text: str) -> int:
    return len(re.findall(r"\w+(?:['’]\w+)?", text))


def blocks(text: str):
    """Yield (line number, kind, text) for headings, list items and paragraphs, without code, math or tables."""
    text = re.sub(r"\A---\n.*?\n---\n", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    for pattern in (r"```.*?```", r"\$\$.*?\$\$", r"<!--.*?-->", r"<(style|svg|table)\b.*?</\1>"):
        text = re.sub(pattern, lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    held, start, kind = [], 0, "paragraph"
    for number, line in enumerate([*text.splitlines(), ""], 1):
        bare = line.strip()
        item = re.match(r"(?:[-*+]|\d+[.)])\s+", bare)
        ends = not bare or bare[0] in "|#<{" or bare.startswith("![")
        if held and (ends or item):
            yield start, kind, clean(" ".join(held))
            held = []
        if bare.startswith("#"):
            yield number, "heading", clean(bare.lstrip("# "))
        elif not ends:
            if not held:
                start, kind = number, "item" if item else "paragraph"
            held.append(bare[item.end() :] if item else bare)


def clean(text: str) -> str:
    text = re.sub(r"\$[^$\n]+\$", "x", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"<[^>]+>|\{[.#][^}]*\}|[*_`]{1,3}", "", text).strip()


def lint(text: str, skip: set[str]) -> list[str]:
    found, dashes, contrasts = [], [], []
    for line, kind, content in blocks(text):
        if kind == "heading":
            if words(content) > LONG_HEADING or content.endswith("!"):
                found.append(f'{line}: heading: long or loud, a plain name is easier to find: "{content[:60]}"')
        else:
            limit = LONG_ITEM if kind == "item" else LONG_PARAGRAPH
            if words(content) > limit:
                found.append(f'{line}: {kind} of {words(content)} words: "{content[:50]}..."')
            for sentence in SENTENCE_END.split(content):
                if words(sentence) > LONG_SENTENCE:
                    found.append(f'{line}: sentence of {words(sentence)} words: "{sentence[:50]}..."')
        if "—" in content:
            dashes.append(line)
        for name, pattern in PATTERNS.items():
            for hit in re.finditer(pattern, content, re.I):
                if name == "contrast":
                    contrasts.append(line)
                elif name not in skip:
                    found.append(f'{line}: {name}: "{hit[0]}": {ADVICE[name]}')
    if len(dashes) > 2:
        found.append(f"{dashes[0]}: {len(dashes)} blocks use long dashes; commas and full stops read more naturally")
    if len(contrasts) > 2:
        found.append(f'{contrasts[0]}: "not only / not just" appears {len(contrasts)} times: {ADVICE["contrast"]}')
    return sorted(found, key=lambda hit: int(hit.split(":")[0]))


def first_mentions(text: str) -> list[str]:
    """Names, bold terms and abbreviations, each with the sentence it first appears in."""
    bold = {clean(term).rstrip(".:,") for term in re.findall(r"\*\*(.+?)\*\*", text)}
    seen, out = set(), []
    name = r"(?<![.!?:] )(?<!^)\b[A-Z][\w'’-]+(?: (?:of|the|de|al|and|von) [A-Z][\w'’-]+| [A-Z][\w'’-]+)*|\b[A-Z]{2,}s?\b"
    for line, kind, content in blocks(text):
        if kind == "heading":
            continue
        for sentence in SENTENCE_END.split(content):
            terms = [term for term in bold if term and term in sentence]
            names = [re.sub(r"['’]s$", "", term) for term in re.findall(name, sentence)]
            for term in [*terms, *(term for term in names if term.lower() not in COMMON)]:
                if term.lower() not in seen:
                    seen.add(term.lower())
                    out.append(f"{line}: {term}\n      {sentence[:170]}")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("notes", nargs="+", type=Path)
    parser.add_argument("--skip", action="append", default=[], choices=sorted(PATTERNS))
    parser.add_argument("--first-mentions", action="store_true")
    args = parser.parse_args()
    for path in args.notes:
        text = path.read_text(encoding="utf-8")
        hits = first_mentions(text) if args.first_mentions else lint(text, set(args.skip))
        print(f"{path}: {len(hits) or 'nothing'} to look at")
        print("\n".join(f"  {hit}" for hit in hits))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
