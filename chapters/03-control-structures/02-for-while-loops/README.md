# Lesson 2: for and while loops

In lesson 1 your code made a decision once, with `if / elif / else`.
In this lesson your code repeats an action for many items — exactly
what QA work needs: check every record in a dataset, not just one.

## The for loop

Use `for` when you have a collection and want to visit each item:

```python
scores = [80, 45, 92]

for score in scores:
    print(score)
```

This prints 80, then 45, then 92. The indented lines are the loop
body — they run once per item. Indentation is what puts a line
inside the loop, just like it puts a line inside a function.

## Counting with an accumulator

A common pattern: start a counter at 0, add 1 inside the loop
whenever a condition is true, and `return` the counter after the
loop finishes:

```python
def count_big(numbers):
    total = 0
    for number in numbers:
        if number > 10:
            total = total + 1
    return total
```

Notice where `return total` sits: inside the function (4 spaces),
but outside the loop. If it were inside the loop, the function
would stop after the first item.

## Returning early from a loop

Sometimes you stop as soon as you find what you are looking for.
A `return` inside the loop exits the whole function immediately:

```python
def find_first_negative(numbers):
    for number in numbers:
        if number < 0:
            return number
    return None
```

If the loop finishes without finding anything, the code after the
loop runs — here it returns `None`, Python's "nothing found" value.

## The while loop

Use `while` when you repeat until a condition becomes false, and
you do not have a collection to walk through:

```python
attempts_left = 3

while attempts_left > 0:
    print(attempts_left)
    attempts_left = attempts_left - 1
```

This prints 3, 2, 1. The line that changes `attempts_left` is
essential: without it the condition stays true forever and the
loop never ends (an infinite loop). Every `while` loop needs a
way to make progress toward stopping.

To collect results in a list, start with an empty list and add
items with `.append(...)`:

```python
result = []
result.append(3)
result.append(2)
# result is now [3, 2]
```

## Remember from lesson 1

- Code that belongs to a function or a loop is indented.
  Flush with the left margin means outside.
- `return` gives a value back to the caller (and to the test).
  `print` only shows it on screen. In exercises, use `return`.

## Your exercises

Open `exercises.py` and replace each `pass` with your code:

1. `count_passing(scores)` — count scores of 50 or more, with `for`.
2. `find_first_invalid_label(labels)` — return the first label that
   is not "positive", "negative" or "neutral", or `None` if all
   labels are valid.
3. `retry_countdown(max_retries)` — with `while`, return a list
   counting down, for example `retry_countdown(3)` returns
   `[3, 2, 1]` and `retry_countdown(0)` returns `[]`.

Run the tests from this folder:

```bash
../../../.venv/bin/pytest -v
```

Goal: `3 passed`. Then commit and push, like in lesson 1.
