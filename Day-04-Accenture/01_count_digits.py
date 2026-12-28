# Company: Accenture (Interview Practice)
# Day 04 - Question 01
# Question: Count Digits in a Number
# Difficulty: Easy

# Problem Statement:
# Count the total number of digits in an integer.


# Method 1: Using While Loop
def count_digits_loop(number):
    number = abs(number)

    if number == 0:
        return 1

    count = 0

    while number > 0:
        number //= 10
        count += 1

    return count


# Method 2: Using String Conversion
def count_digits_string(number):
    return len(str(abs(number)))


# Method 3: Using Recursion
def count_digits_recursive(number):
    number = abs(number)

    if number < 10:
        return 1

    return 1 + count_digits_recursive(number // 10)


# Method 4: Using For Loop
def count_digits_for_loop(number):
    count = 0

    for digit in str(abs(number)):
        count += 1

    return count


# Method 5: Using Powers of Ten
def count_digits_power(number):
    number = abs(number)

    count = 1
    power = 10

    while number >= power:
        count += 1
        power *= 10

    return count


# Sample Inputs and Outputs
number = 123456789

print("Original Number:", number)

print("Using While Loop:",
      count_digits_loop(number))

print("Using String Conversion:",
      count_digits_string(number))

print("Using Recursion:",
      count_digits_recursive(number))

print("Using For Loop:",
      count_digits_for_loop(number))

print("Using Powers of Ten:",
      count_digits_power(number))


# Test Cases
for count_digits in (
    count_digits_loop,
    count_digits_string,
    count_digits_recursive,
    count_digits_for_loop,
    count_digits_power
):
    assert count_digits(12345) == 5
    assert count_digits(0) == 1
    assert count_digits(7) == 1
    assert count_digits(-9876) == 4
    assert count_digits(1000) == 4
    assert count_digits(-1) == 1
    assert count_digits(999999) == 6
    assert count_digits(1000000) == 7
    assert count_digits(10) == 2
    assert count_digits(1234567890) == 10

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Convert the number to positive using abs().
# Step 2: Handle zero as a special case.
# Step 3: Initialize the digit counter.
# Step 4: Divide the number by 10.
# Step 5: Increment the counter.
# Step 6: Repeat until the number becomes zero.
# Step 7: Return the total digit count.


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

# Method 4 - For Loop:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 5 - Powers of Ten:
# Time Complexity: O(d)
# Auxiliary Space: O(1)

# Complexity estimates use the conventional
# unit-cost arithmetic model.

# Assumptions:
# Input must be an integer.
# Negative signs are not counted as digits.
# Zero contains one digit.

# Recommended Interview Approach:
# Mathematical While Loop
