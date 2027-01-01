
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 05
# Question: Check Valid Palindrome
# Difficulty: Easy

import re
import random
import string
from collections import deque


# Helper Function:
# Check ASCII Alphanumeric Character
def is_alphanumeric(character):

    return (
        character.isascii()
        and character.isalnum()
    )


# Helper Function:
# Normalize String
def normalize_string(text):

    return "".join(
        character.lower()
        for character in text
        if is_alphanumeric(character)
    )


# Method 1: Using String Slicing
def is_palindrome_slicing(text):

    cleaned = normalize_string(text)

    return cleaned == cleaned[::-1]


# Method 2: Using Two Pointers
# Recommended Interview Approach
def is_palindrome_two_pointers(text):

    left = 0
    right = len(text) - 1

    while left < right:

        while (
            left < right
            and not is_alphanumeric(text[left])
        ):

            left += 1

        while (
            left < right
            and not is_alphanumeric(text[right])
        ):

            right -= 1

        if text[left].lower() != text[right].lower():

            return False

        left += 1
        right -= 1

    return True


# Method 3: Using Regular Expressions
def is_palindrome_regex(text):

    cleaned = re.sub(
        r"[^a-zA-Z0-9]",
        "",
        text
    ).lower()

    return cleaned == cleaned[::-1]


# Method 4: Using Recursion
def is_palindrome_recursive(text):

    cleaned = normalize_string(text)

    def check(left, right):

        if left >= right:

            return True

        if cleaned[left] != cleaned[right]:

            return False

        return check(left + 1, right - 1)

    return check(0, len(cleaned) - 1)


# Method 5: Using Stack
def is_palindrome_stack(text):

    cleaned = normalize_string(text)

    stack = list(cleaned)

    for character in cleaned:

        if character != stack.pop():

            return False

    return True


# Method 6: Using Deque
def is_palindrome_deque(text):

    characters = deque(normalize_string(text))

    while len(characters) > 1:

        if characters.popleft() != characters.pop():

            return False

    return True


# Method 7: Using reversed()
def is_palindrome_reversed(text):

    cleaned = normalize_string(text)

    return cleaned == "".join(reversed(cleaned))


# Additional Function:
# Check Strict Palindrome
# Includes spaces, punctuation and case
def is_strict_palindrome(text):

    return text == text[::-1]


# Additional Function:
# Check Palindrome After At Most One Deletion
def valid_palindrome_one_deletion(text):

    cleaned = normalize_string(text)

    def check_range(left, right):

        while left < right:

            if cleaned[left] != cleaned[right]:

                return False

            left += 1
            right -= 1

        return True

    left = 0
    right = len(cleaned) - 1

    while left < right:

        if cleaned[left] != cleaned[right]:

            return (
                check_range(left + 1, right)
                or check_range(left, right - 1)
            )

        left += 1
        right -= 1

    return True


# Additional Function:
# Check Numeric Palindrome
def is_numeric_palindrome(number):

    if number < 0:

        return False

    text = str(number)

    return text == text[::-1]


# Additional Function:
# Find Palindromes in a List
def find_palindromes(words):

    return [
        word
        for word in words
        if is_palindrome_two_pointers(word)
    ]


# Additional Function:
# Count Palindromes
def count_palindromes(words):

    return sum(
        1
        for word in words
        if is_palindrome_two_pointers(word)
    )


# Additional Function:
# Find Longest Palindrome in a List
# Returns first match when lengths are equal
def longest_palindrome_word(words):

    return max(
        (
            word
            for word in words
            if is_palindrome_two_pointers(word)
        ),
        key=lambda word: len(normalize_string(word)),
        default=None
    )


# Additional Function:
# Display Palindrome Details
def palindrome_details(text):

    cleaned = normalize_string(text)

    reversed_text = cleaned[::-1]

    return {
        "original_string": text,
        "normalized_string": cleaned,
        "reversed_string": reversed_text,
        "original_length": len(text),
        "normalized_length": len(cleaned),
        "removed_characters": (
            len(text) - len(cleaned)
        ),
        "is_palindrome": cleaned == reversed_text,
        "valid_after_one_deletion": (
            valid_palindrome_one_deletion(text)
        )
    }


# Additional Function:
# Record Two Pointer Algorithm Steps
def palindrome_steps(text):

    cleaned = normalize_string(text)

    left = 0
    right = len(cleaned) - 1

    steps = []

    while left < right:

        matched = cleaned[left] == cleaned[right]

        steps.append({
            "left_index": left,
            "right_index": right,
            "left_character": cleaned[left],
            "right_character": cleaned[right],
            "matched": matched
        })

        if not matched:

            break

        left += 1
        right -= 1

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    text = "A man, a plan, a canal: Panama"

    print("Original String:", text)

    print("Normalized String:",
          normalize_string(text))

    print("Using String Slicing:",
          is_palindrome_slicing(text))

    print("Using Two Pointers:",
          is_palindrome_two_pointers(text))

    print("Using Regular Expressions:",
          is_palindrome_regex(text))

    print("Using Recursion:",
          is_palindrome_recursive(text))

    print("Using Stack:",
          is_palindrome_stack(text))

    print("Using Deque:",
          is_palindrome_deque(text))

    print("Using reversed():",
          is_palindrome_reversed(text))

    print("Strict Palindrome:",
          is_strict_palindrome(text))

    print("Valid After One Deletion (abca):",
          valid_palindrome_one_deletion("abca"))

    print("Numeric Palindrome (12321):",
          is_numeric_palindrome(12321))

    words = [
        "madam",
        "python",
        "racecar",
        "level",
        "hello",
        "radar"
    ]

    print("Palindrome Words:",
          find_palindromes(words))

    print("Total Palindrome Words:",
          count_palindromes(words))

    print("Longest Palindrome Word:",
          longest_palindrome_word(words))

    print("Palindrome Details:",
          palindrome_details(text))

    print("\nAlgorithm Steps for Racecar:")

    for step in palindrome_steps("Racecar"):

        print(step)


    # Test Cases
    test_cases = [
        ("madam", True),
        ("Madam", True),
        ("racecar", True),
        ("level", True),
        ("radar", True),
        ("refer", True),
        ("noon", True),
        ("Python", False),
        ("hello", False),
        ("race a car", False),
        ("A man, a plan, a canal: Panama", True),
        ("No lemon, no melon", True),
        ("Was it a car or a cat I saw?", True),
        ("Never odd or even", True),
        ("12321", True),
        ("12345", False),
        ("0P", False),
        ("", True),
        (" ", True),
        ("!!!", True),
        ("a", True),
        ("A", True),
        ("ab", False),
        ("aa", True),
        ("a1b1a", True),
        ("a-b-a", True),
        ("a.b,c", False),
        (".,", True),
        ("a!", True),
        ("éa", True)
    ]


    # Test All Seven Methods
    methods = (
        is_palindrome_slicing,
        is_palindrome_two_pointers,
        is_palindrome_regex,
        is_palindrome_recursive,
        is_palindrome_stack,
        is_palindrome_deque,
        is_palindrome_reversed
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected, (
                method.__name__,
                value,
                expected
            )


    # Normalization Tests
    assert normalize_string("Madam") == "madam"

    assert normalize_string("A-B-C!") == "abc"

    assert normalize_string("123-321") == "123321"

    assert normalize_string("!!!") == ""

    assert normalize_string("éa") == "a"


    # Strict Palindrome Tests
    assert is_strict_palindrome("madam") is True

    assert is_strict_palindrome("Madam") is False

    assert is_strict_palindrome("") is True


    # One Deletion Tests
    assert valid_palindrome_one_deletion("abca") is True

    assert valid_palindrome_one_deletion("abc") is False

    assert valid_palindrome_one_deletion("racecar") is True

    assert valid_palindrome_one_deletion("deeee") is True

    assert valid_palindrome_one_deletion("") is True

    assert valid_palindrome_one_deletion("ab") is True


    # Numeric Palindrome Tests
    assert is_numeric_palindrome(12321) is True

    assert is_numeric_palindrome(1221) is True

    assert is_numeric_palindrome(12345) is False

    assert is_numeric_palindrome(-121) is False

    assert is_numeric_palindrome(10) is False

    assert is_numeric_palindrome(0) is True


    # Palindrome List Tests
    assert find_palindromes(words) == [
        "madam",
        "racecar",
        "level",
        "radar"
    ]

    assert find_palindromes([]) == []

    assert count_palindromes(words) == 4

    assert count_palindromes([]) == 0


    # Longest Palindrome Tests
    assert longest_palindrome_word(words) == "racecar"

    assert longest_palindrome_word(
        ["hello", "python"]
    ) is None

    assert longest_palindrome_word([]) is None

    assert longest_palindrome_word(
        ["level", "radar"]
    ) == "level"


    # Details Tests
    details = palindrome_details("Racecar")

    assert details["normalized_string"] == "racecar"

    assert details["reversed_string"] == "racecar"

    assert details["is_palindrome"] is True

    assert details["normalized_length"] == 7

    assert details["valid_after_one_deletion"] is True


    # Algorithm Steps Tests
    steps = palindrome_steps("Racecar")

    assert len(steps) == 3

    assert all(step["matched"] for step in steps)

    assert palindrome_steps("abc")[0]["matched"] is False

    assert palindrome_steps("") == []


    # Large String Tests
    large_palindrome = "a" * 10000

    assert is_palindrome_two_pointers(
        large_palindrome
    ) is True

    assert is_palindrome_slicing(
        large_palindrome
    ) is True

    assert is_palindrome_two_pointers(
        large_palindrome + "b"
    ) is False


    # Randomized Test Cases
    rng = random.Random(42)

    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
        + " "
    )

    for _ in range(100):

        value = "".join(
            rng.choice(characters)
            for _ in range(rng.randint(0, 50))
        )

        cleaned = normalize_string(value)

        expected = cleaned == cleaned[::-1]

        for method in methods:

            assert method(value) == expected


    # Randomized Positive Palindrome Tests
    for _ in range(100):

        half = "".join(
            rng.choice(string.ascii_lowercase)
            for _ in range(rng.randint(1, 20))
        )

        palindrome = half + half[::-1]

        for method in methods:

            assert method(palindrome) is True


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Two Pointer Approach
#
# Step 1: Initialize left at the beginning.
# Step 2: Initialize right at the end.
# Step 3: Skip non-alphanumeric characters.
# Step 4: Compare lowercase characters.
# Step 5: Return False if characters differ.
# Step 6: Move both pointers inward.
# Step 7: Repeat until the pointers meet.
# Step 8: Return True.


# Complexity Analysis:
# n = length of the original string

# Method 1 - String Slicing:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 2 - Two Pointers:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 3 - Regular Expressions:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 4 - Recursion:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - Stack:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 6 - Deque:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 7 - reversed():
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Valid Palindrome After One Deletion:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
# Includes normalized string storage.


# Assumptions:
# Input is a Python string.
# Only ASCII letters and digits are retained.
# Uppercase and lowercase letters are equivalent.
# Spaces and punctuation are ignored.
# Empty normalized strings are valid palindromes.
# Recursive solutions are limited by Python's
# recursion depth.
# Negative integers are not numeric palindromes.

# Recommended Interview Approach:
# Two Pointers - O(n) Time and O(1) Space
