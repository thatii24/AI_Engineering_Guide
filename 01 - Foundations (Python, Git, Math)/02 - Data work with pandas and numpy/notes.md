# Data work with pandas and numpy

Skill: Data work with pandas, numpy, and notebooks in VS Code

Companion practice file: practice_pandas_numpy.py
Installed on this PC: numpy 2.5.2, pandas 3.0.6, matplotlib 3.11.2

## 1. Why numpy and pandas?

- **numpy** gives fast n-dimensional arrays and math on whole arrays at once (vectorisation). Almost every ML library is built on it.
- **pandas** gives labelled tables (DataFrame) and columns (Series) on top of numpy: load CSVs, clean, filter, group and summarise data.

## 2. NumPy arrays

    import numpy as np

    a = np.array([1, 2, 3])
    b = np.array([[1, 2, 3],
                  [4, 5, 6]])

    a.shape      # (3,)
    b.shape      # (2, 3)  -> 2 rows, 3 columns
    b.ndim       # 2
    b.dtype      # int64
    b.size       # 6

Creating arrays:

    np.zeros((2, 3)); np.ones(4); np.full((2, 2), 7)
    np.arange(0, 10, 2)        # [0 2 4 6 8]
    np.linspace(0, 1, 5)       # [0. 0.25 0.5 0.75 1.]
    rng = np.random.default_rng(42)   # seeded = reproducible
    rng.normal(0, 1, size=5)
    rng.integers(0, 10, size=(2, 3))

### Vectorised operations

    a * 2          # [2 4 6]      element-wise, no loop needed
    a + a          # [2 4 6]
    a ** 2
    np.sqrt(a); np.exp(a); np.log(a)

Compare with Java: int[] needs a for-loop to double every element; numpy does it in one expression, in compiled C.

### Indexing, slicing, boolean masks

    b[0, 1]        # 2
    b[:, 0]        # first column [1 4]
    b[1, :]        # second row  [4 5 6]
    a[a > 1]       # values greater than 1
    b[b % 2 == 0]  # even values

Slices are **views**, not copies: c = a[:2]; c[0] = 99 also changes a. Use .copy() when you need independence.

### Aggregations and axes

    b.sum()            # all elements
    b.sum(axis=0)      # down the rows -> per column
    b.sum(axis=1)      # across columns -> per row
    b.mean(), b.std(), b.min(), b.max(), b.argmin(), b.argmax()

Memory trick: axis=0 collapses rows (result has one value per column); axis=1 collapses columns.

### Reshaping and broadcasting

    np.arange(6).reshape(2, 3)
    b.T                        # transpose
    b.flatten()
    b + np.array([10, 20, 30]) # broadcast a row across every row
    col = np.array([[100], [200]])
    b + col                    # broadcast a column across every column

Broadcasting rule: dimensions are compatible if they are equal or one of them is 1.

### Linear algebra

    u = np.array([1, 2, 3]); v = np.array([4, 5, 6])
    u @ v                 # dot product = 32
    A = np.array([[1, 2], [3, 4]])
    A @ A                 # matrix multiplication
    np.linalg.norm(u)     # vector length
    np.linalg.inv(A)      # inverse
    A.T

## 3. pandas Series and DataFrame

    import pandas as pd

    s = pd.Series([10, 20, 30], index=["a", "b", "c"])

    df = pd.DataFrame({
        "name": ["Ann", "Ben", "Cat"],
        "score": [88, 72, 95],
        "city": ["Colombo", "Kandy", "Colombo"],
    })

Loading and saving:

    df = pd.read_csv("data.csv")
    df.to_csv("out.csv", index=False)
    df = pd.read_json("data.json")
    df = pd.read_excel("data.xlsx")   # needs openpyxl (not installed here)

Inspecting:

    df.head(); df.tail(3)
    df.shape; df.columns; df.dtypes
    df.info()
    df.describe()          # count, mean, std, min, quartiles, max for numeric columns
    df["city"].value_counts()
    df["score"].unique(); df["score"].nunique()

## 4. Selecting data

    df["score"]                 # one column -> Series
    df[["name", "score"]]       # several columns -> DataFrame
    df.loc[0]                   # row by LABEL
    df.iloc[0]                  # row by POSITION
    df.loc[1:2, ["name"]]       # loc slices are inclusive of the end!
    df.iloc[1:2]                # iloc slices exclude the end

Filtering:

    df[df["score"] >= 80]
    df[(df["score"] >= 80) & (df["city"] == "Colombo")]   # use & | ~ with parentheses
    df[df["city"].isin(["Kandy", "Galle"])]
    df.query("score >= 80 and city == 'Colombo'")

## 5. Adding and changing columns

    df["passed"] = df["score"] >= 50
    df["score_scaled"] = (df["score"] - df["score"].mean()) / df["score"].std()
    df["grade"] = df["score"].apply(lambda x: "A" if x >= 90 else "B")
    df = df.rename(columns={"score": "marks"})
    df = df.drop(columns=["passed"])
    df = df.sort_values("marks", ascending=False)

## 6. Missing data

    df.isna().sum()                 # missing count per column
    df = df.dropna()                # drop rows with any missing value
    df["score"] = df["score"].fillna(df["score"].median())

## 7. Grouping and aggregation

    df.groupby("city")["score"].mean()
    df.groupby("city").agg(avg_score=("score", "mean"),
                           n=("score", "count"),
                           best=("score", "max"))
    pd.pivot_table(df, values="score", index="city", columns="passed", aggfunc="mean")

## 8. Combining tables

    pd.concat([df1, df2])                              # stack rows
    pd.merge(students, scores, on="student_id", how="left")   # like SQL JOIN

## 9. Simple plotting

    import matplotlib
    matplotlib.use("Agg")          # save to file without opening a window
    import matplotlib.pyplot as plt

    df["score"].hist()
    plt.savefig("hist.png")

## 10. Notebooks in VS Code

- Install the "Jupyter" extension in VS Code, and run: pip install notebook ipykernel (inside your .venv).
- Create a file ending in .ipynb, choose the Python kernel, write code in cells and press Shift+Enter.
- Notebooks are great for exploration; move finished logic into .py files so it is easy to test and version with Git.

## Common pitfalls

- Using and / or instead of & / | in pandas filters.
- Forgetting parentheses: df[df.a > 1 & df.b < 2] fails; write df[(df.a > 1) & (df.b < 2)].
- Chained assignment: df[df.a > 1]["b"] = 0 may not change df. Use df.loc[df.a > 1, "b"] = 0.
- Confusing loc (labels, inclusive) with iloc (positions, exclusive end).
- numpy slices are views: changing the slice changes the original.
- Reading numbers stored as text: check df.dtypes; convert with pd.to_numeric(df["x"], errors="coerce").
- Shape mismatch in broadcasting, e.g. (3, 1) + (3,) works but (3,) + (4,) fails.

## Self-check questions

1. What is the difference between a numpy array and a Python list?
2. For a (3, 4) array, what shape does arr.sum(axis=0) have?
3. How do you select rows where score > 80 and city is "Colombo"?
4. What is the difference between loc and iloc?
5. How do you fill missing values in a column with that column's median?
6. How do you compute the average score per city?

## What I learned

- 

## Questions

- 

## Resources I used

- pandas Getting started: https://pandas.pydata.org/docs/getting_started/
- NumPy quickstart: https://numpy.org/doc/stable/user/quickstart.html
- 

## Next steps

- Run practice_pandas_numpy.py and do its TODO exercises.
- Build projects/02 - Dataset analysis notebook.
