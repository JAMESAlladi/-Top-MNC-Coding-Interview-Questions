
# Day 06 – Capgemini Coding Interview Questions

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Company](https://img.shields.io/badge/Company-Capgemini-blue)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy%20to%20Medium-orange)
![Questions](https://img.shields.io/badge/Questions-10-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)
![DSA](https://img.shields.io/badge/DSA-Interview%20Preparation-purple)
![Progress](https://img.shields.io/badge/Overall%20Progress-40%25-green)

## Overview

Welcome to Day 06 of the Top MNC Coding Interview
Questions preparation series.

This module contains 10 Capgemini-style coding interview
practice problems implemented using Python.

Each problem focuses on problem-solving skills,
algorithmic thinking, data structures, optimization,
and technical interview preparation.

These are curated practice questions and are not
verified official Capgemini interview questions.

## Learning Objectives

- Improve Python programming skills.
- Understand mathematical algorithms.
- Master arrays and string manipulation.
- Learn hash maps and hash sets.
- Implement efficient sorting algorithms.
- Understand prefix and suffix products.
- Learn prefix sum techniques.
- Apply sliding window algorithms.
- Improve time and space complexity analysis.
- Prepare for technical coding interviews.

## Coding Questions

| No. | Coding Question | Difficulty | Topic |
|---|---|---|---|
| 01 | Check Automorphic Number | Easy | Mathematics |
| 02 | Check Neon Number | Easy | Mathematics |
| 03 | Find Digital Root | Easy | Mathematics |
| 04 | Check Isomorphic Strings | Easy | Hash Maps |
| 05 | Find Common Characters | Easy | Frequency Counting |
| 06 | Quick Sort | Medium | Sorting |
| 07 | Find Kth Largest Element | Medium | Arrays and Heaps |
| 08 | Product of Array Except Self | Medium | Prefix and Suffix |
| 09 | Find Subarray With Given Sum | Medium | Prefix Sum |
| 10 | Longest Consecutive Sequence | Medium | Hash Sets |

## Repository Structure

```text
Day-06-Capgemini/
│
├── 01_automorphic_number.py
├── 02_neon_number.py
├── 03_digital_root.py
├── 04_isomorphic_strings.py
├── 05_common_characters.py
├── 06_quick_sort.py
├── 07_kth_largest_element.py
├── 08_product_except_self.py
├── 09_subarray_with_given_sum.py
├── 10_longest_consecutive_sequence.py
└── README.md
```

---

## 01. Check Automorphic Number

An automorphic number is a non-negative integer
whose square ends with the number itself.

### Example

```text
Input: 25
Square: 625
Output: True
```

### Recommended Solution

```python
def is_automorphic(n):
    return n >= 0 and str(n * n).endswith(str(n))
```

### Concepts

- Mathematical operations
- String manipulation
- Modulo operations
- Digit extraction
- Recursion

[View Python Solution](./01_automorphic_number.py)

---

## 02. Check Neon Number

A neon number is a non-negative integer whose
square's digit sum equals the original number.

### Example

```text
Input: 9
Square: 81
Digit Sum: 8 + 1 = 9
Output: True
```

### Recommended Solution

```python
def is_neon(n):
    return n >= 0 and sum(map(int, str(n * n))) == n
```

### Concepts

- Digit manipulation
- Mathematical operations
- Recursion
- Python built-in functions

[View Python Solution](./02_neon_number.py)

---

## 03. Find Digital Root

Repeatedly calculate the sum of digits until
a single-digit number remains.

### Example

```text
Input: 9875

9875 -> 29 -> 11 -> 2

Output: 2
```

### Recommended Solution

```python
def digital_root(n):
    if n < 0:
        raise ValueError("Expected a non-negative integer")

    return 0 if n == 0 else 1 + (n - 1) % 9
```

### Concepts

- Digit sum
- Modulo arithmetic
- Recursion
- Mathematical optimization

[View Python Solution](./03_digital_root.py)

---

## 04. Check Isomorphic Strings

Two strings are isomorphic when their characters
can be mapped consistently using a one-to-one
relationship.

### Example

```text
Input: "paper", "title"
Output: True

Input: "foo", "bar"
Output: False
```

### Recommended Solution

```python
def is_isomorphic(s, t):
    return (
        len(s) == len(t)
        and len(set(zip(s, t))) == len(set(s)) == len(set(t))
    )
```

### Concepts

- Hash maps
- Sets
- Character mapping
- String patterns

[View Python Solution](./04_isomorphic_strings.py)

---

## 05. Find Common Characters

Find characters that appear in every input word,
including their shared duplicate occurrences.

### Example

```text
Input: ["bella", "label", "roller"]
Output: ["e", "l", "l"]
```

### Recommended Solution

```python
from collections import Counter

def common_characters(words):
    if not words:
        return []

    common = Counter(words[0])

    for word in words[1:]:
        common &= Counter(word)

    return sorted(common.elements())
```

### Concepts

- Character frequency
- Counter
- Dictionary operations
- Multiset intersection

[View Python Solution](./05_common_characters.py)

---

## 06. Quick Sort

Quick Sort is a divide-and-conquer sorting algorithm
that partitions elements around a selected pivot.

### Example

```text
Input: [10, 7, 8, 9, 1, 5]
Output: [1, 5, 7, 8, 9, 10]
```

### Recommended Solution

```python
def quick_sort(nums):
    if len(nums) <= 1:
        return nums[:]

    pivot = nums[len(nums) // 2]

    left = [x for x in nums if x < pivot]
    middle = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)
```

### Concepts

- Divide and conquer
- Recursion
- Pivot selection
- Partitioning
- Sorting algorithms

[View Python Solution](./06_quick_sort.py)

---

## 07. Find Kth Largest Element

Find the kth largest element in an unsorted array.
Duplicate elements count toward the ranking.

### Example

```text
Input: [3, 2, 1, 5, 6, 4]
K: 2
Output: 5
```

### Recommended Solution

```python
import heapq

def kth_largest(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid value of k")

    heap = []

    for number in nums:
        heapq.heappush(heap, number)

        if len(heap) > k:
            heapq.heappop(heap)

    return heap[0]
```

### Concepts

- Min heaps
- Priority queues
- Sorting
- Order statistics
- Quickselect

[View Python Solution](./07_kth_largest_element.py)

---

## 08. Product of Array Except Self

Calculate the product of all other elements for
each array position without using division.

### Example

```text
Input: [1, 2, 3, 4]
Output: [24, 12, 8, 6]
```

### Recommended Solution

```python
def product_except_self(nums):
    result = [1] * len(nums)

    prefix = 1

    for i in range(len(nums)):
        result[i] = prefix
        prefix *= nums[i]

    suffix = 1

    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result
```

### Concepts

- Prefix products
- Suffix products
- Array traversal
- Space optimization
- Zero handling

[View Python Solution](./08_product_except_self.py)

---

## 09. Find Subarray With Given Sum

Find a non-empty contiguous subarray whose
elements add up to a given target.

### Example

```text
Input: [1, 2, 3, 7, 5]
Target: 12
Subarray: [2, 3, 7]
Output: [1, 3]
```

### Recommended Solution

```python
def subarray_sum(nums, target):
    prefix_map = {0: -1}
    current_sum = 0

    for i, number in enumerate(nums):
        current_sum += number

        required = current_sum - target

        if required in prefix_map:
            return [prefix_map[required] + 1, i]

        prefix_map.setdefault(current_sum, i)

    return [-1, -1]
```

### Concepts

- Prefix sum
- Hash maps
- Sliding window
- Contiguous subarrays
- Negative number handling

[View Python Solution](./09_subarray_with_given_sum.py)

---

## 10. Longest Consecutive Sequence

Find the length of the longest sequence of
consecutive integers in an unsorted array.

### Example

```text
Input: [100, 4, 200, 1, 3, 2]
Sequence: [1, 2, 3, 4]
Output: 4
```

### Recommended Solution

```python
def longest_consecutive(nums):
    numbers = set(nums)
    longest = 0

    for number in numbers:
        if number - 1 not in numbers:
            length = 1

            while number + length in numbers:
                length += 1

            longest = max(longest, length)

    return longest
```

### Concepts

- Hash sets
- Sequence detection
- Membership testing
- Duplicate handling
- Linear-time optimization

[View Python Solution](./10_longest_consecutive_sequence.py)

---

## Time and Space Complexity

| Question | Recommended Approach | Time | Extra Space |
|---|---|---|---|
| Automorphic Number | String comparison | O(d)* | O(d) |
| Neon Number | Digit extraction | O(d)* | O(d) |
| Digital Root | Mathematical formula | O(1)* | O(1)* |
| Isomorphic Strings | Hash sets | O(n) average | O(n) |
| Common Characters | Counter | O(N + r log r) average | O(m + u) |
| Quick Sort | Three-way partition | O(n log n) average | O(n) average |
| Kth Largest | Min heap | O(n log(k+1)) | O(k) |
| Product Except Self | Prefix and suffix | O(n)* | O(1) |
| Subarray Sum | Prefix sum and hash map | O(n) average | O(n) |
| Longest Consecutive | Hash set | O(n) average | O(n) |

### Complexity Notes

- n: Number of input elements or characters.
- d: Number of relevant decimal digits.
- N: Total characters across all input words.
- r: Number of returned common characters.
- m: Number of input words.
- u: Maximum distinct characters in a word.
- k: Requested element rank.
- Output storage is excluded from auxiliary space.
- Hash-based complexities assume average-case lookups.
- Arithmetic estimates marked * use simplified
  unit-cost arithmetic assumptions.
- Python arbitrary-precision integer operations
  can require additional time and memory.
- Quick Sort can degrade to O(n²) time and
  O(n²) auxiliary space in the displayed
  list-based recursive implementation.

---

## Data Structures Covered

| Data Structure | Applications |
|---|---|
| Lists | Sorting and array traversal |
| Strings | Digit and character manipulation |
| Dictionaries | Prefix sums and character mapping |
| Sets | Membership testing and sequence detection |
| Heaps | Kth largest element |
| Counter | Character frequency |
| Recursion Stack | Quick Sort |

## Algorithms Covered

- Mathematical digit manipulation
- Modulo arithmetic
- Frequency counting
- Hashing
- Divide and conquer
- Quick Sort
- Quickselect
- Heap-based selection
- Prefix products
- Suffix products
- Prefix sums
- Sliding window
- Consecutive sequence detection

## Edge Cases

The implementations include test cases for
applicable conditions such as:

- Empty arrays
- Single-element arrays
- Duplicate elements
- Negative integers
- Zero values
- Invalid input parameters
- Already sorted arrays
- Reverse-sorted arrays
- Missing matching subarrays
- Multiple matching subarrays
- Repeated characters
- Different string lengths

## How to Explore Using GitHub

1. Open this repository.
2. Navigate to the Day-06-Capgemini folder.
3. Select any Python solution.
4. Read the problem statement.
5. Understand each implementation.
6. Review the assertion tests.
7. Compare time and space complexity.
8. Practice writing the solution independently.

## How to Run Locally (Optional)

Requirements:

- Python 3.8 or later
- Git
- Any Python-compatible code editor

Clone the repository:

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

Navigate to the Day 6 folder:

```bash
cd Top-MNC-Coding-Interview-Questions/Day-06-Capgemini
```

Run an individual solution:

```bash
python 01_automorphic_number.py
```

Run the optimized array problems:

```bash
python 08_product_except_self.py
python 09_subarray_with_given_sum.py
python 10_longest_consecutive_sequence.py
```

## Testing Strategy

The Python solutions include:

- Sample input and output examples
- Assertion-based testing
- Boundary condition testing
- Edge case validation
- Multiple implementation comparisons
- Randomized testing in selected problems
- Input mutation checks in selected problems

Run each Python file to verify its assertions.

## Technical Interview Questions and Answers

### Q1. What is a hash map?

A hash map stores key-value pairs and provides
average O(1) lookup, insertion, and deletion.

### Q2. What is a hash set?

A hash set stores unique elements and supports
efficient average-case membership testing.

### Q3. What is divide and conquer?

An algorithmic technique that divides a problem
into smaller subproblems, solves them, and
combines their results.

### Q4. What is the average complexity of Quick Sort?

O(n log n), with O(n²) worst-case time.

### Q5. What is a min heap?

A heap where the smallest element is available
at the root.

### Q6. What is a prefix sum?

The cumulative sum of elements from the
beginning of an array.

### Q7. What is a sliding window?

A technique that maintains a range of elements
and adjusts its boundaries during traversal.

### Q8. Can standard sliding window solve every
subarray sum problem with negative numbers?

No. Prefix sums and hash maps are generally
more suitable for this case.

### Q9. Why are prefix and suffix products useful?

They allow the product of array elements except
the current element to be calculated without division.

### Q10. How can consecutive sequences be found
without sorting?

Use a hash set and start counting only when
the predecessor of a number is absent.

## Interview Preparation Strategy

For each coding problem:

1. Understand the requirements.
2. Identify constraints and edge cases.
3. Explain the brute-force solution.
4. Identify performance bottlenecks.
5. Develop an optimized solution.
6. Explain time and space complexity.
7. Test the solution.
8. Communicate the reasoning clearly.

## Overall Preparation Roadmap

| Day | Company | Questions | Status |
|---|---|---|---|
| 01 | TCS | 10 | Completed |
| 02 | Infosys | 10 | Completed |
| 03 | Wipro | 10 | Completed |
| 04 | Accenture | 10 | Completed |
| 05 | Cognizant | 10 | Completed |
| 06 | Capgemini | 10 | Completed |
| 07 | HCLTech | 10 | Upcoming |
| 08 | Tech Mahindra | 10 | Upcoming |
| 09 | Deloitte | 10 | Upcoming |
| 10 | IBM | 10 | Upcoming |
| 11 | Amazon | 10 | Upcoming |
| 12 | Microsoft | 10 | Upcoming |
| 13 | Google | 10 | Upcoming |
| 14 | Oracle | 10 | Upcoming |
| 15 | Adobe | 10 | Upcoming |

## Progress Summary

- Total Companies: 15
- Companies Completed: 6
- Remaining Companies: 9
- Total Planned Questions: 150
- Questions Completed: 60
- Remaining Questions: 90
- Overall Progress: 40%

## Skills Developed

Python | Data Structures | Algorithms | Problem Solving |
Hash Maps | Hash Sets | Sorting | Recursion |
Heaps | Prefix Sum | Sliding Window |
Technical Interview Preparation

## Author

**James Alladi**

- Artificial Intelligence
- Python Development
- Machine Learning
- Full Stack Development
- Data Structures and Algorithms

GitHub: [JAMESAlladi](https://github.com/JAMESAlladi)

LinkedIn: [Bhavanesh Nidamanuri](https://www.linkedin.com/in/bhavaneshnidamanuri)

## Support

If you find this repository helpful:

- Star the repository.
- Fork the repository.
- Practice the coding questions.
- Share it with other developers.
- Suggest improvements through GitHub Issues.

---

**Day 06 – Capgemini: Completed**

**Next: Day 07 – HCLTech Coding Interview Questions**

**Keep Learning. Keep Coding. Keep Building.**
