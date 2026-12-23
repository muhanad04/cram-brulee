# Writing the source and making the PDF

Contents: [Render](#render) · [Front matter](#front-matter) · [Building blocks](#building-blocks) · [Reading the report](#reading-the-report) · [Page budget](#page-budget) · [Fonts and right-to-left](#fonts-and-right-to-left-text) · [Other formats](#other-formats)

## Render

Install once with `python -m pip install -r scripts/requirements.txt`. Then, from the skill folder or with full paths:

```bash
python scripts/render.py notes/01-topic.md -o out/
```

This writes `out/01-topic.pdf`, a PNG of every page in `out/01-topic-pages/`, and `all.png`, which shows all the pages together. **Open the pictures.** The script finds split tables, stranded headings, content that runs off the paper and pages left a third empty. It cannot see an ugly page, a label on top of a line or a drawing that explains nothing.

WeasyPrint makes the PDF and needs Pango (macOS: `brew install pango`). If it cannot start, which is usual on Windows, the script uses Playwright with Chromium, Chrome or Edge: `python -m pip install playwright`, then `playwright install chromium` unless Chrome or Edge is there. Force one with `--engine`. Page breaks differ a little between the two, so use one of them for a whole course.

## Front matter

```yaml
---
title: Hypothesis tests
subtitle: Deciding whether a difference is real
lang: en            # ar, fa, he and ur turn the page right-to-left
page: A4            # A4, A5, Letter, phone, or any CSS size
accent: "#1f6f5c"   # the one colour for headings and bullets
font: Calibri, Carlito, sans-serif
size: 11.5pt
max_pages: 6        # the budget from the brief, checked on every run
css: ../course.css  # shared by all files of the course
---
```

The title becomes the heading of the first page, so start the text with `##`.

## Building blocks

Ordinary Markdown, plus:

- `![what it shows](fig.svg "The caption, saying what to notice")` on its own line becomes a figure. Add `{width=70%}` straight after it to make it smaller.
- `$...$` for a formula in a line and `$$...$$` for one on its own. Write a price as `\$5`.
- `{.new-page}` on the line above a heading starts a new page. Use it only for the answers at the end, because forced breaks are the main cause of empty space.
- `<div class="keep">…</div>` holds things together, such as a formula and the line that explains it. Leave blank lines inside so that Markdown still works.
- `<div class="two">…</div>` sets two columns: a short word list, two pieces of code, or code beside its drawing. It saves more space than any other change, because short lines of code leave half the page white.
- `>` for a passage the reader works on, such as lines of a poem or the text of a law.

Tables, figures, code and list items are never cut by a page break. A paragraph may be, but at least two lines stay together on each side. Keep decoration away: no banners, no coloured box around every paragraph, no icons beside headings, no header or footer beyond the page number. Bold is for terms when they are introduced and not for whole sentences.

## Reading the report

| Line | What to do |
|---|---|
| `is split` | The block is longer than a page. Divide it by meaning into two tables with their own headings |
| `is alone at the foot of the page` | A heading, or a line ending in a colon, was parted from what it introduces. Usually a tall figure or table follows. Put a paragraph between them or make the figure smaller |
| `runs off the paper`, `wider than the paper` | Shorten the cells, drop a column, or turn rows into columns |
| `is missing from the pages` | A block was cut away, usually by a grid or a fixed height in your own CSS. Use the building blocks above |
| `the bottom N% is empty` | A tall block moved to the next page. Move a paragraph up from below it, reduce the figure, or change the order. Do not fill the space with new text |
| `the last page holds only a few lines` | Cut a repetition somewhere, or reduce one figure |
| `over the budget` | Go back to the cutting order in [writing.md](writing.md). Never shrink the type or the margins to win a page |

Change the text or the picture, and render again. Fix the pages from the front, because each repair moves everything after it.

## Page budget

A page of explained notes with a drawing holds about 300 to 400 words. Pages with only answers do not count, unless the student named a hard limit ("5 pages max"), which covers everything. If a topic needs one more page to stay clear and there is no hard limit, take it and tell the student. If it needs three more, the budget or the plan is wrong, so say so and ask.

## Fonts and right-to-left text

Use one readable family. Look at the first page image for missing letters (small empty boxes) or letters that do not join. If the system has no good font for the script, download an openly licensed one, such as a Noto family, and name it with `@font-face` in the course's CSS file, with the font's path written relative to that CSS file. For vowelled Arabic or Hebrew, use a font made for it and more line height.

With `lang: ar`, the page, tables and bullets follow the right-to-left direction. If the course writes ١٢٣, add `ol { list-style-type: arabic-indic; }` to its CSS so that lists match. Arabic and Hebrew inside SVG pictures are joined and ordered for you. Wrap a formula or a Latin term that jumps out of place in `<bdi>…</bdi>`.

## Other formats

Give the student what they will really use.

- **Word**: `pandoc notes.md -o notes.docx`, or the app's own document skill if it has one. Convert SVG pictures to PNG first and check the result page by page.
- **Phone**: `page: phone` makes narrow pages that need no zooming.
- **Flashcards**: a CSV with one question and one answer on each line, which Anki and Quizlet import. Take the cards from the finished notes.
- **Google Docs, Notion**: paste or import the Word version.
