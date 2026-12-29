
# Day 05 - Cognizant Coding Interview Preparation

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Company](https://img.shields.io/badge/Company-Cognizant-blue)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy%20%7C%20Medium-orange)
![Questions](https://img.shields.io/badge/Questions-10-green)
![Progress](https://img.shields.io/badge/Progress-100%25-brightgreen)
![Category](https://img.shields.io/badge/Category-Data%20Structures%20%26%20Algorithms-purple)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

## Overview

This directory contains 10 Python coding interview
practice questions designed for Cognizant-style
technical interview preparation.

The solutions cover mathematical programming,
strings, arrays, hashing, sorting, recursion,
dynamic programming and algorithm optimization.

Each Python file contains multiple solution
approaches, example inputs and outputs, edge cases,
assertion tests and complexity analysis.

> Disclaimer: These are company-style practice
> questions, not verified official Cognizant
> interview questions.

---

## Learning Objectives

- Improve Python programming skills.
- Develop logical and analytical thinking.
- Understand mathematical algorithms.
- Master string manipulation techniques.
- Learn dictionary and hash map operations.
- Understand the Boyer-Moore Voting Algorithm.
- Implement divide-and-conquer algorithms.
- Learn recursive and iterative Merge Sort.
- Understand prefix sum optimization.
- Implement dynamic programming solutions.
- Analyze time and space complexity.
- Prepare for MNC technical coding interviews.

---

## Coding Questions

| No. | Coding Question | Difficulty | Main Technique | Solution |
|---|---|---|---|---|
| 01 | Check Happy Number | Easy | Cycle Detection | [Python](01_happy_number.py) |
| 02 | Check Harshad Number | Easy | Digit Manipulation | [Python](02_harshad_number.py) |
| 03 | Trailing Zeros in Factorial | Easy | Mathematics | [Python](03_trailing_zeros_factorial.py) |
| 04 | Check Pangram | Easy | Sets and Strings | [Python](04_check_pangram.py) |
| 05 | Find Duplicate Characters | Easy | Hash Map | [Python](05_duplicate_characters.py) |
| 06 | Find Majority Element | Medium | Boyer-Moore | [Python](06_majority_element.py) |
| 07 | Merge Sort | Medium | Divide and Conquer | [Python](07_merge_sort.py) |
| 08 | Find Equilibrium Index | Medium | Prefix Sum | [Python](08_equilibrium_index.py) |
| 09 | Maximum Product Subarray | Medium | Dynamic Programming | [Python](09_maximum_product_subarray.py) |
| 10 | Group Anagrams | Medium | Hashing and Sorting | [Python](10_group_anagrams.py) |

---

## Directory Structure

```text
Day-05-Cognizant/
│
├── 01_happy_number.py
├── 02_harshad_number.py
├── 03_trailing_zeros_factorial.py
├── 04_check_pangram.py
├── 05_duplicate_characters.py
├── 06_majority_element.py
├── 07_merge_sort.py
├── 08_equilibrium_index.py
├── 09_maximum_product_subarray.py
├── 10_group_anagrams.py
└── README.md
```

---

## Question 01 - Check Happy Number

A happy number eventually becomes 1 when
repeatedly replaced by the sum of the squares
of its digits.

### Example

```text
Input: 19

19 → 82 → 68 → 100 → 1

Output: True
```

### Recommended Solution

```python
def is_happy(n):
    if n <= 0:
        return False

    seen = set()

    while n != 1 and n not in seen:
        seen.add(n)

        n = sum(
            int(digit) ** 2
            for digit in str(n)
        )

    return n == 1
```

### Concepts Covered

- Digit manipulation
- Sets
- Cycle detection
- Recursion
- Floyd's cycle detection algorithm

---

## Question 02 - Check Harshad Number

A Harshad number is a positive integer divisible
by the sum of its digits.

### Example

```text
Input: 18

Digit sum = 1 + 8 = 9
18 % 9 = 0

Output: True
```

### Recommended Solution

```python
def is_harshad(n):
    if n <= 0:
        return False

    digit_sum = sum(
        int(digit)
        for digit in str(n)
    )

    return n % digit_sum == 0
```

### Concepts Covered

- Modulo operator
- Digit sum
- Mathematical programming
- Conditional statements

---

## Question 03 - Trailing Zeros in Factorial

Find the number of trailing zeros in the
factorial of a non-negative integer.

### Example

```text
Input: 25
Output: 6
```

### Recommended Solution

```python
def trailing_zeros(n):
    if n < 0:
        raise ValueError(
            "Number must be non-negative"
        )

    count = 0

    while n > 0:
        n //= 5
        count += n

    return count
```

### Concepts Covered

- Factorials
- Factors of five
- Mathematical optimization
- Integer division
- Logarithmic complexity

---

## Question 04 - Check Pangram

A pangram is a sentence containing every
English alphabet letter at least once.

### Example

```text
Input:
The quick brown fox jumps over the lazy dog

Output: True
```

### Recommended Solution

```python
def is_pangram(sentence):
    letters = set()

    for char in sentence:
        char = char.lower()

        if "a" <= char <= "z":
            letters.add(char)

        if len(letters) == 26:
            return True

    return False
```

### Concepts Covered

- String manipulation
- Sets
- Character filtering
- Case-insensitive comparison

---

## Question 05 - Find Duplicate Characters

Find characters that appear more than once
in a string and return their frequencies.

### Example

```text
Input: programming

Output:
{'r': 2, 'g': 2, 'm': 2}
```

### Recommended Solution

```python
from collections import Counter


def find_duplicates(text):
    return {
        char: count
        for char, count in Counter(text).items()
        if count > 1
    }
```

### Concepts Covered

- Dictionaries
- Hash maps
- Character frequency
- Counter
- Dictionary comprehension

---

## Question 06 - Find Majority Element

Find an element appearing more than n/2 times
in an array.

Return None when no majority element exists.

### Example

```text
Input: [2, 2, 1, 1, 1, 2, 2]

Output: 2
```

### Recommended Solution

```python
def majority_element(arr):
    candidate = None
    count = 0

    for num in arr:

        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    if arr.count(candidate) > len(arr) // 2:
        return candidate

    return None
```

### Concepts Covered

- Boyer-Moore Voting Algorithm
- Candidate selection
- Candidate verification
- Frequency counting
- Space optimization

---

## Question 07 - Merge Sort

Sort an array using the divide-and-conquer
algorithm.

### Example

```text
Input: [38, 27, 43, 3, 9, 82, 10]

Output: [3, 9, 10, 27, 38, 43, 82]
```

### Recommended Solution

```python
def merge_sort(arr):

    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
```

### Concepts Covered

- Divide and conquer
- Recursion
- Stable sorting
- Two pointers
- Inversion counting
- Bottom-up sorting

---

## Question 08 - Find Equilibrium Index

Find the first index where the sum of elements
on the left equals the sum on the right.

Return -1 if no such index exists.

### Example

```text
Input: [1, 7, 3, 6, 5, 6]

Left sum  = 1 + 7 + 3 = 11
Right sum = 5 + 6 = 11

Output: 3
```

### Recommended Solution

```python
def equilibrium_index(arr):

    total_sum = sum(arr)
    left_sum = 0

    for i, num in enumerate(arr):

        right_sum = total_sum - left_sum - num

        if left_sum == right_sum:
            return i

        left_sum += num

    return -1
```

### Concepts Covered

- Prefix sum
- Running sum
- Array traversal
- Space optimization
- Pivot index

---

## Question 09 - Maximum Product Subarray

Find the maximum product of a non-empty
contiguous subarray.

### Example

```text
Input: [-2, 3, -4]

Output: 24

Explanation:
-2 × 3 × -4 = 24
```

### Recommended Solution

```python
def max_product(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    current_max = arr[0]
    current_min = arr[0]
    result = arr[0]

    for i in range(1, len(arr)):

        num = arr[i]

        if num < 0:
            current_max, current_min = (
                current_min, current_max
            )

        current_max = max(
            num,
            current_max * num
        )

        current_min = min(
            num,
            current_min * num
        )

        result = max(result, current_max)

    return result
```

### Concepts Covered

- Dynamic programming
- Modified Kadane's algorithm
- Minimum and maximum tracking
- Negative number handling
- Contiguous subarrays

---

## Question 10 - Group Anagrams

Group words containing identical characters
with identical frequencies.

### Example

```text
Input:
["eat", "tea", "tan", "ate", "nat", "bat"]

Output:
[
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"]
]
```

### Recommended Solution

```python
from collections import defaultdict


def group_anagrams(words):

    groups = defaultdict(list)

    for word in words:

        key = "".join(sorted(word))

        groups[key].append(word)

    return list(groups.values())
```

### Concepts Covered

- Hash maps
- Defaultdict
- String sorting
- Character frequency
- Hashable keys
- Tuples and frozensets

---

## Time and Space Complexity

| Question | Recommended Algorithm | Time Complexity | Auxiliary Space |
|---|---|---|---|
| Happy Number | Set-based Cycle Detection | O(t × d) | O(t + d) |
| Harshad Number | Digit Sum | O(d) | O(d) |
| Trailing Zeros | Repeated Division | O(log n) | O(1) |
| Pangram | Character Set | O(n) | O(1) |
| Duplicate Characters | Counter | O(n) average | O(k) |
| Majority Element | Boyer-Moore | O(n) | O(1) |
| Merge Sort | Recursive Merge Sort | O(n log n) | O(n) |
| Equilibrium Index | Running Sum | O(n) | O(1) |
| Maximum Product | Optimized DP | O(n) | O(1) |
| Group Anagrams | Sorting and Hash Map | O(n + nk log(k+1)) average | O(n + gk + k) |

### Complexity Notation

- n: Number of elements, words or characters,
  depending on the problem.
- d: Maximum number of digits processed.
- t: Number of happy-number transformations.
- k: Number of distinct characters or maximum
  word length, depending on the problem.
- g: Number of anagram groups.

Arithmetic complexity assumes unit-cost
integer operations.

Group Anagrams space includes output references.

---

## Sample Input and Output

| Question | Input | Expected Output |
|---|---|---|
| Happy Number | 19 | True |
| Harshad Number | 18 | True |
| Trailing Zeros | 100 | 24 |
| Pangram | The quick brown fox jumps over the lazy dog | True |
| Duplicate Characters | banana | {'a': 3, 'n': 2} |
| Majority Element | [3, 2, 3] | 3 |
| Merge Sort | [5, 3, 1, 4, 2] | [1, 2, 3, 4, 5] |
| Equilibrium Index | [1, 3, 5, 2, 2] | 2 |
| Maximum Product | [-2, 3, -4] | 24 |
| Group Anagrams | ["eat", "tea", "bat"] | [["eat", "tea"], ["bat"]] |

---

## Python Concepts Practiced

| Concept | Application |
|---|---|
| Variables | Store algorithm states |
| Loops | Traverse arrays and strings |
| Conditional Statements | Evaluate conditions |
| Functions | Build reusable solutions |
| Lists | Store and process arrays |
| Dictionaries | Frequency counting |
| Sets | Duplicate and cycle detection |
| Tuples | Hashable frequency keys |
| Recursion | Merge Sort |
| Counter | Count character occurrences |
| Defaultdict | Group anagrams |
| Exception Handling | Invalid input validation |
| Assertions | Verify expected results |
| List Comprehension | Filter and transform data |
| Dynamic Programming | Optimize subarray products |

---

## Data Structures Practiced

- Arrays
- Strings
- Lists
- Dictionaries
- Hash Maps
- Sets
- Tuples
- Frequency Arrays
- Recursion Stack

---

## Algorithms Practiced

### Mathematical Algorithms

- Happy Number Detection
- Harshad Number Detection
- Digit Sum Calculation
- Factorial Trailing Zero Optimization

### String Algorithms

- Pangram Detection
- Duplicate Character Detection
- Anagram Grouping
- Character Frequency Analysis

### Array Algorithms

- Majority Element Detection
- Equilibrium Index
- Maximum Product Subarray

### Advanced Algorithms

- Floyd's Cycle Detection
- Boyer-Moore Voting Algorithm
- Merge Sort
- Prefix Sum
- Dynamic Programming
- Modified Kadane's Algorithm

---

## Edge Cases Covered

- Empty arrays
- Empty strings
- Single elements
- Negative integers
- Zero values
- Duplicate elements
- Repeated characters
- Already sorted arrays
- Reverse sorted arrays
- Missing majority elements
- Multiple equilibrium indices
- Uppercase and lowercase characters
- Unicode characters where supported
- Invalid inputs

---

## Testing Strategy

Each Python solution includes assertion-based
test cases to check normal inputs and edge cases.

Example:

```python
assert majority_element([3, 2, 3]) == 3

assert majority_element([1, 2, 3]) is None

assert equilibrium_index([1, 3, 5, 2, 2]) == 2

assert max_product([-2, 3, -4]) == 24

print("All test cases passed!")
```

Test execution should be verified before claiming
that all tests have passed.

---

## How to Explore This Repository

### Using the GitHub Website

1. Open the main repository.
2. Navigate to the Day-05-Cognizant folder.
3. Select any Python file.
4. Read the problem statement.
5. Study the different solution approaches.
6. Review the example inputs and outputs.
7. Understand the test cases.
8. Compare time and space complexity.

### Running Locally (Optional)

Requirements:

- Python 3.8 or later
- Git, if cloning the repository

Clone the repository:

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

Navigate to the directory:

```bash
cd Top-MNC-Coding-Interview-Questions/Day-05-Cognizant
```

Run a Python file:

```bash
python3 01_happy_number.py
```

```bash
python3 06_majority_element.py
```

```bash
python3 07_merge_sort.py
```

```bash
python3 09_maximum_product_subarray.py
```

No third-party Python packages are required.

---

## Technical Interview Preparation

### Important Interview Questions

| Question | Answer |
|---|---|
| What is a hash map? | A key-value data structure. |
| What is cycle detection? | Identifying repeated states in a sequence. |
| What is a happy number? | A number whose digit-square sequence reaches 1. |
| Why count factors of five in factorials? | Factors of five limit the number of factors of ten. |
| What is a pangram? | A sentence containing all 26 English letters. |
| What is Boyer-Moore? | A voting algorithm for majority candidate selection. |
| What is divide and conquer? | Dividing a problem into smaller subproblems. |
| Is Merge Sort stable? | Yes, with appropriate handling of equal elements. |
| What is prefix sum? | The cumulative sum of array elements. |
| What is dynamic programming? | Solving problems using previously computed states. |
| Why track minimum products? | Negative multiplication can turn them into maximum products. |
| What is an anagram? | A rearrangement of identical character frequencies. |

---

## Interview Problem-Solving Strategy

1. Understand the problem statement.
2. Clarify input and output requirements.
3. Identify edge cases.
4. Explain a brute-force solution.
5. Analyze its complexity.
6. Identify optimization opportunities.
7. Select the appropriate data structure.
8. Implement the optimized solution.
9. Perform a manual dry run.
10. Test normal and boundary conditions.
11. Explain the final time and space complexity.

---

## Day 5 Completion Checklist

- [x] Question 01 - Happy Number
- [x] Question 02 - Harshad Number
- [x] Question 03 - Trailing Zeros in Factorial
- [x] Question 04 - Pangram
- [x] Question 05 - Duplicate Characters
- [x] Question 06 - Majority Element
- [x] Question 07 - Merge Sort
- [x] Question 08 - Equilibrium Index
- [x] Question 09 - Maximum Product Subarray
- [x] Question 10 - Group Anagrams
- [x] README Documentation

---

## 15-Day MNC Coding Preparation Roadmap

| Day | Company | Questions | Status |
|---|---|---|---|
| Day 01 | TCS | 10 | Completed |
| Day 02 | Infosys | 10 | Completed |
| Day 03 | Wipro | 10 | Completed |
| Day 04 | Accenture | 10 | Completed |
| Day 05 | Cognizant | 10 | Completed |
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

| Metric | Progress |
|---|---|
| Total Planned Questions | 150 |
| Completed Questions | 50 |
| Remaining Questions | 100 |
| Completed Days | 5 |
| Remaining Days | 10 |
| Overall Completion | 33.33% |

```text
Day 05 Progress     [████████████████████] 100%
Overall Progress    [███████░░░░░░░░░░░░░] 33.33%
```

---

## Skills Developed

- Python Programming
- Data Structures and Algorithms
- Object-Oriented Problem Solving
- Mathematical Programming
- Algorithm Optimization
- Hashing and Frequency Counting
- Recursion
- Divide and Conquer
- Dynamic Programming
- Software Testing
- Technical Documentation
- GitHub Repository Management
- Technical Interview Preparation

---

## Author

### James Alladi

Aspiring Python Full Stack Developer

Interested in:

- Python Development
- Full Stack Development
- Artificial Intelligence
- Machine Learning
- Data Structures and Algorithms
- Backend Development
- Software Engineering

GitHub:
https://github.com/JAMESAlladi

Project Repository:
https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions

---

## Support

If you find this repository useful:

- Star the repository.
- Fork the repository.
- Practice the coding questions.
- Suggest alternative solutions.
- Share it with other developers.

---

## Next Challenge

Day 06 - Capgemini Coding Interview Preparation

Continue improving problem-solving skills
through consistent coding practice.

---

**Learn. Practice. Optimize. Repeat.**

**Day 05 - Cognizant Coding Practice Completed.**
