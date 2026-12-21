# Company: TCS (Interview Practice)
# Question 03: Prime Number Check
# Difficulty: Easy

# Problem Statement:
# Write a Python program to check whether
# a given integer is a prime number.

# Example:
# Input: 17
# Output: True

import math


# Method 1: Brute Force
def is_prime(number):
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


# Method 2: Optimized Approach
def is_prime_optimized(number):
    if number < 2:
        return False

    for i in range(2, math.isqrt(number) + 1):
        if number % i == 0:
            return False

    return True


# Sample Inputs and Outputs
print("17 is prime:", is_prime(17))
print("10 is prime:", is_prime(10))
print("29 is prime:", is_prime_optimized(29))
print("49 is prime:", is_prime_optimized(49))


# Test Cases
for check_prime in (is_prime, is_prime_optimized):
    assert check_prime(2) == True
    assert check_prime(7) == True
    assert check_prime(17) == True
    assert check_prime(10) == False
    assert check_prime(1) == False
    assert check_prime(0) == False
    assert check_prime(-5) == False
    assert check_prime(49) == False

print("All test cases passed!")


# Explanation:
# Method 1 checks every possible divisor
# from 2 to number - 1.

# Method 2 checks divisors only up to
# the square root of the number.

# Method 1:
# Time Complexity: O(n)
# Space Complexity: O(1)

# Method 2:
# Time Complexity: O(sqrt(n))
# Space Complexity: O(1)
