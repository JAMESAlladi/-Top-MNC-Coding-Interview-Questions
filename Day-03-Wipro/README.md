
# Day 03 - Wipro Coding Interview Preparation

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Company](https://img.shields.io/badge/Company-Wipro-purple)
![Questions](https://img.shields.io/badge/Questions-10-blue)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy%20to%20Medium-orange)
![Progress](https://img.shields.io/badge/Progress-100%25-brightgreen)
![DSA](https://img.shields.io/badge/DSA-Interview%20Preparation-red)

## Overview

Welcome to Day 03 of my 15-Day MNC Coding Interview Preparation Challenge.

This module focuses on Wipro-style coding interview practice using Python, mathematical algorithms, arrays, sorting, stacks, hash maps, two-pointer techniques, and dynamic programming.

Each coding problem includes:

- Problem statement
- Multiple solution approaches
- Python implementation
- Sample inputs and outputs
- Test cases
- Edge case handling
- Time complexity analysis
- Space complexity analysis
- Recommended interview approach

> These are company-style practice questions, not verified official Wipro interview questions.

---

## Coding Questions

| No. | Coding Question | Difficulty | Solution |
|---|---|---|---|
| 01 | Reverse an Integer | Easy | [View Code](01_reverse_integer.py) |
| 02 | Perfect Number | Easy | [View Code](02_perfect_number.py) |
| 03 | Strong Number | Easy | [View Code](03_strong_number.py) |
| 04 | Decimal to Binary Conversion | Easy | [View Code](04_decimal_to_binary.py) |
| 05 | Find Duplicate Elements | Easy | [View Code](05_find_duplicate_elements.py) |
| 06 | Rotate an Array | Medium | [View Code](06_rotate_array.py) |
| 07 | Selection Sort | Easy | [View Code](07_selection_sort.py) |
| 08 | Move Zeros to End | Medium | [View Code](08_move_zeros_to_end.py) |
| 09 | Valid Parentheses | Medium | [View Code](09_valid_parentheses.py) |
| 10 | Maximum Subarray Sum | Medium | [View Code](10_maximum_subarray_sum.py) |

---

## Repository Structure

```text
Day-03-Wipro/
├── 01_reverse_integer.py
├── 02_perfect_number.py
├── 03_strong_number.py
├── 04_decimal_to_binary.py
├── 05_find_duplicate_elements.py
├── 06_rotate_array.py
├── 07_selection_sort.py
├── 08_move_zeros_to_end.py
├── 09_valid_parentheses.py
├── 10_maximum_subarray_sum.py
└── README.md
```

---

## Concepts Covered

### Python Fundamentals

- Variables and data types
- Conditional statements
- Loops and iterations
- Functions
- Recursion
- List comprehension
- Exception handling
- Python built-in functions

### Data Structures

- Arrays and lists
- Strings
- Dictionaries
- Sets
- Stacks
- Deque
- Hash maps

### Algorithms

- Mathematical algorithms
- Digit manipulation
- Factorial computation
- Binary number conversion
- Frequency counting
- Selection Sort
- Array rotation
- Two-pointer algorithm
- Stack-based validation
- Dynamic programming
- Kadane's Algorithm

---

## Time and Space Complexity

The following table describes the recommended solution for each problem.

| Problem | Recommended Approach | Time | Auxiliary Space |
|---|---|---|---|
| Reverse Integer | Mathematical Loop | O(d) | O(1) |
| Perfect Number | Square Root Method | O(sqrt(n)) | O(1) |
| Strong Number | Precomputed Factorials | O(d) | O(1) |
| Decimal to Binary | Division Method | O(log n)* | O(log n) |
| Find Duplicates | Hash Set | O(n + k log k) | O(n) |
| Rotate Array | Reversal Algorithm | O(n) | O(1) |
| Selection Sort | In-Place Selection Sort | O(n²) | O(1) |
| Move Zeros | Two Pointers | O(n) | O(1) |
| Valid Parentheses | Stack | O(n) | O(n) |
| Maximum Subarray | Kadane's Algorithm | O(n) | O(1) |

Where:

- n represents the input size or numeric value.
- d represents the number of digits.
- k represents the number of distinct duplicate elements.
- Auxiliary space excludes the returned output unless noted.
- Hash-based complexity assumes average-case hash operations.
- *Binary conversion requires logarithmically many division steps. Repeated string concatenation can add extra copying costs.

---

## Sample Inputs and Outputs

### Question 01: Reverse an Integer

```text
Input: 12345
Output: 54321

Input: -123
Output: -321
```

### Question 02: Perfect Number

```text
Input: 28
Output: True

Input: 10
Output: False
```

### Question 03: Strong Number

```text
Input: 145
Output: True

Explanation:
1! + 4! + 5! = 145
```

### Question 04: Decimal to Binary

```text
Input: 25
Output: 11001
```

### Question 05: Find Duplicate Elements

```text
Input: [1, 2, 3, 2, 4, 5, 1, 3]
Output: [1, 2, 3]
```

### Question 06: Rotate an Array

```text
Input: [1, 2, 3, 4, 5, 6, 7]
Rotation: 3

Right Rotation:
[5, 6, 7, 1, 2, 3, 4]

Left Rotation:
[4, 5, 6, 7, 1, 2, 3]
```

### Question 07: Selection Sort

```text
Input: [64, 25, 12, 22, 11]
Output: [11, 12, 22, 25, 64]
```

### Question 08: Move Zeros to End

```text
Input: [0, 1, 0, 3, 12]
Output: [1, 3, 12, 0, 0]
```

### Question 09: Valid Parentheses

```text
Input: "({[]})"
Output: True

Input: "([)]"
Output: False
```

### Question 10: Maximum Subarray Sum

```text
Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]

Maximum Subarray: [4, -1, 2, 1]
Maximum Sum: 6
```

---

## Important Interview Algorithms

### 1. Two-Pointer Algorithm

The two-pointer technique uses two indices to process data efficiently.

Applications:

- Moving zeros
- Removing duplicates from sorted arrays
- Reversing arrays
- Finding pairs in sorted arrays
- Palindrome checking

### 2. Stack Data Structure

A stack follows the LIFO principle.

LIFO: Last In, First Out.

Applications:

- Valid parentheses
- Expression evaluation
- Syntax validation
- Undo operations
- Depth-first search

### 3. Kadane's Algorithm

Kadane's Algorithm finds the maximum contiguous subarray sum in linear time.

```python
def kadane(numbers):
    if not numbers:
        raise ValueError("Array cannot be empty")

    current_sum = numbers[0]
    maximum_sum = numbers[0]

    for i in range(1, len(numbers)):
        current_sum = max(
            numbers[i],
            current_sum + numbers[i]
        )

        maximum_sum = max(
            maximum_sum,
            current_sum
        )

    return maximum_sum
```

Time Complexity: O(n)

Auxiliary Space Complexity: O(1)

### 4. Selection Sort

Selection Sort repeatedly selects the smallest element from the unsorted portion of an array.

Properties:

- Simple implementation
- In-place sorting
- Quadratic time complexity
- Generally not stable
- At most n - 1 necessary swaps

### 5. Hash-Based Algorithms

Hash sets and dictionaries support efficient average-case searching and frequency counting.

Applications:

- Duplicate detection
- Frequency counting
- Two Sum
- Anagram checking
- Finding unique elements

---

## How to Run the Programs

### Prerequisites

- Python 3
- Git (optional)
- VS Code or another Python editor (optional)

No third-party Python packages are required.

### Clone the Repository

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

### Navigate to the Day 03 Folder

```bash
cd Top-MNC-Coding-Interview-Questions/Day-03-Wipro
```

### Run Individual Programs

```bash
python3 01_reverse_integer.py
python3 02_perfect_number.py
python3 03_strong_number.py
python3 04_decimal_to_binary.py
python3 05_find_duplicate_elements.py
python3 06_rotate_array.py
python3 07_selection_sort.py
python3 08_move_zeros_to_end.py
python3 09_valid_parentheses.py
python3 10_maximum_subarray_sum.py
```

### Run All Programs

For macOS and Linux:

```bash
for file in *.py; do
    echo "Running $file"
    python3 "$file" || exit 1
done
```

For Windows PowerShell:

```powershell
Get-ChildItem *.py | ForEach-Object {
    python $_.FullName
    if ($LASTEXITCODE -ne 0) {
        throw "Test execution failed"
    }
}
```

---

## Testing Strategy

The programs include Python assertions to validate expected results.

Test scenarios include:

- Empty inputs
- Single-element arrays
- Negative numbers
- Positive numbers
- Duplicate elements
- Already sorted arrays
- Reverse sorted arrays
- Arrays containing only zeros
- Invalid bracket sequences
- Large rotation counts
- Arrays containing only negative numbers

Expected success message in programs with assertion tests:

```text
All test cases passed!
```

---

## Interview Preparation Strategy

For every coding question:

1. Understand the problem statement.
2. Identify input and output requirements.
3. Discuss assumptions and constraints.
4. Explain the brute-force solution.
5. Identify a more efficient approach.
6. Implement clean and readable code.
7. Test normal and edge cases.
8. Explain time and space complexity.
9. Discuss alternative approaches.
10. Practice explaining the solution verbally.

---

## Frequently Asked Interview Questions

### What is the difference between an array and a linked list?

Arrays provide efficient indexed access, while linked lists store elements in connected nodes.

### What is a stack?

A stack is a linear data structure that follows the Last In, First Out principle.

### What is dynamic programming?

Dynamic programming solves problems using related subproblems and their previously computed results.

### What is an in-place algorithm?

An in-place algorithm modifies the original data structure using a constant amount of auxiliary space in the strict sense.

### What is time complexity?

Time complexity describes how the computational work of an algorithm grows with its input size.

### What is space complexity?

Space complexity describes how memory requirements grow with input size.

### Why is Kadane's Algorithm efficient?

It processes the array once while maintaining the current and maximum subarray sums.

### Why are sets useful?

Sets store unique elements and provide average-case constant-time membership checks.

---

## Skills Developed

- Python programming
- Problem-solving
- Data structures and algorithms
- Mathematical reasoning
- Logical thinking
- Algorithm optimization
- Dynamic programming
- Code debugging
- Test case design
- Technical documentation
- Git and GitHub
- Technical interview preparation

---

## Technologies Used

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)

---

## 15-Day MNC Interview Preparation Roadmap

| Day | Company | Questions | Status |
|---|---|---|---|
| Day 01 | TCS | 10 | Completed |
| Day 02 | Infosys | 10 | Completed |
| Day 03 | Wipro | 10 | Completed |
| Day 04 | Accenture | 10 | Upcoming |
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

- Total Companies: 15
- Target Coding Questions: 150
- Completed Questions: 30
- Remaining Questions: 120
- Completed Days: 3
- Remaining Days: 12
- Overall Progress: 20%

![Progress](https://img.shields.io/badge/Overall%20Progress-20%25-blue)

---

## Day 03 Completion Checklist

- [x] Reverse an Integer
- [x] Perfect Number
- [x] Strong Number
- [x] Decimal to Binary Conversion
- [x] Find Duplicate Elements
- [x] Rotate an Array
- [x] Selection Sort
- [x] Move Zeros to End
- [x] Valid Parentheses
- [x] Maximum Subarray Sum
- [x] README Documentation

---

## Author

**James Alladi**

Python | Full Stack Development | Artificial Intelligence | Machine Learning | Data Structures and Algorithms

GitHub: [JAMESAlladi](https://github.com/JAMESAlladi)

---

## Support

If you find this repository useful:

- Star the repository.
- Fork the repository.
- Practice the coding questions.
- Suggest improvements through pull requests.
- Share it with other developers preparing for technical interviews.

---

## Navigation

[Previous Day - Infosys](../Day-02-Infosys/)

[Main Repository](../)

---

**Day 03 Completed | Wipro Coding Interview Preparation**

**Next: Day 04 - Accenture Coding Interview Preparation**

Keep Learning. Keep Coding. Keep Improving.
