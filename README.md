<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="docs/images/banner-phone.webp">
    <img src="docs/images/banner.webp" width="100%" alt="Cram Brûlée. Study notes that ask before they start. A smiling custard dish stands on a pile of lecture slides and throws pieces of its hard sugar top in the air.">
  </picture>
</p>

<p align="center">
  <b>A skill that teaches your AI agent to make study notes you understand on the first read.</b><br>
  Crack the hard top. Eat the soft part.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#what-it-asks">What it asks</a> ·
  <a href="#examples">Examples</a> ·
  <a href="#limits">Limits</a> ·
  <a href="https://github.com/muhanad04/cram-brulee/actions/workflows/tests.yml"><img src="https://github.com/muhanad04/cram-brulee/actions/workflows/tests.yml/badge.svg" alt="tests" align="top"></a>
</p>

## How it works

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="docs/images/steps-phone.webp">
    <img src="docs/images/steps.webp" width="100%" alt="Four drawings. One: hand over the hard stuff. Two: answer a few questions. Three: taste one spoonful. Four: eat the rest.">
  </picture>
</p>

1. **Hand over the hard stuff.** Slides, readings, old notes, a returned quiz. It reads all of it before it says anything.
2. **Answer a few questions.** Four at most, about things your files do not say, and each one changes the result.
3. **Taste one spoonful.** It finishes one file and stops, so you correct one file and not ten.
4. **Eat the rest.** Illustrated PDFs for the whole course, and practice papers if you want them.

It works for any subject and language, because the interview shapes the notes and there is no fixed template.

## What comes out

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="docs/images/pages-phone.webp">
    <img src="docs/images/pages.webp" width="100%" alt="Four finished pages taped to a table: statistics, the French Revolution, economics in Arabic, and a practice paper">
  </picture>
</p>

These are real pages from the [examples](#examples). Every course gets a look of its own.

## Why it exists

Ask for "study notes" and you usually get a list of keywords that you can only understand if you already know the topic, or long paragraphs with the same shape on every page. The practice exam that follows has the right answer in the longest option far too often.

This skill does a few things differently:

- **It reads first and asks second.** If your outline gives the exam format, you will not be asked about it.
- **It explains names and terms where they appear,** so you never have to stop and search.
- **It draws what is hard to picture,** in a style made for your course.
- **It looks at its own pages.** A script finds split tables, headings left alone at the bottom of a page, content that is cut off and pages with too much empty space.
- **It remembers what you said.** Your corrections go into a short `brief.md`, marked for this course or for every course.

## Install

<img src="docs/images/box.webp" align="right" width="170" alt="The dish waving from a delivery box with a label that says: eat before the exam">

Pick the way that fits you. The skill itself is plain text and works at once. The PDF tools are a second step, and the agent can take it for you.

### Claude Code, as a plugin

```bash
claude plugin marketplace add muhanad04/cram-brulee
claude plugin install cram-brulee@cram-brulee
```

### Claude Code, by copying the folder

```bash
git clone https://github.com/muhanad04/cram-brulee
mkdir -p ~/.claude/skills
cp -r cram-brulee/skills/cram-brulee ~/.claude/skills/
```

### The Claude app

1. Turn on code execution and file creation in **Settings > Capabilities**.
2. Zip the folder `skills/cram-brulee`, so that the zip holds one folder named `cram-brulee`.
3. Open **Plugins** in the sidebar, choose **Add** and then **Upload plugin**. In versions that show **Customize** instead, open **Skills**, press **+** and upload it there.

### Other agents

The skill follows the open [Agent Skills](https://agentskills.io) format. Copy `skills/cram-brulee` to the place where your agent looks for skills.

### The PDF tools

They need Python 3.10 or newer.

```bash
python -m pip install -r skills/cram-brulee/scripts/requirements.txt
```

[WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html) makes the PDFs and needs the Pango library:

- **Linux:** most systems have Pango already.
- **macOS:** run `brew install pango`.
- **Windows:** run `python -m pip install playwright`, and the script uses your installed Chrome instead. Pages can break in slightly different places than in the examples.

These three ways are [tested on every change](https://github.com/muhanad04/cram-brulee/actions/workflows/tests.yml).

## Use

Put your course files in a folder, or attach them, and say what you need:

> Here are my slides and the outline for the biology final on Thursday. Make me notes.

> These notes are too long. Can you make them shorter without losing anything?

> Make two practice papers like the one my teacher gave us.

> The exam is tomorrow. Two pages, no questions, just make it.

## What it asks

<img src="docs/images/ask.webp" align="right" width="170" alt="The dish taking notes on a waiter's pad with a spoon that is also a pencil">

At most four questions at first, chosen from the list below and written with your own material in them. Each comes with choices, and "you choose" is always an answer.

| It wants to know | What your answer changes |
|---|---|
| Where are you starting from? | How much is explained from zero |
| How does this instructor ask and mark? | What gets the most room, and how practice questions sound |
| How much would you really read before the exam? | The number of pages |
| What about the parts that probably won't be asked? | What is covered, and how deeply |
| What should stay from your old notes, and what annoys you in them? | What is kept and what is fixed |
| Which of these two paragraphs would you rather read twenty pages of? | The style of writing |
| What should it look like? | The drawings and the colour |
| Do you want to practise as well? | Questions in the notes, or full papers |

Further questions appear only when something in your course calls for them. Essays, formulas, open-book exams, code on paper, oral exams, a second language and sources that disagree each have their own.

## Examples

All the course material in these examples was invented for this repository.

| Example | What it shows |
|---|---|
| [Statistics](examples/statistics) | A missed fortnight, a returned quiz, formulas and charts. [Interview](examples/statistics/interview.md) · [Notes](examples/statistics/out/hypothesis-tests.pdf) · [Practice paper](examples/statistics/out/practice-paper.pdf) |
| [The French Revolution](examples/history) | Bad notes turned into one chain of reasons for an essay, with questions to plan. [Interview](examples/history/interview.md) · [Notes](examples/history/out/french-revolution.pdf) |
| [Recursion](examples/programming) | Notes for a programming exam on paper, made by an agent that had never seen the skill. It noticed a wrong number in the slides. [Interview](examples/programming/interview.md) · [Notes](examples/programming/out/week6-recursion.pdf) |
| [Supply and demand, in Arabic](examples/arabic-economics) | A student who wanted no questions, and a page that reads from right to left. [Brief](examples/arabic-economics/brief.md) · [Notes](examples/arabic-economics/out/العرض-والطلب.pdf) |

## Practice papers you cannot guess

<img src="docs/images/exam.webp" align="right" width="210" alt="The dish pointing at option C on an exam while the longest option, B, is crossed out">

The papers that AI writes often give themselves away, because the right answer is the longest one. So a script takes each paper as a student who knows nothing: it always picks the longest option, then the shortest, then looks for a favourite letter. This is what it prints when a paper fails:

```text
GUESSABLE picking the longest option scores 4.8/12 (luck is 3.0);
          it works in question 1, 2, 5, 8, 10, 11
```

The skill then rewrites those options and runs it again.

<br clear="right">

## Use the scripts alone

```bash
cd skills/cram-brulee/scripts
python render.py notes.md -o out/   # Markdown to PDF, page pictures and a layout report
python exam.py paper.yaml -o out/   # a practice paper with its key, tested for guessing
python lint.py notes.md             # sentences that deserve a second look
```

## What is inside

```text
skills/cram-brulee/
  SKILL.md              the steps, and what holds in every course
  references/
    interview.md        which questions to ask, when to skip them, and the brief
    writing.md          how to explain, and how it should sound
    subjects.md         how to teach a proof, a poem, a process, a law case and more
    visuals.md          which drawings help, and how to make them
    layout.md           the Markdown format and the layout report
    mock-exams.md       practice papers and the guessing test
    review.md           reviewing, trimming and handling feedback
  scripts/              render.py, exam.py, lint.py
  assets/               the two stylesheets
examples/               four small courses with sources, briefs, notes and PDFs
docs/                   the art on this page, and the code that draws it
tests/                  tests for the scripts
```

## Limits

- AI makes mistakes. The skill checks facts against your files, but read the notes with the course beside you.
- The scripts judge the layout, never the teaching. The agent has to look at the pages, and so do you.
- Practice papers are guesses about an exam and say so in the footer.
- Keep to your school's rules on AI, and do not publish notes that copy a teacher's slides or a textbook.

## Contributing

Ideas that come from a real course are the most useful, such as a question the interview should have asked, or a page that came out badly. Please leave out course files that are not yours to share.

```bash
python -m pip install -r skills/cram-brulee/scripts/requirements.txt pytest
python -m pytest
```

The drawings in the examples come from `examples/*/notes/figures.py` (the statistics charts also need matplotlib and scipy). The art on this page is drawn by code too, in [`docs/art`](docs/art).

## License

[MIT](LICENSE). The Arabic example includes Noto Sans Arabic, under the [SIL Open Font License](examples/arabic-economics/fonts/OFL.txt). The art uses Caprasimo and Patrick Hand under the same license.

<p align="center"><img src="docs/images/logo.png" width="110" alt="Cram Brûlée logo"></p>
