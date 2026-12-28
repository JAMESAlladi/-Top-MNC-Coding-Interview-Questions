# Company: Accenture (Interview Practice)
# Day 04 - Question 04
# Question: Find the Largest Digit
# Difficulty: Easy

# Problem Statement:
# Find the largest digit in a given integer.


# Method 1: Using While Loop
def largest_digit_loop(number):
    number = abs(number)
    largest = 0

    while number > 0:
        digit = number % 10

        if digit > largest:
            largest = digit

        number //= 10

    return largest


# Method 2: Using String Conversion
def largest_digit_string(number):
    return int(max(str(abs(number))))


# Method 3: Using Recursion
def largest_digit_recursive(number):
    number = abs(number)

    if number < 10:
        return number

    return max(
        number % 10,
        largest_digit_recursive(number // 10)
    )


# Method 4: Using List Comprehension
def largest_digit_comprehension(number):
    digits = [
        int(digit)
        for digit in str(abs(number))
    ]

    return max(digits)


# Method 5: Optimized Mathematical Approach
def largest_digit_optimized(number):
    number = abs(number)
    largest = 0

    while number > 0:
        digit = number % 10

        largest = max(largest, digit)

        # 9 is the largest possible decimal digit.
        if largest == 9:
            return 9

        number //= 10

    return largest


# Additional Function: Find Smallest Digit
def smallest_digit(number):
    return int(min(str(abs(number))))


# Additional Function: Sum of Digits
def sum_of_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


# Additional Function: Digit Frequency
def digit_frequency(number):
    frequency = {}

    for digit in str(abs(number)):
        digit = int(digit)

        frequency[digit] = (
            frequency.get(digit, 0) + 1
        )

    return frequency


# Sample Inputs and Outputs
number = 58329

print("Original Number:", number)

print("Using While Loop:",
      largest_digit_loop(number))

print("Using String Conversion:",
      largest_digit_string(number))

print("Using Recursion:",
      largest_digit_recursive(number))

print("Using List Comprehension:",
      largest_digit_comprehension(number))

print("Using Optimized Algorithm:",
      largest_digit_optimized(number))

print("Smallest Digit:", smallest_digit(number))
print("Sum of Digits:", sum_of_digits(number))
print("Digit Frequency:", digit_frequency(number))


# Test Cases
for find_largest in (
    largest_digit_loop,
    largest_digit_string,
    largest_digit_recursive,
    largest_digit_comprehension,
    largest_digit_optimized
):
    assert find_largest(58329) == 9
    assert find_largest(-4726) == 7
    assert find_largest(0) == 0
    assert find_largest(7) == 7
    assert find_largest(1111) == 1
    assert find_largest(123456789) == 9
    assert find_largest(987654321) == 9
    assert find_largest(1000) == 1
    assert find_largest(222222) == 2
    assert find_largest(-99999) == 9
    assert find_largest(24680) == 8
    assert find_largest(55555) == 5


# Additional Test Cases
assert smallest_digit(58329) == 2
assert smallest_digit(1000) == 0
assert smallest_digit(-4726) == 2
assert smallest_digit(0) == 0

assert sum_of_digits(58329) == 27
assert sum_of_digits(-123) == 6
assert sum_of_digits(0) == 0

assert digit_frequency(112233) == {
    1: 2,
    2: 2,
    3: 2
}

assert digit_frequency(0) == {0: 1}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Convert the number using abs().
# Step 2: Initialize largest digit to zero.
# Step 3: Extract the last digit using % 10.
# Step 4: Compare it with the largest digit.
# Step 5: Update the largest digit if necessary.
# Step 6: Remove the last digit using // 10.
# Step 7: Repeat until the number becomes zero.


# Complexity Analysis:
# d = number of decimal digits

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Method 2 - String Conversion:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 3 - Recursion:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 4 - List Comprehension:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 5 - Optimized Algorithm:
# Best-case Time Complexity: O(1)
# Worst-case Time Complexity: O(d)
# Auxiliary Space: O(1)

# Complexity assumes unit-cost arithmetic.

# Assumptions:
# Input must be an integer.
# Negative signs are ignored.
# Decimal digits range from 0 to 9.

# Recommended Interview Approach:
# Optimized Mathematical Algorithm
