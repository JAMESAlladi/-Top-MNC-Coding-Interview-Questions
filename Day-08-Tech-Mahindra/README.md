
# Day 08 - Tech Mahindra Coding Interview Questions

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Company](https://img.shields.io/badge/Company-Tech%20Mahindra-red)
![Questions](https://img.shields.io/badge/Questions-10%2F10-brightgreen)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy%20%7C%20Medium-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)
![DSA](https://img.shields.io/badge/Focus-Data%20Structures%20%26%20Algorithms-purple)
![Testing](https://img.shields.io/badge/Testing-Python%20Assertions-green)
![Progress](https://img.shields.io/badge/Overall%20Progress-53.33%25-blue)

---

## Overview

Day 08 of the Top MNC Coding Interview Questions
series focuses on Tech Mahindra-style coding
interview preparation using Python.

This module contains 10 coding problems covering
mathematical algorithms, number systems, string
manipulation, sorting, arrays, greedy algorithms,
hashing, binary search and dynamic programming.

Each Python file includes:

- Problem-solving approaches
- Multiple Python implementations
- Optimized algorithms
- Sample inputs and outputs
- Assertion-based testing
- Edge case handling
- Time and space complexity analysis
- Algorithm explanations
- Additional practice functions

> Disclaimer: These are company-style interview
> practice questions, not verified official or
> previously asked Tech Mahindra interview questions.

---

## Table of Contents

- [Coding Questions](#coding-questions)
- [Repository Structure](#repository-structure)
- [Problem Explanations](#problem-explanations)
- [Complexity Analysis](#complexity-analysis)
- [Sample Inputs and Outputs](#sample-inputs-and-outputs)
- [Technical Concepts](#technical-concepts)
- [Interview Questions and Answers](#interview-questions-and-answers)
- [Testing](#testing)
- [How to Run](#how-to-run)
- [Learning Outcomes](#learning-outcomes)
- [Preparation Roadmap](#preparation-roadmap)
- [Author](#author)

---

## Coding Questions

| No. | Coding Problem | Difficulty | Status |
|---|---|---|---|
| 01 | [Check Perfect Square](01_perfect_square.py) | Easy | Completed |
| 02 | [Check Spy Number](02_spy_number.py) | Easy | Completed |
| 03 | [Convert Decimal to Octal](03_decimal_to_octal.py) | Easy | Completed |
| 04 | [Find Sum of Prime Numbers](04_sum_of_prime_numbers.py) | Easy | Completed |
| 05 | [Check Valid Palindrome](05_valid_palindrome.py) | Easy | Completed |
| 06 | [Counting Sort](06_counting_sort.py) | Medium | Completed |
| 07 | [Sort Array of 0s, 1s and 2s](07_sort_zeros_ones_twos.py) | Medium | Completed |
| 08 | [Find Triplets With Zero Sum](08_three_sum.py) | Medium | Completed |
| 09 | [Container With Most Water](09_container_with_most_water.py) | Medium | Completed |
| 10 | [Longest Increasing Subsequence](10_longest_increasing_subsequence.py) | Medium | Completed |

---

## Repository Structure

```text
Day-08-Tech-Mahindra/
│
├── 01_perfect_square.py
├── 02_spy_number.py
├── 03_decimal_to_octal.py
├── 04_sum_of_prime_numbers.py
├── 05_valid_palindrome.py
├── 06_counting_sort.py
├── 07_sort_zeros_ones_twos.py
├── 08_three_sum.py
├── 09_container_with_most_water.py
├── 10_longest_increasing_subsequence.py
└── README.md
```

---

## Problem Explanations

### 01. Check Perfect Square

Determine whether an integer is a perfect square.

A number is a perfect square when it can be
expressed as the square of an integer.

Example:

```text
Input: 49
Output: True

Explanation: 7 × 7 = 49
```

Recommended approach: Binary Search.

```python
def is_perfect_square(n):
    if n < 0:
        return False

    left, right = 0, n

    while left <= right:
        middle = (left + right) // 2
        square = middle * middle

        if square == n:
            return True

        if square < n:
            left = middle + 1
        else:
            right = middle - 1

    return False
```

Time Complexity: O(log(n + 1))  
Auxiliary Space: O(1)

---

### 02. Check Spy Number

A positive integer is a Spy Number when the sum
of its digits equals the product of its digits.

Example:

```text
Input: 1124

Digit Sum = 1 + 1 + 2 + 4 = 8
Digit Product = 1 × 1 × 2 × 4 = 8

Output: True
```

Recommended approach: Arithmetic digit extraction.

```python
def is_spy_number(n):
    if n <= 0:
        return False

    digit_sum = 0
    digit_product = 1

    while n > 0:
        digit = n % 10

        digit_sum += digit
        digit_product *= digit

        n //= 10

    return digit_sum == digit_product
```

Time Complexity: O(d)  
Auxiliary Space: O(1)

Here, d represents the number of decimal digits.

---

### 03. Convert Decimal to Octal

Convert a nonnegative decimal integer into its
base-8 representation.

Example:

```text
Input: 83
Output: 123

83 ÷ 8 = 10, remainder 3
10 ÷ 8 = 1, remainder 2
1 ÷ 8 = 0, remainder 1

Read the remainders in reverse order: 123
```

Recommended approach: Repeated division.

```python
def decimal_to_octal(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    if n == 0:
        return "0"

    digits = []

    while n > 0:
        n, remainder = divmod(n, 8)
        digits.append(str(remainder))

    return "".join(reversed(digits))
```

Time Complexity: O(d)  
Space Complexity: O(d)

Here, d represents the number of octal digits.

---

### 04. Find Sum of Prime Numbers

Calculate the sum of all prime numbers from
2 through a given integer n, inclusive.

Example:

```text
Input: 10

Prime Numbers: 2, 3, 5, 7

Output: 17
```

Recommended approach: Sieve of Eratosthenes.

```python
from math import isqrt


def sum_of_primes(n):
    if n < 2:
        return 0

    prime = [True] * (n + 1)

    prime[0] = prime[1] = False

    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            for multiple in range(p * p, n + 1, p):
                prime[multiple] = False

    return sum(
        i for i in range(2, n + 1)
        if prime[i]
    )
```

Time Complexity: O(n log log n)  
Auxiliary Space: O(n)

---

### 05. Check Valid Palindrome

Determine whether a string reads the same
forward and backward after ignoring
non-alphanumeric characters and letter case.

Example:

```text
Input: "A man, a plan, a canal: Panama"

Normalized String:
amanaplanacanalpanama

Output: True
```

Recommended approach: Two Pointers.

```python
def is_valid_palindrome(text):
    left = 0
    right = len(text) - 1

    while left < right:
        if not text[left].isalnum():
            left += 1
            continue

        if not text[right].isalnum():
            right -= 1
            continue

        if text[left].lower() != text[right].lower():
            return False

        left += 1
        right -= 1

    return True
```

Time Complexity: O(n)  
Auxiliary Space: O(1)

---

### 06. Counting Sort

Sort an integer array by counting the
occurrences of each value.

Counting Sort is particularly useful when
the range of input values is relatively small.

Example:

```text
Input: [4, 2, 2, 8, 3, 3, 1]

Output: [1, 2, 2, 3, 3, 4, 8]
```

Recommended approach: Frequency array with offset.

```python
def counting_sort(arr):
    if not arr:
        return []

    minimum = min(arr)
    maximum = max(arr)

    counts = [0] * (maximum - minimum + 1)

    for number in arr:
        counts[number - minimum] += 1

    result = []

    for index, count in enumerate(counts):
        result.extend([index + minimum] * count)

    return result
```

Time Complexity: O(n + k)  
Extra Space: O(n + k), including output

Where k = maximum - minimum + 1.

Avoid Counting Sort when the value range
is extremely large compared with the input size.

---

### 07. Sort Array of 0s, 1s and 2s

Sort an array containing only 0, 1 and 2
without using a built-in sorting function.

Example:

```text
Input: [2, 0, 2, 1, 1, 0]

Output: [0, 0, 1, 1, 2, 2]
```

Recommended approach: Dutch National Flag Algorithm.

```python
def sort_012(arr):
    if any(number not in (0, 1, 2) for number in arr):
        raise ValueError("Only 0, 1 and 2 are allowed")

    low = 0
    middle = 0
    high = len(arr) - 1

    while middle <= high:
        if arr[middle] == 0:
            arr[low], arr[middle] = arr[middle], arr[low]

            low += 1
            middle += 1

        elif arr[middle] == 1:
            middle += 1

        else:
            arr[middle], arr[high] = arr[high], arr[middle]

            high -= 1

    return arr
```

Time Complexity: O(n)  
Auxiliary Space: O(1)

This implementation modifies the input array.

When recording swap statistics, self-swaps
should be excluded if that is the documented
definition of a swap.

---

### 08. Find Triplets With Zero Sum

Find all unique triplets whose sum equals zero.

Example:

```text
Input: [-1, 0, 1, 2, -1, -4]

Output:
[[-1, -1, 2], [-1, 0, 1]]
```

Recommended approach: Sorting and Two Pointers.

```python
def three_sum(arr):
    nums = sorted(arr)
    result = []

    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        if nums[i] > 0:
            break

        left = i + 1
        right = len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total == 0:
                result.append([
                    nums[i], nums[left], nums[right]
                ])

                left += 1
                right -= 1

                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

            elif total < 0:
                left += 1

            else:
                right -= 1

    return result
```

Time Complexity: O(n²)  
Extra Space: O(n + t), including output

Where t is the number of unique triplets.

---

### 09. Container With Most Water

Find two vertical lines that form a container
with the maximum possible water area.

Formula:

```text
Area = min(height[left], height[right])
       × (right - left)
```

Example:

```text
Input: [1, 8, 6, 2, 5, 4, 8, 3, 7]

Best Left Index: 1
Best Right Index: 8

Width = 7
Effective Height = 7

Maximum Area = 49
```

Recommended approach: Greedy Two Pointers.

```python
def max_area(heights):
    left = 0
    right = len(heights) - 1

    maximum = 0

    while left < right:
        area = (
            min(heights[left], heights[right])
            * (right - left)
        )

        maximum = max(maximum, area)

        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return maximum
```

Time Complexity: O(n)  
Auxiliary Space: O(1)

The input must not be sorted because the
original positions determine the container width.

---

### 10. Longest Increasing Subsequence

Find the length of the longest strictly
increasing subsequence in an integer array.

Example:

```text
Input: [10, 9, 2, 5, 3, 7, 101, 18]

Longest Increasing Subsequence:
[2, 3, 7, 18]

LIS Length: 4

Longest Decreasing Subsequence:
[10, 9, 5, 3]

LDS Length: 4
```

Recommended approach: Binary Search.

```python
from bisect import bisect_left


def longest_increasing_subsequence(arr):
    tails = []

    for number in arr:
        position = bisect_left(tails, number)

        if position == len(tails):
            tails.append(number)
        else:
            tails[position] = number

    return len(tails)
```

Time Complexity: O(n log n) worst case  
Auxiliary Space: O(n) worst case

The tails array maintains the smallest known
ending values for increasing subsequences.

It is not necessarily an actual subsequence.

Parent pointers can be used to reconstruct
a valid longest increasing subsequence.

---

## Complexity Analysis

| Problem | Recommended Algorithm | Time | Extra Space |
|---|---|---|---|
| Perfect Square | Binary Search | O(log(n+1)) | O(1) |
| Spy Number | Digit Extraction | O(d) | O(1) |
| Decimal to Octal | Repeated Division | O(d) | O(d) |
| Sum of Primes | Sieve of Eratosthenes | O(n log log n) | O(n) |
| Valid Palindrome | Two Pointers | O(n) | O(1) |
| Counting Sort | Frequency Array | O(n+k) | O(n+k) |
| Sort 0s, 1s and 2s | Dutch National Flag | O(n) | O(1) |
| Three Sum | Sorting + Two Pointers | O(n²) | O(n+t) |
| Container With Most Water | Greedy Two Pointers | O(n) | O(1) |
| Longest Increasing Subsequence | Binary Search | O(n log n) | O(n) |

### Complexity Notation

- n: Input size or numerical limit, depending on the problem.
- d: Number of digits in the relevant base.
- k: Range of values in Counting Sort.
- t: Number of unique output triplets.

Space estimates include output where stated.

Arithmetic complexity assumes unit-cost
integer operations. Very large Python integers
may require additional processing time.

---

## Sample Inputs and Outputs

| Question | Sample Input | Expected Output |
|---|---|---|
| Perfect Square | 49 | True |
| Spy Number | 1124 | True |
| Decimal to Octal | 83 | "123" |
| Sum of Primes | 10 | 17 |
| Valid Palindrome | "A man, a plan, a canal: Panama" | True |
| Counting Sort | [4,2,2,8,3,3,1] | [1,2,2,3,3,4,8] |
| Sort 012 | [2,0,2,1,1,0] | [0,0,1,1,2,2] |
| Three Sum | [-1,0,1,2,-1,-4] | [[-1,-1,2],[-1,0,1]] |
| Container With Most Water | [1,8,6,2,5,4,8,3,7] | 49 |
| LIS | [10,9,2,5,3,7,101,18] | 4 |

---

## Technical Concepts

### Mathematical Algorithms

- Perfect squares
- Integer square roots
- Digit extraction
- Prime numbers
- Sieve of Eratosthenes
- Number system conversion
- Modulo and integer division

### Data Structures

- Arrays
- Lists
- Dictionaries
- Hash sets
- Frequency arrays

### Algorithmic Techniques

- Brute Force
- Binary Search
- Two Pointers
- Three Pointers
- Greedy Algorithms
- Recursion
- Memoization
- Dynamic Programming
- Space-Optimized Tabulation
- Dutch National Flag Algorithm
- Subsequence Reconstruction

### Python Standard Library

| Module | Purpose |
|---|---|
| math | Integer square roots and mathematical operations |
| bisect | Binary search and insertion positions |
| functools | Memoization and functional programming |
| itertools | Combinations and brute-force verification |
| random | Reproducible randomized testing |

---

## Interview Questions and Answers

### Q1. What is a perfect square?

A nonnegative integer that is the square
of another integer.

### Q2. What is a Spy Number?

A positive integer whose digit sum equals
its digit product.

### Q3. What is the base of the octal number system?

Base 8. It uses digits from 0 through 7.

### Q4. What is the Sieve of Eratosthenes?

An efficient algorithm for finding prime
numbers up to a specified limit.

### Q5. What is a palindrome?

A sequence that reads the same forward
and backward under the defined comparison rules.

### Q6. Is Counting Sort a comparison-based algorithm?

No. It sorts elements using their frequencies.

### Q7. When is Counting Sort inefficient?

When the range of possible values is
very large relative to the array size.

### Q8. What is the Dutch National Flag Algorithm?

A three-pointer partitioning algorithm
commonly used to sort arrays containing
only three distinct values.

### Q9. What is the time complexity of the
Dutch National Flag Algorithm?

O(n) time and O(1) auxiliary space.

### Q10. What is the 3Sum problem?

Finding unique triplets whose sum equals zero.

### Q11. How can duplicate triplets be avoided?

Sort the input and skip duplicate fixed
elements and duplicate pointer values.

### Q12. Why move the shorter boundary in
Container With Most Water?

The shorter boundary limits the area.
Keeping it while reducing the width cannot
produce a larger area.

### Q13. What is Dynamic Programming?

An algorithmic technique that solves
problems by storing and reusing solutions
to smaller overlapping subproblems.

### Q14. What is the difference between a
subarray and a subsequence?

A subarray contains contiguous elements.

A subsequence preserves relative order
but may skip elements.

### Q15. Why use bisect_left for strict LIS?

It finds the first value greater than or
equal to the current number, preventing
equal values from extending the subsequence.

### Q16. What is the difference between
memoization and tabulation?

Memoization uses top-down recursion
with cached results.

Tabulation builds solutions bottom-up.

### Q17. Can the LIS tails array always
be returned as the actual subsequence?

No. Additional index tracking and parent
pointers are needed for reliable reconstruction.

---

## Testing

The Python implementations use assertion-based
tests to verify algorithm correctness.

### Test Categories

- Normal inputs
- Empty arrays
- Single-element arrays
- Duplicate elements
- Negative integers where supported
- Zero values
- Already sorted arrays
- Reverse sorted arrays
- Invalid inputs where applicable
- Large input cases for efficient algorithms
- Randomized comparisons where implemented

### Example Assertions

```python
assert is_perfect_square(49) is True
assert is_perfect_square(50) is False

assert is_spy_number(1124) is True

assert decimal_to_octal(83) == "123"

assert sum_of_primes(10) == 17

assert is_valid_palindrome("Race car") is True

assert counting_sort([4, 2, 1]) == [1, 2, 4]

assert sort_012([2, 0, 1]) == [0, 1, 2]

assert three_sum([-1, 0, 1]) == [[-1, 0, 1]]

assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49

assert longest_increasing_subsequence(
    [10, 9, 2, 5, 3, 7, 101, 18]
) == 4
```

These assertions illustrate the recommended
implementations documented above.

The individual Python files contain their
own executable test cases.

### Testing Status

All ten question files have been tested
successfully during Day 08 preparation,
as recorded by the repository author.

---

## How to Run

### Using GitHub

1. Open the main repository.
2. Navigate to Day-08-Tech-Mahindra.
3. Select a Python file.
4. Review the problem and implementation.
5. Study the test cases and complexity analysis.

GitHub's normal file viewer displays source
code but does not execute Python programs.

### Using GitHub Codespaces

Open a Codespace for the repository.

Run an individual Python file:

```bash
python Day-08-Tech-Mahindra/01_perfect_square.py
```

Run the 3Sum problem:

```bash
python Day-08-Tech-Mahindra/08_three_sum.py
```

Run the Longest Increasing Subsequence problem:

```bash
python Day-08-Tech-Mahindra/10_longest_increasing_subsequence.py
```

### Running All Day 08 Python Files

From the repository root in a Bash terminal:

```bash
for file in Day-08-Tech-Mahindra/*.py; do
    echo "Running $file"
    python "$file" || exit 1
done
```

### Requirements

- Python 3.8 or later
- GitHub account for repository management
- No third-party Python libraries required
  for the recommended implementations

---

## Additional Coding Practice

| Problem | Platform |
|---|---|
| Valid Perfect Square | [LeetCode 367](https://leetcode.com/problems/valid-perfect-square/) |
| Valid Palindrome | [LeetCode 125](https://leetcode.com/problems/valid-palindrome/) |
| Count Primes | [LeetCode 204](https://leetcode.com/problems/count-primes/) |
| Sort Colors | [LeetCode 75](https://leetcode.com/problems/sort-colors/) |
| Three Sum | [LeetCode 15](https://leetcode.com/problems/3sum/) |
| Three Sum Closest | [LeetCode 16](https://leetcode.com/problems/3sum-closest/) |
| Container With Most Water | [LeetCode 11](https://leetcode.com/problems/container-with-most-water/) |
| Longest Increasing Subsequence | [LeetCode 300](https://leetcode.com/problems/longest-increasing-subsequence/) |
| Number of Longest Increasing Subsequence | [LeetCode 673](https://leetcode.com/problems/number-of-longest-increasing-subsequence/) |

Note: Count Primes is a related practice
problem, not the same as Sum of Prime Numbers.

---

## Learning Outcomes

After completing Day 08, I practiced:

- Mathematical problem solving
- Efficient prime number generation
- Decimal and octal number conversion
- String normalization
- Frequency-based sorting
- In-place array partitioning
- Duplicate elimination
- Greedy algorithm design
- Two-pointer and three-pointer techniques
- Binary search optimization
- Dynamic programming
- Subsequence reconstruction
- Algorithm complexity analysis
- Edge case testing
- Randomized algorithm verification
- GitHub repository documentation

---

## Preparation Roadmap

| Day | Company | Questions | Status |
|---|---|---|---|
| 01 | TCS | 10 | Completed |
| 02 | Infosys | 10 | Completed |
| 03 | Wipro | 10 | Completed |
| 04 | Accenture | 10 | Completed |
| 05 | Cognizant | 10 | Completed |
| 06 | Capgemini | 10 | Completed |
| 07 | HCLTech | 10 | Completed |
| 08 | Tech Mahindra | 10 | Completed |
| 09 | Deloitte | 10 | Upcoming |
| 10 | IBM | 10 | Upcoming |
| 11 | Amazon | 10 | Upcoming |
| 12 | Microsoft | 10 | Upcoming |
| 13 | Google | 10 | Upcoming |
| 14 | Oracle | 10 | Upcoming |
| 15 | Adobe | 10 | Upcoming |

---

## Overall Progress

| Metric | Progress |
|---|---|
| Total Planned Questions | 150 |
| Completed Questions | 80 |
| Remaining Questions | 70 |
| Completed Company Modules | 8 |
| Remaining Company Modules | 7 |
| Overall Completion | 53.33% |
| Day 08 Completion | 100% |

```text
Overall Progress: 80 / 150

[███████████░░░░░░░░░] 53.33%

Day 08 Progress: 10 / 10

[████████████████████] 100%
```

---

## Author

### James Alladi

Master's in Artificial Intelligence Systems

EPITA, Paris

Areas of Interest:

- Python Development
- Artificial Intelligence
- Machine Learning
- Full-Stack Development
- Data Structures and Algorithms
- Software Engineering
- Backend Development

### Connect With Me

[![GitHub](https://img.shields.io/badge/GitHub-JAMESAlladi-black?logo=github)](https://github.com/JAMESAlladi)


### Main Repository

[Top MNC Coding Interview Questions](https://github.com/JAMESAlladi/-Top-MNC-Coding-Interview-Questions)

---

## Support

If you find this repository useful:

- Star the repository.
- Fork the repository.
- Practice the coding problems.
- Suggest alternative solutions.
- Report incorrect test cases.
- Share useful learning resources.

---

## Day 08 Completed

10 Coding Interview Questions

80 Overall Questions Completed

8 Company Modules Completed

Next: Day 09 - Deloitte Coding Interview Questions

---

**Consistency + Practice + Problem Solving = Progress**
