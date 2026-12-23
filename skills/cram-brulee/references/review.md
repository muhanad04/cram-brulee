# Reviewing, trimming and feedback

## Review

Run the passes one at a time, because each asks you to read as a different person. If you can hand a pass to a fresh reader (a separate agent that sees only the finished PDF and what it needs to judge it), do that for the first two, since whoever wrote a page can no longer see what is missing from it.

**1. The student who missed the lecture.** Read the finished PDF from the first page, not the source. Stop wherever you would ask "who?", "what is that?", "why?" or "so what?". Mark every sentence that must be read twice, every paragraph with more than one idea, and every page you would skip. Use `lint.py` for hints and `lint.py --first-mentions` to check that each name and term is explained where it first appears.

**2. The fact checker.** Compare every name, date, number, formula, definition and quotation with its source, letter by letter for quotations. Run every calculation and every piece of code. Check that the drawings are right too, because arrows and labels are claims. For anything added from outside, note the source in a list for the student, separate from the notes.

**3. The examiner.** Go through the coverage list. Is every topic there? Does the space it gets match how likely it is to be asked? Could a student answer each past question and each question in the slides from these notes alone?

**4. The printer.** Look at every page picture at full size, then at `all.png` for the rhythm of the whole. Look for overlapping labels, text on lines, small type, a picture far from its text, half-empty pages, and two pages in a row with nothing but text.

Fix what a pass found before you start the next. A fix in the text can break a page, so render last.

## Score

Give each a mark from 1 to 10, as somebody who is looking for faults. A 10 means that you looked for a fault and found none. A 7 means that a student would notice something.

| | 10 looks like |
|---|---|
| Understood on the first read | No sentence needs outside help or a second reading |
| Useful in this exam | Every known question type can be answered from the notes, and likely topics have the most room |
| Complete | Everything on the coverage list is there |
| Correct | Every fact matches its source, and disagreements are shown |
| Pleasant to read | Natural sentences, no packed paragraphs, and something concrete on every page |
| Light | Nothing repeated, inside the budget, and no sentence that could go unnoticed |
| Drawings | Each one teaches something, is clear in two seconds, and belongs only to this course |
| Pages | Nothing split, crowded or stranded, and the space is even |
| Fits the brief | Does what the student chose, including every rule from feedback |

Fix the lowest and score again. Stop when all are an honest 10, or when a full round finds nothing you can improve. An honest 8 is a good result to report and an invented 10 is not. Then hand over, and tell the student which ones stayed below 10 and why. Raising a score without changing the notes helps nobody.

## Trimming notes

1. **Look first and change nothing.** Say whether it can be done, which cuts you would make and how many pages each file would lose, as a list: "Topic 3: 12 to 8 pages, because the main study is explained twice." Wait for their yes.
2. **Save the long version** in a dated folder. Tell the student, because it makes them less nervous about cutting.
3. **Cut** in the order given in [writing.md](writing.md#cutting-without-losing-anything). Turn packed paragraphs into points on the way. This can add lines, so do not promise an exact number.
4. **Compare old and new.** Write down every term, study, rule, example and quotation in the old version, and find each in the new one. Put back whatever is missing, unless they agreed to lose it.
5. Report the pages before and after, anything you put back, and any file that stayed over its target because it would have become unclear.

## Feedback

- Answer the remark, then look for the same fault everywhere. "What do you mean by *a good sample*?" is about one line, but the lesson is that the notes use words without saying what they mean, and there are probably ten more.
- Say what you understood, in one line, before a large change.
- Write the rule into `brief.md`, marked "this course" or "every course". Newer words replace older ones. If a remark seems to contradict an earlier choice, follow the newer one and say so.
- Keep what they praised. "Everything else is good" means that the rest stays as it is.
- When they say that a file is finished, it is finished. Do not improve it later without being asked.
- Keep the file names, so that a new version replaces the old one, and keep the old one in the dated folder.
