# Company: Wipro (Interview Practice)
# Question 03: Strong Number
# Difficulty: Easy

# Problem Statement:
# Check whether the sum of factorials
# of individual digits equals the number.

# Example:
# Input: 145
# Output: True

import math


# Helper Function: Calculate Factorial
def factorial(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


# Method 1: Using While Loop
def is_strong_loop(number):
    if number <= 0:
        return False

    original = number
    total = 0

    while number > 0:
        digit = number % 10
        total += factorial(digit)
        number //= 10

    return total == original


# Method 2: Using Built-in Factorial
def is_strong_builtin(number):
    if number <= 0:
        return False

    total = sum(
        math.factorial(int(digit))
        for digit in str(number)
    )

    return total == number


# Method 3: Optimized Lookup Table
FACTORIALS = [
    math.factorial(i)
    for i in range(10)
]


def is_strong_optimized(number):
    if number <= 0:
        return False

    original = number
    total = 0

    while number > 0:
        digit = number % 10
        total += FACTORIALS[digit]
        number //= 10

    return total == original


# Find Strong Numbers in a Range
def find_strong_numbers(start, end):
    return [
        number
        for number in range(start, end + 1)
        if is_strong_optimized(number)
    ]


# Sample Inputs and Outputs
number = 145

print("Original Number:", number)

print("Using While Loop:",
      is_strong_loop(number))

print("Using Built-in Factorial:",
      is_strong_builtin(number))

print("Using Optimized Method:",
      is_strong_optimized(number))

print("Strong Numbers from 1 to 50000:",
      find_strong_numbers(1, 50000))


# Test Cases
for check_strong in (
    is_strong_loop,
    is_strong_builtin,
    is_strong_optimized
):
    assert check_strong(1) is True
    assert check_strong(2) is True
    assert check_strong(145) is True
    assert check_strong(40585) is True
    assert check_strong(123) is False
    assert check_strong(100) is False
    assert check_strong(0) is False
    assert check_strong(-145) is False
    assert check_strong(10) is False
    assert check_strong(999) is False

assert factorial(0) == 1
assert factorial(5) == 120

assert find_strong_numbers(1, 50000) == [
    1, 2, 145, 40585
]

print("All test cases passed!")


# Explanation:
# Step 1: Store the original number.
# Step 2: Extract each digit using % 10.
# Step 3: Calculate the factorial of the digit.
# Step 4: Add the factorial to the total.
# Step 5: Compare the total with the original.

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 2 - Built-in Factorial:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 3 - Lookup Table:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# d represents the number of digits.
# Each digit is between 0 and 9.
# Complexity assumes constant-cost arithmetic.

# Recommended Interview Approach:
# Optimized Factorial Lookup Table
