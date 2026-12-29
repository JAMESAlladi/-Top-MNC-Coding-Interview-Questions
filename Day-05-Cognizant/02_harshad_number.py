# Company: Cognizant (Interview Practice)
# Day 05 - Question 02
# Question: Check Harshad Number
# Difficulty: Easy

# Problem Statement:
# Determine whether a positive integer
# is divisible by the sum of its digits.


# Helper Function: Calculate Sum of Digits
def sum_of_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


# Method 1: Using While Loop
def is_harshad_loop(number):
    if number <= 0:
        return False

    original = number
    digit_sum = 0

    while number > 0:
        digit_sum += number % 10
        number //= 10

    return original % digit_sum == 0


# Method 2: Using String Conversion
def is_harshad_string(number):
    if number <= 0:
        return False

    digit_sum = sum(
        int(digit)
        for digit in str(number)
    )

    return number % digit_sum == 0


# Method 3: Using Recursion
def recursive_digit_sum(number):
    if number == 0:
        return 0

    return (
        number % 10
        + recursive_digit_sum(number // 10)
    )


def is_harshad_recursive(number):
    if number <= 0:
        return False

    digit_sum = recursive_digit_sum(number)

    return number % digit_sum == 0


# Method 4: Using Map Function
def is_harshad_map(number):
    if number <= 0:
        return False

    digit_sum = sum(map(int, str(number)))

    return number % digit_sum == 0


# Method 5: Using Helper Function
def is_harshad_optimized(number):
    if number <= 0:
        return False

    return number % sum_of_digits(number) == 0


# Method 6: Using For Loop
def is_harshad_for_loop(number):
    if number <= 0:
        return False

    digit_sum = 0

    for digit in str(number):
        digit_sum += int(digit)

    return number % digit_sum == 0


# Additional Function:
# Find Harshad Numbers in a Range
def find_harshad_numbers(start, end):
    return [
        number
        for number in range(start, end + 1)
        if is_harshad_optimized(number)
    ]


# Additional Function:
# Count Harshad Numbers in a Range
def count_harshad_numbers(start, end):
    return sum(
        is_harshad_optimized(number)
        for number in range(start, end + 1)
    )


# Additional Function:
# Find the Next Harshad Number
def next_harshad_number(number):
    number = max(1, number + 1)

    while not is_harshad_optimized(number):
        number += 1

    return number


# Additional Function:
# Display Harshad Number Details
def harshad_details(number):
    if number <= 0:
        return {
            "number": number,
            "is_harshad": False
        }

    digit_sum = sum_of_digits(number)

    return {
        "number": number,
        "digit_sum": digit_sum,
        "quotient": number // digit_sum,
        "remainder": number % digit_sum,
        "is_harshad": number % digit_sum == 0
    }


# Sample Inputs and Outputs
number = 18

print("Original Number:", number)

print("Sum of Digits:",
      sum_of_digits(number))

print("Using While Loop:",
      is_harshad_loop(number))

print("Using String Conversion:",
      is_harshad_string(number))

print("Using Recursion:",
      is_harshad_recursive(number))

print("Using Map:",
      is_harshad_map(number))

print("Using Helper Function:",
      is_harshad_optimized(number))

print("Using For Loop:",
      is_harshad_for_loop(number))

print("Harshad Number Details:",
      harshad_details(number))

print("Harshad Numbers from 1 to 100:",
      find_harshad_numbers(1, 100))

print("Total Harshad Numbers:",
      count_harshad_numbers(1, 100))

print("Next Harshad Number:",
      next_harshad_number(number))


# Test Cases
for check_harshad in (
    is_harshad_loop,
    is_harshad_string,
    is_harshad_recursive,
    is_harshad_map,
    is_harshad_optimized,
    is_harshad_for_loop
):
    assert check_harshad(1) is True
    assert check_harshad(9) is True
    assert check_harshad(10) is True
    assert check_harshad(12) is True
    assert check_harshad(18) is True
    assert check_harshad(20) is True
    assert check_harshad(21) is True
    assert check_harshad(24) is True
    assert check_harshad(27) is True
    assert check_harshad(100) is True
    assert check_harshad(111) is True
    assert check_harshad(1729) is True

    assert check_harshad(11) is False
    assert check_harshad(13) is False
    assert check_harshad(19) is False
    assert check_harshad(23) is False
    assert check_harshad(101) is False
    assert check_harshad(0) is False
    assert check_harshad(-18) is False


# Sum of Digits Tests
assert sum_of_digits(18) == 9
assert sum_of_digits(1729) == 19
assert sum_of_digits(0) == 0
assert sum_of_digits(-123) == 6


# Range Tests
assert find_harshad_numbers(1, 10) == [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10
]

assert find_harshad_numbers(11, 20) == [
    12, 18, 20
]

assert count_harshad_numbers(1, 100) == 33


# Next Harshad Number Tests
assert next_harshad_number(18) == 20
assert next_harshad_number(20) == 21
assert next_harshad_number(0) == 1


# Details Test
assert harshad_details(18) == {
    "number": 18,
    "digit_sum": 9,
    "quotient": 2,
    "remainder": 0,
    "is_harshad": True
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a positive integer.
# Step 2: Extract all decimal digits.
# Step 3: Calculate the sum of digits.
# Step 4: Divide the number by the digit sum.
# Step 5: Check whether the remainder is zero.
# Step 6: Return True or False.


# Complexity Analysis:
# d = number of decimal digits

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

# Method 5 - Helper Function:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 6 - For Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(d)

# Complexity assumes unit-cost integer arithmetic.

# Assumptions:
# Input is an integer.
# Harshad numbers are positive integers.
# Zero and negative numbers return False.
# Digits are represented in base 10.

# Recommended Interview Approach:
# Mathematical While Loop
