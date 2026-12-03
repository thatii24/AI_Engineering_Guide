# Phase 1 - Python basics practice
# Run with: python 01_python_basics.py

# 1. Variables and f-strings
name = "Thatila"
goal = "AI Engineer"
print(f"Hi {name}, future {goal}!")

# 2. Lists and dicts
skills = ["Python", "Git", "Math"]
progress = {"Python": 10, "Git": 0, "Math": 0}
for s in skills:
    print(f"{s}: {progress[s]}% done")

# 3. Functions
def square(x):
    return x * x

print("Squares:", [square(n) for n in range(1, 6)])

# 4. A small class
class Learner:
    def __init__(self, name):
        self.name = name
        self.completed = []

    def finish(self, topic):
        self.completed.append(topic)
        print(f"{self.name} finished {topic}")

me = Learner(name)
me.finish("Python basics")

# TODO exercises:
# a) Write a function that returns the average of a list of numbers.
# b) Count how many times each word appears in a sentence (use a dict).
# c) Add a method to Learner that prints how many topics are completed.
