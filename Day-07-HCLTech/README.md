
# Day 07 - HCLTech Coding Interview Preparation

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Company](https://img.shields.io/badge/Company-HCLTech-blue)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy%20to%20Medium-orange)
![Questions](https://img.shields.io/badge/Questions-10-green)
![Algorithms](https://img.shields.io/badge/Algorithms-DSA-purple)
![Progress](https://img.shields.io/badge/Day-07-brightgreen)

## Overview

This directory contains 10 Python coding interview
practice questions designed for HCLTech-style
technical interview preparation.

The questions cover mathematical programming,
string manipulation, searching, sorting, heaps,
dynamic programming, greedy algorithms, and
interval processing.

Each Python file contains:

- Problem explanation
- Multiple solution approaches
- Optimized algorithms
- Sample inputs and outputs
- Assertion-based test cases
- Edge case handling
- Time and space complexity analysis
- Interview preparation concepts

> Disclaimer: These are company-style practice
> questions, not verified official HCLTech
> interview questions.

---

## Coding Questions

| No. | Question | Difficulty | Topic | Solution |
|---|---|---|---|---|
| 01 | Check Abundant Number | Easy | Mathematics | [Python](01_abundant_number.py) |
| 02 | Check Duck Number | Easy | Number Manipulation | [Python](02_duck_number.py) |
| 03 | Convert Binary to Decimal | Easy | Number Systems | [Python](03_binary_to_decimal.py) |
| 04 | Find All Prime Factors | Easy | Mathematics | [Python](04_prime_factors.py) |
| 05 | Check String Rotation | Easy | Strings | [Python](05_string_rotation.py) |
| 06 | Heap Sort | Medium | Sorting and Heaps | [Python](06_heap_sort.py) |
| 07 | Find Kth Smallest Element | Medium | Heap and Quickselect | [Python](07_kth_smallest_element.py) |
| 08 | Maximum Sum Circular Subarray | Medium | Dynamic Programming | [Python](08_maximum_circular_subarray.py) |
| 09 | Merge Overlapping Intervals | Medium | Greedy Algorithm | [Python](09_merge_overlapping_intervals.py) |
| 10 | Search in Rotated Sorted Array | Medium | Binary Search | [Python](10_search_rotated_sorted_array.py) |

---

## Directory Structure

```text
Day-07-HCLTech/
|
|-- 01_abundant_number.py
|-- 02_duck_number.py
|-- 03_binary_to_decimal.py
|-- 04_prime_factors.py
|-- 05_string_rotation.py
|-- 06_heap_sort.py
|-- 07_kth_smallest_element.py
|-- 08_maximum_circular_subarray.py
|-- 09_merge_overlapping_intervals.py
|-- 10_search_rotated_sorted_array.py
|-- README.md
```

---

## Question 01 - Check Abundant Number

An abundant number is a positive integer whose
proper divisors have a sum greater than the number.

### Example

```text
Input: 12

Proper divisors: 1, 2, 3, 4, 6
Sum: 16

Output: True
```

### Recommended Solution

```python
from math import isqrt


def is_abundant(n):
    if n <= 1:
        return False

    total = 1

    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            total += i

            if i != n // i:
                total += n // i

    return total > n
```

- Time Complexity: O(sqrt(n))
- Auxiliary Space: O(1)

### Concepts

- Divisors
- Square root optimization
- Perfect numbers
- Deficient numbers
- Number classification

---

## Question 02 - Check Duck Number

A duck number is a positive integer containing
at least one zero in its decimal representation.

Leading zeros are not considered.

### Example

```text
Input: 1024
Output: True

Input: 1234
Output: False
```

### Recommended Solution

```python
def is_duck(n):
    if n <= 0:
        return False

    while n:
        if n % 10 == 0:
            return True

        n //= 10

    return False
```

- Time Complexity: O(d)
- Auxiliary Space: O(1)

Here, d represents the number of decimal digits.

---

## Question 03 - Convert Binary to Decimal

Convert a valid binary string into its
corresponding decimal integer.

### Example

```text
Input: "1011"

Calculation:
1 * 8 + 0 * 4 + 1 * 2 + 1 * 1

Output: 11
```

### Recommended Solution

```python
def binary_to_decimal(binary):
    if not binary or any(
        digit not in "01" for digit in binary
    ):
        raise ValueError("Invalid binary number")

    decimal = 0

    for digit in binary:
        decimal = decimal * 2 + int(digit)

    return decimal
```

- Time Complexity: O(n) arithmetic iterations
- Auxiliary Space: O(1) extra variables

### Concepts

- Binary number system
- Decimal number system
- Positional notation
- Bitwise operations
- Input validation

---

## Question 04 - Find All Prime Factors

Find all prime factors of a positive integer,
including repeated factors.

### Example

```text
Input: 84

84 = 2 * 2 * 3 * 7

Output: [2, 2, 3, 7]
```

### Recommended Solution

```python
def prime_factors(n):
    if n <= 0:
        raise ValueError("Expected positive integer")

    factors = []

    while n % 2 == 0:
        factors.append(2)
        n //= 2

    divisor = 3

    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor

        divisor += 2

    if n > 1:
        factors.append(n)

    return factors
```

- Time Complexity: O(sqrt(n)) worst case
- Auxiliary Space: O(1), excluding output

---

## Question 05 - Check String Rotation

Determine whether one string is a circular
rotation of another string.

### Example

```text
Input:
String 1 = "ABCD"
String 2 = "CDAB"

Output: True
```

### Recommended Solution

```python
def is_rotation(first, second):
    return (
        len(first) == len(second)
        and second in first + first
    )
```

- Auxiliary Space: O(n)
- Time depends on substring search implementation.
- A KMP-based implementation guarantees O(n) time.

### Concepts

- String concatenation
- Substring searching
- Circular rotation
- Pattern matching

---

## Question 06 - Heap Sort

Heap Sort is a comparison-based sorting algorithm
that uses a binary heap.

### Example

```text
Input: [12, 11, 13, 5, 6, 7]

Max Heap:
[13, 11, 12, 5, 6, 7]

Output:
[5, 6, 7, 11, 12, 13]
```

### Recommended Solution

```python
def heap_sort(arr):

    def heapify(n, i):
        while True:
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and arr[left] > arr[largest]:
                largest = left

            if right < n and arr[right] > arr[largest]:
                largest = right

            if largest == i:
                break

            arr[i], arr[largest] = (
                arr[largest], arr[i]
            )

            i = largest

    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(i, 0)

    return arr
```

- Time Complexity: O(n log n) worst case
- Auxiliary Space: O(1)
- Heap Construction: O(n)
- Stability: Not stable
- Modifies the input array

### Binary Heap Index Formulas

| Node | Formula |
|---|---|
| Parent | `(i - 1) // 2` |
| Left Child | `2 * i + 1` |
| Right Child | `2 * i + 2` |

---

## Question 07 - Find Kth Smallest Element

Find the element at position k when an array
is arranged in ascending order.

Duplicate elements are counted separately.

### Example

```text
Input: [7, 10, 4, 3, 20, 15]
k = 3

Sorted: [3, 4, 7, 10, 15, 20]

Output: 7
```

### Recommended Solution

```python
import heapq


def kth_smallest(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid k")

    heap = []

    for number in nums:
        heapq.heappush(heap, -number)

        if len(heap) > k:
            heapq.heappop(heap)

    return -heap[0]
```

- Time Complexity: O(n log(k + 1))
- Auxiliary Space: O(k)

### Alternative Approaches

- Sorting
- Selection Sort
- Min Heap
- Max Heap
- Randomized Quickselect
- Three-Way Quickselect

---

## Question 08 - Maximum Sum Circular Subarray

Find the maximum sum of a nonempty contiguous
subarray in a circular array.

### Example

```text
Input: [5, -3, 5]

Maximum normal sum: 7
Minimum subarray sum: -3
Total sum: 7

Circular sum: 7 - (-3) = 10

Output: 10
```

### Recommended Solution

```python
def max_circular_subarray(nums):
    if not nums:
        raise ValueError("Array cannot be empty")

    total = 0
    current_max = current_min = 0
    maximum = minimum = nums[0]

    for num in nums:
        current_max = max(num, current_max + num)
        maximum = max(maximum, current_max)

        current_min = min(num, current_min + num)
        minimum = min(minimum, current_min)

        total += num

    if maximum < 0:
        return maximum

    return max(maximum, total - minimum)
```

- Time Complexity: O(n)
- Auxiliary Space: O(1)

### Important Formula

```text
Circular Sum = Total Sum - Minimum Subarray Sum

Result = max(Normal Maximum Sum, Circular Sum)
```

All-negative arrays require special handling
to prevent selecting an empty subarray.

---

## Question 09 - Merge Overlapping Intervals

Merge overlapping closed intervals into
non-overlapping intervals.

### Example

```text
Input:
[[1, 3], [2, 6], [8, 10], [15, 18]]

Output:
[[1, 6], [8, 10], [15, 18]]
```

### Recommended Solution

```python
def merge_intervals(intervals):
    merged = []

    for start, end in sorted(intervals):
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(
                merged[-1][1], end
            )

    return merged
```

- Time Complexity: O(n log n)
- Auxiliary Space: O(n)
- Already sorted merging phase: O(n)

### Applications

- Meeting scheduling
- Calendar applications
- Resource allocation
- Reservation systems
- Timeline processing

---

## Question 10 - Search in Rotated Sorted Array

Find the target index in a rotated ascending
sorted array containing distinct integers.

Return -1 when the target does not exist.

### Example

```text
Input: [4, 5, 6, 7, 0, 1, 2]
Target: 0

Output: 4
```

### Recommended Solution

```python
def search_rotated(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1
```

- Time Complexity: O(log n)
- Auxiliary Space: O(1)

With duplicate elements, a modified approach
is required and worst-case time can become O(n).

---

## Complexity Summary

| Question | Recommended Approach | Time | Auxiliary Space |
|---|---|---|---|
| Abundant Number | Square Root | O(sqrt(n)) | O(1) |
| Duck Number | Digit Extraction | O(d) | O(1) |
| Binary to Decimal | Iterative Conversion | O(n) | O(1) |
| Prime Factors | Trial Division | O(sqrt(n)) | O(1)* |
| String Rotation | KMP Pattern Search | O(n) | O(n) |
| Heap Sort | Iterative Heapify | O(n log n) | O(1) |
| Kth Smallest | Max Heap | O(n log(k+1)) | O(k) |
| Circular Subarray | Kadane's Algorithm | O(n) | O(1) |
| Merge Intervals | Sorting and Greedy | O(n log n) | O(n) |
| Rotated Array Search | Modified Binary Search | O(log n) | O(1) |

*Excluding output storage.

Complexities for mathematical operations assume
a simplified unit-cost arithmetic model. Python
arbitrary-precision integer operations can require
additional time and memory.

---

## Algorithm Comparison

| Algorithm | Average Time | Worst Time |
|---|---|---|
| Linear Search | O(n) | O(n) |
| Binary Search | O(log n) | O(log n) |
| Bubble Sort | O(n²) | O(n²) |
| Selection Sort | O(n²) | O(n²) |
| Insertion Sort | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n²) |
| Heap Sort | O(n log n) | O(n log n) |
| Randomized Three-Way Quickselect | O(n) expected | O(n²) |
| Kadane's Algorithm | O(n) | O(n) |

---

## Sample Inputs and Outputs

| Question | Input | Expected Output |
|---|---|---|
| Abundant Number | 12 | True |
| Duck Number | 1024 | True |
| Binary to Decimal | "1011" | 11 |
| Prime Factors | 84 | [2, 2, 3, 7] |
| String Rotation | "ABCD", "CDAB" | True |
| Heap Sort | [5, 3, 1, 4, 2] | [1, 2, 3, 4, 5] |
| Kth Smallest | [7,10,4,3,20,15], k=3 | 7 |
| Circular Subarray | [5,-3,5] | 10 |
| Merge Intervals | [[1,3],[2,6]] | [[1,6]] |
| Rotated Search | [4,5,6,7,0,1,2], target=0 | 4 |

---

## Technical Concepts Covered

### Python Programming

- Functions
- Conditional statements
- For and while loops
- Recursion
- List manipulation
- String manipulation
- Dictionaries and sets
- Exception handling
- List comprehensions
- Standard library modules

### Data Structures

- Arrays
- Strings
- Stacks
- Binary heaps
- Priority queues
- Hash sets
- Intervals

### Algorithms

- Trial division
- Pattern matching
- Linear search
- Binary search
- Modified binary search
- Heap Sort
- Quickselect
- Greedy algorithms
- Sweep line algorithms
- Dynamic programming
- Kadane's Algorithm

### Optimization Techniques

- Square root optimization
- Early termination
- In-place operations
- Divide and conquer
- Space optimization
- Single-pass algorithms
- Heap-based selection

---

## Edge Cases

The solutions consider relevant edge cases such as:

- Empty arrays
- Empty strings
- Single-element arrays
- Negative integers
- Zero values
- Duplicate elements
- Invalid binary strings
- Invalid values of k
- Already sorted arrays
- Unrotated arrays
- Missing search targets
- Nested intervals
- Intervals sharing endpoints
- All-negative circular arrays
- Large integer inputs

---

## Testing Strategy

The Python solutions include relevant assertion-based
tests and randomized tests for selected algorithms.

Example:

```python
assert search_rotated(
    [4, 5, 6, 7, 0, 1, 2], 0
) == 4

assert search_rotated(
    [4, 5, 6, 7, 0, 1, 2], 3
) == -1

assert search_rotated([], 5) == -1
```

Testing objectives:

1. Verify expected outputs.
2. Validate edge cases.
3. Compare optimized and brute-force solutions.
4. Check input mutation behavior.
5. Validate exception handling.
6. Compare randomized results where applicable.

Expected successful execution message:

```text
All test cases passed!
```

Actual test status should be confirmed by running
the Python files.

---

## How to Explore Using GitHub

1. Open the repository.
2. Navigate to Day-07-HCLTech.
3. Select a Python solution.
4. Read the problem and implementation.
5. Compare the different approaches.
6. Review the test cases.
7. Study the complexity analysis.
8. Practice implementing the optimized solution.

No local installation is required to read the code
and documentation on GitHub.

---

## How to Run Locally (Optional)

### Clone Repository

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

### Navigate to Directory

```bash
cd Top-MNC-Coding-Interview-Questions/Day-07-HCLTech
```

### Execute Python Files

```bash
python3 01_abundant_number.py
python3 02_duck_number.py
python3 03_binary_to_decimal.py
python3 04_prime_factors.py
python3 05_string_rotation.py
python3 06_heap_sort.py
python3 07_kth_smallest_element.py
python3 08_maximum_circular_subarray.py
python3 09_merge_overlapping_intervals.py
python3 10_search_rotated_sorted_array.py
```

### Requirements

- Python 3.x
- Git (optional for cloning)
- No external Python packages required

---

## Important Interview Questions and Answers

### 1. What is an abundant number?

A positive integer whose proper divisors have
a sum greater than the integer itself.

### 2. What is prime factorization?

Representing an integer greater than one as
a product of prime numbers.

### 3. What is a binary heap?

A complete binary tree that satisfies either
the min-heap or max-heap property.

### 4. What is the difference between a min heap
and a max heap?

A min heap stores its smallest element at the
root, while a max heap stores its largest.

### 5. Is Heap Sort stable?

No. Conventional Heap Sort does not guarantee
the original order of equal elements.

### 6. What is the complexity of heap construction?

Bottom-up heap construction takes O(n) time.

### 7. What is Quickselect?

A partition-based algorithm used to find an
element of a specified rank.

### 8. What is Kadane's Algorithm?

A dynamic programming algorithm that finds the
maximum contiguous subarray sum in O(n) time.

### 9. Why calculate the minimum subarray sum
in a circular array?

Subtracting the minimum subarray sum from the
total sum produces a candidate wrapping sum.

### 10. What is a greedy algorithm?

An algorithm that makes locally optimal choices
to solve a problem where those choices lead
to a correct global solution.

### 11. Why sort intervals before merging?

Sorting by starting position allows overlapping
intervals to be processed consecutively.

### 12. What is modified binary search?

A variation of binary search that uses additional
conditions to identify which part of the search
range can contain the target.

### 13. What is the complexity of rotated array search?

O(log n) for distinct elements using modified
binary search.

### 14. What is the difference between time
and space complexity?

Time complexity describes how computational work
grows with input size. Space complexity describes
how memory usage grows with input size.

### 15. What is the difference between brute force
and an optimized solution?

Brute force examines possibilities directly.
An optimized solution uses algorithmic properties
to reduce unnecessary computational work.

---

## Interview Preparation Checklist

- [ ] Understand all 10 problem statements
- [ ] Practice mathematical programming
- [ ] Understand binary number conversion
- [ ] Practice prime factorization
- [ ] Understand string rotation
- [ ] Implement Heap Sort independently
- [ ] Understand min heaps and max heaps
- [ ] Practice Quickselect
- [ ] Implement Kadane's Algorithm
- [ ] Practice greedy interval merging
- [ ] Implement modified binary search
- [ ] Review time and space complexity
- [ ] Execute all Python test cases
- [ ] Explain optimized solutions without notes

---

## 15-Day MNC Preparation Roadmap

| Day | Company | Questions | Planned Progress |
|---|---|---|---|
| 01 | TCS | 10 | Completed |
| 02 | Infosys | 10 | Completed |
| 03 | Wipro | 10 | Completed |
| 04 | Accenture | 10 | Completed |
| 05 | Cognizant | 10 | Completed |
| 06 | Capgemini | 10 | Completed |
| 07 | HCLTech | 10 | Completed |
| 08 | Tech Mahindra | 10 | Upcoming |
| 09 | Deloitte | 10 | Upcoming |
| 10 | IBM | 10 | Upcoming |
| 11 | Amazon | 10 | Upcoming |
| 12 | Microsoft | 10 | Upcoming |
| 13 | Google | 10 | Upcoming |
| 14 | Oracle | 10 | Upcoming |
| 15 | Adobe | 10 | Upcoming |

---

## Overall Repository Progress

```text
Total Companies:       15
Companies Covered:      7
Remaining Companies:    8

Total Questions:      150
Questions Covered:     70
Remaining Questions:   80

Overall Progress: 46.67%
```

---

## Learning Outcomes

After studying this directory, learners should
be able to:

- Solve mathematical coding problems.
- Convert binary strings into decimal integers.
- Implement prime factorization.
- Solve string rotation problems.
- Understand binary heap operations.
- Implement Heap Sort from scratch.
- Solve kth element selection problems.
- Apply Kadane's Algorithm to circular arrays.
- Merge overlapping intervals efficiently.
- Implement modified binary search.
- Analyze algorithmic complexity.
- Design meaningful test cases.
- Explain solutions during technical interviews.

---

## Career Preparation

This repository supports technical interview
preparation for roles including:

- Python Developer
- Software Engineer
- Full Stack Developer
- Backend Developer
- Data Scientist
- Machine Learning Engineer
- AI Engineer
- Graduate Software Engineer

---

## Author

**James Alladi**

Python Developer | Full Stack Development |
Artificial Intelligence | Machine Learning |
Data Structures and Algorithms

- GitHub: [JAMESAlladi](https://github.com/JAMESAlladi)
- LinkedIn: [Bhavanesh Nidamanuri](https://www.linkedin.com/in/bhavaneshnidamanuri)

---

## Repository

[Top-MNC-Coding-Interview-Questions](https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions)

If you find this repository useful, consider
giving it a star and sharing it with others
preparing for technical interviews.

---

## Next Challenge

Day 08 - Tech Mahindra Coding Interview Preparation

Keep Learning. Keep Coding. Keep Improving.
