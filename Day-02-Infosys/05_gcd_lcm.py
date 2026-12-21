# Company: Infosys (Interview Practice)
# Question 05: GCD and LCM
# Difficulty: Easy

# Problem Statement:
# Find the Greatest Common Divisor (GCD)
# and Least Common Multiple (LCM)
# of two integers.

# Example:
# Input: 12, 18
# Output: GCD = 6, LCM = 36

import math


# Method 1: Using Euclidean Algorithm
def gcd_euclidean(a, b):
    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


# Method 2: Using Recursion
def gcd_recursive(a, b):
    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


# Method 3: Using Built-in Function
def gcd_builtin(a, b):
    return math.gcd(a, b)


# Calculate LCM
def calculate_lcm(a, b):
    if a == 0 or b == 0:
        return 0

    return abs(a * b) // gcd_euclidean(a, b)


# Sample Inputs and Outputs
a = 12
b = 18

print("First Number:", a)
print("Second Number:", b)

print("GCD Using Euclidean:",
      gcd_euclidean(a, b))

print("GCD Using Recursion:",
      gcd_recursive(a, b))

print("GCD Using Built-in:",
      gcd_builtin(a, b))

print("LCM:", calculate_lcm(a, b))


# GCD Test Cases
for gcd in (
    gcd_euclidean,
    gcd_recursive,
    gcd_builtin
):
    assert gcd(12, 18) == 6
    assert gcd(24, 36) == 12
    assert gcd(7, 13) == 1
    assert gcd(10, 10) == 10
    assert gcd(0, 5) == 5
    assert gcd(0, 0) == 0
    assert gcd(-12, 18) == 6


# LCM Test Cases
assert calculate_lcm(12, 18) == 36
assert calculate_lcm(4, 6) == 12
assert calculate_lcm(7, 13) == 91
assert calculate_lcm(10, 10) == 10
assert calculate_lcm(0, 5) == 0
assert calculate_lcm(0, 0) == 0
assert calculate_lcm(-12, 18) == 36

print("All test cases passed!")


# Explanation:
# The Euclidean algorithm repeatedly replaces
# a with b and b with the remainder of a / b.
# The process stops when b becomes zero.

# LCM Formula:
# LCM(a, b) = abs(a * b) / GCD(a, b)
# For nonzero integers.

# Method 1 - Euclidean Algorithm:
# Time Complexity: O(log(min(a, b)))
# Auxiliary Space Complexity: O(1)

# Method 2 - Recursion:
# Time Complexity: O(log(min(a, b)))
# Space Complexity: O(log(min(a, b)))

# Complexity assumes positive input magnitudes
# and constant-cost arithmetic.

# Recommended Interview Approach:
# Iterative Euclidean Algorithm
