# Brief: Introduction to Programming with Python, week 6 (recursion)

- Reader: the student who asked. Was at the lecture and got lost at the Fibonacci tree. Tires quickly.
- Exam: next week, 2 hours, closed book, on paper, no computer. Q1 trace the output, Q2 find and fix the bug, Q3 write a function (source: outline.txt). Marks per question not given.
- Instructor rewards / penalises (lab-feedback.txt): correct trace praised; -3 for printing instead of returning, -2 for a missing base case for the empty list. `***` on a slide means it has been asked before (outline.txt): slide 7, `items[1:]` makes a copy.
- Files and page budget: one PDF of 5 A4 pages at most, answers included.
- Coverage: everything on the slides; most room for the tree, return/base case, the copy. Left out on request: nothing.
- Wording: own words, course terms kept in English.
- Style chosen: B, short explanations in paragraphs that start from an everyday situation ("nicer to read").
- Look: white page, thin ink lines, a bakery queue as the recurring example. Blue = a call that is waiting; orange = a value coming back. Colour is always repeated by an arrow or a word.
- Practice: 5 short questions on paper, answers on the last page only.
- Assumed, not confirmed: no photo of the board for slide 11, so the flatten code is a standard version; practice covers all three exam types plus the starred slide and the tree.

## Coverage list
| Slide | Topic | Page |
|---|---|---|
| 1, 2, 6 | function calling itself, base and recursive case, total | 1 |
| 3, 4 | fact, call stack, LIFO, frames | 1-2 |
| 5, lab | no base case, RecursionError; print vs return; empty list | 2 |
| 10, 12 | recursion vs iteration, tail recursion | 2-3 |
| 8, 9 | fib, tree of calls (slide's count is wrong: 15, not 25) | 3 |
| 7 *** | items[1:] copies | 3-4 |
| 11 | flatten (no code in the file) | 4 |

## Rules from feedback
- Answers never beside the question (every course)
- At most 5 pages for a topic (this course)
- Paragraphs that start from an everyday situation, not lists of points (this course)
