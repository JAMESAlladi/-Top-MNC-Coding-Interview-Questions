
# Company: Deloitte (Interview Practice)
# Day 09 - Question 03
# Question: Check Balanced Binary String
# Difficulty: Easy

import random
from collections import Counter


# Helper Function:
# Validate Binary String
def validate_binary_string(text):

    if not isinstance(text, str):

        raise TypeError(
            "Input must be a string"
        )

    if any(char not in "01" for char in text):

        raise ValueError(
            "Binary string must contain only 0 and 1"
        )


# Method 1: Using Count
def is_balanced_count(text):

    validate_binary_string(text)

    return text.count("0") == text.count("1")


# Method 2: Using For Loop
def is_balanced_loop(text):

    validate_binary_string(text)

    zeros = 0

    ones = 0

    for char in text:

        if char == "0":

            zeros += 1

        else:

            ones += 1

    return zeros == ones


# Method 3: Using Counter
def is_balanced_counter(text):

    validate_binary_string(text)

    frequency = Counter(text)

    return frequency["0"] == frequency["1"]


# Method 4: Using Balance Variable
# Recommended Interview Approach
def is_balanced_difference(text):

    if not isinstance(text, str):

        raise TypeError(
            "Input must be a string"
        )

    balance = 0

    for char in text:

        if char == "0":

            balance -= 1

        elif char == "1":

            balance += 1

        else:

            raise ValueError(
                "Binary string must contain only 0 and 1"
            )

    return balance == 0


# Method 5: Using Mathematical Approach
def is_balanced_mathematical(text):

    validate_binary_string(text)

    if len(text) % 2 != 0:

        return False

    return text.count("1") == len(text) // 2


# Method 6: Using Generator Expression
def is_balanced_generator(text):

    validate_binary_string(text)

    balance = sum(
        1 if char == "1" else -1
        for char in text
    )

    return balance == 0


# Method 7: Using Recursion
# Intended for small strings
def is_balanced_recursive(text):

    validate_binary_string(text)

    def calculate(index, balance):

        if index == len(text):

            return balance == 0

        if text[index] == "1":

            balance += 1

        else:

            balance -= 1

        return calculate(
            index + 1,
            balance
        )

    return calculate(0, 0)


# Method 8: Using Frequency Dictionary
def is_balanced_dictionary(text):

    validate_binary_string(text)

    frequency = {
        "0": 0,
        "1": 0
    }

    for char in text:

        frequency[char] += 1

    return frequency["0"] == frequency["1"]


# Additional Function:
# Check Whether String Is Valid Binary
def is_valid_binary(text):

    return (
        isinstance(text, str)
        and all(
            char in "01"
            for char in text
        )
    )


# Additional Function:
# Count Zeros
def count_zeros(text):

    validate_binary_string(text)

    return text.count("0")


# Additional Function:
# Count Ones
def count_ones(text):

    validate_binary_string(text)

    return text.count("1")


# Additional Function:
# Calculate Signed Balance
def calculate_balance(text):

    validate_binary_string(text)

    return text.count("1") - text.count("0")


# Additional Function:
# Minimum Insertions to Balance String
def minimum_insertions(text):

    return abs(calculate_balance(text))


# Additional Function:
# Minimum Deletions to Balance String
def minimum_deletions(text):

    return abs(calculate_balance(text))


# Additional Function:
# Minimum Bit Flips to Balance String
# Returns -1 for odd-length strings
def minimum_flips(text):

    validate_binary_string(text)

    if len(text) % 2 != 0:

        return -1

    return abs(calculate_balance(text)) // 2


# Additional Function:
# Balance String by Appending Missing Bits
def balance_by_appending(text):

    balance = calculate_balance(text)

    if balance > 0:

        return text + "0" * balance

    if balance < 0:

        return text + "1" * abs(balance)

    return text


# Additional Function:
# Find All Balanced Prefix Lengths
def balanced_prefix_lengths(text):

    validate_binary_string(text)

    balance = 0

    result = []

    for index, char in enumerate(text):

        if char == "1":

            balance += 1

        else:

            balance -= 1

        if balance == 0:

            result.append(index + 1)

    return result


# Additional Function:
# Split Into Maximum Balanced Substrings
# Requires the entire string to be balanced
def split_balanced_strings(text):

    validate_binary_string(text)

    if not is_balanced_difference(text):

        raise ValueError(
            "Entire string must be balanced"
        )

    result = []

    balance = 0

    start = 0

    for index, char in enumerate(text):

        balance += 1 if char == "1" else -1

        if balance == 0:

            result.append(
                text[start:index + 1]
            )

            start = index + 1

    return result


# Additional Function:
# Count Balanced Contiguous Substrings
# Different index ranges count separately
def count_balanced_substrings(text):

    validate_binary_string(text)

    frequency = {0: 1}

    balance = 0

    result = 0

    for char in text:

        balance += 1 if char == "1" else -1

        result += frequency.get(balance, 0)

        frequency[balance] = (
            frequency.get(balance, 0) + 1
        )

    return result


# Additional Function:
# Find Longest Balanced Contiguous Substring
# Returns earliest substring when lengths tie
def longest_balanced_substring(text):

    validate_binary_string(text)

    first_index = {0: -1}

    balance = 0

    best_start = 0

    best_length = 0

    for index, char in enumerate(text):

        balance += 1 if char == "1" else -1

        if balance in first_index:

            length = index - first_index[balance]

            if length > best_length:

                best_length = length

                best_start = first_index[balance] + 1

        else:

            first_index[balance] = index

    return text[
        best_start:best_start + best_length
    ]


# Additional Function:
# Display Binary String Details
def binary_string_details(text):

    validate_binary_string(text)

    zeros = text.count("0")

    ones = text.count("1")

    return {
        "binary_string": text,
        "length": len(text),
        "zeros": zeros,
        "ones": ones,
        "balance": ones - zeros,
        "is_balanced": zeros == ones,
        "minimum_insertions": abs(ones - zeros),
        "minimum_deletions": abs(ones - zeros),
        "minimum_flips": minimum_flips(text)
    }


# Additional Function:
# Record Algorithm Steps
def balanced_binary_steps(text):

    validate_binary_string(text)

    zeros = 0

    ones = 0

    steps = []

    for index, char in enumerate(text):

        if char == "0":

            zeros += 1

        else:

            ones += 1

        steps.append({
            "index": index,
            "character": char,
            "zeros": zeros,
            "ones": ones,
            "balance": ones - zeros,
            "prefix_balanced": zeros == ones
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    text = "010110"

    print("Binary String:", text)

    print("Count Approach:",
          is_balanced_count(text))

    print("Loop Approach:",
          is_balanced_loop(text))

    print("Counter Approach:",
          is_balanced_counter(text))

    print("Balance Variable:",
          is_balanced_difference(text))

    print("Mathematical Approach:",
          is_balanced_mathematical(text))

    print("Generator Approach:",
          is_balanced_generator(text))

    print("Recursive Approach:",
          is_balanced_recursive(text))

    print("Dictionary Approach:",
          is_balanced_dictionary(text))

    print("Number of Zeros:",
          count_zeros(text))

    print("Number of Ones:",
          count_ones(text))

    print("Signed Balance:",
          calculate_balance(text))

    print("Minimum Insertions:",
          minimum_insertions(text))

    print("Minimum Deletions:",
          minimum_deletions(text))

    print("Minimum Flips:",
          minimum_flips(text))

    print("Balanced Prefix Lengths:",
          balanced_prefix_lengths(text))

    print("Balanced Substring Split:",
          split_balanced_strings(text))

    print("Total Balanced Substrings:",
          count_balanced_substrings(text))

    print("Longest Balanced Substring:",
          longest_balanced_substring(text))

    print("Balance Unbalanced String:",
          balance_by_appending("1110"))

    print("Binary String Details:",
          binary_string_details(text))

    print("\nAlgorithm Steps:")

    for step in balanced_binary_steps(text):

        print(step)


    # Test Cases
    test_cases = [
        ("", True),
        ("0", False),
        ("1", False),
        ("01", True),
        ("10", True),
        ("00", False),
        ("11", False),
        ("0011", True),
        ("1100", True),
        ("0101", True),
        ("1010", True),
        ("010110", True),
        ("111000", True),
        ("000111", True),
        ("1110", False),
        ("0001", False),
        ("101", False),
        ("00000", False),
        ("11111", False),
        ("00110101", True),
        ("00001111", True),
        ("00001110", False)
    ]


    # Test All Eight Methods
    methods = (
        is_balanced_count,
        is_balanced_loop,
        is_balanced_counter,
        is_balanced_difference,
        is_balanced_mathematical,
        is_balanced_generator,
        is_balanced_recursive,
        is_balanced_dictionary
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected, (
                method.__name__,
                value,
                expected
            )


    # Invalid Binary String Tests
    invalid_strings = [
        "10201",
        "abc",
        "01 10",
        "0b101",
        "01\n",
        "12",
        "2"
    ]

    for method in methods:

        for value in invalid_strings:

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

        for value in (1010, None, [0, 1]):

            try:

                method(value)

            except TypeError:

                pass

            else:

                raise AssertionError(
                    "Expected TypeError"
                )


    # Binary Validation Tests
    assert is_valid_binary("0101") is True

    assert is_valid_binary("") is True

    assert is_valid_binary("012") is False

    assert is_valid_binary(1010) is False


    # Count Tests
    assert count_zeros(text) == 3

    assert count_ones(text) == 3

    assert count_zeros("111") == 0

    assert count_ones("000") == 0

    assert count_zeros("") == 0

    assert count_ones("") == 0


    # Balance Tests
    assert calculate_balance(text) == 0

    assert calculate_balance("1110") == 2

    assert calculate_balance("0001") == -2

    assert calculate_balance("") == 0


    # Minimum Insertion Tests
    assert minimum_insertions("1110") == 2

    assert minimum_insertions("0001") == 2

    assert minimum_insertions("0101") == 0

    assert minimum_insertions("111") == 3


    # Minimum Deletion Tests
    assert minimum_deletions("1110") == 2

    assert minimum_deletions("0001") == 2

    assert minimum_deletions("") == 0


    # Minimum Flip Tests
    assert minimum_flips("1110") == 1

    assert minimum_flips("0000") == 2

    assert minimum_flips("0101") == 0

    assert minimum_flips("111") == -1

    assert minimum_flips("") == 0


    # Balance by Appending Tests
    assert balance_by_appending("1110") == "111000"

    assert balance_by_appending("0001") == "000111"

    assert balance_by_appending("0101") == "0101"

    assert balance_by_appending("") == ""


    # Balanced Prefix Tests
    assert balanced_prefix_lengths(text) == [
        2, 4, 6
    ]

    assert balanced_prefix_lengths("0011") == [4]

    assert balanced_prefix_lengths("111") == []

    assert balanced_prefix_lengths("") == []


    # Balanced Split Tests
    assert split_balanced_strings(text) == [
        "01", "01", "10"
    ]

    assert split_balanced_strings("0011") == [
        "0011"
    ]

    assert split_balanced_strings("") == []

    try:

        split_balanced_strings("1110")

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Expected ValueError"
        )


    # Balanced Substring Count Tests
    assert count_balanced_substrings("01") == 1

    assert count_balanced_substrings("0101") == 4

    assert count_balanced_substrings("0011") == 2

    assert count_balanced_substrings(text) == 7

    assert count_balanced_substrings("111") == 0

    assert count_balanced_substrings("") == 0


    # Longest Balanced Substring Tests
    assert longest_balanced_substring(text) == text

    assert longest_balanced_substring("00110") == "0011"

    assert longest_balanced_substring("1110001") == "111000"

    assert longest_balanced_substring("111") == ""

    assert longest_balanced_substring("") == ""


    # Details Tests
    details = binary_string_details(text)

    assert details["zeros"] == 3

    assert details["ones"] == 3

    assert details["is_balanced"] is True

    assert details["minimum_flips"] == 0


    # Algorithm Steps Tests
    steps = balanced_binary_steps(text)

    assert len(steps) == 6

    assert steps[0]["balance"] == -1

    assert steps[1]["balance"] == 0

    assert steps[-1]["balance"] == 0

    assert steps[-1]["prefix_balanced"] is True

    assert balanced_binary_steps("") == []


    # Large Input Tests
    large_string = "01" * 50000

    assert is_balanced_difference(large_string)

    assert is_balanced_count(large_string)

    assert is_balanced_counter(large_string)

    assert not is_balanced_difference(
        large_string + "1"
    )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = "".join(
            rng.choice("01")
            for _ in range(
                rng.randint(0, 30)
            )
        )

        expected = (
            value.count("0") == value.count("1")
        )

        for method in methods:

            assert method(value) == expected

        balanced = balance_by_appending(value)

        assert is_balanced_difference(balanced)

        assert len(balanced) - len(value) == (
            minimum_insertions(value)
        )


    # Randomized Substring Verification
    for _ in range(100):

        value = "".join(
            rng.choice("01")
            for _ in range(
                rng.randint(0, 15)
            )
        )

        balanced_substrings = []

        for i in range(len(value)):

            for j in range(i + 1, len(value) + 1):

                substring = value[i:j]

                if is_balanced_count(substring):

                    balanced_substrings.append(
                        substring
                    )

        assert count_balanced_substrings(value) == (
            len(balanced_substrings)
        )

        expected_longest = max(
            balanced_substrings,
            key=len,
            default=""
        )

        assert longest_balanced_substring(value) == (
            expected_longest
        )


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Balance Variable Approach
#
# Step 1: Initialize balance = 0.
# Step 2: Traverse the binary string.
# Step 3: Subtract 1 whenever a zero is found.
# Step 4: Add 1 whenever a one is found.
# Step 5: Reject any nonbinary character.
# Step 6: Return True if the final balance is 0.
#
# A positive balance means more ones.
# A negative balance means more zeros.
# A zero balance means equal counts.


# Complexity Analysis:
#
# n = length of the binary string
#
# Method 1 - Count:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 2 - Loop:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 3 - Counter:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
# Only two possible keys.
#
# Method 4 - Balance Variable:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 5 - Mathematical:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 6 - Generator:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 7 - Recursion:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Method 8 - Dictionary:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Count Balanced Substrings:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Longest Balanced Substring:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Split Balanced Strings:
# Time Complexity: O(n)
# Extra Space: O(n), including output.
#
# Algorithm Tracing:
# Time Complexity: O(n)
# Extra Space: O(n), including recorded steps.


# Assumptions:
# Input must be a Python string.
# Only ASCII characters 0 and 1 are accepted.
# Empty strings are considered balanced.
# Invalid characters raise ValueError.
# Invalid input types raise TypeError.
# Equal total counts define balance.
# Prefixes do not need to be balanced.
# Odd-length strings cannot be balanced.
# Recursive methods are intended for small inputs.


# Recommended Interview Approach:
# Balance Variable
# Time Complexity: O(n)
# Auxiliary Space: O(1)
