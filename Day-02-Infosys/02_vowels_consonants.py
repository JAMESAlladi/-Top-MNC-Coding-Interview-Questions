# Company: Infosys (Interview Practice)
# Question 02: Count Vowels and Consonants
# Difficulty: Easy

# Problem Statement:
# Count the vowels and consonants in a string.

# Example:
# Input: "Hello World"
# Output: Vowels = 3, Consonants = 7

import string


# Method 1: Using a For Loop
def count_vowels_consonants(text):
    vowels = 0
    consonants = 0

    for char in text.lower():
        if char in string.ascii_lowercase:
            if char in "aeiou":
                vowels += 1
            else:
                consonants += 1

    return vowels, consonants


# Method 2: Using Generator Expressions
def count_using_generator(text):
    text = text.lower()

    vowels = sum(
        1 for char in text
        if char in "aeiou"
    )

    consonants = sum(
        1 for char in text
        if char in string.ascii_lowercase
        and char not in "aeiou"
    )

    return vowels, consonants


# Sample Inputs and Outputs
text = "Hello World"

vowels, consonants = count_vowels_consonants(text)

print("Original String:", text)
print("Vowels:", vowels)
print("Consonants:", consonants)

print("Using Generator:", count_using_generator(text))


# Test Cases
for count in (
    count_vowels_consonants,
    count_using_generator
):
    assert count("Hello World") == (3, 7)
    assert count("Python") == (1, 5)
    assert count("AEIOU") == (5, 0)
    assert count("bcdfg") == (0, 5)
    assert count("") == (0, 0)
    assert count("12345") == (0, 0)
    assert count("Hello123!") == (2, 3)
    assert count("a e i o u") == (5, 0)
    assert count("Artificial Intelligence") == (10, 12)

print("All test cases passed!")


# Explanation:
# Step 1: Convert the string to lowercase.
# Step 2: Traverse each character.
# Step 3: Check whether it is an English letter.
# Step 4: Count vowels and consonants separately.
# Step 5: Return both counts.

# Method 1 - For Loop:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 2 - Generator Expressions:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Space complexity includes the lowercase string.
# Both methods use O(1) additional counting space.

# Assumption:
# Only English alphabet characters are counted.
# Numbers, spaces and punctuation are ignored.
# The letter y is treated as a consonant.

# Recommended Interview Approach:
# Single-pass For Loop
