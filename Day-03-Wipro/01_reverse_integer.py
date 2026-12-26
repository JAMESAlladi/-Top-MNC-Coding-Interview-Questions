# Company: Wipro (Interview Practice)
# Question 01: Reverse an Integer
# Difficulty: Easy

# Problem Statement:
# Reverse the digits of an integer
# while preserving its original sign.

# Example:
# Input: 12345
# Output: 54321


# Method 1: Using a While Loop
def reverse_using_loop(number):
    sign = -1 if number < 0 else 1
    number = abs(number)

    reversed_number = 0

    while number > 0:
        digit = number % 10

        reversed_number = (
            reversed_number * 10 + digit
        )

        number //= 10

    return sign * reversed_number


# Method 2: Using String Slicing
def reverse_using_string(number):
    sign = -1 if number < 0 else 1

    reversed_number = int(
        str(abs(number))[::-1]
    )

    return sign * reversed_number


# Method 3: Using Recursion
def reverse_using_recursion(number):
    sign = -1 if number < 0 else 1

    def reverse(n, result):
        if n == 0:
            return result

        return reverse(
            n // 10,
            result * 10 + n % 10
        )

    return sign * reverse(abs(number), 0)


# Sample Inputs and Outputs
number = 12345

print("Original Number:", number)

print("Using While Loop:",
      reverse_using_loop(number))

print("Using String Slicing:",
      reverse_using_string(number))

print("Using Recursion:",
      reverse_using_recursion(number))


# Test Cases
for reverse_number in (
    reverse_using_loop,
    reverse_using_string,
    reverse_using_recursion
):
    assert reverse_number(12345) == 54321
    assert reverse_number(-12345) == -54321
    assert reverse_number(1200) == 21
    assert reverse_number(0) == 0
    assert reverse_number(7) == 7
    assert reverse_number(100) == 1
    assert reverse_number(-120) == -21
    assert reverse_number(987654321) == 123456789
    assert reverse_number(111) == 111
    assert reverse_number(1010) == 101

print("All test cases passed!")


# Explanation:
# Step 1: Store the original sign.
# Step 2: Convert the number to positive.
# Step 3: Extract the last digit using % 10.
# Step 4: Add it to the reversed number.
# Step 5: Remove the last digit using // 10.
# Step 6: Repeat until the number becomes zero.
# Step 7: Restore the original sign.

# Method 1 - While Loop:
# Time Complexity: O(d)
# Auxiliary Space Complexity: O(1)

# Method 2 - String Slicing:
# Time Complexity: O(d)
# Space Complexity: O(d)

# Method 3 - Recursion:
# Time Complexity: O(d)
# Space Complexity: O(d)

# d represents the number of digits.
# Complexity assumes constant-cost arithmetic
# and linear-cost digit conversion.

# Assumptions:
# Input is an integer.
# Leading zeros in the result are removed.
# No fixed-width integer overflow restriction.

# Recommended Interview Approach:
# Mathematical While Loop
