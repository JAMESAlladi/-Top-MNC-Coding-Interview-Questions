# Company: Wipro (Interview Practice)
# Question 02: Perfect Number
# Difficulty: Easy

# Problem Statement:
# Check whether a given integer
# is a perfect number.

# Example:
# Input: 28
# Output: True

from math import isqrt


# Method 1: Brute Force
def is_perfect_brute_force(number):
    if number <= 1:
        return False

    total = 0

    for i in range(1, number):
        if number % i == 0:
            total += i

    return total == number


# Method 2: Using Half Range
def is_perfect_half_range(number):
    if number <= 1:
        return False

    total = 0

    for i in range(1, number // 2 + 1):
        if number % i == 0:
            total += i

    return total == number


# Method 3: Optimized Square Root
def is_perfect_optimized(number):
    if number <= 1:
        return False

    total = 1

    for i in range(2, isqrt(number) + 1):
        if number % i == 0:
            total += i

            paired_divisor = number // i

            if paired_divisor != i:
                total += paired_divisor

    return total == number


# Find Perfect Numbers in a Range
def find_perfect_numbers(start, end):
    return [
        number
        for number in range(start, end + 1)
        if is_perfect_optimized(number)
    ]


# Sample Inputs and Outputs
number = 28

print("Original Number:", number)

print("Using Brute Force:",
      is_perfect_brute_force(number))

print("Using Half Range:",
      is_perfect_half_range(number))

print("Using Optimized Method:",
      is_perfect_optimized(number))

print("Perfect Numbers from 1 to 10000:",
      find_perfect_numbers(1, 10000))


# Test Cases
for check_perfect in (
    is_perfect_brute_force,
    is_perfect_half_range,
    is_perfect_optimized
):
    assert check_perfect(6) is True
    assert check_perfect(28) is True
    assert check_perfect(496) is True
    assert check_perfect(8128) is True
    assert check_perfect(12) is False
    assert check_perfect(1) is False
    assert check_perfect(0) is False
    assert check_perfect(-6) is False
    assert check_perfect(7) is False
    assert check_perfect(36) is False

assert find_perfect_numbers(1, 10000) == [
    6, 28, 496, 8128
]

print("All test cases passed!")


# Explanation:
# Method 1 checks all possible divisors.

# Method 2 checks divisors only up to
# half of the given number.

# Method 3 checks divisors up to the
# square root and adds divisor pairs.

# Method 1 - Brute Force:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 2 - Half Range:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 3 - Optimized:
# Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Complexity assumes constant-cost arithmetic.

# Recommended Interview Approach:
# Optimized Square Root Method
