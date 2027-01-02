
# Day 09 - Deloitte Coding Interview Preparation

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Company](https://img.shields.io/badge/Company-Deloitte-green)
![Questions](https://img.shields.io/badge/Questions-10-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Tests](https://img.shields.io/badge/Tests-Passed-success)
![DSA](https://img.shields.io/badge/Focus-Data%20Structures%20%26%20Algorithms-purple)

## Overview

Welcome to Day 09 of the Top MNC Coding Interview
Preparation series.

This module focuses on Deloitte-style coding interview
practice using Python, covering mathematical problems,
arrays, strings, hashing, stacks, matrices, dynamic
programming, and algorithm optimization.

Each problem includes multiple solution approaches,
algorithm explanations, sample inputs and outputs,
complexity analysis, and test cases.

> Disclaimer: These are company-style interview practice
> questions. They are not verified official Deloitte
> interview questions.

---

## Learning Objectives

- Strengthen Python programming fundamentals.
- Improve mathematical problem-solving skills.
- Understand efficient array and string manipulation.
- Master hashing and frequency-based algorithms.
- Learn monotonic stack techniques.
- Understand matrix traversal.
- Apply dynamic programming to optimization problems.
- Learn two-pointer algorithms.
- Understand recursion and memoization.
- Compare brute-force and optimized solutions.
- Analyze time and space complexity.
- Develop reliable software testing practices.

---

## Coding Questions

| No. | Problem | Difficulty | Solution | Status |
|---|---|---|---|---|
| 01 | Armstrong Numbers in a Range | Easy | [Python](01_armstrong_numbers_in_range.py) | Completed |
| 02 | First Repeating Element | Easy | [Python](02_first_repeating_element.py) | Completed |
| 03 | Balanced Binary String | Easy | [Python](03_balanced_binary_string.py) | Completed |
| 04 | Missing and Repeating Number | Easy | [Python](04_missing_and_repeating_number.py) | Completed |
| 05 | Leaders in an Array | Easy | [Python](05_leaders_in_array.py) | Completed |
| 06 | Next Greater Element | Medium | [Python](06_next_greater_element.py) | Completed |
| 07 | Spiral Matrix Traversal | Medium | [Python](07_spiral_matrix_traversal.py) | Completed |
| 08 | Maximum Sum Increasing Subsequence | Medium | [Python](08_maximum_sum_increasing_subsequence.py) | Completed |
| 09 | Trapping Rain Water | Hard | [Python](09_trapping_rain_water.py) | Completed |
| 10 | Coin Change Problem | Medium | [Python](10_coin_change_problem.py) | Completed |

---

## Repository Structure

```text
Day-09-Deloitte/
|
|-- 01_armstrong_numbers_in_range.py
|-- 02_first_repeating_element.py
|-- 03_balanced_binary_string.py
|-- 04_missing_and_repeating_number.py
|-- 05_leaders_in_array.py
|-- 06_next_greater_element.py
|-- 07_spiral_matrix_traversal.py
|-- 08_maximum_sum_increasing_subsequence.py
|-- 09_trapping_rain_water.py
|-- 10_coin_change_problem.py
|-- README.md
```

---

## Detailed Problem Explanations

### 01. Armstrong Numbers in a Range

Find all Armstrong numbers within a specified
inclusive range.

An Armstrong number is equal to the sum of its
digits raised to the power of its number of digits.

Example:

```python
start = 100
end = 999

# Output:
[153, 370, 371, 407]
```

Concepts covered:

- Mathematical operations
- Digit extraction
- Recursion
- List comprehension
- Generators
- Precomputed digit powers
- Input validation

Recommended approach: Arithmetic digit extraction.

Complexity:

- Time: O(R * d)
- Auxiliary space: O(1), excluding output

R represents the range size.
d represents the maximum number of digits.

---

### 02. First Repeating Element

Find the repeating element whose first occurrence
has the smallest index.

Example:

```python
arr = [10, 5, 3, 4, 3, 5, 6]

# Output:
5
```

Concepts covered:

- Hash tables
- Dictionaries
- Sets
- Frequency counting
- Reverse traversal
- collections.Counter

Recommended approach: Reverse traversal with a set.

Complexity:

- Expected time: O(n)
- Auxiliary space: O(n)

---

### 03. Balanced Binary String

Check whether a binary string contains an equal
number of zeros and ones.

Example:

```python
binary_string = "010110"

# Output:
True
```

Concepts covered:

- String manipulation
- Character counting
- Running balance
- Prefix sums
- Hash maps
- Balanced substring counting

Recommended approach: Single-pass balance counter.

Complexity:

- Time: O(n)
- Auxiliary space: O(1)

---

### 04. Missing and Repeating Number

Given an array containing integers from 1 to n,
find the missing number and the repeating number.

Exactly one number is missing and exactly one
number appears twice.

Example:

```python
arr = [4, 3, 6, 2, 1, 1]

# Output (missing, repeating):
(5, 1)
```

Concepts covered:

- Frequency counting
- Hashing
- Mathematical formulas
- Sum and sum of squares
- XOR operations
- Array manipulation

Recommended approaches:

- Mathematical approach
- XOR approach

Complexity for valid input:

- Time: O(n)
- Auxiliary space: O(1)

Full input validation may require additional space.

---

### 05. Leaders in an Array

Find elements that are greater than or equal to
every element on their right, using the
non-strict leader definition.

Example:

```python
arr = [16, 17, 4, 3, 5, 2]

# Output:
[17, 5, 2]
```

Concepts covered:

- Array traversal
- Suffix maximum
- Reverse traversal
- Maximum tracking

Recommended approach: Right-to-left traversal.

Complexity:

- Time: O(n)
- Auxiliary space: O(1), excluding output

---

### 06. Next Greater Element

Find the first strictly greater element appearing
to the right of each array element.

Return -1 when no greater element exists.

Example:

```python
arr = [4, 5, 2, 25]

# Output:
[5, 25, 25, -1]
```

Concepts covered:

- Stack data structure
- Monotonic stacks
- Array traversal
- Brute-force comparison
- Algorithm optimization

Recommended approach: Monotonic stack.

Complexity:

- Time: O(n)
- Auxiliary space: O(n)

---

### 07. Spiral Matrix Traversal

Traverse a matrix in clockwise spiral order,
starting from its top-left element.

Example:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Output:
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

Concepts covered:

- Two-dimensional arrays
- Matrix traversal
- Boundary management
- Directional movement
- Index manipulation

Recommended approach: Four boundary pointers.

Complexity:

- Time: O(m * n)
- Auxiliary space: O(1), excluding output

---

### 08. Maximum Sum Increasing Subsequence

Find the maximum sum of a strictly increasing
subsequence while preserving the original order.

Example:

```python
arr = [1, 101, 2, 3, 100, 4, 5]

# Optimal subsequence:
[1, 2, 3, 100]

# Maximum sum:
106
```

Concepts covered:

- Recursion
- Memoization
- Bottom-up dynamic programming
- Reverse dynamic programming
- Fenwick trees
- Coordinate compression
- Subsequence reconstruction

Recommended approach: Bottom-up dynamic programming.

Complexity:

- Time: O(n^2)
- Auxiliary space: O(n)

Advanced approach: Fenwick tree.

- Expected time: O(n log n)
- Auxiliary space: O(n)

---

### 09. Trapping Rain Water

Calculate the total amount of rainwater trapped
between elevation bars.

Example:

```python
heights = [
    0, 1, 0, 2, 1, 0,
    1, 3, 2, 1, 2, 1
]

# Output:
6
```

Formula:

```text
water[i] = min(left_max[i], right_max[i]) - height[i]
```

Concepts covered:

- Two pointers
- Prefix maximum
- Suffix maximum
- Dynamic programming
- Monotonic stacks
- Water distribution
- Boundary tracking

Recommended approach: Two pointers.

Complexity:

- Time: O(n)
- Auxiliary space: O(1)

---

### 10. Coin Change Problem

Find the minimum number of coins required to form
a target amount using an unlimited supply of each
coin denomination.

Example:

```python
coins = [1, 2, 5]
amount = 11

# Optimal combination:
[1, 5, 5]

# Minimum coins:
3
```

Concepts covered:

- Recursion
- Memoization
- Dynamic programming
- Breadth-first search
- GCD optimization
- Greedy algorithms
- Backtracking
- Combination counting
- Solution reconstruction

Recommended approach: Bottom-up dynamic programming.

Complexity:

- Time: O(C * A)
- Auxiliary space: O(A)

C represents the number of coin denominations.
A represents the target amount.

---

## Complexity Summary

| Problem | Recommended Algorithm | Time | Auxiliary Space |
|---|---|---|---|
| Armstrong Numbers | Arithmetic | O(R * d) | O(1) |
| First Repeating Element | Hash Set | O(n) expected | O(n) |
| Balanced Binary String | Running Balance | O(n) | O(1) |
| Missing and Repeating Number | Mathematics / XOR | O(n) | O(1) |
| Leaders in Array | Reverse Traversal | O(n) | O(1) |
| Next Greater Element | Monotonic Stack | O(n) | O(n) |
| Spiral Matrix Traversal | Boundary Pointers | O(m * n) | O(1) |
| Maximum Sum Increasing Subsequence | Dynamic Programming | O(n^2) | O(n) |
| Trapping Rain Water | Two Pointers | O(n) | O(1) |
| Coin Change | Dynamic Programming | O(C * A) | O(A) |

Complexities exclude returned output storage unless
otherwise stated and assume standard unit-cost
arithmetic and valid input.

---

## Difficulty Distribution

| Difficulty | Questions | Percentage |
|---|---:|---:|
| Easy | 5 | 50% |
| Medium | 4 | 40% |
| Hard | 1 | 10% |
| Total | 10 | 100% |

---

## Data Structures Covered

- Arrays
- Strings
- Lists
- Dictionaries
- Sets
- Hash maps
- Stacks
- Queues
- Matrices
- Fenwick trees

---

## Algorithms Covered

- Brute Force
- Linear Traversal
- Reverse Traversal
- Frequency Counting
- Hashing
- Prefix and Suffix Maximum
- Two Pointers
- Monotonic Stack
- Matrix Boundary Traversal
- Recursion
- Memoization
- Dynamic Programming
- Breadth-First Search
- Backtracking
- Greedy Algorithms
- XOR
- Coordinate Compression
- GCD Optimization

---

## Python Standard Library

The solutions use Python's built-in functionality
and standard library modules where appropriate.

| Module | Purpose |
|---|---|
| collections | Counter and deque |
| functools | Memoization using lru_cache |
| itertools | Generating subsequences |
| math | Mathematical operations and GCD |
| random | Randomized testing |

No third-party packages are required.

---

## How to Run the Programs

### Requirements

- Python 3.8 or later
- Git or GitHub Codespaces (optional)
- A terminal or Python IDE

### Clone the Repository

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

### Navigate to Day 09

```bash
cd Top-MNC-Coding-Interview-Questions/Day-09-Deloitte
```

### Execute Individual Programs

```bash
python3 01_armstrong_numbers_in_range.py
python3 02_first_repeating_element.py
python3 03_balanced_binary_string.py
python3 04_missing_and_repeating_number.py
python3 05_leaders_in_array.py
python3 06_next_greater_element.py
python3 07_spiral_matrix_traversal.py
python3 08_maximum_sum_increasing_subsequence.py
python3 09_trapping_rain_water.py
python3 10_coin_change_problem.py
```

### Run All Programs

For macOS, Linux, or GitHub Codespaces:

```bash
for file in [0-9][0-9]_*.py; do
    echo "Running $file"
    python3 "$file" || exit 1
done
```

For Windows PowerShell:

```powershell
Get-ChildItem -Filter "*.py" | ForEach-Object {
    Write-Host "Running $($_.Name)"
    python $_.FullName

    if ($LASTEXITCODE -ne 0) {
        throw "Test failed: $($_.Name)"
    }
}
```

---

## Testing Strategy

The solutions include relevant combinations of:

- Standard input tests
- Empty input tests
- Single-element tests
- Duplicate element tests
- Boundary condition tests
- Negative number tests
- Invalid input tests
- Randomized verification
- Large input tests
- Cross-method verification
- Input mutation checks
- Algorithm reconstruction tests

Tests are implemented using Python assert statements.

Expected successful test output:

```text
All test cases passed!
```

---

## Interview Preparation Questions

### Python Fundamentals

1. What is the difference between a list and a tuple?
2. What is the difference between a set and a dictionary?
3. What is list comprehension?
4. What is a generator?
5. What is recursion?
6. What is memoization?
7. What is the purpose of lru_cache?
8. What is the difference between shallow and deep copying?

### Data Structures

1. What is a hash table?
2. How does a Python dictionary work?
3. What is a stack?
4. What is a queue?
5. What is a monotonic stack?
6. What is a Fenwick tree?
7. What is a two-dimensional array?
8. What is coordinate compression?

### Algorithms

1. What is dynamic programming?
2. What is the difference between top-down and bottom-up DP?
3. What are overlapping subproblems?
4. What is optimal substructure?
5. When should we use two pointers?
6. What is breadth-first search?
7. Why does the greedy coin change algorithm sometimes fail?
8. How does XOR help find missing numbers?
9. What is the difference between a substring and a subsequence?
10. How can we reconstruct an optimal DP solution?

### Complexity Analysis

1. What is Big O notation?
2. What is constant auxiliary space?
3. What is linear time complexity?
4. What is quadratic time complexity?
5. What is logarithmic time complexity?
6. What is exponential time complexity?
7. Why is an O(n) algorithm preferable to O(n^2)?
8. What is the difference between auxiliary and total space?

---

## Related Coding Practice

| Problem | Platform |
|---|---|
| Trapping Rain Water | [LeetCode 42](https://leetcode.com/problems/trapping-rain-water/) |
| Spiral Matrix | [LeetCode 54](https://leetcode.com/problems/spiral-matrix/) |
| Next Greater Element I | [LeetCode 496](https://leetcode.com/problems/next-greater-element-i/) |
| Next Greater Element II | [LeetCode 503](https://leetcode.com/problems/next-greater-element-ii/) |
| Coin Change | [LeetCode 322](https://leetcode.com/problems/coin-change/) |
| Coin Change II | [LeetCode 518](https://leetcode.com/problems/coin-change-ii/) |
| Longest Increasing Subsequence | [LeetCode 300](https://leetcode.com/problems/longest-increasing-subsequence/) |
| Set Mismatch | [LeetCode 645](https://leetcode.com/problems/set-mismatch/) |
| Contiguous Array | [LeetCode 525](https://leetcode.com/problems/contiguous-array/) |
| Split a String in Balanced Strings | [LeetCode 1221](https://leetcode.com/problems/split-a-string-in-balanced-strings/) |

---

## Day 09 Completion Checklist

- [x] Question 01 - Armstrong Numbers in a Range
- [x] Question 02 - First Repeating Element
- [x] Question 03 - Balanced Binary String
- [x] Question 04 - Missing and Repeating Number
- [x] Question 05 - Leaders in an Array
- [x] Question 06 - Next Greater Element
- [x] Question 07 - Spiral Matrix Traversal
- [x] Question 08 - Maximum Sum Increasing Subsequence
- [x] Question 09 - Trapping Rain Water
- [x] Question 10 - Coin Change Problem
- [x] Python programs tested
- [x] Complexity analysis documented
- [x] README documentation completed

---

## Overall MNC Coding Preparation Progress

| Day | Company | Questions | Status |
|---|---|---:|---|
| Day 01 | TCS | 10 | Completed |
| Day 02 | Infosys | 10 | Completed |
| Day 03 | Wipro | 10 | Completed |
| Day 04 | Accenture | 10 | Completed |
| Day 05 | Cognizant | 10 | Completed |
| Day 06 | Capgemini | 10 | Completed |
| Day 07 | HCLTech | 10 | Completed |
| Day 08 | Tech Mahindra | 10 | Completed |
| Day 09 | Deloitte | 10 | Completed |
| Day 10 | IBM | 10 | Upcoming |
| Day 11 | Amazon | 10 | Upcoming |
| Day 12 | Microsoft | 10 | Upcoming |
| Day 13 | Google | 10 | Upcoming |
| Day 14 | Oracle | 10 | Upcoming |
| Day 15 | Adobe | 10 | Upcoming |

### Overall Statistics

- Total planned questions: 150
- Completed questions: 90
- Remaining questions: 60
- Completed company modules: 9
- Remaining company modules: 6
- Overall completion: 60%

![Progress](https://img.shields.io/badge/Overall%20Progress-60%25-brightgreen)

---

## Skills Developed

- Python Programming
- Data Structures and Algorithms
- Mathematical Problem Solving
- Dynamic Programming
- Algorithm Optimization
- Software Testing
- Debugging
- Complexity Analysis
- Technical Interview Preparation
- Git and GitHub
- Technical Documentation

---

## Author

**James Alladi**

Python | Full Stack Development | Artificial Intelligence |
Machine Learning | Data Structures and Algorithms

- GitHub: https://github.com/JAMESAlladi
- Repository: https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions

---

## Navigation

- [Main Repository](../README.md)
- [Previous Day - Tech Mahindra](../Day-08-Tech-Mahindra/)
- Next Day - IBM (Upcoming)

---

## Conclusion

Day 09 completes ten Deloitte-style coding interview
practice problems covering mathematical algorithms,
arrays, strings, hashing, stacks, matrices, and dynamic
programming.

The objective is to develop strong problem-solving
skills by understanding multiple approaches, evaluating
their complexities, and testing their correctness.

**Day 09 Completed - 10/10 Questions**

**90/150 Coding Questions Completed**

**Next: Day 10 - IBM Coding Interview Preparation**

Keep Learning. Keep Coding. Keep Improving.
