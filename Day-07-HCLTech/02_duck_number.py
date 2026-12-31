
# Company: HCLTech (Interview Practice)
# Day 07 - Question 02
# Question: Check Duck Number
# Difficulty: Easy

import random


# Method 1: Using String Conversion
def is_duck_string(n):

    if n <= 0:
        return False

    return "0" in str(n)


# Method 2: Using While Loop
def is_duck_loop(n):

    if n <= 0:
        return False

    while n > 0:

        digit = n % 10

        if digit == 0:

            return True

        n //= 10

    return False


# Method 3: Using For Loop
def is_duck_for_loop(n):

    if n <= 0:
        return False

    for digit in str(n):

        if digit == "0":

            return True

    return False


# Method 4: Using Recursion
def is_duck_recursive(n):

    if n <= 0:
        return False

    if n % 10 == 0:
        return True

    return is_duck_recursive(n // 10)


# Method 5: Using Count Function
def is_duck_count(n):

    if n <= 0:
        return False

    return str(n).count("0") > 0


# Method 6: Using Any Function
def is_duck_any(n):

    if n <= 0:
        return False

    return any(
        digit == "0"
        for digit in str(n)
    )


# Additional Function:
# Check Duck Number from String Input
# Leading zeros are ignored.
def is_duck_text(text):

    if not text:
        return False

    if any(
        digit not in "0123456789"
        for digit in text
    ):
        return False

    digits = text.lstrip("0")

    return bool(digits) and "0" in digits


# Additional Function:
# Count Zero Digits
def count_zero_digits(n):

    return str(abs(n)).count("0")


# Additional Function:
# Find Duck Numbers in a Range
def find_duck_numbers(start, end):

    return [
        number
        for number in range(max(1, start), end + 1)
        if is_duck_loop(number)
    ]


# Additional Function:
# Count Duck Numbers in a Range
def count_duck_numbers(start, end):

    return sum(
        is_duck_loop(number)
        for number in range(max(1, start), end + 1)
    )


# Additional Function:
# Find Next Duck Number
def next_duck_number(n):

    candidate = max(1, n + 1)

    while not is_duck_loop(candidate):

        candidate += 1

    return candidate


# Additional Function:
# Find Zero Positions
# Positions are zero-based from left to right.
def find_zero_positions(n):

    return [
        index
        for index, digit in enumerate(str(abs(n)))
        if digit == "0"
    ]


# Additional Function:
# Display Duck Number Details
def duck_number_details(n):

    return {
        "number": n,
        "total_digits": len(str(abs(n))),
        "zero_count": count_zero_digits(n),
        "zero_positions": find_zero_positions(n),
        "is_duck": is_duck_loop(n)
    }


# Additional Function:
# Record Digit Extraction Steps
def duck_number_steps(n):

    if n <= 0:
        return []

    steps = []

    while n > 0:

        digit = n % 10

        steps.append({
            "remaining_number": n,
            "extracted_digit": digit,
            "is_zero": digit == 0
        })

        n //= 10

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 1024

    print("Number:", number)

    print("Using String Conversion:",
          is_duck_string(number))

    print("Using While Loop:",
          is_duck_loop(number))

    print("Using For Loop:",
          is_duck_for_loop(number))

    print("Using Recursion:",
          is_duck_recursive(number))

    print("Using Count Function:",
          is_duck_count(number))

    print("Using Any Function:",
          is_duck_any(number))

    print("Zero Count:",
          count_zero_digits(number))

    print("Zero Positions:",
          find_zero_positions(number))

    print("Leading Zero Example 0123:",
          is_duck_text("0123"))

    print("Leading Zero Example 0102:",
          is_duck_text("0102"))

    print("Duck Numbers (1-100):",
          find_duck_numbers(1, 100))

    print("Total Duck Numbers (1-100):",
          count_duck_numbers(1, 100))

    print("Next Duck Number After 19:",
          next_duck_number(19))

    print("Number Details:",
          duck_number_details(number))

    print("\nAlgorithm Steps:")

    for step in duck_number_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (1024, True),
        (1200, True),
        (1001, True),
        (10, True),
        (20, True),
        (100, True),
        (101, True),
        (10000, True),
        (90876, True),
        (1234567890, True),
        (1234, False),
        (999, False),
        (111, False),
        (987654321, False),
        (1, False),
        (9, False),
        (0, False),
        (-102, False),
        (-1000, False)
    ]


    # Test All Six Methods
    methods = (
        is_duck_string,
        is_duck_loop,
        is_duck_for_loop,
        is_duck_recursive,
        is_duck_count,
        is_duck_any
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # String Input Tests
    assert is_duck_text("1024") is True

    assert is_duck_text("0102") is True

    assert is_duck_text("00100") is True

    assert is_duck_text("0123") is False

    assert is_duck_text("000") is False

    assert is_duck_text("0") is False

    assert is_duck_text("") is False

    assert is_duck_text("-102") is False

    assert is_duck_text("10abc") is False


    # Zero Count Tests
    assert count_zero_digits(1024) == 1

    assert count_zero_digits(1001) == 2

    assert count_zero_digits(10000) == 4

    assert count_zero_digits(1234) == 0

    assert count_zero_digits(0) == 1


    # Range Tests
    assert find_duck_numbers(
        1, 50
    ) == [10, 20, 30, 40, 50]

    assert count_duck_numbers(
        1, 100
    ) == 10

    assert find_duck_numbers(
        1, 9
    ) == []


    # Next Duck Number Tests
    assert next_duck_number(1) == 10

    assert next_duck_number(19) == 20

    assert next_duck_number(99) == 100

    assert next_duck_number(100) == 101


    # Zero Position Tests
    assert find_zero_positions(1024) == [1]

    assert find_zero_positions(1001) == [1, 2]

    assert find_zero_positions(1234) == []


    # Details Tests
    details = duck_number_details(1024)

    assert details["total_digits"] == 4

    assert details["zero_count"] == 1

    assert details["is_duck"] is True


    # Algorithm Steps Tests
    steps = duck_number_steps(1024)

    assert len(steps) == 4

    assert [
        step["extracted_digit"]
        for step in steps
    ] == [4, 2, 0, 1]

    assert duck_number_steps(0) == []


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(-100000, 100000)

        expected = is_duck_string(value)

        for method in methods:

            assert method(value) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Check whether n is positive.
# Step 2: Extract the last digit using n % 10.
# Step 3: If the digit is zero, return True.
# Step 4: Remove the last digit using n // 10.
# Step 5: Repeat until all digits are checked.
# Step 6: Return False if no zero is found.


# Complexity Analysis:
# d = number of decimal digits
# Assumes simplified unit-cost arithmetic
# and linear decimal string conversion.

# Method 1 - String Conversion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 2 - While Loop:
# Worst Time Complexity: O(d)
# Best Time Complexity: O(1)
# Auxiliary Space: O(1)

# Method 3 - For Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 4 - Recursion:
# Worst Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 5 - Count Function:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 6 - Any Function:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Python arbitrary-precision integer arithmetic
# and decimal conversion may have higher costs
# for very large numbers.


# Assumptions:
# Main functions accept integers.
# Duck numbers must be positive.
# Negative numbers and zero return False.
# Leading zeros are ignored in string input.
# Recursion is limited by Python's recursion depth.

# Recommended Interview Approach:
# While Loop and Digit Extraction
