# Company: Capgemini (Interview Practice)
# Day 06 - Question 02
# Question: Check Neon Number
# Difficulty: Easy

# Problem Statement:
# Check whether the sum of the digits
# of a number's square equals the number.


# Method 1: Using While Loop
def is_neon_loop(n):

    if n < 0:
        return False

    square = n * n
    digit_sum = 0

    while square > 0:

        digit = square % 10
        digit_sum += digit
        square //= 10

    return digit_sum == n


# Method 2: Using String Conversion
def is_neon_string(n):

    if n < 0:
        return False

    square = n * n

    digit_sum = sum(
        int(digit)
        for digit in str(square)
    )

    return digit_sum == n


# Method 3: Using Recursion
def is_neon_recursive(n):

    if n < 0:
        return False

    def digit_sum(number):

        if number == 0:
            return 0

        return (
            number % 10
            + digit_sum(number // 10)
        )

    return digit_sum(n * n) == n


# Method 4: Using Map Function
def is_neon_map(n):

    if n < 0:
        return False

    return sum(
        map(int, str(n * n))
    ) == n


# Method 5: Using For Loop
def is_neon_for_loop(n):

    if n < 0:
        return False

    square = str(n * n)
    digit_sum = 0

    for digit in square:

        digit_sum += int(digit)

    return digit_sum == n


# Method 6: Using Helper Function
def calculate_digit_sum(number):

    number = abs(number)
    total = 0

    while number > 0:

        total += number % 10
        number //= 10

    return total


def is_neon_helper(n):

    if n < 0:
        return False

    return calculate_digit_sum(n * n) == n


# Additional Function:
# Find Neon Numbers Within a Range
def find_neon_numbers(start, end):

    return [
        number
        for number in range(max(0, start), end + 1)
        if is_neon_loop(number)
    ]


# Additional Function:
# Count Neon Numbers Within a Range
def count_neon_numbers(start, end):

    return sum(
        is_neon_loop(number)
        for number in range(max(0, start), end + 1)
    )


# Additional Function:
# Display Neon Number Details
def neon_details(n):

    if n < 0:
        raise ValueError(
            "Number must be non-negative"
        )

    square = n * n

    digits = [
        int(digit)
        for digit in str(square)
    ]

    digit_sum = sum(digits)

    return {
        "number": n,
        "square": square,
        "digits": digits,
        "digit_sum": digit_sum,
        "is_neon": digit_sum == n
    }


# Additional Function:
# Record Digit Sum Calculation Steps
def neon_steps(n):

    if n < 0:
        raise ValueError(
            "Number must be non-negative"
        )

    square = n * n
    digit_sum = 0
    steps = []

    while True:

        digit = square % 10
        digit_sum += digit

        steps.append({
            "remaining_number": square,
            "extracted_digit": digit,
            "running_sum": digit_sum
        })

        square //= 10

        if square == 0:
            break

    return steps


# Sample Inputs and Outputs
number = 9

print("Original Number:", number)
print("Square:", number * number)

print("Using While Loop:",
      is_neon_loop(number))

print("Using String:",
      is_neon_string(number))

print("Using Recursion:",
      is_neon_recursive(number))

print("Using Map:",
      is_neon_map(number))

print("Using For Loop:",
      is_neon_for_loop(number))

print("Using Helper Function:",
      is_neon_helper(number))

print("Is 7 a Neon Number:",
      is_neon_loop(7))

print("Neon Numbers (0-1000):",
      find_neon_numbers(0, 1000))

print("Total Neon Numbers (0-1000):",
      count_neon_numbers(0, 1000))

print("Number Details:",
      neon_details(number))

print("\nDigit Sum Calculation Steps:")

for step in neon_steps(number):
    print(step)


# Test Cases
for check_neon in (
    is_neon_loop,
    is_neon_string,
    is_neon_recursive,
    is_neon_map,
    is_neon_for_loop,
    is_neon_helper
):

    # Valid Neon Numbers
    assert check_neon(0) is True
    assert check_neon(1) is True
    assert check_neon(9) is True

    # Non-Neon Numbers
    assert check_neon(2) is False
    assert check_neon(3) is False
    assert check_neon(4) is False
    assert check_neon(5) is False
    assert check_neon(6) is False
    assert check_neon(7) is False
    assert check_neon(8) is False
    assert check_neon(10) is False
    assert check_neon(25) is False
    assert check_neon(76) is False
    assert check_neon(100) is False
    assert check_neon(1000) is False

    # Negative Numbers
    assert check_neon(-1) is False
    assert check_neon(-9) is False
    assert check_neon(-100) is False


# Digit Sum Tests
assert calculate_digit_sum(81) == 9
assert calculate_digit_sum(49) == 13
assert calculate_digit_sum(12345) == 15
assert calculate_digit_sum(0) == 0
assert calculate_digit_sum(-123) == 6


# Range Tests
assert find_neon_numbers(0, 100) == [
    0, 1, 9
]

assert find_neon_numbers(1, 1000) == [
    1, 9
]

assert find_neon_numbers(-10, 10) == [
    0, 1, 9
]

assert find_neon_numbers(10, 100) == []
assert find_neon_numbers(100, 10) == []


# Count Tests
assert count_neon_numbers(0, 1000) == 3
assert count_neon_numbers(1, 1000) == 2
assert count_neon_numbers(10, 100) == 0


# Details Tests
assert neon_details(9) == {
    "number": 9,
    "square": 81,
    "digits": [8, 1],
    "digit_sum": 9,
    "is_neon": True
}

assert neon_details(7)["digit_sum"] == 13
assert neon_details(7)["is_neon"] is False


# Algorithm Steps Tests
steps = neon_steps(9)

assert len(steps) == 2
assert steps[0]["extracted_digit"] == 1
assert steps[1]["extracted_digit"] == 8
assert steps[-1]["running_sum"] == 9

assert neon_steps(0)[0]["running_sum"] == 0


# Invalid Input Tests
for function in (
    neon_details,
    neon_steps
):

    try:
        function(-9)

    except ValueError:
        pass

    else:
        raise AssertionError(
            "Negative input should raise ValueError"
        )


print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Accept an integer.
# Step 2: Reject negative integers.
# Step 3: Calculate the square.
# Step 4: Extract each digit.
# Step 5: Calculate the sum of digits.
# Step 6: Compare the sum with the input.
# Step 7: Return True if both are equal.
# Step 8: Otherwise, return False.


# Complexity Analysis:
# d = number of digits in the square

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 2 - String Conversion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 3 - Recursion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 4 - Map Function:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 5 - For Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 6 - Helper Function:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Complexity assumes unit-cost arithmetic
# and linear-time decimal string conversion.

# Assumptions:
# Input is an integer.
# Negative numbers return False.
# Zero is considered a Neon Number.
# Range endpoints are inclusive.
# Recursive solutions are subject to
# Python's recursion depth limit.

# Recommended Interview Approach:
# While Loop or Helper Function
