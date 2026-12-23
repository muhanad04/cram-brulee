# The interview for this example

This example is a trial. An agent that had never seen the skill got the three invented files in `source/`, this message, and nothing else:

> cs final next week, week 6 (recursion) kills me. can u make notes for it

**Settled by the files, so not asked:** the exam is on paper with three kinds of question (outline), tracing is already fine and marks were lost for printing and for the empty list (lab feedback).

**The message it sent back:**

> I've read your three files. The outline settles the exam (closed book, on paper: trace the output, fix the bug, write a function), so I'll build the notes around those three. Your lab feedback shows your traces are already right and the marks went on `return` and the empty list, so those two get the most room. Four quick things, and "you choose" works for any of them:
>
> 1. **How much would you read for this one week?**
>    a) about 6 pages that explain it from the start, roughly half an hour for one careful read (my pick)
>    b) 2 or 3 pages that remind you, faster, but they assume the lecture made sense
> 2. **Slide 11 says "flatten a nested list (done on the board)", but the code isn't there.** Do you have a photo or your own copy of it?
>    a) yes, I'll send it
>    b) no, so write a standard version and mark it as yours (my pick if you have nothing)
> 3. **Which of these would you rather read more of?**
>
>    A.
>    - `total([4, 7])` cannot answer straight away, because it needs the total of `[7]` first.
>    - So Python pauses that call and starts a new one, `total([7])`.
>    - The new call pauses too and starts `total([])`.
>    - The empty list is the base case, so this call answers 0 without calling anything.
>    - Now the paused calls finish in reverse: 7 + 0 gives 7, then 4 + 7 gives 11.
>
>    B. Imagine asking the person at the front of a queue how many people are in it. They don't know, so they ask the person behind them, who asks the next one. The last person has nobody behind them and simply says "1". Then each person adds one and passes the number forward. `total([4, 7])` works the same way: each call waits for the one after it, and the empty list is the one that answers at once.
> 4. **Practice at the end?**
>    a) one question of each exam type, on paper, with worked answers on the last page (my pick)
>    b) more "write a function" and "fix the bug" questions, about 8 in all, which adds a page or two
>    c) notes only
>
> One thing I'll fix on the way: slide 8 says `fib(5)` makes 25 calls. I counted by running the code on slide 9, and it makes 15 (25 is `fib(6)`).

**The answers:** "ok so: like 5 pages max i get tired. i was there but got lost at the tree thing. the second one is nicer to read. yes some practice pls but not the answers next to it. idk about the rest, you choose"

The wrong number on slide 8 was in the material by accident, and the agent found it by running the code. The trial also showed what was weak in the skill, and those parts were repaired afterwards. The notes here are the agent's own, with one sentence shortened and a few pictures made smaller to fit the repaired layout.
