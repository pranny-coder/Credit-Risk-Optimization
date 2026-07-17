import pandas as pd
import numpy as np

# ==========================================================
# Load Dataset
# ==========================================================

df = pd.read_csv("Task4/Task 3 and 4_Loan_Data.csv")

# Keep only required columns
df = df[["fico_score", "default"]]

# Sort by FICO
df = df.sort_values("fico_score").reset_index(drop=True)

# ----------------------------------------------------------
# Number of Buckets
# ----------------------------------------------------------

NUM_BUCKETS = 10

# ----------------------------------------------------------
# Prefix sums for efficient DP
# ----------------------------------------------------------

scores = df["fico_score"].to_numpy()
defaults = df["default"].to_numpy()

n = len(df)

default_prefix = np.zeros(n + 1)
count_prefix = np.zeros(n + 1)

for i in range(n):
    default_prefix[i + 1] = default_prefix[i] + defaults[i]
    count_prefix[i + 1] = count_prefix[i] + 1


def bucket_cost(l, r):
    """
    Negative Log-Likelihood of bucket [l,r]
    """

    total = count_prefix[r + 1] - count_prefix[l]
    defaults = default_prefix[r + 1] - default_prefix[l]

    if total == 0:
        return 0

    p = defaults / total

    eps = 1e-10
    p = min(max(p, eps), 1 - eps)

    return -(
        defaults * np.log(p)
        +
        (total - defaults) * np.log(1 - p)
    )


# ----------------------------------------------------------
# Dynamic Programming
# ----------------------------------------------------------

INF = 1e18

dp = np.full((NUM_BUCKETS + 1, n), INF)

parent = np.zeros((NUM_BUCKETS + 1, n), dtype=int)

for i in range(n):
    dp[1][i] = bucket_cost(0, i)

for k in range(2, NUM_BUCKETS + 1):

    for i in range(k - 1, n):

        for j in range(k - 2, i):

            cost = dp[k - 1][j] + bucket_cost(j + 1, i)

            if cost < dp[k][i]:

                dp[k][i] = cost

                parent[k][i] = j

# ----------------------------------------------------------
# Recover Bucket Boundaries
# ----------------------------------------------------------

boundaries = []

idx = n - 1

k = NUM_BUCKETS

while k > 1:

    split = parent[k][idx]

    boundaries.append(scores[split])

    idx = split

    k -= 1

boundaries.reverse()

print("Bucket Boundaries:")

print(boundaries)

# ----------------------------------------------------------
# Rating Function
# ----------------------------------------------------------

def assign_rating(fico_score):

    rating = 1

    for boundary in boundaries:

        if fico_score > boundary:

            rating += 1

    return rating


# ----------------------------------------------------------
# Example
# ----------------------------------------------------------

fico = 720

rating = assign_rating(fico)

print(f"\nFICO Score : {fico}")

print(f"Rating : {rating}")