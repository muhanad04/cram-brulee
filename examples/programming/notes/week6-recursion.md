---
title: "Recursion"
subtitle: "Week 6: functions that call themselves"
lang: en
page: A4
accent: "#24507a"
max_pages: 5
---

## A function that asks a smaller version of itself

Three people queue at a bakery, and the first one wants to know how many loaves the whole queue will buy. They only know their own number, 4, so they ask the person behind them: "How many from you to the end?" That person has the same problem and asks the next one. Behind the last person there is nobody, so that answer is 0. Now each person adds their own number and passes the result forward.

![Three people in a queue pass a question back and the answers forward](figures/queue.svg "Every person asks the same question about a shorter queue, until the queue is empty."){width=80%}

A function that calls itself in this way is **recursive**. Here is the queue in Python:

```python
def total(items):
    if not items:                       # empty list: nobody is left
        return 0
    return items[0] + total(items[1:])  # my number + the answer from behind
```

The first `return` is the **base case**, where the input is so small that the function answers without calling itself. The second is the **recursive case**: `items[0]` is the first item, `items[1:]` is the rest of the list, and the function calls itself on that rest. Every call gets a shorter list, so the calls must reach the empty one.

To write such a function yourself, answer two questions: what is the result for the smallest input, and how do you get the whole result once you have the result for the rest?

## Where the unfinished calls wait

When `total([4, 7, 2])` asks `total([7, 2])`, it has not finished. It still has to add its 4, so Python keeps it waiting, together with its own variables. The place where one call keeps its variables is called a **frame**, and the pile of frames is the **call stack**. A new call goes on top, and only the top one can finish, as with a stack of plates. This order is called **LIFO** (last in, first out).

The factorial of 3 is 3 × 2 × 1 = 6, and the factorial of 0 is 1. The trace on the right can be written on paper: a line for each call on the way down, then the values after the arrows, starting from the bottom.

<div class="two">

```python
def fact(n):
    if n == 0:
        return 1
    return n * fact(n - 1)
```

```text
fact(3) = 3 * fact(2)   → 6
fact(2) = 2 * fact(1)   → 2
fact(1) = 1 * fact(0)   → 1
fact(0) = 1
```

</div>

![The stack for fact(3) grows to four frames and then shrinks](figures/stack.svg "The stack for fact(3), at seven moments. Each frame has its own n, and the 3 at the bottom never changes."){width=78%}

Prints follow the same order. A line above the recursive call runs on the way down. A line below it waits until that call has finished, so it runs on the way back. With `print("down", n)` above it and `print("back", n)` below it, a function that runs from 2 to 0 shows down 2, down 1, back 1, back 2.

## Mistakes that break a recursive function

**Printing instead of returning.** The person behind you in the queue writes their number on the wall and tells you nothing. If the last line of `total` is `print(items[0] + total(items[1:]))`, the call for `[2]` shows 2 on the screen but hands back `None`, Python's word for "no value". The call for `[7, 2]` then tries 7 + `None` and stops with a `TypeError`. A value that another call needs must be returned.

**No base case.** Without its first two lines, `fact` goes on to `fact(-1)`, `fact(-2)` and further. Every call adds a frame, and at about 1000 frames Python stops with a `RecursionError`. `fact(-1)` does the same even with the base case, because counting down from -1 never meets 0. `total` without its base case fails sooner and differently: it reaches `[]` and asks for `items[0]`, which does not exist, so you see an `IndexError` (list index out of range).

## Recursion or a loop

Repeating with a loop is called **iteration**. A loop stays in one frame, so it needs less memory and has no limit on its steps. It suits work in one straight row, such as adding up a list or `fact(n)`. Recursion suits work that contains smaller copies of itself, such as lists inside lists, or trees like folders inside folders.

In **tail recursion** the recursive call is the very last thing a function does, with nothing left to add or multiply. `fact` is not tail recursive, because it still multiplies by `n`. Some languages reuse the same frame for a tail call, but Python does not, so the stack still grows.

## The tree: when a function calls itself twice

In the Fibonacci numbers 0, 1, 1, 2, 3, 5, 8 each number is the sum of the two before it. To find `fib(4)` you need both `fib(3)` and `fib(2)`, so one call starts two:

```python
def fib(n):
    if n < 2:
        return n                        # fib(0) is 0 and fib(1) is 1
    return fib(n - 1) + fib(n - 2)
```

The two calls do not run side by side. Python first works out the left one, `fib(n - 1)`, with everything below it, and only then starts the right one. Follow it with a finger in the drawing: go down on the left until you reach a base case, come back up one step, and go down on the right.

![The nine calls of fib(4) as a tree](figures/tree.svg "Follow the blue numbers from 1 to 9. A box gets its orange value when both boxes under it have theirs.")

Calls 1, 2, 3 and 4 go straight down the left side. Call 4 is `fib(1)`, a base case, and returns 1. Python goes back to call 3, which now needs its right side, so call 5 starts and returns 0. Call 3 can now add 1 + 0 and return 1 to call 2, which starts its own right side, call 6. The tree shows every call that ever happens, while the stack holds only the calls from the top box down to your finger, never more than four here.

To count calls, count the boxes. `fib(5)` is one box with the tree of `fib(4)` on its left and the tree of `fib(3)` on its right, so it makes 1 + 9 + 5 = 15 calls. (Slide 8 says 25, but that is the count for `fib(6)`.) The number grows quickly because the same work is done again, like `fib(2)` here.

## What items[1:] does to the list

If you photocopy a shopping list without its first line, you have a second sheet, and the first is unchanged. In the same way, `items[1:]` builds a **new list**, a copy of everything after the first item.

The answer is right, but copying costs time and memory: 2 + 1 + 0 = 3 copied items for our queue, and 99 + 98 + … + 0 = 4950 for a list of 100. To avoid it, pass on the same list and a position `i` that moves by one: `return items[i] + total(items, i + 1)`, with `i == len(items)` as the base case.

![Each call of total receives a new, shorter list](figures/slices.svg "The original list stays whole. Each call gets a shorter copy of its own."){width=66%}

## Flattening a nested list

A **nested list** is a list with lists inside it, like a box that holds smaller boxes. To flatten it, lay everything out in one row. A smaller box is the same job again, so the function calls itself on it.

<div class="two">
<div>

```python
def flatten(items):
    flat = []
    for item in items:
        if isinstance(item, list):
            flat += flatten(item)
        else:
            flat += [item]
    return flat
```

`isinstance(item, list)` asks: is this item a list? The base case is hidden: a list with no inner lists makes no recursive call.

</div>
<div>

![A nested list becomes one row](figures/flatten.svg "The order stays the same; only the inner boxes go."){width=70%}

</div>
</div>

## Practice on paper

<div class="two">

1. **Trace.** What does `show(3)` print?

    ```python
    def show(n):
        if n > 0:
            print(n)
            show(n - 1)
            print(n * 10)
    ```

2. **Find and fix.** `product([2, 5, 3])` should give 30. Correct its two mistakes.

    ```python
    def product(nums):
        print(nums[0]
              * product(nums[1:]))
    ```

</div>

3. **Write.** Write a recursive `reverse(text)`, so that `reverse("cat")` returns `"tac"`.
4. **Copies.** How many items does `total([5, 1, 8, 3])` copy, and does the original list change?
5. **Tree.** Draw the tree of `fib(3)`, number the calls in order, and write what each one returns.

{.new-page}
## Answers

1. It prints 3, 2, 1, 10, 20, 30, each on its own line. The first `print` runs on the way down. `show(0)` does nothing, so it is the base case. `print(n * 10)` waits for the call above it, so the call with n = 1 is the first to print on the way back.

2. The empty list has no base case, so the function as written stops with an `IndexError`. The result is also printed when it should be returned. The base case returns 1 and not 0, because multiplying by 0 would make every answer 0.

    ```python
    def product(nums):
        if not nums:
            return 1
        return nums[0] * product(nums[1:])
    ```

3. The first letter has to end up last, so reverse the rest and put the first letter behind it. The empty string is the base case.

    ```python
    def reverse(text):
        if text == "":
            return ""
        return reverse(text[1:]) + text[0]
    ```

4. 3 + 2 + 1 + 0 = 6 items. The original list does not change, because every slice is a new list.

5. Five calls: `fib(3)`, `fib(2)`, `fib(1)`, `fib(0)`, `fib(1)`. They return 2, 1, 1, 0 and 1. 

    ![The five calls of fib(3) as a tree](figures/tree3.svg "The same shape as the part under call 2 in the drawing of fib(4)."){width=60%}
