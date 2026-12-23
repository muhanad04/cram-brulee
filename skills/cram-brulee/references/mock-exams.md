# Practice papers

A practice paper helps only if it feels like the real one and cannot be passed by reading the shape of the options. Generated papers often fail the second test: the right answer is the longest, the most careful, or the letter B.

Contents: [Learn how this instructor asks](#learn-how-this-instructor-asks) · [Writing questions](#writing-the-questions) · [The key](#the-key) · [The file format](#the-file-format) · [The guessing test](#the-guessing-test) · [Honesty](#honesty)

## Learn how this instructor asks

Use the strongest evidence you have: a marked test, then a past or sample paper, then questions inside the slides and handouts, then the outline, then the student's memory. Look for:

- the question types, their number and marks, and the order of sections
- the words used ("which is NOT", "best describes", "justify")
- recall or application, and how much of each
- where the traps are: small details from handouts, two theories in one question, an example that nearly fits
- pictures, charts, maps, or passages nobody has seen
- which topics come back, and which were stressed in class

When something is unknown, choose a reasonable format and tell the student that you chose it.

Make a plan before you write: a table of topics against question types, with marks. Every topic appears at least once across the set of papers, and the likely ones most often. If you make several papers, let them get harder, and do not test the same fact in the same way twice.

## Writing the questions

- **Test understanding with a situation the notes did not use.** If the notes explain a term with a café, the question uses a bus station.
- **Every wrong option is a mistake a real student makes:** the neighbouring term, the right idea for another case, the result of a common slip in the calculation. Delete an option that nobody would choose.
- **Make the options look alike.** Same length, same grammar, same level of detail. When the right answer needs a condition, give the wrong ones conditions too.
- **Write the wrong options first,** then the right one, and trim it to match.
- Put numbers in order of size, and then see where the right one fell. Spread the letters evenly.
- Use "always" and "never" in right answers as well, or leave them out.
- Avoid "all of the above", and avoid a double negative.
- True or false: the false ones are wrong in one place that matters, not through a trick of wording. Mix the two about evenly.
- Gaps: one word or number fits, and the sentence shows which kind.
- Open questions: say what to do and how much is expected ("Explain, with one example of your own"). Give a mark for each thing asked.
- Data and case questions: hide what the student needs in the introduction or the chart, start with an easy reading task, and end with "why", answered from the course.
- Hard means closer options and new situations. It does not mean confusing English, unless the instructor writes that way and the student wants to be ready for it.

Solve the paper yourself without looking at the key. Where you hesitate between two options, the question is unfair, so repair it. Check every calculation by running it.

## The key

Put it after the last page of the paper or in a second file, and never beside a question. For each question say why the right answer is right, and why the tempting one is wrong. Refer to an option by its content and not its letter, so that the options can be reordered later. For open questions give a model answer of the length a student could write in the time, and say where the marks are.

## The file format

Write one YAML file for each paper. Then `python scripts/exam.py paper.yaml -o out/` checks it, builds it and reports on the layout. Text fields take Markdown and `$...$`. Put quotes around any text that contains a colon.

```yaml
title: Practice Final Examination
header: ["Department of Geography"]   # lines above the title
course: "GEOG 101: Weather and Climate"
time: 90 minutes
total: 40 marks
fields: [Name, ID]
key: end                 # or: separate
sections:
  - title: "Section A: Multiple choice (20 marks)"
    instructions: Circle the best answer. Each question carries one mark.
    type: mcq
    questions:
      - q: "On a clear night the ground cools faster than on a cloudy one. Why?"
        options:
          - Clouds send some of the lost heat back
          - Clear air holds less oxygen near the ground
          - Clouds stop the wind from taking the heat
          - Clear nights are longer than cloudy ones
        answer: A
        why: Clouds absorb heat that leaves the ground and send part of it back down.
        trap: Wind does move heat, but clouds do not stop the wind.
  - title: "Section B: True or false (5 marks)"
    type: truefalse
    questions:
      - {q: Warm air can hold more water vapour than cold air., answer: true, why: "..."}
  - title: "Section C: Fill in the gap (5 marks)"
    type: gap
    questions:
      - {q: Lines that join places of equal pressure are called ____., answer: isobars}
  - title: "Section D: Case study (10 marks)"
    type: open
    passage: |
      A town in a valley reports fog on most winter mornings...
    figure: figures/valley.svg
    caption: Temperature by height on 12 January
    questions:
      - q: At what height was it warmest?
        marks: 1
        lines: 1
        answer: At about 300 metres.
      - q: Explain why the fog stays in the valley until noon.
        marks: 4
        lines: 6
        answer: |
          Cold air is heavier than warm air, so at night it sinks into the valley...
        marking: "1 mark for the cold air sinking, 1 for the warm layer above it, 2 for linking them to the fog"
```

`lang`, `dir`, `page`, `css` and `key_title` work as well. For a paper in another language, translate the printed words with `labels: {letters: أبجد, true: صح, false: خطأ, footer: ورقة تدريبية}`, and keep writing the answers as A, B, C and D. A `figure` can belong to a section or to one question.

## The guessing test

`exam.py` plays a student who knows nothing and follows a trick: always the longest option, always the shortest, always one letter. It also counts true and false, and looks for words such as "always" that appear only in wrong options (in English). `GUESSABLE` means the trick beats luck, so rewrite those options, usually by trimming the right one or by giving the wrong ones the same detail. Then run it again. `python scripts/exam.py paper.yaml --check-only` is quick enough to run after each section.

It cannot tell whether two options are both right, or whether a question is worth asking. Only solving the paper shows that.

## Honesty

- The footer reads "Practice paper" so that nobody mistakes the file for a real or leaked exam. Keep it there, even when the heading copies the look of the university's papers. Leave out the instructor's name.
- Never describe a question as one that "will" come up.
- If the material looks like a live assessment that has to be handed in for marks, teach the topic instead of answering it.
