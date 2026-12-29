# Company: Cognizant (Interview Practice)
# Day 05 - Question 04
# Question: Check Pangram
# Difficulty: Easy

# Problem Statement:
# Check whether a sentence contains all
# 26 letters of the English alphabet.

import string


# Method 1: Using Set
def is_pangram_set(text):
    alphabet = set(string.ascii_lowercase)

    return alphabet.issubset(set(text.lower()))


# Method 2: Using For Loop
def is_pangram_loop(text):
    text = text.lower()

    for letter in string.ascii_lowercase:
        if letter not in text:
            return False

    return True


# Method 3: Using All Function
def is_pangram_all(text):
    text = text.lower()

    return all(
        letter in text
        for letter in string.ascii_lowercase
    )


# Method 4: Using Dictionary
def is_pangram_dictionary(text):
    frequency = {}

    for char in text.lower():
        if "a" <= char <= "z":
            frequency[char] = (
                frequency.get(char, 0) + 1
            )

    return len(frequency) == 26


# Method 5: Using Boolean Array
def is_pangram_boolean(text):
    visited = [False] * 26

    for char in text.lower():
        if "a" <= char <= "z":
            index = ord(char) - ord("a")
            visited[index] = True

    return all(visited)


# Method 6: Using Bit Manipulation
def is_pangram_bitmask(text):
    mask = 0

    for char in text.lower():
        if "a" <= char <= "z":
            index = ord(char) - ord("a")

            mask |= 1 << index

    return mask == (1 << 26) - 1


# Method 7: Optimized Set With Early Return
def is_pangram_optimized(text):
    seen = set()

    for char in text.lower():
        if "a" <= char <= "z":
            seen.add(char)

            if len(seen) == 26:
                return True

    return False


# Additional Function:
# Find Missing Alphabet Letters
def missing_letters(text):
    alphabet = set(string.ascii_lowercase)

    return sorted(
        alphabet - set(text.lower())
    )


# Additional Function:
# Count Unique English Letters
def count_unique_letters(text):
    return len({
        char
        for char in text.lower()
        if "a" <= char <= "z"
    })


# Additional Function:
# Calculate Letter Frequency
def letter_frequency(text):
    frequency = {}

    for char in text.lower():
        if "a" <= char <= "z":
            frequency[char] = (
                frequency.get(char, 0) + 1
            )

    return dict(sorted(frequency.items()))


# Additional Function:
# Check Perfect Pangram
# Every English letter must appear exactly once.
def is_perfect_pangram(text):
    letters = [
        char
        for char in text.lower()
        if "a" <= char <= "z"
    ]

    return (
        len(letters) == 26
        and len(set(letters)) == 26
    )


# Additional Function:
# Display Pangram Details
def pangram_details(text):
    unique_count = count_unique_letters(text)

    return {
        "original_text": text,
        "is_pangram": unique_count == 26,
        "unique_letters": unique_count,
        "missing_letters": missing_letters(text),
        "coverage_percentage": round(
            unique_count / 26 * 100, 2
        )
    }


# Sample Inputs and Outputs
text = "The quick brown fox jumps over the lazy dog"

print("Original Text:", text)

print("Using Set:",
      is_pangram_set(text))

print("Using For Loop:",
      is_pangram_loop(text))

print("Using All Function:",
      is_pangram_all(text))

print("Using Dictionary:",
      is_pangram_dictionary(text))

print("Using Boolean Array:",
      is_pangram_boolean(text))

print("Using Bit Manipulation:",
      is_pangram_bitmask(text))

print("Using Optimized Set:",
      is_pangram_optimized(text))

print("Unique Letters:",
      count_unique_letters(text))

print("Missing Letters:",
      missing_letters(text))

print("Perfect Pangram:",
      is_perfect_pangram(text))

print("Letter Frequency:",
      letter_frequency("Hello World"))

print("Pangram Details:",
      pangram_details(text))


# Test Cases
for check_pangram in (
    is_pangram_set,
    is_pangram_loop,
    is_pangram_all,
    is_pangram_dictionary,
    is_pangram_boolean,
    is_pangram_bitmask,
    is_pangram_optimized
):
    assert check_pangram(
        "The quick brown fox jumps over the lazy dog"
    ) is True

    assert check_pangram(
        "Pack my box with five dozen liquor jugs"
    ) is True

    assert check_pangram(
        "Sphinx of black quartz, judge my vow"
    ) is True

    assert check_pangram(
        "abcdefghijklmnopqrstuvwxyz"
    ) is True

    assert check_pangram(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ) is True

    assert check_pangram(
        "abcdefghijklmnopqrstuvwxyz123!@#"
    ) is True

    assert check_pangram(
        "abcdefghijklmnopqrstuvwxy"
    ) is False

    assert check_pangram(
        "Hello World"
    ) is False

    assert check_pangram("") is False

    assert check_pangram("123456789") is False

    assert check_pangram("!@#$%^&*") is False

    assert check_pangram("aaaaaaa") is False

    assert check_pangram("     ") is False

    assert check_pangram("éàèç") is False


# Missing Letters Tests
assert missing_letters(
    "abcdefghijklmnopqrstuvwxy"
) == ["z"]

assert missing_letters(
    "abcdefghijklmnopqrstuvwxyz"
) == []

assert missing_letters("") == list(
    string.ascii_lowercase
)


# Unique Letter Tests
assert count_unique_letters("Hello") == 4
assert count_unique_letters("abcabc") == 3
assert count_unique_letters("") == 0
assert count_unique_letters("123") == 0


# Perfect Pangram Tests
assert is_perfect_pangram(
    "abcdefghijklmnopqrstuvwxyz"
) is True

assert is_perfect_pangram(
    "The quick brown fox jumps over the lazy dog"
) is False


# Frequency Tests
assert letter_frequency("Hello") == {
    "e": 1,
    "h": 1,
    "l": 2,
    "o": 1
}


# Details Test
assert pangram_details("abc") == {
    "original_text": "abc",
    "is_pangram": False,
    "unique_letters": 3,
    "missing_letters": list(
        "defghijklmnopqrstuvwxyz"
    ),
    "coverage_percentage": 11.54
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a string as input.
# Step 2: Convert the string to lowercase.
# Step 3: Ignore non-English-alphabet characters.
# Step 4: Store unique English letters.
# Step 5: Count the unique letters.
# Step 6: Return True if the count is 26.
# Step 7: Otherwise, return False.


# Complexity Analysis:
# n = length of the input string

# Method 1 - Set:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 2 - For Loop:
# Time Complexity: O(26*n) = O(n)
# Auxiliary Space: O(n)

# Method 3 - All Function:
# Time Complexity: O(26*n) = O(n)
# Auxiliary Space: O(n)

# Method 4 - Dictionary:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - Boolean Array:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 6 - Bit Manipulation:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 7 - Optimized Set:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)

# Note:
# text.lower() creates a temporary string.
# Dictionary, boolean array, bitmask and
# filtered set storage are constant-sized
# because the English alphabet has 26 letters.

# Assumptions:
# Input must be a string.
# English alphabet contains 26 letters.
# Character comparison is case-insensitive.
# Numbers and punctuation are ignored.
# Empty strings are not pangrams.

# Recommended Interview Approach:
# Filtered Set or Bit Manipulation
