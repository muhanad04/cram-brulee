# Drawings

A drawing earns its place by teaching something the text cannot do as quickly. The same number of pictures in every section, or a row of boxes that repeats the paragraph beside it, is decoration.

## Decide before you draw

For each file, answer four questions. The answers are the list of drawings.

1. What is hard to picture?
2. What is easy to mix up?
3. What changes, and in what order?
4. What should they still see in their head during the exam?

| What needs explaining | What to draw |
|---|---|
| Position or shape | A map, a cutaway, an object with its parts named |
| Order, with something changing at each step | One route with thick numbered arrows that match the text |
| Levels and types | A tree, read from the top, with one text size for each level |
| Strong to weak, formal to casual, cheap to dear | One line or staircase where height or thickness carries the meaning |
| Two things that get confused | The same scene twice, with the one difference in colour |
| Data | A real chart with the finding written on it |
| A moment, person or place | A scene with the true details |
| How ideas belong together | A mind map for the recap, made from this file's own ideas |

## The structure has to show at a glance

Cover the caption and look for two seconds. If you cannot say what the drawing shows, a prettier version will not help, so change its form. The usual failures are a clever metaphor that has to be decoded, a cycle with no visible direction, and a tree whose branches cross.

- Direction is shown by arrows and numbers, amount by size, and difference by colour.
- One drawing explains one thing.
- The label sits on the thing it names, or is joined to it by a line. Avoid separate legends.
- The caption says what to notice, in one sentence. It does not repeat the title.

## A look for this course

Take the look from the subject so that no two courses resemble each other, and write it in the brief. A few directions, to show the range:

- marine biology: ink line drawings with one blue, like a field notebook
- Roman history: flat terracotta and black figures, like painted pottery
- circuits: thin technical lines on white, one red for the current
- a gothic novel: dark engraved scenes with one lit window
- microeconomics: one market stall that returns in every chart

Then fix it for all files: the line weight, three or four calm colours and what each one means, and the recurring people with one feature each (a hat, a bag) so they are recognised. Colour must never be the only signal, because the notes may be printed in grey.

Keep people respectful and varied. Draw original work: do not copy a known character, film still, book cover or another artist. A real photograph is welcome when seeing the real thing helps and its licence allows it. Credit it.

## Making them

- **Charts** from numbers: use a plotting library (matplotlib or similar). Never draw data by hand. Remove the frame, the grid and the legend unless they are needed, and write the finding on the chart.
- **Trees and networks** with many nodes: Graphviz or Mermaid, exported to SVG and coloured to match.
- **Scenes and diagrams**: SVG that you write, one file for each picture. Build repeated things once (a person, a house, a cell) and reuse them with `<use>`. Give shapes overlap, a few irregular details and a ground to stand on, because rows of identical figures look like clip art.
- Set `viewBox="0 0 W H"` close to the size it will have on the page, with W around 640 for full width. Text of 15 to 17 units is then readable in print. Nothing below 13.
- Set `font-family="Calibri, Carlito, sans-serif"`, or the font of the notes. Symbols built from two characters, such as x̄, can break inside an SVG, so draw the bar as a line of its own. Arabic and Hebrew labels work with `render.py`, but in other programs check that the letters join.
- Leave 12 units of space at the edges, and keep labels off lines and off each other. Estimate the width of a label as 0.52 × font size × number of letters before you place it.
- Render the picture alone and look at it at full size, then again on the page. Overlapping labels and text that touches an edge are the most common faults, and neither shows in the code.

If an image model is available, it can make a background scene, but add the labels yourself, since generated lettering and generated facts are unreliable.
