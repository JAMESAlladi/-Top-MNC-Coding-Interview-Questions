
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 02
# Question: Check Spy Number
# Difficulty: Easy

import math
import random
from functools import reduce
from operator import mul


# Method 1: Using While Loop
# Recommended Interview Approach
def is_spy_number_loop(n):

    if n <= 0:
        return False

    digit_sum = 0

    digit_product = 1

    while n > 0:

        digit = n % 10

        digit_sum += digit

        digit_product *= digit

        n //= 10

    return digit_sum == digit_product


# Method 2: Using String Conversion
def is_spy_number_string(n):

    if n <= 0:
        return False

    digits = [int(digit) for digit in str(n)]

    return sum(digits) == math.prod(digits)


# Method 3: Using For Loop
def is_spy_number_for_loop(n):

    if n <= 0:
        return False

    digit_sum = 0

    digit_product = 1

    for character in str(n):

        digit = int(character)

        digit_sum += digit

        digit_product *= digit

    return digit_sum == digit_product


# Method 4: Using Recursion
def is_spy_number_recursive(n):

    if n <= 0:
        return False

    def calculate(number):

        if number == 0:

            return 0, 1

        digit = number % 10

        total, product = calculate(number // 10)

        return total + digit, product * digit

    digit_sum, digit_product = calculate(n)

    return digit_sum == digit_product


# Method 5: Using Map and Reduce
def is_spy_number_reduce(n):

    if n <= 0:
        return False

    digits = list(map(int, str(n)))

    digit_sum = sum(digits)

    digit_product = reduce(mul, digits, 1)

    return digit_sum == digit_product


# Method 6: Optimized Early Termination
def is_spy_number_optimized(n):

    if n <= 0:
        return False

    digit_sum = 0

    digit_product = 1

    while n > 0:

        digit = n % 10

        # A positive integer containing zero
        # cannot be a Spy Number.
        if digit == 0:

            return False

        digit_sum += digit

        digit_product *= digit

        n //= 10

    return digit_sum == digit_product


# Additional Function:
# Calculate Sum of Digits
def calculate_digit_sum(n):

    n = abs(n)

    total = 0

    while n > 0:

        total += n % 10

        n //= 10

    return total


# Additional Function:
# Calculate Product of Digits
def calculate_digit_product(n):

    n = abs(n)

    if n == 0:

        return 0

    product = 1

    while n > 0:

        product *= n % 10

        n //= 10

    return product


# Additional Function:
# Find Spy Numbers in a Range
def find_spy_numbers(start, end):

    return [
        number
        for number in range(max(1, start), end + 1)
        if is_spy_number_optimized(number)
    ]


# Additional Function:
# Count Spy Numbers in a Range
def count_spy_numbers(start, end):

    return sum(
        1
        for number in range(max(1, start), end + 1)
        if is_spy_number_optimized(number)
    )


# Additional Function:
# Find Next Spy Number
def next_spy_number(n):

    candidate = max(1, n + 1)

    while not is_spy_number_optimized(candidate):

        candidate += 1

    return candidate


# Additional Function:
# Display Spy Number Details
def spy_number_details(n):

    if n <= 0:

        raise ValueError(
            "Number must be a positive integer"
        )

    digit_sum = calculate_digit_sum(n)

    digit_product = calculate_digit_product(n)

    return {
        "number": n,
        "digits": list(map(int, str(n))),
        "digit_sum": digit_sum,
        "digit_product": digit_product,
        "difference": digit_sum - digit_product,
        "is_spy_number": digit_sum == digit_product
    }


# Additional Function:
# Record Algorithm Steps
def spy_number_steps(n):

    if n <= 0:

        raise ValueError(
            "Number must be a positive integer"
        )

    digit_sum = 0

    digit_product = 1

    steps = []

    while n > 0:

        digit = n % 10

        digit_sum += digit

        digit_product *= digit

        steps.append({
            "remaining_number": n,
            "extracted_digit": digit,
            "running_sum": digit_sum,
            "running_product": digit_product
        })

        n //= 10

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 1124

    print("Original Number:", number)

    print("Using While Loop:",
          is_spy_number_loop(number))

    print("Using String Conversion:",
          is_spy_number_string(number))

    print("Using For Loop:",
          is_spy_number_for_loop(number))

    print("Using Recursion:",
          is_spy_number_recursive(number))

    print("Using Map and Reduce:",
          is_spy_number_reduce(number))

    print("Using Optimized Method:",
          is_spy_number_optimized(number))

    print("Sum of Digits:",
          calculate_digit_sum(number))

    print("Product of Digits:",
          calculate_digit_product(number))

    print("Spy Numbers from 1 to 100:",
          find_spy_numbers(1, 100))

    print("Total Spy Numbers:",
          count_spy_numbers(1, 100))

    print("Next Spy Number:",
          next_spy_number(number))

    print("Spy Number Details:",
          spy_number_details(number))

    print("\nAlgorithm Steps:")

    for step in spy_number_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (1, True),
        (2, True),
        (5, True),
        (9, True),
        (10, False),
        (11, False),
        (22, True),
        (33, False),
        (99, False),
        (123, True),
        (132, True),
        (213, True),
        (231, True),
        (312, True),
        (321, True),
        (1124, True),
        (124, False),
        (1234, False),
        (105, False),
        (1000, False),
        (0, False),
        (-123, False)
    ]


    # Test All Six Methods
    methods = (
        is_spy_number_loop,
        is_spy_number_string,
        is_spy_number_for_loop,
        is_spy_number_recursive,
        is_spy_number_reduce,
        is_spy_number_optimized
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # Digit Sum Tests
    assert calculate_digit_sum(1124) == 8

    assert calculate_digit_sum(1234) == 10

    assert calculate_digit_sum(0) == 0

    assert calculate_digit_sum(-123) == 6


    # Digit Product Tests
    assert calculate_digit_product(1124) == 8

    assert calculate_digit_product(1234) == 24

    assert calculate_digit_product(105) == 0

    assert calculate_digit_product(0) == 0

    assert calculate_digit_product(-123) == 6


    # Range Tests
    assert find_spy_numbers(1, 100) == [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 22
    ]

    assert find_spy_numbers(120, 135) == [
        123, 132
    ]

    assert find_spy_numbers(-10, 3) == [
        1, 2, 3
    ]

    assert find_spy_numbers(50, 10) == []


    # Count Tests
    assert count_spy_numbers(1, 100) == 10

    assert count_spy_numbers(120, 135) == 2

    assert count_spy_numbers(50, 10) == 0


    # Next Spy Number Tests
    assert next_spy_number(9) == 22

    assert next_spy_number(22) == 123

    assert next_spy_number(123) == 132

    assert next_spy_number(0) == 1


    # Details Tests
    details = spy_number_details(1124)

    assert details["digit_sum"] == 8

    assert details["digit_product"] == 8

    assert details["difference"] == 0

    assert details["is_spy_number"] is True


    # Algorithm Steps Tests
    steps = spy_number_steps(1124)

    assert len(steps) == 4

    assert steps[-1]["running_sum"] == 8

    assert steps[-1]["running_product"] == 8


    # Invalid Input Tests
    for function in (
        spy_number_details,
        spy_number_steps
    ):

        for invalid in (0, -123):

            try:

                function(invalid)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(1, 1000000)

        digits = list(map(int, str(value)))

        expected = sum(digits) == math.prod(digits)

        for method in methods:

            assert method(value) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Check whether the number is positive.
# Step 2: Initialize digit_sum = 0.
# Step 3: Initialize digit_product = 1.
# Step 4: Extract the last digit using n % 10.
# Step 5: Add the digit to digit_sum.
# Step 6: Multiply digit_product by the digit.
# Step 7: Remove the last digit using n // 10.
# Step 8: Repeat until all digits are processed.
# Step 9: Compare digit_sum and digit_product.


# Complexity Analysis:
# d = number of decimal digits
# Simplified unit-cost arithmetic model

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 2 - String Conversion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 3 - For Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 4 - Recursion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 5 - Map and Reduce:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 6 - Optimized Method:
# Worst Time Complexity: O(d)
# Best Time Complexity: O(1)
# Auxiliary Space: O(1)

# Recording algorithm steps:
# Time Complexity: O(d)
# Space Complexity: O(d)


# Assumptions:
# Input is an integer.
# Spy Numbers must be positive.
# Zero and negative integers return False.
# All positive single-digit numbers are Spy Numbers.
# Range boundaries are inclusive.
# Next Spy Number is strictly greater than input.
# Python arbitrary-precision integer operations
# may require additional computational resources.

# Recommended Interview Approach:
# While Loop with Digit Extraction
