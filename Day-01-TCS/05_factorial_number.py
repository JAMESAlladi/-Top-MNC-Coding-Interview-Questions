# Company: TCS (Interview Practice)
# Question 05: Factorial of a Number
# Difficulty: Easy

# Problem Statement:
# Write a Python program to calculate
# the factorial of a non-negative integer.

# Example:
# Input: 5
# Output: 120

import math


# Method 1: Using a Loop
def factorial_iterative(n):
    if n < 0:
        raise ValueError("Number must be non-negative")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# Method 2: Using Recursion
def factorial_recursive(n):
    if n < 0:
        raise ValueError("Number must be non-negative")

    if n <= 1:
        return 1

    return n * factorial_recursive(n - 1)


# Method 3: Using Built-in Function
def factorial_builtin(n):
    return math.factorial(n)


# Sample Inputs and Outputs
print("Factorial of 5:", factorial_iterative(5))
print("Factorial of 6:", factorial_recursive(6))
print("Factorial of 7:", factorial_builtin(7))
print("Factorial of 0:", factorial_iterative(0))


# Test Cases
for factorial in (
    factorial_iterative,
    factorial_recursive,
    factorial_builtin
):
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6
    assert factorial(5) == 120
    assert factorial(6) == 720
    assert factorial(10) == 3628800

    try:
        factorial(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("Negative input must fail")

print("All test cases passed!")


# Explanation:
# Method 1 multiplies numbers from 1 to n.
# Method 2 calls itself until n reaches 1.
# Method 3 uses Python's built-in math module.

# Method 1 - Iteration:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

# Method 2 - Recursion:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(n)

# Complexity assumes constant-cost arithmetic.
# Actual large-integer arithmetic costs increase
# as the factorial result grows.

# Recommended Interview Approach: Iteration
