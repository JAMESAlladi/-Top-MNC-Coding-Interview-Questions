# Company: Wipro (Interview Practice)
# Question 04: Decimal to Binary Conversion
# Difficulty: Easy

# Problem Statement:
# Convert a non-negative decimal integer
# into its binary representation.

# Example:
# Input: 25
# Output: 11001


# Method 1: Using While Loop
def decimal_to_binary_loop(number):
    if number < 0:
        raise ValueError("Enter a non-negative integer")

    if number == 0:
        return "0"

    digits = []

    while number > 0:
        remainder = number % 2
        digits.append(str(remainder))
        number //= 2

    return "".join(reversed(digits))


# Method 2: Using Built-in Function
def decimal_to_binary_builtin(number):
    if number < 0:
        raise ValueError("Enter a non-negative integer")

    return bin(number)[2:]


# Method 3: Using Recursion
def decimal_to_binary_recursive(number):
    if number < 0:
        raise ValueError("Enter a non-negative integer")

    if number < 2:
        return str(number)

    return (
        decimal_to_binary_recursive(number // 2)
        + str(number % 2)
    )


# Method 4: Using String Formatting
def decimal_to_binary_format(number):
    if number < 0:
        raise ValueError("Enter a non-negative integer")

    return format(number, "b")


# Sample Inputs and Outputs
number = 25

print("Decimal Number:", number)

print("Using While Loop:",
      decimal_to_binary_loop(number))

print("Using Built-in Function:",
      decimal_to_binary_builtin(number))

print("Using Recursion:",
      decimal_to_binary_recursive(number))

print("Using String Formatting:",
      decimal_to_binary_format(number))


# Test Cases
for convert in (
    decimal_to_binary_loop,
    decimal_to_binary_builtin,
    decimal_to_binary_recursive,
    decimal_to_binary_format
):
    assert convert(0) == "0"
    assert convert(1) == "1"
    assert convert(2) == "10"
    assert convert(5) == "101"
    assert convert(8) == "1000"
    assert convert(10) == "1010"
    assert convert(25) == "11001"
    assert convert(100) == "1100100"
    assert convert(255) == "11111111"
    assert convert(1024) == "10000000000"

    # Negative Input Test
    try:
        convert(-5)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")

print("All test cases passed!")


# Explanation:
# Step 1: Divide the decimal number by 2.
# Step 2: Store the remainder.
# Step 3: Update the number using // 2.
# Step 4: Repeat until the number becomes zero.
# Step 5: Reverse the collected remainders.

# Complexity Analysis:
# Let k be the number of binary digits.

# Method 1 - While Loop:
# Time Complexity: O(k)
# Space Complexity: O(k)

# Method 2 - Built-in Function:
# Time Complexity: O(k)
# Space Complexity: O(k)

# Method 3 - Recursion:
# Time Complexity: O(k^2)
# Space Complexity: O(k)

# Method 4 - String Formatting:
# Time Complexity: O(k)
# Space Complexity: O(k)

# Complexity assumes constant-cost arithmetic.
# For positive n, k = floor(log2(n)) + 1.

# Recommended Interview Approach:
# Mathematical While Loop
