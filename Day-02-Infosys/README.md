# Day 02 – Infosys Coding Interview Preparation

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Company](https://img.shields.io/badge/Company-Infosys-blue)
![Questions](https://img.shields.io/badge/Questions-10-orange)
![Level](https://img.shields.io/badge/Level-Easy%20to%20Medium-yellow)
![Topic](https://img.shields.io/badge/Topic-Data%20Structures%20and%20Algorithms-purple)

## Overview

This directory contains 10 Python coding interview practice
questions designed to prepare candidates for Infosys-style
technical interviews and software developer assessments.

Each solution includes:

- Detailed problem statement
- Multiple solution approaches
- Python implementations
- Sample inputs and outputs
- Test cases and edge cases
- Time and space complexity analysis
- Recommended interview approaches

These are practice questions and are not verified official
Infosys interview questions.

---

## Coding Questions and Solutions

| No. | Coding Question | Difficulty | Solution |
|---|---|---|---|
| 01 | Count Character Frequency | Easy | [Python](01_character_frequency.py) |
| 02 | Count Vowels and Consonants | Easy | [Python](02_vowels_consonants.py) |
| 03 | Find Largest and Smallest Element | Easy | [Python](03_largest_smallest_element.py) |
| 04 | Sum of Digits | Easy | [Python](04_sum_of_digits.py) |
| 05 | GCD and LCM | Easy | [Python](05_gcd_lcm.py) |
| 06 | Binary Search | Medium | [Python](06_binary_search.py) |
| 07 | Bubble Sort | Easy-Medium | [Python](07_bubble_sort.py) |
| 08 | Merge Two Sorted Arrays | Medium | [Python](08_merge_sorted_arrays.py) |
| 09 | Two Sum Problem | Medium | [Python](09_two_sum.py) |
| 10 | First Non-Repeating Character | Medium | [Python](10_first_non_repeating_character.py) |

---

## Repository Structure

```text
Day-02-Infosys/
├── 01_character_frequency.py
├── 02_vowels_consonants.py
├── 03_largest_smallest_element.py
├── 04_sum_of_digits.py
├── 05_gcd_lcm.py
├── 06_binary_search.py
├── 07_bubble_sort.py
├── 08_merge_sorted_arrays.py
├── 09_two_sum.py
├── 10_first_non_repeating_character.py
└── README.md
```

---

## Concepts Covered

### Python Fundamentals

- Variables and data types
- Conditional statements
- For loops and while loops
- Functions
- Recursion
- Generator expressions
- Built-in Python functions

### Data Structures

- Strings
- Lists
- Dictionaries
- Hash maps
- Heaps
- Arrays

### Algorithms

- Linear Search
- Binary Search
- Bubble Sort
- Two-Pointer Algorithm
- Euclidean Algorithm
- Frequency Counting
- Brute Force
- Hash Map Optimization

### Problem-Solving Techniques

- Divide and Conquer
- Iterative Programming
- Recursive Programming
- Algorithm Optimization
- Edge Case Handling
- Time and Space Complexity Analysis

---

## Sample Inputs and Outputs

| Question | Input | Expected Output |
|---|---|---|
| Character Frequency | banana | b:1, a:3, n:2 |
| Vowels and Consonants | Hello World | Vowels: 3, Consonants: 7 |
| Largest and Smallest | [10,25,3,99,45] | (99,3) |
| Sum of Digits | 12345 | 15 |
| GCD and LCM | 12,18 | GCD: 6, LCM: 36 |
| Binary Search | [10,20,30,40,50], target=30 | 2 |
| Bubble Sort | [5,3,1,4,2] | [1,2,3,4,5] |
| Merge Sorted Arrays | [1,3,5], [2,4,6] | [1,2,3,4,5,6] |
| Two Sum | [2,7,11,15], target=9 | [0,1] |
| First Unique Character | swiss | w |

---

## Algorithm Complexity Analysis

| Question | Recommended Approach | Time | Space |
|---|---|---|---|
| Character Frequency | Dictionary | O(n) average | O(k) |
| Vowels and Consonants | Single Pass | O(n) | O(n) |
| Largest and Smallest | Single Pass | O(n) | O(1) |
| Sum of Digits | While Loop | O(d) | O(1) |
| GCD and LCM | Euclidean Algorithm | O(log(min(a,b))) | O(1) |
| Binary Search | Iterative | O(log n) | O(1) |
| Bubble Sort | Optimized Bubble Sort | O(n²) | O(n) |
| Merge Sorted Arrays | Two Pointers | O(n+m) | O(n+m) |
| Two Sum | Hash Map | O(n) average | O(n) |
| First Unique Character | Dictionary | O(n) average | O(k) |

### Complexity Notation

- n: Number of input elements or characters
- m: Number of elements in the second array
- k: Number of distinct characters
- d: Number of digits in an integer

Space complexity includes copied strings or output lists
where applicable. Arithmetic complexity assumes
constant-cost integer operations.

---

## How to Run the Programs

### Prerequisites

- Python 3.x
- Git (optional)
- VS Code or any Python editor

No external Python libraries are required.

### Clone the Repository

```bash
git clone https://github.com/JAMESAlladi/Top-MNC-Coding-Interview-Questions.git
```

### Navigate to the Directory

```bash
cd Top-MNC-Coding-Interview-Questions
cd Day-02-Infosys
```

### Run Individual Programs

```bash
python3 01_character_frequency.py
python3 02_vowels_consonants.py
python3 03_largest_smallest_element.py
python3 04_sum_of_digits.py
python3 05_gcd_lcm.py
python3 06_binary_search.py
python3 07_bubble_sort.py
python3 08_merge_sorted_arrays.py
python3 09_two_sum.py
python3 10_first_non_repeating_character.py
```

---

## Interview Preparation Tips

1. Understand the problem before writing code.
2. Explain your approach to the interviewer.
3. Start with a brute-force solution when appropriate.
4. Improve the solution using efficient algorithms.
5. Explain time and space complexity.
6. Test empty inputs and single-element inputs.
7. Consider duplicates and negative numbers.
8. Use meaningful variable and function names.
9. Write clean and readable Python code.
10. Practice explaining your solutions without assistance.

---

## Learning Outcomes

After completing Day 02, learners should be able to:

- Solve string manipulation problems.
- Implement searching and sorting algorithms.
- Use dictionaries for efficient frequency counting.
- Apply the two-pointer technique.
- Understand recursive and iterative approaches.
- Optimize brute-force algorithms.
- Analyze algorithm complexity.
- Prepare for technical coding assessments.

---

## Day 02 Progress

- [x] Question 01 – Character Frequency
- [x] Question 02 – Vowels and Consonants
- [x] Question 03 – Largest and Smallest Element
- [x] Question 04 – Sum of Digits
- [x] Question 05 – GCD and LCM
- [x] Question 06 – Binary Search
- [x] Question 07 – Bubble Sort
- [x] Question 08 – Merge Two Sorted Arrays
- [x] Question 09 – Two Sum Problem
- [x] Question 10 – First Non-Repeating Character
- [x] README Documentation

---

## MNC Coding Interview Roadmap

| Day | Company | Questions | Status |
|---|---|---|---|
| 01 | TCS | 10 | Completed |
| 02 | Infosys | 10 | Completed |
| 03 | Wipro | 10 | Upcoming |
| 04 | Accenture | 10 | Upcoming |
| 05 | Cognizant | 10 | Upcoming |
| 06 | Capgemini | 10 | Upcoming |
| 07 | HCLTech | 10 | Upcoming |
| 08 | Tech Mahindra | 10 | Upcoming |
| 09 | Deloitte | 10 | Upcoming |
| 10 | IBM | 10 | Upcoming |
| 11 | Amazon | 10 | Upcoming |
| 12 | Microsoft | 10 | Upcoming |
| 13 | Google | 10 | Upcoming |
| 14 | Oracle | 10 | Upcoming |
| 15 | Adobe | 10 | Upcoming |

**Total Questions Planned:** 150

**Questions Completed:** 20

---

## Technologies Used

- Python
- Data Structures and Algorithms
- Git
- GitHub
- Markdown

---

## Author

**James Alladi**

Python | Artificial Intelligence | Machine Learning |
Software Development | Data Structures and Algorithms

- GitHub: [JAMESAlladi](https://github.com/JAMESAlladi)

---

## Support

If you find this repository helpful, consider giving
it a star on GitHub.

Happy Coding!
