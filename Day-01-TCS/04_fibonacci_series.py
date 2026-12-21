# Company: TCS (Interview Practice)
# Question 04: Fibonacci Series
# Difficulty: Easy

# Problem Statement:
# Write a Python program to generate the
# first n numbers of the Fibonacci series.

# Example:
# Input: 7
# Output: [0, 1, 1, 2, 3, 5, 8]


# Method 1: Using a Loop
def fibonacci_series(n):
    result = []
    a, b = 0, 1

    for i in range(n):
        result.append(a)
        a, b = b, a + b

    return result


# Method 2: Using Recursion
def fibonacci_recursive(n):
    if n < 0:
        raise ValueError("Index must be non-negative")

    if n <= 1:
        return n

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Sample Inputs and Outputs
print("First 10 Fibonacci numbers:")
print(fibonacci_series(10))

print("Using Recursion:")
print([fibonacci_recursive(i) for i in range(10)])


# Test Cases
assert fibonacci_series(0) == []
assert fibonacci_series(1) == [0]
assert fibonacci_series(2) == [0, 1]
assert fibonacci_series(5) == [0, 1, 1, 2, 3]
assert fibonacci_series(7) == [0, 1, 1, 2, 3, 5, 8]

assert fibonacci_recursive(0) == 0
assert fibonacci_recursive(1) == 1
assert fibonacci_recursive(6) == 8
assert fibonacci_recursive(9) == 34

print("All test cases passed!")


# Explanation:
# The iterative method generates Fibonacci
# numbers by updating two variables.

# The recursive method calculates a Fibonacci
# number by calling itself with smaller indices.

# Method 1 - Iteration:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# Output Space Complexity: O(n)

# Method 2 - Recursion:
# Time Complexity: O(2^n) upper bound
# Space Complexity: O(n)

# Recommended Approach: Iteration
