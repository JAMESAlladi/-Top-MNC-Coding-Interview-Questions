
# Company: HCLTech (Interview Practice)
# Day 07 - Question 01
# Question: Check Abundant Number
# Difficulty: Easy

from math import isqrt
import random


# Method 1: Using Brute Force
def is_abundant_brute_force(n):

    if n <= 0:
        return False

    total = 0

    for i in range(1, n):

        if n % i == 0:

            total += i

    return total > n


# Method 2: Using Half Range
def is_abundant_half_range(n):

    if n <= 0:
        return False

    total = 0

    for i in range(1, n // 2 + 1):

        if n % i == 0:

            total += i

    return total > n


# Method 3: Using List Comprehension
def is_abundant_comprehension(n):

    if n <= 0:
        return False

    divisors = [
        i for i in range(1, n // 2 + 1)
        if n % i == 0
    ]

    return sum(divisors) > n


# Method 4: Using Generator Expression
def is_abundant_generator(n):

    if n <= 0:
        return False

    return sum(
        i for i in range(1, n // 2 + 1)
        if n % i == 0
    ) > n


# Method 5: Optimized Square Root Approach
def is_abundant_optimized(n):

    if n <= 1:
        return False

    total = 1

    for i in range(2, isqrt(n) + 1):

        if n % i == 0:

            total += i

            paired_divisor = n // i

            if paired_divisor != i:

                total += paired_divisor

    return total > n


# Method 6: Optimized Early Termination
def is_abundant_early_stop(n):

    if n <= 1:
        return False

    total = 1

    for i in range(2, isqrt(n) + 1):

        if n % i == 0:

            total += i

            paired_divisor = n // i

            if paired_divisor != i:

                total += paired_divisor

            if total > n:

                return True

    return False


# Additional Function:
# Find All Proper Divisors
def proper_divisors(n):

    if n <= 0:

        raise ValueError(
            "Number must be a positive integer"
        )

    if n == 1:
        return []

    divisors = [1]

    for i in range(2, isqrt(n) + 1):

        if n % i == 0:

            divisors.append(i)

            paired_divisor = n // i

            if paired_divisor != i:

                divisors.append(paired_divisor)

    return sorted(divisors)


# Additional Function:
# Calculate Sum of Proper Divisors
def sum_proper_divisors(n):

    if n <= 0:

        raise ValueError(
            "Number must be a positive integer"
        )

    if n == 1:
        return 0

    total = 1

    for i in range(2, isqrt(n) + 1):

        if n % i == 0:

            total += i

            if i != n // i:

                total += n // i

    return total


# Additional Function:
# Classify a Number
def classify_number(n):

    total = sum_proper_divisors(n)

    if total > n:

        return "Abundant Number"

    elif total == n:

        return "Perfect Number"

    else:

        return "Deficient Number"


# Additional Function:
# Find Abundant Numbers in a Range
def find_abundant_numbers(start, end):

    return [
        number
        for number in range(max(1, start), end + 1)
        if is_abundant_optimized(number)
    ]


# Additional Function:
# Count Abundant Numbers
def count_abundant_numbers(start, end):

    return sum(
        is_abundant_optimized(number)
        for number in range(max(1, start), end + 1)
    )


# Additional Function:
# Calculate Abundance
def calculate_abundance(n):

    return sum_proper_divisors(n) - n


# Additional Function:
# Find Next Abundant Number
def next_abundant_number(n):

    candidate = max(1, n + 1)

    while not is_abundant_optimized(candidate):

        candidate += 1

    return candidate


# Additional Function:
# Display Number Details
def abundant_number_details(n):

    divisors = proper_divisors(n)

    total = sum(divisors)

    return {
        "number": n,
        "proper_divisors": divisors,
        "divisor_sum": total,
        "abundance": total - n,
        "is_abundant": total > n,
        "classification": classify_number(n)
    }


# Additional Function:
# Record Algorithm Steps
def abundant_number_steps(n):

    divisors = proper_divisors(n)

    total = 0

    steps = []

    for divisor in divisors:

        total += divisor

        steps.append({
            "divisor": divisor,
            "running_sum": total,
            "is_abundant_so_far": total > n
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 12

    print("Number:", number)

    print("Using Brute Force:",
          is_abundant_brute_force(number))

    print("Using Half Range:",
          is_abundant_half_range(number))

    print("Using List Comprehension:",
          is_abundant_comprehension(number))

    print("Using Generator:",
          is_abundant_generator(number))

    print("Using Optimized Approach:",
          is_abundant_optimized(number))

    print("Using Early Termination:",
          is_abundant_early_stop(number))

    print("Proper Divisors:",
          proper_divisors(number))

    print("Sum of Proper Divisors:",
          sum_proper_divisors(number))

    print("Classification:",
          classify_number(number))

    print("Abundance:",
          calculate_abundance(number))

    print("Abundant Numbers (1-100):",
          find_abundant_numbers(1, 100))

    print("Total Abundant Numbers (1-100):",
          count_abundant_numbers(1, 100))

    print("Next Abundant Number After 12:",
          next_abundant_number(12))

    print("Number Details:",
          abundant_number_details(number))

    print("\nAlgorithm Steps:")

    for step in abundant_number_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (12, True),
        (18, True),
        (20, True),
        (24, True),
        (30, True),
        (36, True),
        (40, True),
        (100, True),
        (945, True),
        (6, False),
        (28, False),
        (15, False),
        (25, False),
        (49, False),
        (13, False),
        (2, False),
        (1, False),
        (0, False),
        (-12, False)
    ]


    # Test All Six Methods
    methods = (
        is_abundant_brute_force,
        is_abundant_half_range,
        is_abundant_comprehension,
        is_abundant_generator,
        is_abundant_optimized,
        is_abundant_early_stop
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # Proper Divisor Tests
    assert proper_divisors(12) == [
        1, 2, 3, 4, 6
    ]

    assert proper_divisors(36) == [
        1, 2, 3, 4, 6, 9, 12, 18
    ]

    assert proper_divisors(13) == [1]

    assert proper_divisors(1) == []


    # Divisor Sum Tests
    assert sum_proper_divisors(12) == 16

    assert sum_proper_divisors(28) == 28

    assert sum_proper_divisors(1) == 0


    # Classification Tests
    assert classify_number(12) == (
        "Abundant Number"
    )

    assert classify_number(28) == (
        "Perfect Number"
    )

    assert classify_number(15) == (
        "Deficient Number"
    )


    # Range Tests
    assert find_abundant_numbers(
        1, 30
    ) == [12, 18, 20, 24, 30]

    assert count_abundant_numbers(
        1, 100
    ) == 22

    assert find_abundant_numbers(
        1, 10
    ) == []


    # Abundance Tests
    assert calculate_abundance(12) == 4

    assert calculate_abundance(28) == 0

    assert calculate_abundance(15) == -6


    # Next Abundant Number Tests
    assert next_abundant_number(1) == 12

    assert next_abundant_number(12) == 18

    assert next_abundant_number(18) == 20


    # Details Tests
    details = abundant_number_details(12)

    assert details["divisor_sum"] == 16

    assert details["abundance"] == 4

    assert details["is_abundant"] is True


    # Algorithm Steps Tests
    steps = abundant_number_steps(12)

    assert len(steps) == 5

    assert steps[-1]["running_sum"] == 16


    # Invalid Input Tests
    for value in (0, -12):

        try:

            proper_divisors(value)

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(1, 1000)

        expected = is_abundant_brute_force(value)

        for method in methods:

            assert method(value) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Reject non-positive integers and 1.
# Step 2: Initialize the divisor sum to 1.
# Step 3: Iterate from 2 to the square root.
# Step 4: Check whether i divides the number.
# Step 5: Add i and its paired divisor.
# Step 6: Avoid counting square roots twice.
# Step 7: Compare the divisor sum with n.
# Step 8: Return True if the sum exceeds n.


# Complexity Analysis:
# n = input number
# d = number of proper divisors
# Assumes unit-cost integer arithmetic.

# Method 1 - Brute Force:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 2 - Half Range:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 3 - List Comprehension:
# Time Complexity: O(n)
# Auxiliary Space: O(d)

# Method 4 - Generator:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 5 - Optimized:
# Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Method 6 - Early Termination:
# Worst Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)


# Assumptions:
# Inputs are integers.
# Abundant numbers must be positive.
# Proper divisors exclude the number itself.
# Non-positive inputs return False in checkers.
# Perfect squares must not count divisors twice.

# Recommended Interview Approach:
# Optimized Square Root Method
