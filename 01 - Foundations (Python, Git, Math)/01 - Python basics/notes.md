# Python basics

Skill: Python syntax, functions, modules, virtual environments, and packaging

Companion practice file: practice_python_basics.py (keeps 01_python_basics.py unchanged)

## 1. Running Python

    python --version                 # check the interpreter (3.14 on this PC)
    python 01_python_basics.py       # run a script
    python                           # start the interactive REPL (exit with exit())

In VS Code: open the file and press the Run button, or Ctrl+F5.

Unlike Java, Python is **interpreted** and **dynamically typed**: there is no compile step, no main class requirement, and no type declarations needed. The file name does not need to match anything.

## 2. Variables and types

    name = "Thatila"        # str   (Java: String name = "Thatila";)
    age = 21                # int   (unlimited size in Python!)
    height = 1.75           # float
    learning = True         # bool  (capital T / F)
    nothing = None          # like null

    type(age)               # <class 'int'>
    int("42"), float("3.5"), str(10), bool(0)   # conversions

Rules:
- Variable names: snake_case by convention (Java uses camelCase).
- A variable is a *name bound to an object*; you can rebind it to another type: x = 5; x = "five" is legal.
- Truthy / falsy: 0, 0.0, "", [], {}, None are False in if-conditions.

## 3. Strings

    s = "hello world"
    len(s)             # 11
    s.upper()          # 'HELLO WORLD'
    s.split(" ")       # ['hello', 'world']
    "-".join(["a","b"])# 'a-b'
    s.replace("l", "L")
    s.strip()          # remove surrounding whitespace
    s[0], s[-1], s[0:5]  # 'h', 'd', 'hello'  (slicing)
    f"{name} scored {87.456:.1f}%"   # f-string formatting -> 'Thatila scored 87.5%'

Strings are **immutable** (like Java String): methods return new strings.

## 4. Collections

| Python | Java rough equivalent | Ordered | Mutable | Duplicates |
| ------ | --------------------- | ------- | ------- | ---------- |
| list   | ArrayList             | yes     | yes     | yes |
| tuple  | fixed record / List.of | yes    | no      | yes |
| dict   | HashMap               | insertion order | yes | keys unique |
| set    | HashSet               | no      | yes     | no |

    nums = [3, 1, 2]
    nums.append(4); nums.insert(0, 9); nums.pop()
    sorted(nums); nums.sort()
    nums[1:3]               # slice
    point = (10, 20)        # tuple, cannot change
    person = {"name": "Thatila", "phase": 1}
    person["phase"] = 2
    person.get("email", "n/a")   # safe lookup with default
    for k, v in person.items(): ...
    unique = {1, 2, 2, 3}   # {1, 2, 3}

## 5. Control flow

Indentation (4 spaces) defines blocks instead of { }.

    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    else:
        grade = "C"

    for i in range(5):          # 0,1,2,3,4
        print(i)
    for i, skill in enumerate(skills):   # index + value
        print(i, skill)
    for a, b in zip(names, scores):      # iterate two lists together
        ...
    while n > 0:
        n -= 1

There is no ++ or --, and no do-while. Use n += 1.

## 6. Functions

    def average(numbers, default=0.0):
        if not numbers:
            return default
        return sum(numbers) / len(numbers)

    def stats(*args, **kwargs):   # variable positional / keyword args
        ...

    square = lambda x: x * x      # small anonymous function

Type hints are optional but good practice: def average(numbers: list[float]) -> float:

## 7. Comprehensions

    squares = [n * n for n in range(1, 6)]
    evens = [n for n in range(20) if n % 2 == 0]
    lengths = {w: len(w) for w in ["ai", "python"]}
    uniq = {c for c in "mississippi"}

## 8. Classes

    class Learner:
        def __init__(self, name):        # constructor (Java: Learner(String name))
            self.name = name             # self == this, but must be written explicitly
            self.completed = []

        def finish(self, topic):
            self.completed.append(topic)

        def __str__(self):               # like toString()
            return f"Learner({self.name})"

Differences from Java: no access modifiers (prefix _ means "internal by convention"), multiple inheritance exists, everything is public.

## 9. Errors and exceptions

    try:
        value = int(input_text)
    except ValueError as e:
        print("Not a number:", e)
    else:
        print("Parsed", value)
    finally:
        print("Always runs")

    raise ValueError("age must be positive")   # like throw

Read tracebacks bottom-up: the last line is the error type and message; above it is the file and line.

Common errors: SyntaxError, IndentationError, NameError, TypeError, ValueError, IndexError, KeyError, ZeroDivisionError, FileNotFoundError, ModuleNotFoundError.

## 10. Files

    with open("data.txt", "w", encoding="utf-8") as f:   # with = auto-close (try-with-resources)
        f.write("hello\n")
    with open("data.txt", encoding="utf-8") as f:
        for line in f:
            print(line.rstrip())

    import json
    json.dump({"a": 1}, open("x.json", "w"))
    data = json.load(open("x.json"))

Use pathlib for paths:

    from pathlib import Path
    p = Path("projects") / "notes.md"
    p.exists(), p.name, p.suffix, p.parent

## 11. Modules and imports

    import math
    from math import sqrt
    import numpy as np
    import my_module            # my_module.py in the same folder

    if __name__ == "__main__":  # runs only when the file is executed, not imported
        main()

Standard library highlights: math, random, statistics, json, csv, os, sys, pathlib, datetime, collections, itertools, argparse.

## 12. Virtual environments and packaging

A virtual environment (.venv) keeps each project's packages separate.

    python -m venv .venv
    .venv\Scripts\Activate.ps1        # PowerShell (if blocked: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned)
    pip install numpy pandas
    pip list
    pip freeze > requirements.txt
    pip install -r requirements.txt
    deactivate

Add .venv/ and __pycache__/ to .gitignore.

Packaging basics: a project can be described by pyproject.toml (name, version, dependencies) and built with python -m build. For study projects, requirements.txt is enough.

## 13. Python vs Java quick table

| Java | Python |
| ---- | ------ |
| int x = 5; | x = 5 |
| { } blocks | indentation |
| System.out.println(x) | print(x) |
| null | None |
| true / false | True / False |
| && , \|\| , ! | and, or, not |
| a.length / list.size() | len(a) |
| String.format / + | f-strings |
| ArrayList, HashMap | list, dict |
| this | self |
| throws / try-catch | try-except (not checked) |

## Common pitfalls

- Mixing tabs and spaces -> IndentationError.
- Forgetting the colon after if/for/while/def/class.
- Mutable default arguments: def f(x, items=[]) shares the list across calls. Use items=None.
- Copying lists: b = a does not copy; use b = a.copy() or b = a[:].
- Using == to compare with None; use is None.
- Integer division: 7 / 2 == 3.5, 7 // 2 == 3.
- Modifying a list while iterating over it.

## Self-check questions

1. What is the difference between a list and a tuple, and when would you use each?
2. What does the slice s[::-1] do to a string?
3. Why is if __name__ == "__main__": useful?
4. How do you create, activate and record the packages of a virtual environment on Windows?
5. What will print(bool([]), bool("0"), 7 // 2, 7 / 2) output?

## What I learned

- 

## Questions

- 

## Resources I used

- Official Python tutorial: https://docs.python.org/3/tutorial/
- 

## Next steps

- Finish the TODO exercises in 01_python_basics.py and practice_python_basics.py.
