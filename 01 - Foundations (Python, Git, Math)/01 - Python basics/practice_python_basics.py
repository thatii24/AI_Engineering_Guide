# Phase 1 - Python basics: hands-on practice
# Run with: python practice_python_basics.py
# Companion to 01_python_basics.py. Work through the sections, then do the TODOs at the bottom.

import json
from collections import Counter
from pathlib import Path


def section(title):
    print("\n=== " + title + " ===")


# 1. Types and conversions -------------------------------------------------
section("1. Types and conversions")
age_text = "21"
age = int(age_text)
print(age, type(age), float("3.5"), str(10) + "0", bool(0), bool("hi"))
big = 2 ** 100  # Python ints have no overflow
print("2 ** 100 =", big)
print("division:", 7 / 2, 7 // 2, 7 % 2, 2 ** 3)


# 2. Strings ----------------------------------------------------------------
section("2. Strings")
sentence = "  Python is fun for AI engineering  "
clean = sentence.strip()
print(clean.upper())
print("words:", clean.split())
print("reversed:", clean[::-1])
print("first 6 chars:", clean[:6])
score = 87.456
print(f"Score: {score:.1f}%")


# 3. Lists, tuples, dicts, sets ----------------------------------------------
section("3. Collections")
skills = ["Python", "Git", "Math"]
skills.append("NumPy")
skills.insert(0, "Command line")
print("skills:", skills)
print("sorted:", sorted(skills), "| last two:", skills[-2:])

point = (10, 20)
x, y = point  # tuple unpacking
print("point:", point, "x =", x, "y =", y)

progress = {"Python": 40, "Git": 20}
progress["Math"] = 10
for skill, pct in progress.items():
    print(f"  {skill:<8} {pct:>3}%")
print("Pandas progress (default):", progress.get("Pandas", 0))

letters = "mississippi"
print("unique letters:", sorted(set(letters)))


# 4. Control flow -----------------------------------------------------------
section("4. Control flow")


def grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    return "F"


for s in [95, 80, 60, 30]:
    print(f"  {s} -> {grade(s)}")

for i, skill in enumerate(skills, start=1):
    print(f"  {i}. {skill}")

names = ["Ann", "Ben", "Cat"]
scores = [88, 72, 95]
for n, s in zip(names, scores):
    print(f"  {n}: {s}")


# 5. Functions and comprehensions -------------------------------------------
section("5. Functions and comprehensions")


def average(numbers, default=0.0):
    """Return the mean of numbers, or default if the list is empty."""
    if not numbers:
        return default
    return sum(numbers) / len(numbers)


def describe(*args, **kwargs):
    return f"args={args}, kwargs={kwargs}"


print("average:", average(scores), "| empty:", average([]))
print(describe(1, 2, topic="functions"))
print("squares:", [n * n for n in range(1, 6)])
print("evens:", [n for n in range(20) if n % 2 == 0])
print("lengths:", {w: len(w) for w in clean.split()})


# 6. Word counting ----------------------------------------------------------
section("6. Word counting")
text = "learn python learn git learn math python"
counts = Counter(text.split())
print(counts.most_common(2))


# 7. Classes ----------------------------------------------------------------
section("7. Classes")


class Learner:
    def __init__(self, name):
        self.name = name
        self.completed = []

    def finish(self, topic):
        if topic not in self.completed:
            self.completed.append(topic)

    def summary(self):
        return f"{self.name} completed {len(self.completed)} topic(s): {', '.join(self.completed) or 'none'}"

    def __str__(self):
        return self.summary()


me = Learner("Thatila")
me.finish("Python basics")
me.finish("Python basics")  # ignored, already completed
me.finish("Git")
print(me)


# 8. Exceptions -------------------------------------------------------------
section("8. Exceptions")
for raw in ["42", "forty-two", "0"]:
    try:
        n = int(raw)
        result = 100 / n
    except ValueError:
        print(f"  {raw!r}: not a whole number")
    except ZeroDivisionError:
        print(f"  {raw!r}: cannot divide by zero")
    else:
        print(f"  {raw!r}: 100 / {n} = {result}")
    finally:
        pass


# 9. Files, JSON and pathlib ------------------------------------------------
section("9. Files and JSON")
out_dir = Path(__file__).resolve().parent / "practice_output"
out_dir.mkdir(exist_ok=True)
json_path = out_dir / "learner.json"
json_path.write_text(json.dumps({"name": me.name, "completed": me.completed}, indent=2), encoding="utf-8")
loaded = json.loads(json_path.read_text(encoding="utf-8"))
print("saved to:", json_path)
print("loaded back:", loaded)

# ---------------------------------------------------------------------------
# TODO exercises (try them yourself, then run the file again):
# 1) Write is_palindrome(text) that ignores case and spaces. Test "Never odd or even".
# 2) Given temps = [30, 28, 35, 31, 29], print the max, min and average using built-ins.
# 3) Build a dict mapping each word in text to its length WITHOUT Counter.
# 4) Add a method Learner.progress_percent(total_topics) to the class.
# 5) Write safe_divide(a, b) that returns None instead of raising ZeroDivisionError.
# 6) Read learner.json back with pathlib and print each completed topic on its own line.
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("\nDone. Now try the TODO exercises at the bottom of this file.")
