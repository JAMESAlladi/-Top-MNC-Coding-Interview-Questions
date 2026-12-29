# Company: Capgemini (Interview Practice)
# Day 06 - Question 01
# Question: Check Automorphic Number
# Difficulty: Easy

# Problem Statement:
# Check whether the square of a number
# ends with the original number.


# Method 1: Using String Comparison
def is_automorphic_string(n):

    if n < 0:
        return False

    square = n * n

    return str(square).endswith(str(n))


# Method 2: Using Modulo Operator
def is_automorphic_modulo(n):

    if n < 0:
        return False

    digits = len(str(n))
    square = n * n

    return square % (10 ** digits) == n


# Method 3: Using While Loop
def is_automorphic_loop(n):

    if n < 0:
        return False

    square = n * n
    number = n

    while number > 0:

        if number % 10 != square % 10:
            return False

        number //= 10
        square //= 10

    return True


# Method 4: Using Recursion
def is_automorphic_recursive(n):

    if n < 0:
        return False

    def compare(number, square):

        if number == 0:
            return True

        if number % 10 != square % 10:
            return False

        return compare(
            number // 10,
            square // 10
        )

    return compare(n, n * n)


# Method 5: Using Mathematical Digit Counting
def is_automorphic_math(n):

    if n < 0:
        return False

    divisor = 10
    number = n

    while number >= 10:

        divisor *= 10
        number //= 10

    return (n * n) % divisor == n


# Method 6: Using String Slicing
def is_automorphic_slicing(n):

    if n < 0:
        return False

    number = str(n)
    square = str(n * n)

    return square[-len(number):] == number


# Additional Function:
# Find Automorphic Numbers Within a Range
def find_automorphic_numbers(start, end):

    return [
        number
        for number in range(max(0, start), end + 1)
        if is_automorphic_loop(number)
    ]


# Additional Function:
# Count Automorphic Numbers
def count_automorphic_numbers(start, end):

    return sum(
        is_automorphic_loop(number)
        for number in range(max(0, start), end + 1)
    )


# Additional Function:
# Display Automorphic Number Details
def automorphic_details(n):

    if n < 0:
        raise ValueError(
            "Number must be non-negative"
        )

    square = n * n
    digits = len(str(n))
    last_digits = square % (10 ** digits)

    return {
        "number": n,
        "square": square,
        "number_of_digits": digits,
        "last_digits": last_digits,
        "is_automorphic": last_digits == n
    }


# Additional Function:
# Record Digit Comparison Steps
def automorphic_steps(n):

    if n < 0:
        raise ValueError(
            "Number must be non-negative"
        )

    number = n
    square = n * n
    steps = []

    while True:

        number_digit = number % 10
        square_digit = square % 10

        steps.append({
            "number_digit": number_digit,
            "square_digit": square_digit,
            "match": number_digit == square_digit
        })

        if number_digit != square_digit:
            break

        number //= 10
        square //= 10

        if number == 0:
            break

    return steps


# Sample Inputs and Outputs
number = 76

print("Original Number:", number)
print("Square:", number * number)

print("Using String:",
      is_automorphic_string(number))

print("Using Modulo:",
      is_automorphic_modulo(number))

print("Using While Loop:",
      is_automorphic_loop(number))

print("Using Recursion:",
      is_automorphic_recursive(number))

print("Using Mathematical Approach:",
      is_automorphic_math(number))

print("Using String Slicing:",
      is_automorphic_slicing(number))

print("Is 7 Automorphic:",
      is_automorphic_loop(7))

print("Automorphic Numbers (1-1000):",
      find_automorphic_numbers(1, 1000))

print("Total Automorphic Numbers (1-1000):",
      count_automorphic_numbers(1, 1000))

print("Number Details:",
      automorphic_details(number))

print("\nDigit Comparison Steps:")

for step in automorphic_steps(number):
    print(step)


# Test Cases
for check_automorphic in (
    is_automorphic_string,
    is_automorphic_modulo,
    is_automorphic_loop,
    is_automorphic_recursive,
    is_automorphic_math,
    is_automorphic_slicing
):

    assert check_automorphic(0) is True
    assert check_automorphic(1) is True
    assert check_automorphic(5) is True
    assert check_automorphic(6) is True
    assert check_automorphic(25) is True
    assert check_automorphic(76) is True
    assert check_automorphic(376) is True
    assert check_automorphic(625) is True
    assert check_automorphic(9376) is True
    assert check_automorphic(90625) is True

    assert check_automorphic(2) is False
    assert check_automorphic(3) is False
    assert check_automorphic(7) is False
    assert check_automorphic(10) is False
    assert check_automorphic(24) is False
    assert check_automorphic(100) is False
    assert check_automorphic(-5) is False
    assert check_automorphic(-25) is False


# Range Tests
assert find_automorphic_numbers(1, 100) == [
    1, 5, 6, 25, 76
]

assert find_automorphic_numbers(1, 1000) == [
    1, 5, 6, 25, 76, 376, 625
]

assert find_automorphic_numbers(-5, 1) == [
    0, 1
]

assert find_automorphic_numbers(10, 5) == []


# Count Tests
assert count_automorphic_numbers(1, 100) == 5
assert count_automorphic_numbers(1, 1000) == 7
assert count_automorphic_numbers(10, 5) == 0


# Details Test
assert automorphic_details(76) == {
    "number": 76,
    "square": 5776,
    "number_of_digits": 2,
    "last_digits": 76,
    "is_automorphic": True
}

assert automorphic_details(7)["is_automorphic"] is False


# Algorithm Steps Tests
steps = automorphic_steps(76)

assert len(steps) == 2
assert steps[0]["match"] is True
assert steps[1]["match"] is True

assert automorphic_steps(7)[0]["match"] is False


# Invalid Input Tests
for function in (
    automorphic_details,
    automorphic_steps
):

    try:
        function(-5)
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
# Step 4: Compare the last digits of the
# square with the original number.
# Step 5: Return True if all digits match.
# Step 6: Otherwise, return False.


# Complexity Analysis:
# d = number of digits in the input

# Method 1 - String Comparison:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 2 - Modulo Operator:
# Time Complexity: O(d)
# Auxiliary Space: O(d)
# String conversion is used to count digits.

# Method 3 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 4 - Recursion:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Method 5 - Mathematical Approach:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 6 - String Slicing:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Complexity assumes unit-cost arithmetic
# and linear-time decimal string conversion.
# Actual Python big-integer costs may differ.

# Assumptions:
# Input is an integer.
# Negative integers return False.
# Zero is considered automorphic.
# Range endpoints are inclusive.
# Recursive solutions are subject to
# Python's recursion depth limit.

# Recommended Interview Approach:
# While Loop or Mathematical Modulo
