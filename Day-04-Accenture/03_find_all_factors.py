# Company: Accenture (Interview Practice)
# Day 04 - Question 03
# Question: Find All Factors of a Number
# Difficulty: Easy

# Problem Statement:
# Find all positive factors of a given integer.

from math import isqrt


# Input Validation
def validate_number(number):
    if number <= 0:
        raise ValueError("Number must be positive")


# Method 1: Using For Loop
def find_factors_loop(number):
    validate_number(number)

    factors = []

    for i in range(1, number + 1):
        if number % i == 0:
            factors.append(i)

    return factors


# Method 2: Using List Comprehension
def find_factors_comprehension(number):
    validate_number(number)

    return [
        i
        for i in range(1, number + 1)
        if number % i == 0
    ]


# Method 3: Using Half Range
def find_factors_half_range(number):
    validate_number(number)

    factors = []

    for i in range(1, number // 2 + 1):
        if number % i == 0:
            factors.append(i)

    factors.append(number)

    return factors


# Method 4: Using Square Root and Sorting
def find_factors_sqrt(number):
    validate_number(number)

    factors = []

    for i in range(1, isqrt(number) + 1):
        if number % i == 0:
            factors.append(i)

            paired_factor = number // i

            if paired_factor != i:
                factors.append(paired_factor)

    return sorted(factors)


# Method 5: Optimized Factor Pair Algorithm
# Returns sorted factors without using sorting.
def find_factors_optimized(number):
    validate_number(number)

    small_factors = []
    large_factors = []

    for i in range(1, isqrt(number) + 1):
        if number % i == 0:
            small_factors.append(i)

            paired_factor = number // i

            if paired_factor != i:
                large_factors.append(paired_factor)

    return small_factors + large_factors[::-1]


# Additional Function: Count Factors
def count_factors(number):
    validate_number(number)

    count = 0

    for i in range(1, isqrt(number) + 1):
        if number % i == 0:
            if i == number // i:
                count += 1
            else:
                count += 2

    return count


# Additional Function: Sum of Factors
def sum_of_factors(number):
    return sum(find_factors_optimized(number))


# Additional Function: Check Prime Number
def is_prime(number):
    if number < 2:
        return False

    return count_factors(number) == 2


# Sample Inputs and Outputs
number = 36

print("Original Number:", number)

print("Using For Loop:",
      find_factors_loop(number))

print("Using List Comprehension:",
      find_factors_comprehension(number))

print("Using Half Range:",
      find_factors_half_range(number))

print("Using Square Root:",
      find_factors_sqrt(number))

print("Using Optimized Algorithm:",
      find_factors_optimized(number))

print("Total Factors:", count_factors(number))
print("Sum of Factors:", sum_of_factors(number))
print("Is Prime:", is_prime(number))


# Test Cases
for find_factors in (
    find_factors_loop,
    find_factors_comprehension,
    find_factors_half_range,
    find_factors_sqrt,
    find_factors_optimized
):
    assert find_factors(1) == [1]
    assert find_factors(2) == [1, 2]
    assert find_factors(7) == [1, 7]

    assert find_factors(12) == [
        1, 2, 3, 4, 6, 12
    ]

    assert find_factors(28) == [
        1, 2, 4, 7, 14, 28
    ]

    assert find_factors(36) == [
        1, 2, 3, 4, 6, 9, 12, 18, 36
    ]

    assert find_factors(100) == [
        1, 2, 4, 5, 10, 20, 25, 50, 100
    ]

    assert find_factors(97) == [1, 97]

    # Invalid Input Tests
    for invalid_number in (0, -10):
        try:
            find_factors(invalid_number)
        except ValueError:
            pass
        else:
            raise AssertionError(
                "Expected ValueError"
            )


# Additional Test Cases
assert count_factors(36) == 9
assert count_factors(12) == 6
assert count_factors(1) == 1
assert count_factors(7) == 2

assert sum_of_factors(12) == 28
assert sum_of_factors(36) == 91

assert is_prime(7) is True
assert is_prime(97) is True
assert is_prime(36) is False
assert is_prime(1) is False
assert is_prime(0) is False

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a positive integer.
# Step 2: Iterate from 1 to its square root.
# Step 3: Check whether the remainder is zero.
# Step 4: Store the divisor and its paired factor.
# Step 5: Avoid duplicate square root factors.
# Step 6: Combine factors in ascending order.


# Complexity Analysis:
# n = input number
# k = number of factors

# Method 1 - For Loop:
# Time Complexity: O(n)
# Space Complexity: O(k)

# Method 2 - List Comprehension:
# Time Complexity: O(n)
# Space Complexity: O(k)

# Method 3 - Half Range:
# Time Complexity: O(n)
# Space Complexity: O(k)

# Method 4 - Square Root and Sorting:
# Time Complexity: O(sqrt(n) + k log k)
# Space Complexity: O(k)

# Method 5 - Optimized Factor Pairs:
# Time Complexity: O(sqrt(n))
# Space Complexity: O(k)

# Count Factors:
# Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Assumptions:
# Input must be a positive integer.
# Factors are returned in ascending order.
# Duplicate factors are not allowed.
# Complexity uses unit-cost integer arithmetic.

# Recommended Interview Approach:
# Optimized Square Root Factor Pair Algorithm
