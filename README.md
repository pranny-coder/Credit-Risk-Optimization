# Credit Risk Optimization using Dynamic Programming

## Overview

This project optimally groups borrowers into credit rating buckets based on their **FICO scores** and **loan default history**. Instead of using manually chosen score ranges, it employs **Dynamic Programming** to determine bucket boundaries that minimize the **Negative Log-Likelihood (NLL)** of defaults within each bucket.

The resulting buckets provide a statistically meaningful credit rating system that can be used in credit risk assessment, loan pricing, and portfolio management.

---

## Features

* Reads loan data containing **FICO scores** and **default labels**
* Sorts borrowers by FICO score
* Computes efficient prefix sums for fast range queries
* Uses **Dynamic Programming** to find globally optimal bucket boundaries
* Minimizes **Negative Log-Likelihood (NLL)** within each bucket
* Automatically assigns a credit rating based on learned bucket boundaries
* Supports configurable number of credit rating buckets

---

## Dataset

The dataset should contain the following columns:

| Column       | Description                              |
| ------------ | ---------------------------------------- |
| `fico_score` | Borrower's FICO credit score             |
| `default`    | Loan default indicator (0 = No, 1 = Yes) |

Example:

| fico_score | default |
| ---------- | ------- |
| 610        | 1       |
| 645        | 0       |
| 690        | 0       |
| 725        | 1       |

---

## Algorithm

### Step 1: Data Preparation

* Load the dataset
* Select only the required columns
* Sort borrowers by FICO score

### Step 2: Prefix Sum Computation

Prefix sums are computed for:

* Number of borrowers
* Number of defaults

This allows constant-time computation of default statistics for any score interval.

### Step 3: Bucket Cost

Each candidate bucket is evaluated using the **Negative Log-Likelihood**:

* Estimate default probability inside the bucket.
* Compute the likelihood of observed defaults.
* Lower NLL indicates a better grouping.

### Step 4: Dynamic Programming Optimization

Dynamic Programming searches all valid bucket partitions and finds the globally optimal split.

State definition:

* **dp[k][i]** = Minimum NLL using the first **i** borrowers divided into **k** buckets.

Parent pointers are stored to reconstruct the optimal bucket boundaries.

### Step 5: Rating Assignment

Once optimal boundaries are found, any new FICO score is mapped to its corresponding credit rating.

---

## Project Structure

```text
Credit-Risk-Optimization/
│
├── Task4/
│   └── Task 3 and 4_Loan_Data.csv
│
├── credit_risk_optimization.py
├── README.md
└── requirements.txt
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Credit-Risk-Optimization.git
cd Credit-Risk-Optimization
```

Install dependencies:

```bash
pip install pandas numpy
```

---

## Usage

Run the program:

```bash
python credit_risk_optimization.py
```

Example output:

```text
Bucket Boundaries:
[602, 631, 658, 683, 704, 724, 742, 761, 785]

FICO Score : 720
Rating : 6
```

---

## Technologies Used

* Python
* NumPy
* Pandas
* Dynamic Programming
* Maximum Likelihood Estimation
* Credit Risk Analytics

---

## Applications

* Credit scoring
* Loan underwriting
* Banking risk management
* Credit rating optimization
* Financial analytics
* Portfolio segmentation

---

## Future Improvements

* Divide-and-Conquer DP optimization for faster execution
* Automatic selection of the optimal number of buckets
* Interactive visualization of bucket boundaries
* Probability of Default (PD) estimation for each bucket
* Integration with machine learning credit scoring models
* Performance evaluation using ROC-AUC and calibration metrics

---

## Key Concepts

* Dynamic Programming
* Prefix Sum Optimization
* Negative Log-Likelihood
* Credit Risk Modeling
* Credit Rating Bucketing
* Probability Estimation

---

## Author

**Pranav Thobhani**

Computer Science Student at BITS Pilani, Hyderabad Campus

Interested in Quantitative Finance, Machine Learning, Algorithms, and Credit Risk Modeling.
