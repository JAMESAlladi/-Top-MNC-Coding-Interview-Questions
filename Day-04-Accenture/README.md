
# Day 04 - Accenture Coding Interview Preparation

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Company](https://img.shields.io/badge/Company-Accenture-purple)
![Questions](https://img.shields.io/badge/Questions-10-green)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy%20to%20Medium-orange)
![DSA](https://img.shields.io/badge/Focus-Data%20Structures%20%26%20Algorithms-blue)
![Status](https://img.shields.io/badge/Practice%20Content-Complete-success)
![Day](https://img.shields.io/badge/Day-04%2F15-brightgreen)

---

## Overview

Welcome to Day 04 of my 15-Day Top MNC Coding Interview Preparation Challenge.

This module focuses on Accenture-style coding interview practice using Python.

The objective is to strengthen problem-solving skills, mathematical algorithms, string manipulation, array operations, sorting techniques, hash maps, and sliding window algorithms.

Each coding problem includes:

- Problem statement
- Multiple solution approaches
- Python implementation
- Sample inputs and outputs
- Algorithm explanations
- Edge case handling
- Test cases using assertions
- Time and space complexity analysis
- Recommended interview approach

> Disclaimer: These are independently prepared company-style practice questions, not verified official Accenture interview questions.

---

## About Accenture

Accenture is a global professional services and technology consulting company providing services in:

- Software Engineering
- Artificial Intelligence
- Data Analytics
- Cloud Computing
- Cybersecurity
- Technology Consulting
- Digital Transformation
- Business Process Services

Official Careers Page:

https://www.accenture.com/in-en/careers

---

## Coding Questions

| No. | Coding Question | Difficulty | Solution |
|---|---|---|---|
| 01 | Count Digits in a Number | Easy | [Python](01_count_digits.py) |
| 02 | Check Leap Year | Easy | [Python](02_check_leap_year.py) |
| 03 | Find All Factors of a Number | Easy | [Python](03_find_all_factors.py) |
| 04 | Find the Largest Digit | Easy | [Python](04_largest_digit.py) |
| 05 | Reverse Words in a String | Easy | [Python](05_reverse_words.py) |
| 06 | Check Array Equality | Easy | [Python](06_check_array_equality.py) |
| 07 | Insertion Sort | Easy | [Python](07_insertion_sort.py) |
| 08 | Intersection of Two Arrays | Medium | [Python](08_array_intersection.py) |
| 09 | Longest Common Prefix | Medium | [Python](09_longest_common_prefix.py) |
| 10 | Longest Substring Without Repeating Characters | Medium | [Python](10_longest_substring.py) |

---

## Repository Structure

```text
Day-04-Accenture/
│
├── 01_count_digits.py
├── 02_check_leap_year.py
├── 03_find_all_factors.py
├── 04_largest_digit.py
├── 05_reverse_words.py
├── 06_check_array_equality.py
├── 07_insertion_sort.py
├── 08_array_intersection.py
├── 09_longest_common_prefix.py
├── 10_longest_substring.py
└── README.md
```

---

## Problem 01 - Count Digits in a Number

### Objective

Calculate the total number of decimal digits in an integer.

### Example

```text
Input: 123456
Output: 6

Input: -9876
Output: 4

Input: 0
Output: 1
```

### Concepts

- While loops
- Integer division
- String conversion
- Recursion
- Absolute values

### Recommended Approach

```python
def count_digits(number):
    number = abs(number)

    if number == 0:
        return 1

    count = 0

    while number > 0:
        count += 1
        number //= 10

    return count
```

Time Complexity: O(d)

Auxiliary Space: O(1)

Here, d is the number of decimal digits.

---

## Problem 02 - Check Leap Year

### Objective

Determine whether a given Gregorian calendar year is a leap year.

### Example

```text
Input: 2024
Output: True

Input: 1900
Output: False

Input: 2000
Output: True
```

### Recommended Approach

```python
def is_leap_year(year):
    return (
        year % 400 == 0
        or (
            year % 4 == 0
            and year % 100 != 0
        )
    )
```

Time Complexity: O(1)

Auxiliary Space: O(1)

---

## Problem 03 - Find All Factors of a Number

### Objective

Find all positive factors of a given positive integer.

### Example

```text
Input: 36
Output: [1, 2, 3, 4, 6, 9, 12, 18, 36]
```

### Concepts

- Divisibility
- Modulo operator
- Square root optimization
- Factor pairs

### Recommended Approach

```python
from math import isqrt


def find_factors(number):
    if number <= 0:
        raise ValueError("Number must be positive")

    small = []
    large = []

    for i in range(1, isqrt(number) + 1):
        if number % i == 0:
            small.append(i)

            if i != number // i:
                large.append(number // i)

    return small + large[::-1]
```

Time Complexity: O(sqrt(n))

Space Complexity: O(k), where k is the number of factors.

---

## Problem 04 - Find the Largest Digit

### Objective

Find the maximum decimal digit in an integer.

### Example

```text
Input: 58329
Output: 9

Input: -4726
Output: 7
```

### Recommended Approach

```python
def largest_digit(number):
    number = abs(number)
    largest = 0

    while number > 0:
        largest = max(largest, number % 10)

        if largest == 9:
            return 9

        number //= 10

    return largest
```

Best-case Time Complexity: O(1)

Worst-case Time Complexity: O(d)

Auxiliary Space: O(1)

---

## Problem 05 - Reverse Words in a String

### Objective

Reverse the order of words without reversing individual characters.

### Example

```text
Input: Python is a powerful language
Output: language powerful a is Python
```

### Recommended Approach

```python
def reverse_words(text):
    return " ".join(text.split()[::-1])
```

Time Complexity: O(n)

Auxiliary Space: O(n)

---

## Problem 06 - Check Array Equality

### Objective

Determine whether two arrays contain identical elements with matching frequencies, regardless of their order.

### Example

```text
Input:
Array 1: [1, 2, 3]
Array 2: [3, 2, 1]

Output: True
```

### Recommended Approach

```python
from collections import Counter


def check_array_equality(arr1, arr2):
    return Counter(arr1) == Counter(arr2)
```

Average Time Complexity: O(n + m)

Auxiliary Space: O(k)

Here, k is the total number of distinct elements.

---

## Problem 07 - Insertion Sort

### Objective

Sort an array by inserting each element into its correct position.

### Example

```text
Input: [12, 11, 13, 5, 6]
Output: [5, 6, 11, 12, 13]
```

### Recommended Approach

```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr
```

### Algorithm Properties

- Stable sorting algorithm
- In-place sorting algorithm
- Adaptive sorting algorithm
- Suitable for small and nearly sorted arrays

Best-case Time Complexity: O(n)

Average-case Time Complexity: O(n²)

Worst-case Time Complexity: O(n²)

Auxiliary Space: O(1)

---

## Problem 08 - Intersection of Two Arrays

### Objective

Find unique elements that appear in both arrays.

### Example

```text
Input:
Array 1: [1, 2, 2, 3, 4]
Array 2: [2, 2, 4, 6]

Output: [2, 4]
```

### Recommended Approach

```python
def intersection(arr1, arr2):
    return sorted(set(arr1) & set(arr2))
```

Average Time Complexity: O(n + m + k log k)

Auxiliary Space: O(n + m)

Here, k is the number of unique common elements.

---

## Problem 09 - Longest Common Prefix

### Objective

Find the longest common starting sequence among a list of strings.

### Example

```text
Input: ["flower", "flow", "flight"]
Output: "fl"
```

### Recommended Approach

```python
def longest_common_prefix(words):
    if not words:
        return ""

    for i, char in enumerate(words[0]):
        for j in range(1, len(words)):
            if (
                i >= len(words[j])
                or words[j][i] != char
            ):
                return words[0][:i]

    return words[0]
```

Time Complexity: O(n(p + 1))

Auxiliary Space: O(1), excluding the returned string.

Here, p is the shortest string length.

---

## Problem 10 - Longest Substring Without Repeating Characters

### Objective

Find the maximum length of a substring containing unique characters.

### Example

```text
Input: "abcabcbb"
Output: 3

Input: "pwwkew"
Output: 3
```

### Recommended Approach

```python
def longest_substring(text):
    last_seen = {}
    left = 0
    max_length = 0

    for right, char in enumerate(text):
        if char in last_seen:
            left = max(
                left,
                last_seen[char] + 1
            )

        last_seen[char] = right

        max_length = max(
            max_length,
            right - left + 1
        )

    return max_length
```

Average Time Complexity: O(n)

Auxiliary Space: O(k)

Here, k is the number of distinct characters.

---

## Time and Space Complexity Summary

| Problem | Recommended Algorithm | Time Complexity | Space Complexity |
|---|---|---|---|
| Count Digits | Mathematical Loop | O(d) | O(1) |
| Leap Year | Conditional Logic | O(1) | O(1) |
| Find Factors | Square Root Optimization | O(sqrt(n)) | O(k) |
| Largest Digit | Mathematical Loop | O(d) | O(1) |
| Reverse Words | Split and Slicing | O(n) | O(n) |
| Array Equality | Counter | O(n + m) average | O(k) |
| Insertion Sort | In-Place Sorting | O(n²) worst case | O(1) |
| Array Intersection | Hash Sets and Sorting | O(n + m + k log k) average | O(n + m) |
| Longest Common Prefix | Vertical Scanning | O(n(p + 1)) | O(1) |
| Longest Substring | Sliding Window | O(n) average | O(k) |

Complexity notation depends on the problem:

- n and m: input sizes
- d: number of decimal digits
- k: number of distinct elements or result elements
- p: shortest string length

Mathematical algorithms assume unit-cost integer arithmetic.

---

## Data Structures Covered

| Data Structure | Application |
|---|---|
| Lists | Array manipulation and sorting |
| Strings | Prefix and substring problems |
| Sets | Unique elements and intersections |
| Dictionaries | Frequency counting and hash maps |
| Stack | Reversing word order |
| Counter | Element frequency comparison |

---

## Algorithms Covered

- Mathematical Algorithms
- Conditional Algorithms
- Brute Force
- Recursion
- Square Root Optimization
- Insertion Sort
- Binary Search
- Hash Map Algorithms
- Two-Pointer Algorithms
- Horizontal Scanning
- Vertical Scanning
- Sliding Window Algorithms

---

## Sliding Window Algorithm

The sliding window technique maintains a range of elements using two pointers.

For the input:

```text
abcabcbb
```

The window changes as follows:

```text
a
ab
abc
 bca
  cab
   abc
     cb
       b
```

Maximum unique substring length:

```text
3
```

This technique reduces the need to examine every possible substring.

---

## Edge Cases Covered

- Empty arrays
- Empty strings
- Single elements
- Negative numbers
- Zero
- Duplicate elements
- Already sorted arrays
- Reverse sorted arrays
- Case-sensitive strings
- Multiple whitespace characters
- Special characters
- Unicode characters
- Invalid nonpositive factor inputs

---

## How to View Solutions on GitHub

1. Open the main repository.
2. Navigate to the Day-04-Accenture folder.
3. Select any Python file.
4. Review the problem statement.
5. Study each implementation.
6. Compare time and space complexities.
7. Review the included assertion tests.

---

## How to Run Locally

### Prerequisites

- Python 3.8 or later
- Git
- VS Code or another Python editor

### Clone the Repository

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

### Navigate to the Folder

```bash
cd Top-MNC-Coding-Interview-Questions/Day-04-Accenture
```

### Run Individual Programs

```bash
python3 01_count_digits.py
python3 02_check_leap_year.py
python3 03_find_all_factors.py
python3 04_largest_digit.py
python3 05_reverse_words.py
python3 06_check_array_equality.py
python3 07_insertion_sort.py
python3 08_array_intersection.py
python3 09_longest_common_prefix.py
python3 10_longest_substring.py
```

### Run All Programs

For macOS and Linux:

```bash
for file in *.py; do
    echo "Running $file"
    python3 "$file" || exit 1
done
```

No third-party Python packages are required.

---

## Testing Strategy

Every coding solution contains assertion-based tests.

Example:

```python
assert longest_substring("abcabcbb") == 3
assert longest_substring("bbbbb") == 1
assert longest_substring("") == 0
```

Testing objectives:

- Validate normal inputs
- Validate edge cases
- Verify expected outputs
- Compare multiple implementations
- Prevent regression errors
- Improve algorithm reliability

Test execution should be performed before claiming that all tests pass.

---

## Interview Preparation Strategy

1. Understand the problem statement.
2. Identify input and output requirements.
3. Discuss assumptions and edge cases.
4. Start with a brute-force solution.
5. Identify unnecessary computations.
6. Optimize the algorithm.
7. Explain time and space complexity.
8. Perform a manual dry run.
9. Test the implementation.
10. Communicate the solution clearly.

---

## Frequently Asked Interview Questions

### What is the difference between a list and a set?

A list preserves order and supports duplicate elements. A set stores unique hashable elements and does not guarantee positional ordering.

### What is a hash map?

A hash map stores key-value pairs and supports average constant-time lookup, insertion, and deletion.

### What is a stable sorting algorithm?

A stable sorting algorithm preserves the relative order of elements with equal sorting keys.

### What is an in-place algorithm?

An algorithm that operates directly on its input using a small amount of additional memory.

### What is the sliding window technique?

An algorithmic technique that maintains a moving range of elements to solve contiguous array or string problems efficiently.

### What is time complexity?

A mathematical description of how algorithm execution cost grows with input size.

### What is space complexity?

A mathematical description of how memory requirements grow with input size.

---

## 15-Day MNC Coding Preparation Roadmap

| Day | Company Practice | Questions | Status |
|---|---|---|---|
| Day 01 | TCS | 10 | Completed |
| Day 02 | Infosys | 10 | Completed |
| Day 03 | Wipro | 10 | Completed |
| Day 04 | Accenture | 10 | Completed |
| Day 05 | Cognizant | 10 | Upcoming |
| Day 06 | Capgemini | 10 | Upcoming |
| Day 07 | HCLTech | 10 | Upcoming |
| Day 08 | Tech Mahindra | 10 | Upcoming |
| Day 09 | Deloitte | 10 | Upcoming |
| Day 10 | IBM | 10 | Upcoming |
| Day 11 | Amazon | 10 | Upcoming |
| Day 12 | Microsoft | 10 | Upcoming |
| Day 13 | Google | 10 | Upcoming |
| Day 14 | Oracle | 10 | Upcoming |
| Day 15 | Adobe | 10 | Upcoming |

---

## Overall Progress

- Total Planned Questions: 150
- Completed Practice Questions: 40
- Remaining Questions: 110
- Completed Days: 4 out of 15
- Overall Progress: 26.67%

```text
[█████░░░░░░░░░░░░░░░] 26.67%
```

---

## Learning Outcomes

After completing this module, I have practiced:

- Mathematical problem-solving
- Python string manipulation
- Array operations
- Frequency counting
- Hash map optimization
- Sorting algorithms
- Two-pointer techniques
- Sliding window algorithms
- Time and space complexity analysis
- Assertion-based testing
- Technical documentation

---

## Technologies Used

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?logo=markdown&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC)

---

## Author

### James Alladi

Python Developer | Full Stack Development | Artificial Intelligence | Data Science | Data Structures and Algorithms

GitHub:

https://github.com/JAMESAlladi

Project Repository:

https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions

---

## Contributions

Suggestions, improvements, alternative solutions, and additional test cases are welcome.

Feel free to explore the repository and provide feedback.

---

## Support

If you find this repository helpful:

- Star the repository
- Fork the repository
- Share it with other developers
- Practice the coding questions regularly

---

## Next Module

Day 05 - Cognizant Coding Interview Preparation

The next module will focus on additional Python programming problems, array algorithms, string manipulation, searching, sorting, and problem-solving techniques.

---

**Keep Learning | Keep Coding | Keep Improving**

**Day 04 - Accenture Practice Completed**
