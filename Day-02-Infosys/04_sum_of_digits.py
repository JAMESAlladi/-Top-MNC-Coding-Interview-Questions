# Company: Infosys (Interview Practice)
# Question 04: Sum of Digits
# Difficulty: Easy

# Problem Statement:
# Calculate the sum of all digits
# in a given integer.

# Example:
# Input: 12345
# Output: 15


# Method 1: Using a While Loop
def sum_digits_loop(number):
    number = abs(number)
    total = 0

    while number > 0:
        digit = number % 10
        total += digit
        number //= 10

    return total


# Method 2: Using String Conversion
def sum_digits_string(number):
    return sum(int(digit) for digit in str(abs(number)))


# Method 3: Using Recursion
def sum_digits_recursive(number):
    number = abs(number)

    if number == 0:
        return 0

    return number % 10 + sum_digits_recursive(number // 10)


# Sample Inputs and Outputs
number = 12345

print("Original Number:", number)

print("Using While Loop:",
      sum_digits_loop(number))

print("Using String Conversion:",
      sum_digits_string(number))

print("Using Recursion:",
      sum_digits_recursive(number))


# Test Cases
for calculate_sum in (
    sum_digits_loop,
    sum_digits_string,
    sum_digits_recursive
):
    assert calculate_sum(12345) == 15
    assert calculate_sum(999) == 27
    assert calculate_sum(123) == 6
    assert calculate_sum(0) == 0
    assert calculate_sum(5) == 5
    assert calculate_sum(-123) == 6
    assert calculate_sum(1000) == 1
    assert calculate_sum(987654321) == 45

print("All test cases passed!")


# Explanation:
# Method 1 extracts the last digit using
# the modulo operator (%) and removes it
# using integer division (//).

# Method 2 converts the integer into a
# string and adds each individual digit.

# Method 3 recursively extracts and adds
# digits until the number becomes zero.

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space Complexity: O(1)

# Method 2 - String Conversion:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 3 - Recursion:
# Time Complexity: O(d)
# Space Complexity: O(d)

# d represents the number of digits.
# Complexity assumes constant-cost arithmetic.

# Assumption:
# Negative numbers are converted to positive
# numbers using abs().

# Recommended Interview Approach:
# While Loop
