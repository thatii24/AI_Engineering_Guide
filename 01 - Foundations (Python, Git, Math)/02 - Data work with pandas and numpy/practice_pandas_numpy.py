# Phase 1 - Data work with pandas and numpy: hands-on practice
# Run with: python practice_pandas_numpy.py
# Uses numpy, pandas and matplotlib (all installed in C:\Python314).
# Creates sample data and output files in ./practice_output next to this script.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save charts to files instead of opening windows
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE / "practice_output"
OUT.mkdir(exist_ok=True)


def section(title):
    print("\n=== " + title + " ===")


# ---------------------------------------------------------------- numpy ---
section("1. Creating arrays")
a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3], [4, 5, 6]])
print("a:", a, "shape", a.shape, "dtype", a.dtype)
print("b:\n", b, "\nshape", b.shape, "ndim", b.ndim)
print("arange:", np.arange(0, 10, 2))
print("linspace:", np.linspace(0, 1, 5))
print("zeros:\n", np.zeros((2, 3)))

section("2. Vectorised math")
print("a * 2 =", a * 2)
print("a ** 2 =", a ** 2)
print("sqrt(a) =", np.sqrt(a).round(3))

section("3. Indexing and masks")
print("b[0, 1] =", b[0, 1])
print("first column:", b[:, 0])
print("second row:", b[1, :])
print("a > 2:", a[a > 2])
print("even values in b:", b[b % 2 == 0])

view = a[:3]
copied = a[:3].copy()
view[0] = 99
print("after changing a view, a =", a, "(the view changed the original)")
print("the copy is independent:", copied)
a[0] = 1  # restore

section("4. Aggregations and axes")
print("sum all:", b.sum())
print("sum axis=0 (per column):", b.sum(axis=0))
print("sum axis=1 (per row):", b.sum(axis=1))
print("mean:", b.mean(), "std:", round(float(b.std()), 3), "argmax:", b.argmax())

section("5. Reshape and broadcast")
print(np.arange(6).reshape(2, 3))
print("b.T:\n", b.T)
print("add [10, 20, 30] to each row:\n", b + np.array([10, 20, 30]))
print("add a column:\n", b + np.array([[100], [200]]))

section("6. Linear algebra")
u = np.array([1.0, 2.0, 3.0])
v = np.array([4.0, 5.0, 6.0])
print("dot u.v =", u @ v)
print("norm of u =", round(float(np.linalg.norm(u)), 4))
A = np.array([[1.0, 2.0], [3.0, 4.0]])
print("A @ A =\n", A @ A)
print("inverse of A:\n", np.linalg.inv(A))

section("7. Reproducible randomness")
rng = np.random.default_rng(42)
samples = rng.normal(loc=70, scale=10, size=1000)
print("1000 normal samples: mean", round(samples.mean(), 2), "std", round(samples.std(), 2))

# --------------------------------------------------------------- pandas ---
section("8. Build a sample dataset")
rng = np.random.default_rng(7)
n = 30
students = pd.DataFrame({
    "student_id": range(1, n + 1),
    "name": [f"Student {i:02d}" for i in range(1, n + 1)],
    "city": rng.choice(["Colombo", "Kandy", "Galle", "Jaffna"], size=n),
    "hours_studied": rng.integers(1, 20, size=n),
})
students["score"] = np.clip(40 + students["hours_studied"] * 2.5 + rng.normal(0, 6, n), 0, 100).round(1)
# add a few missing values on purpose
students.loc[[3, 11], "score"] = np.nan
students.loc[[5], "hours_studied"] = np.nan
csv_path = OUT / "students.csv"
students.to_csv(csv_path, index=False)

df = pd.read_csv(csv_path)
print(df.head())
print("shape:", df.shape)
print(df.dtypes)

section("9. Inspect")
print(df.describe().round(2))
print("missing values per column:\n", df.isna().sum())
print("students per city:\n", df["city"].value_counts())

section("10. Clean missing values")
df["score"] = df["score"].fillna(df["score"].median())
df["hours_studied"] = df["hours_studied"].fillna(df["hours_studied"].median())
print("missing after fill:", int(df.isna().sum().sum()))

section("11. Select and filter")
print(df.loc[0:2, ["name", "score"]])
print(df.iloc[:3, :3])
top = df[(df["score"] >= 75) & (df["city"] == "Colombo")]
print("Colombo students scoring >= 75:\n", top[["name", "score"]])

section("12. New columns")
df["passed"] = df["score"] >= 50
df["grade"] = pd.cut(df["score"], bins=[0, 50, 65, 80, 90, 100],
                     labels=["F", "C", "B", "A", "A+"], include_lowest=True)
df["score_z"] = ((df["score"] - df["score"].mean()) / df["score"].std()).round(2)
print(df[["name", "score", "passed", "grade", "score_z"]].head(8))

section("13. Group and aggregate")
by_city = df.groupby("city").agg(avg_score=("score", "mean"),
                                 students=("score", "count"),
                                 best=("score", "max"),
                                 avg_hours=("hours_studied", "mean")).round(2)
print(by_city.sort_values("avg_score", ascending=False))
print("pass rate:", round(df["passed"].mean() * 100, 1), "%")

section("14. Merge")
cities = pd.DataFrame({"city": ["Colombo", "Kandy", "Galle", "Jaffna"],
                       "province": ["Western", "Central", "Southern", "Northern"]})
merged = pd.merge(df, cities, on="city", how="left")
print(merged.groupby("province")["score"].mean().round(2))

section("15. Correlation")
corr = df["hours_studied"].corr(df["score"])
print("correlation hours vs score:", round(corr, 3))

section("16. Plots")
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
df["score"].hist(bins=10, ax=axes[0])
axes[0].set_title("Score distribution")
axes[0].set_xlabel("score")
axes[1].scatter(df["hours_studied"], df["score"])
axes[1].set_title(f"Hours vs score (r = {corr:.2f})")
axes[1].set_xlabel("hours studied")
axes[1].set_ylabel("score")
fig.tight_layout()
fig.savefig(OUT / "students_plots.png", dpi=110)
plt.close(fig)

by_city["avg_score"].plot(kind="bar", title="Average score by city")
plt.tight_layout()
plt.savefig(OUT / "avg_score_by_city.png", dpi=110)
plt.close()

clean_path = OUT / "students_clean.csv"
df.to_csv(clean_path, index=False)
print("saved:", csv_path.name, clean_path.name, "students_plots.png, avg_score_by_city.png in", OUT)

# ---------------------------------------------------------------------------
# TODO exercises:
# 1) Print the names of the 3 students with the highest score (hint: sort_values + head).
# 2) Add a column "hours_per_point" = hours_studied / score.
# 3) Count how many students got each grade (hint: value_counts).
# 4) Create a numpy array of shape (4, 5) with values 1..20 and compute the mean of each row.
# 5) Normalise the array a to the 0..1 range: (a - a.min()) / (a.max() - a.min()).
# 6) Make a pivot table of average score with city as rows and passed as columns.
# ---------------------------------------------------------------------------

print("\nDone. Now try the TODO exercises at the bottom of this file.")
