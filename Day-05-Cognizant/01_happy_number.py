# Company: Cognizant (Interview Practice)
# Day 05 - Question 01
# Question: Check Happy Number
# Difficulty: Easy

# Problem Statement:
# Determine whether a positive integer
# is a happy number.


# Helper Function:
# Calculate the sum of squared digits.
def sum_of_squared_digits(number):
    total = 0

    while number > 0:
        digit = number % 10
        total += digit ** 2
        number //= 10

    return total


# Method 1: Using Set
def is_happy_set(number):
    if number <= 0:
        return False

    seen = set()

    while number != 1:

        if number in seen:
            return False

        seen.add(number)

        number = sum_of_squared_digits(number)

    return True


# Method 2: Using List
def is_happy_list(number):
    if number <= 0:
        return False

    seen = []

    while number != 1:

        if number in seen:
            return False

        seen.append(number)

        number = sum_of_squared_digits(number)

    return True


# Method 3: Using Recursion
def is_happy_recursive(number):
    if number <= 0:
        return False

    seen = set()

    def check(current):

        if current == 1:
            return True

        if current in seen:
            return False

        seen.add(current)

        return check(
            sum_of_squared_digits(current)
        )

    return check(number)


# Method 4: Floyd's Cycle Detection
# Slow and Fast Pointer Algorithm
def is_happy_floyd(number):
    if number <= 0:
        return False

    slow = number
    fast = sum_of_squared_digits(number)

    while fast != 1 and slow != fast:

        slow = sum_of_squared_digits(slow)

        fast = sum_of_squared_digits(
            sum_of_squared_digits(fast)
        )

    return fast == 1


# Method 5: Using String Conversion
def is_happy_string(number):
    if number <= 0:
        return False

    seen = set()

    while number != 1:

        if number in seen:
            return False

        seen.add(number)

        number = sum(
            int(digit) ** 2
            for digit in str(number)
        )

    return True


# Method 6: Using Known Unhappy Cycle
def is_happy_optimized(number):
    if number <= 0:
        return False

    while number != 1 and number != 4:

        number = sum_of_squared_digits(number)

    return number == 1


# Additional Function:
# Display Happy Number Sequence
def happy_number_sequence(number):
    if number <= 0:
        return []

    sequence = [number]
    seen = {number}

    while number != 1:

        number = sum_of_squared_digits(number)

        sequence.append(number)

        if number in seen:
            break

        seen.add(number)

    return sequence


# Additional Function:
# Find Happy Numbers in a Range
def find_happy_numbers(start, end):
    return [
        number
        for number in range(start, end + 1)
        if is_happy_floyd(number)
    ]


# Additional Function:
# Count Happy Numbers in a Range
def count_happy_numbers(start, end):
    return sum(
        is_happy_floyd(number)
        for number in range(start, end + 1)
    )


# Sample Inputs and Outputs
number = 19

print("Original Number:", number)

print("Using Set:",
      is_happy_set(number))

print("Using List:",
      is_happy_list(number))

print("Using Recursion:",
      is_happy_recursive(number))

print("Using Floyd's Cycle Detection:",
      is_happy_floyd(number))

print("Using String Conversion:",
      is_happy_string(number))

print("Using Optimized Method:",
      is_happy_optimized(number))

print("Happy Number Sequence:",
      happy_number_sequence(number))

print("Unhappy Number Sequence:",
      happy_number_sequence(2))

print("Happy Numbers from 1 to 100:",
      find_happy_numbers(1, 100))

print("Total Happy Numbers:",
      count_happy_numbers(1, 100))


# Test Cases
for check_happy in (
    is_happy_set,
    is_happy_list,
    is_happy_recursive,
    is_happy_floyd,
    is_happy_string,
    is_happy_optimized
):
    assert check_happy(1) is True
    assert check_happy(7) is True
    assert check_happy(10) is True
    assert check_happy(13) is True
    assert check_happy(19) is True
    assert check_happy(23) is True
    assert check_happy(28) is True
    assert check_happy(100) is True

    assert check_happy(2) is False
    assert check_happy(3) is False
    assert check_happy(4) is False
    assert check_happy(5) is False
    assert check_happy(6) is False
    assert check_happy(20) is False
    assert check_happy(0) is False
    assert check_happy(-19) is False


# Helper Function Tests
assert sum_of_squared_digits(19) == 82
assert sum_of_squared_digits(82) == 68
assert sum_of_squared_digits(100) == 1


# Sequence Tests
assert happy_number_sequence(19) == [
    19, 82, 68, 100, 1
]

assert happy_number_sequence(1) == [1]

assert happy_number_sequence(0) == []

assert happy_number_sequence(2) == [
    2, 4, 16, 37, 58,
    89, 145, 42, 20, 4
]


# Range Tests
assert find_happy_numbers(1, 10) == [
    1, 7, 10
]

assert count_happy_numbers(1, 10) == 3

assert count_happy_numbers(1, 100) == 20

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a positive integer.
# Step 2: Extract each decimal digit.
# Step 3: Calculate the square of each digit.
# Step 4: Add all squared digits.
# Step 5: Repeat the process.
# Step 6: Return True if the number becomes 1.
# Step 7: Return False if a cycle is detected.


# Complexity Analysis:
# d = maximum number of digits in a state
# t = number of transformation steps

# Method 1 - Set:
# Average Time Complexity: O(t*d)
# Auxiliary Space: O(t)

# Method 2 - List:
# Time Complexity: O(t*d + t^2)
# Auxiliary Space: O(t)

# Method 3 - Recursion:
# Average Time Complexity: O(t*d)
# Auxiliary Space: O(t)

# Method 4 - Floyd's Cycle Detection:
# Time Complexity: O(t*d)
# Auxiliary Space: O(1)

# Method 5 - String Conversion:
# Average Time Complexity: O(t*d)
# Auxiliary Space: O(t + d)

# Method 6 - Known Unhappy Cycle:
# Time Complexity: O(t*d)
# Auxiliary Space: O(1)

# Complexity assumes unit-cost integer arithmetic.

# Assumptions:
# Input is an integer.
# Zero and negative integers return False.
# Happy numbers are defined using base 10.

# Recommended Interview Approach:
# Set-based cycle detection for simplicity.
# Floyd's cycle detection for constant space.
