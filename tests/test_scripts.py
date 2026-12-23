"""Tests for the three scripts. Run: python -m pytest"""
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "cram-brulee" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import exam  # noqa: E402
import lint  # noqa: E402
import render  # noqa: E402

LOREM = "A sentence that takes up some room on the page and says nothing at all. " * 6


@pytest.fixture(scope="session")
def engine():
    return render.pick_engine("auto")


def layout(engine, folder: Path, text: str):
    source = folder / "notes.md"
    source.write_text(text, encoding="utf-8")
    meta, body = render.read_source(source)
    return render.produce(
        render.page_html(body, meta), folder, folder / "out", "notes", engine, max_pages=meta.get("max_pages")
    )


# ------------------------------------------------------------- the layout check


def test_plain_notes_are_clean(engine, tmp_path):
    report = layout(engine, tmp_path, "---\ntitle: Tides\n---\n\n## Why the sea rises\n\nThe moon pulls the water.\n")
    assert (report.pages, report.faults, report.warnings) == (1, [], [])


def test_split_table_is_found(engine, tmp_path):
    rows = "\n".join(f"| row {n} | value |" for n in range(90))
    report = layout(engine, tmp_path, f"## Data\n\n| a | b |\n|---|---|\n{rows}\n")
    assert any("table" in fault and "split" in fault for fault in report.faults)


def test_wide_table_is_found(engine, tmp_path):
    cells = "|".join(["unbreakable_long_word_in_a_cell"] * 9)
    report = layout(engine, tmp_path, f"|{cells}|\n|{'---|' * 9}\n|{cells}|\n")
    # WeasyPrint lets the table run off the paper, and Chrome shrinks every page until it fits
    assert any("runs off the paper" in fault or "wider than the paper" in fault for fault in report.faults)


def test_block_cut_away_by_css_is_found(engine, tmp_path):
    hidden = '<div style="height:0;overflow:hidden"><h2>Lost heading</h2><p>Lost text.</p></div>'
    report = layout(engine, tmp_path, f"## Kept\n\nText.\n\n{hidden}\n")
    assert any("Lost heading" in fault and "missing" in fault for fault in report.faults)


def test_empty_page_is_a_warning_unless_it_was_asked_for(engine, tmp_path):
    tall = '<figure style="height:200mm">x</figure>'
    pushed = layout(engine, tmp_path, f"{LOREM}\n\n{LOREM}\n\n{tall}\n")
    assert any("page 1: the bottom" in warning for warning in pushed.warnings)
    text = f"{LOREM}\n\n" * 6
    asked = layout(engine, tmp_path, f"{text}{{.new-page}}\n## Answers\n\nYes.\n")
    assert asked.pages == 2 and not asked.warnings
    wasted = layout(engine, tmp_path, f"{LOREM}\n\n{{.new-page}}\n## Answers\n\nYes.\n")
    assert any("page 1: the bottom" in warning for warning in wasted.warnings)


def test_page_budget(engine, tmp_path):
    report = layout(engine, tmp_path, "---\nmax_pages: 1\n---\n" + f"{LOREM}\n\n" * 20)
    assert any("over the budget of 1" in warning for warning in report.warnings)


# ------------------------------------------------------------- the source format


def test_figure_width_and_caption(tmp_path):
    source = tmp_path / "a.md"
    source.write_text('![a cell](cell.svg "One cell."){width=60%}\n', encoding="utf-8")
    html = render.page_html(*reversed(render.read_source(source)))
    assert "<figcaption>One cell.</figcaption>" in html and "width:60%" in html


def test_lists_can_go_on_after_a_paragraph():
    html = render.page_html(render.markdown().render("1. one\n2. two\n\nA pause.\n\n3. three\n"), {})
    assert "counter-reset:list-item 2" in html


def test_prices_are_not_formulas():
    html = render.markdown().render(r"It costs \$5 and then \$6, and $x = 2$.")
    assert "$5" in html and html.count("<img") == 1


def test_arabic_turns_the_page():
    assert 'dir="rtl"' in render.page_html("<p>نص</p>", {"lang": "ar"})


# ------------------------------------------------------------- practice papers


def paper(answers: str, options=("one", "two", "six", "ten"), **more) -> dict:
    questions = [{"q": f"Question {n}?", "options": list(options), "answer": a, "why": "Because."} for n, a in enumerate(answers)]
    return {"title": "Paper", "sections": [{"title": "Part A", "type": "mcq", "questions": questions}], **more}


def guessable(content: dict) -> str:
    return "\n".join(line for line in exam.guess_report(content) if line.startswith("GUESSABLE"))


def test_balanced_paper_passes():
    assert guessable(paper("ACBDCADB")) == ""


def test_longest_option_is_caught():
    options = ("short", "this one is far longer and more careful", "brief", "small")
    assert "longest" in guessable(paper("BBABCBDB", options))


def test_favourite_letter_and_runs_are_caught():
    found = guessable(paper("CCCCCCAB"))
    assert "right letters" in found and "in a row" in found


def test_mistakes_are_reported():
    broken = paper("AE")
    broken["sections"][0]["questions"][0]["options"][1] = "one"
    faults = "\n".join(exam.problems(broken))
    assert "two options are the same" in faults and "letter from A to D" in faults


def test_answers_come_after_the_questions():
    body, key = exam.build(paper("AB"))
    assert "Because." not in body and "Because." in key


def test_labels_translate_the_paper():
    content = yaml.safe_load("labels: {letters: أبجد, true: صح, false: خطأ}")
    content |= paper("B")
    content["sections"].append({"title": "ب", "type": "truefalse", "questions": [{"q": "؟", "answer": True, "why": "-"}]})
    body, key = exam.build(content)
    assert "ب.&ensp;two" in body and "ب. two" in key and "صح" in key and "True" not in key


# ------------------------------------------------------------- the prose hints


def test_lint_points_at_the_line():
    hits = lint.lint("## Ok\n\nMemorise this, etc.\n", set())
    assert [hit.split(":")[0] for hit in hits] == ["3", "3"]
    assert not lint.lint("Memorise this.\n", {"tone"})


def test_first_mentions():
    found = "\n".join(lint.first_mentions("The **nephron** cleans the blood. It was drawn by Marcello Malpighi.\n"))
    assert "nephron" in found and "Marcello Malpighi" in found


# ------------------------------------------------------------- the examples


NOTES = sorted(path for path in ROOT.glob("examples/*/notes/*.md"))


@pytest.mark.parametrize("notes", NOTES, ids=lambda path: path.parent.parent.name)
def test_examples_have_no_layout_faults(notes, tmp_path):
    run = subprocess.run(
        [sys.executable, SCRIPTS / "render.py", notes, "-o", tmp_path], capture_output=True, text=True, encoding="utf-8"
    )
    assert run.returncode == 0, run.stdout + run.stderr


def test_example_paper_cannot_be_guessed():
    source = ROOT / "examples" / "statistics" / "practice" / "practice-paper.yaml"
    content = yaml.safe_load(source.read_text(encoding="utf-8"))
    assert exam.problems(content) == [] and guessable(content) == ""
