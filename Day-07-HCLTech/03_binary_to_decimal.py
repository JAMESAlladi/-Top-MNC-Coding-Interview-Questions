
# Company: HCLTech (Interview Practice)
# Day 07 - Question 03
# Question: Convert Binary to Decimal
# Difficulty: Easy

import random


# Validate Binary Input
def validate_binary(binary):

    if not isinstance(binary, str):

        raise TypeError(
            "Binary input must be a string"
        )

    if not binary or any(
        digit not in "01"
        for digit in binary
    ):

        raise ValueError(
            "Invalid binary number"
        )


# Method 1: Using Built-in Function
def binary_to_decimal_builtin(binary):

    validate_binary(binary)

    return int(binary, 2)


# Method 2: Using Powers of Two
def binary_to_decimal_power(binary):

    validate_binary(binary)

    decimal = 0

    for index, digit in enumerate(
        reversed(binary)
    ):

        decimal += int(digit) * (2 ** index)

    return decimal


# Method 3: Using While Loop
def binary_to_decimal_while(binary):

    validate_binary(binary)

    decimal = 0
    base = 1
    index = len(binary) - 1

    while index >= 0:

        digit = int(binary[index])

        decimal += digit * base

        base *= 2

        index -= 1

    return decimal


# Method 4: Using For Loop
# Recommended Interview Approach
def binary_to_decimal_loop(binary):

    validate_binary(binary)

    decimal = 0

    for digit in binary:

        decimal = decimal * 2 + int(digit)

    return decimal


# Method 5: Using Recursion
def binary_to_decimal_recursive(binary):

    validate_binary(binary)

    def convert(index, decimal):

        if index == len(binary):

            return decimal

        return convert(
            index + 1,
            decimal * 2 + int(binary[index])
        )

    return convert(0, 0)


# Method 6: Using Generator Expression
def binary_to_decimal_generator(binary):

    validate_binary(binary)

    return sum(
        int(digit) * (2 ** index)
        for index, digit in enumerate(
            reversed(binary)
        )
    )


# Method 7: Using Bitwise Operators
def binary_to_decimal_bitwise(binary):

    validate_binary(binary)

    decimal = 0

    for digit in binary:

        decimal = (decimal << 1) | int(digit)

    return decimal


# Additional Function:
# Check Whether Input Is Valid Binary
def is_valid_binary(binary):

    return (
        isinstance(binary, str)
        and bool(binary)
        and all(
            digit in "01"
            for digit in binary
        )
    )


# Additional Function:
# Convert Decimal Back to Binary
def decimal_to_binary(decimal):

    if decimal < 0:

        raise ValueError(
            "Expected a non-negative integer"
        )

    return bin(decimal)[2:]


# Additional Function:
# Convert Binary to Octal
def binary_to_octal(binary):

    decimal = binary_to_decimal_builtin(binary)

    return format(decimal, "o")


# Additional Function:
# Convert Binary to Hexadecimal
def binary_to_hexadecimal(binary):

    decimal = binary_to_decimal_builtin(binary)

    return format(decimal, "X")


# Additional Function:
# Count Ones and Zeros
def count_binary_digits(binary):

    validate_binary(binary)

    return {
        "ones": binary.count("1"),
        "zeros": binary.count("0")
    }


# Additional Function:
# Convert Multiple Binary Numbers
def convert_binary_list(numbers):

    return [
        binary_to_decimal_loop(number)
        for number in numbers
    ]


# Additional Function:
# Display Binary Number Details
def binary_number_details(binary):

    validate_binary(binary)

    decimal = binary_to_decimal_loop(binary)

    return {
        "binary": binary,
        "decimal": decimal,
        "octal": binary_to_octal(binary),
        "hexadecimal": binary_to_hexadecimal(binary),
        "total_bits": len(binary),
        "ones": binary.count("1"),
        "zeros": binary.count("0")
    }


# Additional Function:
# Record Conversion Steps
def binary_conversion_steps(binary):

    validate_binary(binary)

    decimal = 0

    steps = []

    for digit in binary:

        previous = decimal

        decimal = decimal * 2 + int(digit)

        steps.append({
            "digit": int(digit),
            "previous_value": previous,
            "current_value": decimal
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    binary = "1011"

    print("Binary Number:", binary)

    print("Using Built-in Function:",
          binary_to_decimal_builtin(binary))

    print("Using Powers of Two:",
          binary_to_decimal_power(binary))

    print("Using While Loop:",
          binary_to_decimal_while(binary))

    print("Using For Loop:",
          binary_to_decimal_loop(binary))

    print("Using Recursion:",
          binary_to_decimal_recursive(binary))

    print("Using Generator:",
          binary_to_decimal_generator(binary))

    print("Using Bitwise Operators:",
          binary_to_decimal_bitwise(binary))

    print("Octal:",
          binary_to_octal(binary))

    print("Hexadecimal:",
          binary_to_hexadecimal(binary))

    print("Digit Count:",
          count_binary_digits(binary))

    print("Decimal to Binary:",
          decimal_to_binary(11))

    print("Multiple Conversions:",
          convert_binary_list(
              ["101", "1010", "1111"]
          ))

    print("Binary Number Details:",
          binary_number_details(binary))

    print("\nAlgorithm Steps:")

    for step in binary_conversion_steps(binary):

        print(step)


    # Test Cases
    test_cases = [
        ("0", 0),
        ("1", 1),
        ("10", 2),
        ("11", 3),
        ("100", 4),
        ("101", 5),
        ("110", 6),
        ("111", 7),
        ("1000", 8),
        ("1010", 10),
        ("1011", 11),
        ("1111", 15),
        ("10000", 16),
        ("11001", 25),
        ("11111111", 255),
        ("100000000", 256),
        ("00101", 5),
        ("0000", 0),
        ("1111111111", 1023)
    ]


    # Test All Seven Methods
    methods = (
        binary_to_decimal_builtin,
        binary_to_decimal_power,
        binary_to_decimal_while,
        binary_to_decimal_loop,
        binary_to_decimal_recursive,
        binary_to_decimal_generator,
        binary_to_decimal_bitwise
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # Binary Validation Tests
    assert is_valid_binary("1011") is True

    assert is_valid_binary("00101") is True

    assert is_valid_binary("0") is True

    assert is_valid_binary("1021") is False

    assert is_valid_binary("abc") is False

    assert is_valid_binary("") is False

    assert is_valid_binary(1011) is False


    # Decimal to Binary Tests
    assert decimal_to_binary(11) == "1011"

    assert decimal_to_binary(255) == "11111111"

    assert decimal_to_binary(0) == "0"


    # Octal Conversion Tests
    assert binary_to_octal("1011") == "13"

    assert binary_to_octal("11111111") == "377"


    # Hexadecimal Conversion Tests
    assert binary_to_hexadecimal("1011") == "B"

    assert binary_to_hexadecimal("11111111") == "FF"


    # Digit Count Tests
    assert count_binary_digits("1011") == {
        "ones": 3,
        "zeros": 1
    }

    assert count_binary_digits("0000") == {
        "ones": 0,
        "zeros": 4
    }


    # Multiple Conversion Tests
    assert convert_binary_list(
        ["101", "1010", "1111"]
    ) == [5, 10, 15]

    assert convert_binary_list([]) == []


    # Details Tests
    details = binary_number_details("1011")

    assert details["decimal"] == 11

    assert details["octal"] == "13"

    assert details["hexadecimal"] == "B"

    assert details["total_bits"] == 4


    # Algorithm Steps Tests
    steps = binary_conversion_steps("1011")

    assert [
        step["current_value"]
        for step in steps
    ] == [1, 2, 5, 11]


    # Invalid Input Tests
    invalid_inputs = [
        "",
        "102",
        "abc",
        "-101",
        "10 01",
        "0b101"
    ]

    for method in methods:

        for value in invalid_inputs:

            try:

                method(value)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Invalid Input Type Tests
    for method in methods:

        try:

            method(1011)

        except TypeError:

            pass

        else:

            raise AssertionError(
                "Expected TypeError"
            )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        decimal = rng.randint(0, 100000)

        binary = decimal_to_binary(decimal)

        for method in methods:

            assert method(binary) == decimal


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Validate the binary string.
# Step 2: Initialize decimal to zero.
# Step 3: Traverse digits from left to right.
# Step 4: Multiply the current value by two.
# Step 5: Add the current binary digit.
# Step 6: Repeat until all digits are processed.
# Step 7: Return the decimal number.


# Complexity Analysis:
# n = number of binary digits
# Uses simplified unit-cost integer arithmetic.

# Method 1 - Built-in Function:
# Time Complexity: O(n)
# Extra Storage: O(1), excluding result

# Method 2 - Powers of Two:
# O(n) iterations with exponentiation

# Method 3 - While Loop:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 4 - For Loop:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 5 - Recursion:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 6 - Generator:
# O(n) iterations with exponentiation

# Method 7 - Bitwise Operators:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Python arbitrary-precision integer operations
# require additional time and storage for large
# binary numbers. Exponentiation is not generally
# a constant-time operation.


# Assumptions:
# Binary inputs must be non-empty strings.
# Only digits 0 and 1 are accepted.
# Leading zeros are supported.
# Negative binary numbers are not supported.
# Recursion is subject to Python's depth limit.

# Recommended Interview Approach:
# Iterative For Loop
