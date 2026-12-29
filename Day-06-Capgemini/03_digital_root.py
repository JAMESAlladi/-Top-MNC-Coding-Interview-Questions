# Company: Capgemini (Interview Practice)
# Day 06 - Question 03
# Question: Find Digital Root
# Difficulty: Easy

# Problem Statement:
# Repeatedly calculate the sum of digits
# until a single-digit number is obtained.


# Method 1: Using While Loop
def digital_root_loop(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    while n >= 10:

        digit_sum = 0

        while n > 0:

            digit_sum += n % 10
            n //= 10

        n = digit_sum

    return n


# Method 2: Using String Conversion
def digital_root_string(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    while n >= 10:

        n = sum(
            int(digit)
            for digit in str(n)
        )

    return n


# Method 3: Using Recursion
def digital_root_recursive(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    if n < 10:
        return n

    digit_sum = sum(
        int(digit)
        for digit in str(n)
    )

    return digital_root_recursive(digit_sum)


# Method 4: Using Mathematical Formula
def digital_root_math(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    if n == 0:
        return 0

    return 1 + (n - 1) % 9


# Method 5: Using Modulo Operator
def digital_root_modulo(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    if n == 0:
        return 0

    remainder = n % 9

    if remainder == 0:
        return 9

    return remainder


# Method 6: Using Map Function
def digital_root_map(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    while n >= 10:

        n = sum(map(int, str(n)))

    return n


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
# Record Digital Root Sequence
def digital_root_sequence(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    sequence = [n]

    while n >= 10:

        n = calculate_digit_sum(n)

        sequence.append(n)

    return sequence


# Additional Function:
# Find Additive Persistence
# Number of digit-sum transformations
def additive_persistence(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    count = 0

    while n >= 10:

        n = calculate_digit_sum(n)

        count += 1

    return count


# Additional Function:
# Find Digital Roots Within a Range
def digital_roots_in_range(start, end):

    return {
        number: digital_root_math(number)
        for number in range(max(0, start), end + 1)
    }


# Additional Function:
# Find Numbers With a Specific Digital Root
def find_numbers_with_root(start, end, root):

    if not 0 <= root <= 9:
        raise ValueError("Digital root must be 0-9")

    return [
        number
        for number in range(max(0, start), end + 1)
        if digital_root_math(number) == root
    ]


# Additional Function:
# Display Digital Root Details
def digital_root_details(n):

    sequence = digital_root_sequence(n)

    return {
        "original_number": n,
        "digit_sum": calculate_digit_sum(n),
        "sequence": sequence,
        "digital_root": sequence[-1],
        "additive_persistence": len(sequence) - 1
    }


# Additional Function:
# Record Algorithm Steps
def digital_root_steps(n):

    if n < 0:
        raise ValueError("Number must be non-negative")

    steps = []

    while n >= 10:

        digits = [
            int(digit)
            for digit in str(n)
        ]

        total = sum(digits)

        steps.append({
            "number": n,
            "digits": digits,
            "digit_sum": total
        })

        n = total

    return steps


# Sample Inputs and Outputs
number = 9875

print("Original Number:", number)

print("Using While Loop:",
      digital_root_loop(number))

print("Using String Conversion:",
      digital_root_string(number))

print("Using Recursion:",
      digital_root_recursive(number))

print("Using Mathematical Formula:",
      digital_root_math(number))

print("Using Modulo Operator:",
      digital_root_modulo(number))

print("Using Map Function:",
      digital_root_map(number))

print("Sum of Digits:",
      calculate_digit_sum(number))

print("Digital Root Sequence:",
      digital_root_sequence(number))

print("Additive Persistence:",
      additive_persistence(number))

print("Digital Roots (1-10):",
      digital_roots_in_range(1, 10))

print("Numbers With Digital Root 9 (1-50):",
      find_numbers_with_root(1, 50, 9))

print("Digital Root Details:",
      digital_root_details(number))

print("\nAlgorithm Steps:")

for step in digital_root_steps(number):
    print(step)


# Test Cases
for find_root in (
    digital_root_loop,
    digital_root_string,
    digital_root_recursive,
    digital_root_math,
    digital_root_modulo,
    digital_root_map
):

    assert find_root(0) == 0
    assert find_root(1) == 1
    assert find_root(5) == 5
    assert find_root(9) == 9
    assert find_root(10) == 1
    assert find_root(18) == 9
    assert find_root(19) == 1
    assert find_root(38) == 2
    assert find_root(99) == 9
    assert find_root(123) == 6
    assert find_root(999) == 9
    assert find_root(9875) == 2
    assert find_root(12345) == 6
    assert find_root(99999) == 9
    assert find_root(1000000) == 1
    assert find_root(123456789) == 9

    # Negative Input Test
    try:
        find_root(-123)

    except ValueError:
        pass

    else:
        raise AssertionError(
            "Negative input should raise ValueError"
        )


# Digit Sum Tests
assert calculate_digit_sum(9875) == 29
assert calculate_digit_sum(12345) == 15
assert calculate_digit_sum(0) == 0
assert calculate_digit_sum(-123) == 6


# Digital Root Sequence Tests
assert digital_root_sequence(9875) == [
    9875, 29, 11, 2
]

assert digital_root_sequence(999) == [
    999, 27, 9
]

assert digital_root_sequence(5) == [5]
assert digital_root_sequence(0) == [0]


# Additive Persistence Tests
assert additive_persistence(9875) == 3
assert additive_persistence(999) == 2
assert additive_persistence(10) == 1
assert additive_persistence(5) == 0
assert additive_persistence(0) == 0


# Range Tests
assert digital_roots_in_range(1, 5) == {
    1: 1,
    2: 2,
    3: 3,
    4: 4,
    5: 5
}

assert digital_roots_in_range(10, 5) == {}


# Find Numbers With Specific Root Tests
assert find_numbers_with_root(
    1, 50, 9
) == [9, 18, 27, 36, 45]

assert find_numbers_with_root(
    0, 20, 0
) == [0]

assert find_numbers_with_root(
    1, 20, 1
) == [1, 10, 19]


# Digital Root Details Test
assert digital_root_details(9875) == {
    "original_number": 9875,
    "digit_sum": 29,
    "sequence": [9875, 29, 11, 2],
    "digital_root": 2,
    "additive_persistence": 3
}


# Algorithm Steps Tests
steps = digital_root_steps(9875)

assert len(steps) == 3
assert steps[0]["digit_sum"] == 29
assert steps[1]["digit_sum"] == 11
assert steps[2]["digit_sum"] == 2

assert digital_root_steps(5) == []


# Invalid Root Test
try:
    find_numbers_with_root(1, 100, 10)

except ValueError:
    pass

else:
    raise AssertionError(
        "Invalid root should raise ValueError"
    )


print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a non-negative integer.
# Step 2: Calculate the sum of its digits.
# Step 3: Check whether the result is
# a single-digit number.
# Step 4: If not, repeat the process.
# Step 5: Return the final single digit.


# Mathematical Formula:
# If n == 0:
#     Digital Root = 0
# Otherwise:
#     Digital Root = 1 + (n - 1) % 9


# Complexity Analysis:
# d = number of digits in the input

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 2 - String Conversion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 3 - Recursion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 4 - Mathematical Formula:
# Time Complexity: O(1)
# Auxiliary Space: O(1)

# Method 5 - Modulo Operator:
# Time Complexity: O(1)
# Auxiliary Space: O(1)

# Method 6 - Map Function:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Complexity assumes unit-cost arithmetic
# and linear-time decimal string conversion.
# Python arbitrary-precision integers
# can have additional arithmetic costs.

# Assumptions:
# Input is a non-negative integer.
# Negative inputs raise ValueError.
# Digital root is between 0 and 9.
# Range endpoints are inclusive.
# Zero has a digital root of zero.

# Recommended Interview Approach:
# Mathematical Formula
