# Math essentials

Skill: Math essentials: linear algebra intuition, probability, and basic statistics

Companion practice file: practice_math.py (numpy, matplotlib and the standard library; sympy is also installed)
Goal: build intuition for the math that shows up in machine learning, not formal proofs.

## Part A - Linear algebra

### A1. Scalars, vectors, matrices, tensors

- **Scalar**: a single number, e.g. 3.5
- **Vector**: an ordered list of numbers, e.g. [2, 5, 1]. A data point with 3 features is a vector in 3D.
- **Matrix**: a table of numbers with rows and columns, e.g. a dataset with n rows (samples) and d columns (features).
- **Tensor**: the general name; a scalar is rank 0, a vector rank 1, a matrix rank 2, an image batch (batch, height, width, channels) is rank 4.

    import numpy as np
    v = np.array([2, 5, 1])
    M = np.array([[1, 2], [3, 4], [5, 6]])   # shape (3, 2)

### A2. Vector operations

    a = np.array([1, 2]); b = np.array([3, 4])
    a + b          # [4, 6]
    3 * a          # [3, 6]

**Dot product**: a · b = sum(a_i * b_i) = |a| |b| cos(theta)

    np.dot(a, b)   # 1*3 + 2*4 = 11

Intuition: the dot product measures how much two vectors point in the same direction. It is the core of similarity (cosine similarity in embeddings) and of a neuron: output = w · x + bias.

**Length (norm)**: |a| = sqrt(sum(a_i^2))

    np.linalg.norm(a)   # sqrt(5)

**Cosine similarity**:

    cos = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

1 = same direction, 0 = perpendicular, -1 = opposite.

**Distance** between two points: |a - b|

    np.linalg.norm(a - b)

### A3. Matrix operations

    A @ B          # matrix multiplication
    A.T            # transpose (swap rows and columns)

Matrix multiplication: (m x n) @ (n x p) = (m x p). The inner dimensions must match.

Intuition: multiplying a vector by a matrix transforms it (rotate, scale, stretch). A neural network layer is y = W x + b.

    W = np.random.default_rng(0).normal(size=(4, 3))  # 3 inputs -> 4 outputs
    x = np.array([1.0, 0.5, -2.0])
    y = W @ x                                         # shape (4,)

**Identity matrix** I: A @ I = A. **Inverse** A^-1: A @ A^-1 = I (only for square matrices with non-zero determinant).

### A4. Useful ideas (intuition only)

- **Linear combination**: a weighted sum of vectors, c1 v1 + c2 v2.
- **Rank**: how many independent directions a matrix contains.
- **Eigenvectors**: directions that a matrix only stretches, A v = lambda v (used in PCA).

## Part B - Calculus intuition (short)

- A **derivative** is the slope: how fast f(x) changes when x changes a little.
- A **gradient** is the vector of partial derivatives; it points in the direction of steepest increase.
- **Gradient descent**: repeatedly step against the gradient to minimise a loss:

    x = x - learning_rate * gradient(x)

Example: minimise f(x) = (x - 3)^2, derivative f'(x) = 2(x - 3).

    x = 0.0
    for _ in range(20):
        x = x - 0.1 * 2 * (x - 3)
    # x approaches 3

## Part C - Probability

### C1. Basics

- Probability of an event: P(A) between 0 and 1.
- Complement: P(not A) = 1 - P(A).
- Fair die: P(rolling a 6) = 1/6.

### C2. Joint, conditional, independence

- **Joint**: P(A and B)
- **Conditional**: P(A | B) = P(A and B) / P(B)  ("probability of A given B")
- **Independent** events: P(A and B) = P(A) P(B)
- **Mutually exclusive**: P(A or B) = P(A) + P(B); in general P(A or B) = P(A) + P(B) - P(A and B)

### C3. Bayes' theorem

    P(A | B) = P(B | A) P(A) / P(B)

Example: a disease affects 1% of people. A test is 99% accurate for sick people and gives 5% false positives for healthy people. If you test positive:

    P(sick | positive) = (0.99 * 0.01) / (0.99 * 0.01 + 0.05 * 0.99) = about 0.167

So only about 17%! Base rates matter. Naive Bayes classifiers and many ML ideas use Bayes' theorem.

### C4. Random variables and distributions

- **Bernoulli**: one yes/no trial with probability p.
- **Binomial**: number of successes in n independent trials.
- **Uniform**: every value in a range equally likely.
- **Normal (Gaussian)**: bell curve defined by mean mu and standard deviation sigma. About 68% of values lie within 1 sigma, 95% within 2 sigma, 99.7% within 3 sigma.

    rng = np.random.default_rng(42)
    rng.normal(0, 1, size=1000)
    rng.binomial(n=10, p=0.5, size=1000)

- **Expected value** E[X] = sum(x * P(x)): the long-run average.
- **Variance** = E[(X - E[X])^2]; **standard deviation** = sqrt(variance).

## Part D - Statistics

### D1. Describing data

    import statistics as st
    data = [4, 8, 6, 5, 3, 8, 9]
    st.mean(data)      # average
    st.median(data)    # middle value (robust to outliers)
    st.mode(data)      # most frequent
    st.variance(data)  # sample variance (divides by n - 1)
    st.stdev(data)

numpy: np.mean, np.median, np.var, np.std (numpy divides by n by default; use ddof=1 for sample variance).

Percentiles and quartiles: np.percentile(data, [25, 50, 75]). The IQR = Q3 - Q1; values below Q1 - 1.5 IQR or above Q3 + 1.5 IQR are often treated as outliers.

### D2. Correlation

Pearson correlation r is between -1 and 1 and measures linear relationship.

    np.corrcoef(x, y)[0, 1]

Correlation is not causation.

### D3. Sampling and the central limit theorem

Averages of many random samples are approximately normally distributed, even if the original data is not. This is why the normal distribution appears everywhere.

### D4. Standardisation

    z = (x - mean) / std

Puts features on a common scale (mean 0, std 1), which helps many ML algorithms.

### D5. Loss functions you will meet

- Mean squared error (regression): MSE = (1/n) sum((y_i - y_hat_i)^2)
- Cross-entropy (classification): measures how surprised the model is by the true labels.

## Common pitfalls

- Matrix shapes that do not line up for multiplication.
- Confusing element-wise product a * b with dot product a @ b.
- Using the population vs sample variance without noticing (ddof).
- Forgetting that the median is better than the mean when there are outliers.
- Ignoring base rates when interpreting conditional probabilities.
- Dividing by zero when normalising a constant feature.

## Self-check questions

1. Compute the dot product of [1, 2, 3] and [4, 5, 6] by hand.
2. If A has shape (5, 3) and B has shape (3, 2), what is the shape of A @ B? Can you compute B @ A?
3. What does a cosine similarity close to 1 mean for two embedding vectors?
4. Explain conditional probability P(A | B) in your own words.
5. When is the median a better summary than the mean?
6. What does one step of gradient descent do, and what does the learning rate control?

## What I learned

- 

## Questions

- 

## Resources I used

- 3Blue1Brown, Essence of linear algebra: https://www.3blue1brown.com/topics/linear-algebra
- Khan Academy statistics and probability: https://www.khanacademy.org/math/statistics-probability
- 

## Next steps

- Run practice_math.py and complete its TODO exercises.
