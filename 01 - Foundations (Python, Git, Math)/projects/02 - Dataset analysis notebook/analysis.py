# Project 02 - Dataset analysis
# Run with: python analysis.py
# Loads study_sessions.csv, cleans it, explores it, and saves tables and charts to ./output.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE / "study_sessions.csv"
OUT = HERE / "output"


def section(title):
    print("\n" + "=" * 60 + f"\n{title}\n" + "=" * 60)


# ----------------------------------------------------------------- 1. load ---
def load(path=DATA):
    df = pd.read_csv(path, dtype={"hours": "string", "quiz_score": "string"})
    return df


def inspect(df):
    section("1. Inspect the raw data")
    print(df.head(8).to_string())
    print("\nshape:", df.shape)
    print("\ndtypes:\n", df.dtypes.to_string())
    print("\nmissing values:\n", df.isna().sum().to_string())
    print("\nduplicate rows:", int(df.duplicated().sum()))
    print("\nraw topic values:", sorted(df["topic"].unique().tolist()))


# ---------------------------------------------------------------- 2. clean ---
TOPIC_NAMES = {
    "python basics": "Python basics",
    "git": "Git",
    "numpy": "NumPy",
    "pandas": "pandas",
    "math": "Math",
    "command line": "Command line",
}


def clean(df):
    df = df.copy()
    before = len(df)

    # text: strip spaces and unify capitalisation
    df["topic"] = df["topic"].str.strip().str.lower().map(TOPIC_NAMES)
    df["device"] = df["device"].str.strip().str.title()
    df["city"] = df["city"].str.strip().str.title()

    # numbers stored as text (some with spaces) -> floats; blanks become NaN
    df["hours"] = pd.to_numeric(df["hours"].str.strip(), errors="coerce")
    df["quiz_score"] = pd.to_numeric(df["quiz_score"].str.strip(), errors="coerce")

    # dates
    df["date"] = pd.to_datetime(df["date"])

    # duplicates
    df = df.drop_duplicates()
    removed = before - len(df)

    # missing values:
    # - hours: fill with the median hours for that topic (typical session length)
    # - quiz_score: a guessed score would distort results, so drop those rows for score analysis
    missing_hours = int(df["hours"].isna().sum())
    df["hours"] = df["hours"].fillna(df.groupby("topic")["hours"].transform("median"))
    missing_scores = int(df["quiz_score"].isna().sum())
    df = df.dropna(subset=["quiz_score"])

    df = df.sort_values(["date", "student_id"]).reset_index(drop=True)
    report = {
        "rows_before": before,
        "duplicates_removed": removed,
        "hours_filled": missing_hours,
        "rows_dropped_missing_score": missing_scores,
        "rows_after": len(df),
    }
    return df, report


# -------------------------------------------------------------- 3. explore ---
def explore(df):
    section("3. Summary statistics")
    print(df[["hours", "quiz_score"]].describe().round(2).to_string())

    section("4. By topic")
    by_topic = df.groupby("topic").agg(
        sessions=("quiz_score", "count"),
        total_hours=("hours", "sum"),
        avg_hours=("hours", "mean"),
        avg_score=("quiz_score", "mean"),
        median_score=("quiz_score", "median"),
    ).round(2).sort_values("avg_score", ascending=False)
    print(by_topic.to_string())

    section("5. By device")
    by_device = df.groupby("device").agg(sessions=("quiz_score", "count"),
                                         avg_hours=("hours", "mean"),
                                         avg_score=("quiz_score", "mean")).round(2)
    print(by_device.to_string())

    section("6. Relationship between hours and quiz score")
    corr = df["hours"].corr(df["quiz_score"])
    print("Pearson correlation:", round(corr, 3))
    slope, intercept = np.polyfit(df["hours"], df["quiz_score"], 1)
    print(f"best-fit line: score = {slope:.2f} * hours + {intercept:.2f}")

    section("7. Over time")
    weekly = df.set_index("date").resample("W")["hours"].sum().round(1)
    print("total hours per week:\n", weekly.to_string())

    section("8. Students")
    per_student = df.groupby("student_id").agg(sessions=("quiz_score", "count"),
                                               total_hours=("hours", "sum"),
                                               avg_score=("quiz_score", "mean")).round(2)
    print(per_student.sort_values("total_hours", ascending=False).head(5).to_string())
    return by_topic, by_device, corr, weekly, (slope, intercept)


# ---------------------------------------------------------------- 4. plots ---
def plot(df, by_topic, weekly, line):
    OUT.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(df["quiz_score"], bins=12, edgecolor="white")
    ax.axvline(df["quiz_score"].mean(), color="red", linestyle="--", label="mean")
    ax.set(title="Quiz score distribution", xlabel="quiz score", ylabel="sessions")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "01_score_distribution.png", dpi=110)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    by_topic["avg_score"].sort_values().plot(kind="barh", ax=ax)
    ax.set(title="Average quiz score by topic", xlabel="average score", ylabel="")
    fig.tight_layout()
    fig.savefig(OUT / "02_avg_score_by_topic.png", dpi=110)
    plt.close(fig)

    slope, intercept = line
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df["hours"], df["quiz_score"], alpha=0.7)
    xs = np.linspace(df["hours"].min(), df["hours"].max(), 50)
    ax.plot(xs, slope * xs + intercept, color="red", label="best fit")
    ax.set(title="Study hours vs quiz score", xlabel="hours", ylabel="quiz score")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "03_hours_vs_score.png", dpi=110)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    weekly.plot(kind="bar", ax=ax)
    ax.set(title="Total study hours per week", xlabel="week ending", ylabel="hours")
    ax.set_xticks(range(len(weekly)))
    ax.set_xticklabels([d.strftime("%d %b") for d in weekly.index], rotation=45)
    fig.tight_layout()
    fig.savefig(OUT / "04_hours_per_week.png", dpi=110)
    plt.close(fig)


# ----------------------------------------------------------- 5. conclusions ---
def conclusions(df, by_topic, corr):
    section("9. Conclusions")
    best = by_topic["avg_score"].idxmax()
    worst = by_topic["avg_score"].idxmin()
    top_hours = by_topic["total_hours"].idxmax()
    lines = [
        f"1. The average quiz score is {df['quiz_score'].mean():.1f} and the median is {df['quiz_score'].median():.1f}.",
        f"2. '{best}' has the highest average score ({by_topic.loc[best, 'avg_score']:.1f}); "
        f"'{worst}' has the lowest ({by_topic.loc[worst, 'avg_score']:.1f}).",
        f"3. Most total study time went to '{top_hours}' ({by_topic.loc[top_hours, 'total_hours']:.1f} hours).",
        f"4. Hours studied and quiz score correlate at r = {corr:.2f}: "
        + ("longer sessions go with higher scores." if corr > 0.3 else "the relationship is weak in this data."),
        f"5. {df['student_id'].nunique()} students logged {len(df)} sessions between "
        f"{df['date'].min():%d %b %Y} and {df['date'].max():%d %b %Y}.",
    ]
    print("\n".join(lines))
    (OUT / "conclusions.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    if not DATA.exists():
        raise SystemExit(f"{DATA} not found. Run: python make_dataset.py")
    OUT.mkdir(exist_ok=True)
    raw = load()
    inspect(raw)

    df, report = clean(raw)
    section("2. Cleaning report")
    for k, v in report.items():
        print(f"  {k}: {v}")
    print("  missing after cleaning:", int(df.isna().sum().sum()))
    print("  topics after cleaning:", sorted(df["topic"].unique().tolist()))

    by_topic, by_device, corr, weekly, line = explore(df)
    plot(df, by_topic, weekly, line)
    conclusions(df, by_topic, corr)

    df.to_csv(OUT / "cleaned_study_sessions.csv", index=False)
    by_topic.to_csv(OUT / "summary_by_topic.csv")
    print("\nSaved cleaned data, summaries, conclusions and 4 charts to:", OUT)


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# TODO exercises:
# 1) Add a column "score_band": "low" (<60), "medium" (60-79), "high" (80+), and count each band.
# 2) Compare average quiz_score by city.
# 3) Find sessions longer than 3.5 hours and check their average score.
# 4) Use the IQR rule to flag unusually long sessions.
# 5) Write your own conclusions in a markdown cell of dataset_analysis.ipynb.
# ---------------------------------------------------------------------------
