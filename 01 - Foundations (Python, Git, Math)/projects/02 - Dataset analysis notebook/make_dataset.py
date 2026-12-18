# Regenerates study_sessions.csv for the dataset analysis project.
# Run with: python make_dataset.py

import csv
import random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent / "study_sessions.csv"

TOPICS = ["Python basics", "Git", "NumPy", "pandas", "Math", "Command line"]
TOPIC_SPELLINGS = {
    "Python basics": ["Python basics", "python basics", " PYTHON BASICS ", "Python Basics"],
    "Git": ["Git", "git", "GIT "],
    "NumPy": ["NumPy", "numpy", "Numpy"],
    "pandas": ["pandas", "Pandas", " pandas"],
    "Math": ["Math", "math", "Math "],
    "Command line": ["Command line", "command line", "Command Line"],
}
DEVICES = ["Laptop", "Desktop", "Phone"]
CITIES = ["Colombo", "Kandy", "Galle", "Jaffna", "Negombo"]


def main(n=120, seed=2026):
    rng = random.Random(seed)
    start = date(2026, 11, 2)
    rows = []
    for i in range(1, n + 1):
        student = rng.randint(1, 15)
        topic = rng.choice(TOPICS)
        hours = round(rng.uniform(0.5, 4.0), 1)
        score = max(0, min(100, round(45 + hours * 9 + TOPICS.index(topic) * 1.5 + rng.gauss(0, 8))))
        rows.append({
            "student_id": student,
            "date": (start + timedelta(days=rng.randint(0, 41))).isoformat(),
            "topic": rng.choice(TOPIC_SPELLINGS[topic]),
            "hours": str(hours),
            "quiz_score": str(score),
            "device": rng.choice(DEVICES),
            "city": rng.choice(CITIES),
        })

    # Messy values on purpose
    for idx in rng.sample(range(n), 7):
        rows[idx]["quiz_score"] = ""
    for idx in rng.sample(range(n), 5):
        rows[idx]["hours"] = ""
    for idx in rng.sample(range(n), 6):
        if rows[idx]["hours"]:
            rows[idx]["hours"] = " " + rows[idx]["hours"] + " "

    # Duplicate rows
    for idx in rng.sample(range(n), 4):
        rows.append(dict(rows[idx]))

    rng.shuffle(rows)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    main()
