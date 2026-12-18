# Phase 1 - Math essentials: hands-on practice
# Run with: python practice_math.py
# Linear algebra, gradient descent, probability and statistics with numpy.
# Saves plots into ./practice_output next to this script.

import math
import statistics as st
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent / "practice_output"
OUT.mkdir(exist_ok=True)


def section(title):
    print("\n=== " + title + " ===")


# ------------------------------------------------------- linear algebra ---
section("1. Vectors")
a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 5.0, 6.0])
print("a + b =", a + b)
print("3 * a =", 3 * a)
dot = float(a @ b)
print("a . b =", dot, "(hand check: 4 + 10 + 18 = 32)")
print("|a| =", round(float(np.linalg.norm(a)), 4))
cos = dot / (np.linalg.norm(a) * np.linalg.norm(b))
print("cosine similarity(a, b) =", round(float(cos), 4))
print("distance |a - b| =", round(float(np.linalg.norm(a - b)), 4))

x_axis = np.array([1.0, 0.0])
y_axis = np.array([0.0, 1.0])
print("perpendicular vectors have dot product:", float(x_axis @ y_axis))

section("2. Matrices")
A = np.array([[1.0, 2.0, 3.0],
              [4.0, 5.0, 6.0]])          # (2, 3)
B = np.array([[7.0, 8.0],
              [9.0, 10.0],
              [11.0, 12.0]])             # (3, 2)
print("A shape", A.shape, "B shape", B.shape)
print("A @ B =\n", A @ B, "\nshape", (A @ B).shape)
print("A.T =\n", A.T)

section("3. A neural network layer is a matrix times a vector")
rng = np.random.default_rng(0)
W = rng.normal(size=(4, 3)).round(2)     # 3 inputs -> 4 outputs
x = np.array([1.0, 0.5, -2.0])
bias = np.array([0.1, 0.1, 0.1, 0.1])
y = W @ x + bias
print("W =\n", W)
print("y = W x + b =", y.round(3))
relu = np.maximum(0, y)
print("after ReLU activation:", relu.round(3))

section("4. Identity and inverse")
M = np.array([[2.0, 1.0], [1.0, 3.0]])
print("M @ inv(M) =\n", (M @ np.linalg.inv(M)).round(10))
print("identity:\n", np.eye(2))

section("5. Solving a linear system: 2p + q = 5, p + 3q = 10")
solution = np.linalg.solve(M, np.array([5.0, 10.0]))
print("p, q =", solution.round(4))

# ---------------------------------------------------- gradient descent ---
section("6. Gradient descent: minimise f(x) = (x - 3)^2")
xv = 0.0
lr = 0.1
path = [xv]
for step in range(25):
    grad = 2 * (xv - 3)
    xv = xv - lr * grad
    path.append(xv)
print("start 0.0 -> after 25 steps x =", round(xv, 5), "(minimum at x = 3)")

fig, ax = plt.subplots(figsize=(6, 4))
xs = np.linspace(-1, 6, 200)
ax.plot(xs, (xs - 3) ** 2, label="f(x) = (x - 3)^2")
pts = np.array(path)
ax.plot(pts, (pts - 3) ** 2, "ro-", markersize=4, label="gradient descent steps")
ax.legend()
ax.set_title("Gradient descent")
fig.tight_layout()
fig.savefig(OUT / "gradient_descent.png", dpi=110)
plt.close(fig)

# ---------------------------------------------------------- probability ---
section("7. Probability by simulation")
rng = np.random.default_rng(42)
rolls = rng.integers(1, 7, size=100_000)
print("P(roll a 6) simulated:", round(float(np.mean(rolls == 6)), 4), "| exact:", round(1 / 6, 4))
print("P(roll even) simulated:", round(float(np.mean(rolls % 2 == 0)), 4))

two = rng.integers(1, 7, size=(100_000, 2)).sum(axis=1)
print("P(sum of two dice = 7):", round(float(np.mean(two == 7)), 4), "| exact:", round(6 / 36, 4))

section("8. Bayes' theorem: disease test")
p_sick = 0.01
p_pos_given_sick = 0.99
p_pos_given_healthy = 0.05
p_pos = p_pos_given_sick * p_sick + p_pos_given_healthy * (1 - p_sick)
p_sick_given_pos = p_pos_given_sick * p_sick / p_pos
print("P(positive) =", round(p_pos, 5))
print("P(sick | positive) =", round(p_sick_given_pos, 4), "(only about 17% because the disease is rare)")

section("9. Distributions")
normal = rng.normal(loc=0, scale=1, size=100_000)
within1 = np.mean(np.abs(normal) <= 1)
within2 = np.mean(np.abs(normal) <= 2)
print(f"normal: within 1 std = {within1:.3f} (about 0.68), within 2 std = {within2:.3f} (about 0.95)")
binom = rng.binomial(n=10, p=0.5, size=100_000)
print("binomial(10, 0.5): mean =", round(float(binom.mean()), 3), "(expected n*p = 5)")
print("expected value of a fair die:", round(sum(k * 1 / 6 for k in range(1, 7)), 3))

fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(normal, bins=60, density=True, alpha=0.7)
ax.set_title("Standard normal samples")
fig.tight_layout()
fig.savefig(OUT / "normal_distribution.png", dpi=110)
plt.close(fig)

# ------------------------------------------------------------ statistics ---
section("10. Descriptive statistics")
data = [4, 8, 6, 5, 3, 8, 9, 100]  # 100 is an outlier
arr = np.array(data, dtype=float)
print("data:", data)
print("mean:", round(st.mean(data), 3), "| median:", st.median(data), "| mode:", st.mode([4, 8, 6, 5, 3, 8, 9]))
print("sample stdev:", round(st.stdev(data), 3), "| numpy std (population):", round(float(arr.std()), 3))
q1, q2, q3 = np.percentile(arr, [25, 50, 75])
iqr = q3 - q1
outliers = arr[(arr < q1 - 1.5 * iqr) | (arr > q3 + 1.5 * iqr)]
print(f"Q1={q1}, Q2={q2}, Q3={q3}, IQR={iqr}, outliers={outliers.tolist()}")

section("11. Correlation")
hours = np.array([1, 2, 3, 4, 5, 6, 7, 8], dtype=float)
scores = np.array([50, 55, 58, 65, 66, 72, 75, 80], dtype=float)
print("correlation hours vs scores:", round(float(np.corrcoef(hours, scores)[0, 1]), 4))

section("12. Central limit theorem")
population = rng.exponential(scale=1.0, size=100_000)   # skewed, not normal
means = np.array([rng.choice(population, size=30).mean() for _ in range(2000)])
print("population skew is visible; means of 30 samples look normal.")
print("mean of sample means:", round(float(means.mean()), 3), "| std of sample means:", round(float(means.std()), 3))
print("theory: std / sqrt(30) =", round(float(population.std() / math.sqrt(30)), 3))

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].hist(population, bins=60)
axes[0].set_title("Population (exponential)")
axes[1].hist(means, bins=40)
axes[1].set_title("Means of samples of 30")
fig.tight_layout()
fig.savefig(OUT / "central_limit_theorem.png", dpi=110)
plt.close(fig)

section("13. Standardisation and MSE")
z = (scores - scores.mean()) / scores.std()
print("z-scores:", z.round(2), "| mean", round(float(z.mean()), 10), "std", round(float(z.std()), 4))
predictions = scores + np.array([2, -1, 3, 0, -2, 1, -3, 2], dtype=float)
mse = float(np.mean((scores - predictions) ** 2))
print("MSE =", round(mse, 3))

print("\nplots saved in:", OUT)

# ---------------------------------------------------------------------------
# TODO exercises:
# 1) Compute the cosine similarity between [1, 0] and [1, 1] by hand and with numpy.
# 2) Create two matrices of shapes (3, 4) and (4, 2), multiply them, and print the result shape.
# 3) Change the learning rate in section 6 to 0.01 and to 1.01. What happens?
# 4) Simulate P(getting at least one 6 in 4 rolls) and compare with 1 - (5/6)^4.
# 5) Write a function bayes(prior, sensitivity, false_positive_rate) and test it with a prior of 0.2.
# 6) Compute the variance of data with and without the outlier 100.
# ---------------------------------------------------------------------------

print("\nDone. Now try the TODO exercises at the bottom of this file.")
