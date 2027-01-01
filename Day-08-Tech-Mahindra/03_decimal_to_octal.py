
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 03
# Question: Convert Decimal to Octal
# Difficulty: Easy

import random


# Validate Decimal Input
def validate_decimal(n):

    if not isinstance(n, int) or isinstance(n, bool):

        raise TypeError("Input must be an integer")

    if n < 0:

        raise ValueError("Input must be nonnegative")


# Method 1: Using While Loop
# Recommended Interview Approach
def decimal_to_octal_loop(n):

    validate_decimal(n)

    if n == 0:
        return "0"

    digits = []

    while n > 0:

        remainder = n % 8

        digits.append(str(remainder))

        n //= 8

    return "".join(reversed(digits))


# Method 2: Using Built-in oct()
def decimal_to_octal_builtin(n):

    validate_decimal(n)

    return oct(n)[2:]


# Method 3: Using Recursion
def decimal_to_octal_recursive(n):

    validate_decimal(n)

    def convert(number):

        if number < 8:

            return str(number)

        return (
            convert(number // 8)
            + str(number % 8)
        )

    return convert(n)


# Method 4: Using String Formatting
def decimal_to_octal_format(n):

    validate_decimal(n)

    return format(n, "o")


# Method 5: Using Bitwise Operations
def decimal_to_octal_bitwise(n):

    validate_decimal(n)

    if n == 0:
        return "0"

    digits = []

    while n > 0:

        remainder = n & 7

        digits.append(str(remainder))

        n >>= 3

    return "".join(reversed(digits))


# Method 6: Using divmod()
def decimal_to_octal_divmod(n):

    validate_decimal(n)

    if n == 0:
        return "0"

    digits = []

    while n > 0:

        n, remainder = divmod(n, 8)

        digits.append(str(remainder))

    return "".join(reversed(digits))


# Method 7: Using F-String
def decimal_to_octal_fstring(n):

    validate_decimal(n)

    return f"{n:o}"


# Additional Function:
# Validate Octal String
def is_valid_octal(octal):

    return (
        isinstance(octal, str)
        and bool(octal)
        and all(
            digit in "01234567"
            for digit in octal
        )
    )


# Additional Function:
# Convert Octal to Decimal
def octal_to_decimal(octal):

    if not isinstance(octal, str):

        raise TypeError("Octal input must be a string")

    if not is_valid_octal(octal):

        raise ValueError("Invalid octal number")

    decimal = 0

    for digit in octal:

        decimal = decimal * 8 + int(digit)

    return decimal


# Additional Function:
# Convert Decimal to Binary
def decimal_to_binary(n):

    validate_decimal(n)

    return format(n, "b")


# Additional Function:
# Convert Decimal to Hexadecimal
def decimal_to_hexadecimal(n):

    validate_decimal(n)

    return format(n, "X")


# Additional Function:
# Convert Octal to Binary
def octal_to_binary(octal):

    decimal = octal_to_decimal(octal)

    return decimal_to_binary(decimal)


# Additional Function:
# Convert Octal to Hexadecimal
def octal_to_hexadecimal(octal):

    decimal = octal_to_decimal(octal)

    return decimal_to_hexadecimal(decimal)


# Additional Function:
# Count Octal Digits
def count_octal_digits(n):

    return len(decimal_to_octal_loop(n))


# Additional Function:
# Convert a List of Decimal Numbers
def convert_decimal_list(numbers):

    return [
        decimal_to_octal_loop(number)
        for number in numbers
    ]


# Additional Function:
# Display Number System Details
def number_system_details(n):

    validate_decimal(n)

    return {
        "decimal": n,
        "binary": decimal_to_binary(n),
        "octal": decimal_to_octal_loop(n),
        "hexadecimal": decimal_to_hexadecimal(n),
        "octal_digits": count_octal_digits(n)
    }


# Additional Function:
# Record Conversion Algorithm Steps
def decimal_to_octal_steps(n):

    validate_decimal(n)

    if n == 0:

        return [{
            "number": 0,
            "divisor": 8,
            "quotient": 0,
            "remainder": 0
        }]

    steps = []

    while n > 0:

        quotient, remainder = divmod(n, 8)

        steps.append({
            "number": n,
            "divisor": 8,
            "quotient": quotient,
            "remainder": remainder
        })

        n = quotient

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 156

    print("Decimal Number:", number)

    print("Using While Loop:",
          decimal_to_octal_loop(number))

    print("Using Built-in Function:",
          decimal_to_octal_builtin(number))

    print("Using Recursion:",
          decimal_to_octal_recursive(number))

    print("Using Format:",
          decimal_to_octal_format(number))

    print("Using Bitwise Operations:",
          decimal_to_octal_bitwise(number))

    print("Using divmod:",
          decimal_to_octal_divmod(number))

    print("Using F-String:",
          decimal_to_octal_fstring(number))

    print("Octal to Decimal:",
          octal_to_decimal("234"))

    print("Binary Representation:",
          decimal_to_binary(number))

    print("Hexadecimal Representation:",
          decimal_to_hexadecimal(number))

    print("Octal to Binary:",
          octal_to_binary("234"))

    print("Octal to Hexadecimal:",
          octal_to_hexadecimal("234"))

    print("Total Octal Digits:",
          count_octal_digits(number))

    print("Converted Decimal List:",
          convert_decimal_list(
              [8, 10, 25, 64, 100]
          ))

    print("Number System Details:",
          number_system_details(number))

    print("\nConversion Steps:")

    for step in decimal_to_octal_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (0, "0"),
        (1, "1"),
        (2, "2"),
        (7, "7"),
        (8, "10"),
        (9, "11"),
        (10, "12"),
        (15, "17"),
        (16, "20"),
        (25, "31"),
        (63, "77"),
        (64, "100"),
        (100, "144"),
        (156, "234"),
        (255, "377"),
        (256, "400"),
        (512, "1000"),
        (1000, "1750"),
        (1024, "2000"),
        (4096, "10000")
    ]


    # Test All Seven Methods
    methods = (
        decimal_to_octal_loop,
        decimal_to_octal_builtin,
        decimal_to_octal_recursive,
        decimal_to_octal_format,
        decimal_to_octal_bitwise,
        decimal_to_octal_divmod,
        decimal_to_octal_fstring
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # Octal Validation Tests
    assert is_valid_octal("234") is True

    assert is_valid_octal("0007") is True

    assert is_valid_octal("0") is True

    assert is_valid_octal("128") is False

    assert is_valid_octal("999") is False

    assert is_valid_octal("") is False

    assert is_valid_octal("-12") is False

    assert is_valid_octal("0o12") is False

    assert is_valid_octal(123) is False


    # Octal to Decimal Tests
    assert octal_to_decimal("234") == 156

    assert octal_to_decimal("144") == 100

    assert octal_to_decimal("377") == 255

    assert octal_to_decimal("0007") == 7

    assert octal_to_decimal("0") == 0


    # Binary Conversion Tests
    assert decimal_to_binary(156) == "10011100"

    assert decimal_to_binary(0) == "0"

    assert octal_to_binary("234") == "10011100"


    # Hexadecimal Conversion Tests
    assert decimal_to_hexadecimal(156) == "9C"

    assert decimal_to_hexadecimal(255) == "FF"

    assert decimal_to_hexadecimal(0) == "0"

    assert octal_to_hexadecimal("234") == "9C"


    # Octal Digit Count Tests
    assert count_octal_digits(156) == 3

    assert count_octal_digits(0) == 1

    assert count_octal_digits(4096) == 5


    # List Conversion Tests
    assert convert_decimal_list(
        [8, 10, 25, 64, 100]
    ) == ["10", "12", "31", "100", "144"]

    assert convert_decimal_list([]) == []


    # Number System Details Tests
    details = number_system_details(156)

    assert details["decimal"] == 156

    assert details["binary"] == "10011100"

    assert details["octal"] == "234"

    assert details["hexadecimal"] == "9C"

    assert details["octal_digits"] == 3


    # Algorithm Steps Tests
    steps = decimal_to_octal_steps(156)

    assert len(steps) == 3

    assert steps[0]["remainder"] == 4

    assert steps[1]["remainder"] == 3

    assert steps[2]["remainder"] == 2

    assert steps[-1]["quotient"] == 0

    assert decimal_to_octal_steps(0)[0]["remainder"] == 0


    # Negative Input Tests
    for method in methods:

        try:

            method(-10)

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Invalid Type Tests
    for method in methods:

        for invalid in ("156", 12.5, None, True):

            try:

                method(invalid)

            except TypeError:

                pass

            else:

                raise AssertionError(
                    "Expected TypeError"
                )


    # Invalid Octal Tests
    for invalid in ("128", "", "-10", "0o12"):

        try:

            octal_to_decimal(invalid)

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Large Integer Tests
    large_number = 8 ** 100

    for method in methods:

        assert method(large_number) == (
            "1" + "0" * 100
        )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(0, 1000000)

        expected = format(value, "o")

        for method in methods:

            assert method(value) == expected

        # Round-trip conversion test
        octal = decimal_to_octal_loop(value)

        assert octal_to_decimal(octal) == value


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Validate the decimal integer.
# Step 2: Return "0" if the input is zero.
# Step 3: Divide the number by 8.
# Step 4: Store the remainder.
# Step 5: Replace the number with the quotient.
# Step 6: Repeat until the quotient becomes zero.
# Step 7: Reverse the collected remainders.
# Step 8: Return the octal representation.


# Complexity Analysis:
# d = number of octal digits
# d = floor(log8(n)) + 1 for n > 0
# Zero requires one digit.

# Method 1 - While Loop:
# Time Complexity: O(d) arithmetic iterations
# Auxiliary Space: O(d)

# Method 2 - Built-in oct():
# Produces O(d) output characters.
# Uses Python's optimized base conversion.

# Method 3 - Recursion:
# Arithmetic Iterations: O(d)
# String Concatenation Cost: O(d^2)
# Auxiliary Space: O(d) recursion stack

# Method 4 - Format:
# Produces O(d) output characters.

# Method 5 - Bitwise Operations:
# Time Complexity: O(d) arithmetic iterations
# Auxiliary Space: O(d)

# Method 6 - divmod():
# Time Complexity: O(d) arithmetic iterations
# Auxiliary Space: O(d)

# Method 7 - F-String:
# Produces O(d) output characters.

# Octal to Decimal:
# Time Complexity: O(d) arithmetic iterations
# Auxiliary Space: O(1) extra variables

# Recording conversion steps:
# O(d) records

# Python arbitrary-precision integer operations
# have additional time and memory costs.


# Assumptions:
# Decimal input must be a nonnegative integer.
# Boolean values are rejected.
# Negative numbers raise ValueError.
# Invalid input types raise TypeError.
# Octal output is returned as a string.
# Octal output does not include the 0o prefix.
# Leading zeros are accepted for octal input.
# Octal strings contain only ASCII digits 0-7.

# Recommended Interview Approach:
# Repeated Division and Remainder Collection
