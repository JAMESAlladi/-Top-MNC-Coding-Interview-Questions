
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 01
# Question: Check Perfect Square
# Difficulty: Easy

import math
import random


# Method 1: Brute Force
def is_perfect_square_brute_force(n):

    if n < 0:
        return False

    i = 0

    while i * i <= n:

        if i * i == n:

            return True

        i += 1

    return False


# Method 2: Using Integer Square Root
def is_perfect_square_isqrt(n):

    if n < 0:
        return False

    root = math.isqrt(n)

    return root * root == n


# Method 3: Binary Search
# Recommended Interview Approach
def is_perfect_square_binary_search(n):

    if n < 0:
        return False

    left = 0

    right = n

    while left <= right:

        mid = (left + right) // 2

        square = mid * mid

        if square == n:

            return True

        elif square < n:

            left = mid + 1

        else:

            right = mid - 1

    return False


# Method 4: Sum of Consecutive Odd Numbers
def is_perfect_square_odd_numbers(n):

    if n < 0:
        return False

    odd = 1

    while n > 0:

        n -= odd

        odd += 2

    return n == 0


# Method 5: Newton's Method
def is_perfect_square_newton(n):

    if n < 0:
        return False

    if n < 2:
        return True

    root = n

    while root * root > n:

        root = (root + n // root) // 2

    return root * root == n


# Method 6: Recursive Binary Search
def is_perfect_square_recursive(n):

    if n < 0:
        return False

    def search(left, right):

        if left > right:

            return False

        mid = (left + right) // 2

        square = mid * mid

        if square == n:

            return True

        if square < n:

            return search(mid + 1, right)

        return search(left, mid - 1)

    return search(0, n)


# Additional Function:
# Find Integer Square Root
def integer_square_root(n):

    if n < 0:

        raise ValueError(
            "Number must be nonnegative"
        )

    return math.isqrt(n)


# Additional Function:
# Find Exact Square Root
def exact_square_root(n):

    if not is_perfect_square_isqrt(n):

        return None

    return math.isqrt(n)


# Additional Function:
# Find Perfect Squares in a Range
def find_perfect_squares(start, end):

    start = max(0, start)

    if start > end:

        return []

    first = math.isqrt(start)

    if first * first < start:

        first += 1

    last = math.isqrt(end)

    return [
        i * i
        for i in range(first, last + 1)
    ]


# Additional Function:
# Count Perfect Squares in a Range
def count_perfect_squares(start, end):

    start = max(0, start)

    if start > end:

        return 0

    first = math.isqrt(start)

    if first * first < start:

        first += 1

    last = math.isqrt(end)

    return max(0, last - first + 1)


# Additional Function:
# Find Next Perfect Square
# Strictly greater than n
def next_perfect_square(n):

    if n < 0:

        return 0

    root = math.isqrt(n) + 1

    return root * root


# Additional Function:
# Find Previous Perfect Square
# Strictly smaller than n
def previous_perfect_square(n):

    if n <= 0:

        return None

    root = math.isqrt(n - 1)

    return root * root


# Additional Function:
# Display Perfect Square Details
def perfect_square_details(n):

    return {
        "number": n,
        "is_perfect_square": (
            is_perfect_square_isqrt(n)
        ),
        "exact_square_root": (
            exact_square_root(n)
        ),
        "integer_square_root": (
            math.isqrt(n)
            if n >= 0
            else None
        ),
        "previous_perfect_square": (
            previous_perfect_square(n)
        ),
        "next_perfect_square": (
            next_perfect_square(n)
        )
    }


# Additional Function:
# Record Binary Search Algorithm Steps
def perfect_square_steps(n):

    if n < 0:

        return []

    left = 0

    right = n

    steps = []

    while left <= right:

        mid = (left + right) // 2

        square = mid * mid

        step = {
            "left": left,
            "right": right,
            "mid": mid,
            "square": square
        }

        if square == n:

            step["action"] = "Perfect Square Found"

            steps.append(step)

            break

        elif square < n:

            left = mid + 1

            step["action"] = "Search Right"

        else:

            right = mid - 1

            step["action"] = "Search Left"

        steps.append(step)

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 49

    print("Original Number:", number)

    print("Using Brute Force:",
          is_perfect_square_brute_force(number))

    print("Using Integer Square Root:",
          is_perfect_square_isqrt(number))

    print("Using Binary Search:",
          is_perfect_square_binary_search(number))

    print("Using Odd Numbers:",
          is_perfect_square_odd_numbers(number))

    print("Using Newton's Method:",
          is_perfect_square_newton(number))

    print("Using Recursion:",
          is_perfect_square_recursive(number))

    print("Integer Square Root:",
          integer_square_root(number))

    print("Exact Square Root:",
          exact_square_root(number))

    print("Previous Perfect Square:",
          previous_perfect_square(number))

    print("Next Perfect Square:",
          next_perfect_square(number))

    print("Perfect Squares from 1 to 100:",
          find_perfect_squares(1, 100))

    print("Total Perfect Squares:",
          count_perfect_squares(1, 100))

    print("Perfect Square Details:",
          perfect_square_details(number))

    print("\nBinary Search Steps:")

    for step in perfect_square_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (0, True),
        (1, True),
        (2, False),
        (3, False),
        (4, True),
        (9, True),
        (14, False),
        (16, True),
        (25, True),
        (26, False),
        (36, True),
        (49, True),
        (64, True),
        (81, True),
        (100, True),
        (101, False),
        (144, True),
        (1000, False),
        (1024, True),
        (-16, False),
        (-1, False)
    ]


    # Test All Six Methods
    methods = (
        is_perfect_square_brute_force,
        is_perfect_square_isqrt,
        is_perfect_square_binary_search,
        is_perfect_square_odd_numbers,
        is_perfect_square_newton,
        is_perfect_square_recursive
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # Integer Square Root Tests
    assert integer_square_root(49) == 7

    assert integer_square_root(50) == 7

    assert integer_square_root(0) == 0


    # Exact Square Root Tests
    assert exact_square_root(81) == 9

    assert exact_square_root(82) is None

    assert exact_square_root(-4) is None


    # Perfect Square Range Tests
    assert find_perfect_squares(1, 100) == [
        1, 4, 9, 16, 25,
        36, 49, 64, 81, 100
    ]

    assert find_perfect_squares(10, 30) == [
        16, 25
    ]

    assert find_perfect_squares(-5, 5) == [
        0, 1, 4
    ]

    assert find_perfect_squares(10, 5) == []

    assert find_perfect_squares(-10, -1) == []


    # Count Tests
    assert count_perfect_squares(1, 100) == 10

    assert count_perfect_squares(0, 100) == 11

    assert count_perfect_squares(10, 15) == 0

    assert count_perfect_squares(10, 5) == 0


    # Next Perfect Square Tests
    assert next_perfect_square(49) == 64

    assert next_perfect_square(50) == 64

    assert next_perfect_square(0) == 1

    assert next_perfect_square(-10) == 0


    # Previous Perfect Square Tests
    assert previous_perfect_square(49) == 36

    assert previous_perfect_square(50) == 49

    assert previous_perfect_square(1) == 0

    assert previous_perfect_square(0) is None


    # Details Tests
    details = perfect_square_details(49)

    assert details["is_perfect_square"] is True

    assert details["exact_square_root"] == 7

    assert details["previous_perfect_square"] == 36

    assert details["next_perfect_square"] == 64


    # Binary Search Steps Tests
    steps = perfect_square_steps(49)

    assert steps[-1]["mid"] == 7

    assert steps[-1]["square"] == 49

    assert steps[-1]["action"] == (
        "Perfect Square Found"
    )


    # Invalid Input Test
    try:

        integer_square_root(-1)

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Expected ValueError"
        )


    # Large Integer Tests
    large_square = (10 ** 50) ** 2

    efficient_methods = (
        is_perfect_square_isqrt,
        is_perfect_square_binary_search,
        is_perfect_square_newton,
        is_perfect_square_recursive
    )

    for method in efficient_methods:

        assert method(large_square) is True

        assert method(large_square + 1) is False


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(0, 100000)

        expected = (
            math.isqrt(value) ** 2 == value
        )

        for method in methods:

            assert method(value) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Binary Search Approach
#
# Step 1: Return False for negative numbers.
# Step 2: Initialize left = 0 and right = n.
# Step 3: Calculate the middle value.
# Step 4: Calculate mid * mid.
# Step 5: If square equals n, return True.
# Step 6: If square is smaller than n,
#         search the right half.
# Step 7: Otherwise search the left half.
# Step 8: Return False if no root is found.


# Complexity Analysis:
# Simplified unit-cost arithmetic model

# Method 1 - Brute Force:
# Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Method 2 - Integer Square Root:
# Uses Python's optimized math.isqrt.
# Actual complexity depends on integer
# size and implementation.

# Method 3 - Binary Search:
# Time Complexity: O(log(n + 1))
# Auxiliary Space: O(1)

# Method 4 - Odd Numbers:
# Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Method 5 - Newton's Method:
# Time Complexity: O(log(n + 1)) upper bound
# Auxiliary Space: O(1) extra variables

# Method 6 - Recursive Binary Search:
# Time Complexity: O(log(n + 1))
# Auxiliary Space: O(log(n + 1))

# Recording binary search steps:
# Time Complexity: O(log(n + 1))
# Space Complexity: O(log(n + 1))


# Assumptions:
# Input is an integer.
# Negative integers are not perfect squares.
# Zero and one are perfect squares.
# Floating-point arithmetic is not required.
# Range boundaries are inclusive.
# Next and previous squares are strict.
# Python big integers have additional
# arithmetic and storage costs.

# Recommended Interview Approaches:
# 1. Binary Search without built-in square root.
# 2. math.isqrt for practical Python development.
# 3. Newton's Method for integer root calculation.
