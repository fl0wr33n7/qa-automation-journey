# Lesson 1: if / elif / else

Programs make decisions: they check a condition and run a block of code
only if the condition is true.

```python
age = 20
if age >= 18:
    print("adult")
elif age >= 13:
    print("teenager")
else:
    print("child")
```

Rules:
- The condition ends with `:`
- The code in the block is indented with 4 spaces
- `elif` = "else if" — it is only checked if the first `if` is false
- `else` catches everything that is left
- Only ONE block runs: the first one whose condition is true

Classic mistake: `=` (assignment) instead of `==` (comparison).

## How to work

1. Read the theory above.
2. Open `exercises.py` and complete the three functions.
3. Run `pytest` in this folder.
4. When all tests pass, the lesson is done — commit and push.
