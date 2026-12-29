# Company: Cognizant (Interview Practice)
# Day 05 - Question 03
# Question: Find Trailing Zeros in Factorial
# Difficulty: Easy

# Problem Statement:
# Find the number of trailing zeros in n factorial.

import math


# Method 1: Using Factorial and String Conversion
def trailing_zeros_string(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    factorial = str(math.factorial(number))

    return len(factorial) - len(
        factorial.rstrip("0")
    )


# Method 2: Using Mathematical Loop
def trailing_zeros_brute_force(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    factorial = 1

    for i in range(1, number + 1):
        factorial *= i

    count = 0

    while factorial % 10 == 0:
        count += 1
        factorial //= 10

    return count


# Method 3: Counting Factors of Five
def trailing_zeros_count_factors(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    count = 0

    for i in range(5, number + 1, 5):
        current = i

        while current % 5 == 0:
            count += 1
            current //= 5

    return count


# Method 4: Optimized Mathematical Approach
def trailing_zeros_optimized(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    count = 0

    while number >= 5:
        number //= 5
        count += number

    return count


# Method 5: Using Recursion
def trailing_zeros_recursive(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    if number < 5:
        return 0

    return (
        number // 5
        + trailing_zeros_recursive(number // 5)
    )


# Method 6: Using Powers of Five
def trailing_zeros_powers(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    count = 0
    divisor = 5

    while divisor <= number:
        count += number // divisor
        divisor *= 5

    return count


# Additional Function:
# Count Trailing Zeros in Any Integer
def count_number_zeros(number):
    number = abs(number)

    if number == 0:
        return 1

    count = 0

    while number % 10 == 0:
        count += 1
        number //= 10

    return count


# Additional Function:
# Find the Smallest Factorial With
# At Least the Given Number of Zeros
def minimum_factorial_number(target):
    if target < 0:
        raise ValueError("Target must be non-negative")

    low = 0
    high = 5 * target

    while low < high:
        mid = (low + high) // 2

        if trailing_zeros_optimized(mid) >= target:
            high = mid
        else:
            low = mid + 1

    return low


# Additional Function:
# Display Factorial Zero Details
def factorial_zero_details(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    contributions = {}
    divisor = 5

    while divisor <= number:
        contributions[divisor] = number // divisor
        divisor *= 5

    return {
        "number": number,
        "contributions": contributions,
        "trailing_zeros": sum(contributions.values())
    }


# Sample Inputs and Outputs
number = 25

print("Original Number:", number)

print("Using String Conversion:",
      trailing_zeros_string(number))

print("Using Brute Force:",
      trailing_zeros_brute_force(number))

print("Using Factor Counting:",
      trailing_zeros_count_factors(number))

print("Using Optimized Approach:",
      trailing_zeros_optimized(number))

print("Using Recursion:",
      trailing_zeros_recursive(number))

print("Using Powers of Five:",
      trailing_zeros_powers(number))

print("Trailing Zeros in 12000:",
      count_number_zeros(12000))

print("Factorial Zero Details:",
      factorial_zero_details(number))

print("Trailing Zeros in 100!:",
      trailing_zeros_optimized(100))

print("Trailing Zeros in 1000!:",
      trailing_zeros_optimized(1000))

print("Minimum n With At Least 10 Zeros:",
      minimum_factorial_number(10))


# Test Cases
for find_zeros in (
    trailing_zeros_string,
    trailing_zeros_brute_force,
    trailing_zeros_count_factors,
    trailing_zeros_optimized,
    trailing_zeros_recursive,
    trailing_zeros_powers
):
    assert find_zeros(0) == 0
    assert find_zeros(1) == 0
    assert find_zeros(4) == 0
    assert find_zeros(5) == 1
    assert find_zeros(9) == 1
    assert find_zeros(10) == 2
    assert find_zeros(15) == 3
    assert find_zeros(20) == 4
    assert find_zeros(24) == 4
    assert find_zeros(25) == 6
    assert find_zeros(50) == 12
    assert find_zeros(100) == 24
    assert find_zeros(125) == 31
    assert find_zeros(1000) == 249

    # Invalid Input Test
    try:
        find_zeros(-5)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Negative input should raise ValueError"
        )


# Large Input Tests
assert trailing_zeros_optimized(10000) == 2499
assert trailing_zeros_optimized(100000) == 24999
assert trailing_zeros_optimized(1000000) == 249998


# Integer Trailing Zero Tests
assert count_number_zeros(12000) == 3
assert count_number_zeros(100) == 2
assert count_number_zeros(123) == 0
assert count_number_zeros(-1000) == 3
assert count_number_zeros(0) == 1


# Binary Search Tests
assert minimum_factorial_number(0) == 0
assert minimum_factorial_number(1) == 5
assert minimum_factorial_number(5) == 25
assert minimum_factorial_number(6) == 25
assert minimum_factorial_number(10) == 45


# Details Test
assert factorial_zero_details(25) == {
    "number": 25,
    "contributions": {5: 5, 25: 1},
    "trailing_zeros": 6
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a non-negative integer n.
# Step 2: Initialize count to zero.
# Step 3: Divide n by 5 using integer division.
# Step 4: Add the quotient to count.
# Step 5: Repeat until n becomes smaller than 5.
# Step 6: Return the total count.


# Mathematical Formula:
# Trailing zeros =
# floor(n/5) + floor(n/25)
# + floor(n/125) + ...


# Complexity Analysis:

# Method 1 - String Conversion:
# Requires computing the entire factorial.
# Factorial storage grows as Theta(n log n) bits.
# Decimal conversion adds additional overhead.

# Method 2 - Brute Force:
# Requires n multiplications and repeated division.
# Factorial storage grows as Theta(n log n) bits.

# Method 3 - Factor Counting:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 4 - Optimized Approach:
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

# Method 5 - Recursion:
# Time Complexity: O(log n)
# Auxiliary Space: O(log n)

# Method 6 - Powers of Five:
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

# Additional Binary Search:
# Time Complexity: O(log^2(target + 1))
# Auxiliary Space: O(1)

# Complexity assumes unit-cost arithmetic
# for the optimized counting algorithms.

# Assumptions:
# Input must be a non-negative integer.
# Negative inputs raise ValueError.
# Factorials use decimal representation.
# Zero factorial is equal to 1.

# Recommended Interview Approach:
# Optimized Mathematical Approach
