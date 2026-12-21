# Company: Infosys (Interview Practice)
# Question 01: Count Character Frequency
# Difficulty: Easy

# Problem Statement:
# Write a Python program to count the
# frequency of each character in a string.

# Example:
# Input: "banana"
# Output: {'b': 1, 'a': 3, 'n': 2}

from collections import Counter


# Method 1: Using Dictionary
def character_frequency_dictionary(text):
    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    return frequency


# Method 2: Using Counter
def character_frequency_counter(text):
    return dict(Counter(text))


# Method 3: Using Count Function
def character_frequency_count(text):
    frequency = {}

    for char in text:
        if char not in frequency:
            frequency[char] = text.count(char)

    return frequency


# Sample Inputs and Outputs
text = "banana"

print("Original String:", text)

print("Using Dictionary:",
      character_frequency_dictionary(text))

print("Using Counter:",
      character_frequency_counter(text))

print("Using Count:",
      character_frequency_count(text))


# Test Cases
for frequency in (
    character_frequency_dictionary,
    character_frequency_counter,
    character_frequency_count
):
    assert frequency("banana") == {
        "b": 1, "a": 3, "n": 2
    }

    assert frequency("hello") == {
        "h": 1, "e": 1, "l": 2, "o": 1
    }

    assert frequency("aaa") == {"a": 3}
    assert frequency("") == {}
    assert frequency("a") == {"a": 1}
    assert frequency("1231") == {
        "1": 2, "2": 1, "3": 1
    }

    assert frequency("Aa") == {"A": 1, "a": 1}
    assert frequency("a a") == {"a": 2, " ": 1}

print("All test cases passed!")


# Explanation:
# Method 1 uses a dictionary to store each
# character and its occurrence count.

# Method 2 uses Python's built-in Counter
# from the collections module.

# Method 3 uses the string count() method
# to calculate character frequencies.

# Method 1 - Dictionary:
# Average Time Complexity: O(n)
# Space Complexity: O(k)

# Method 2 - Counter:
# Average Time Complexity: O(n)
# Space Complexity: O(k)

# Method 3 - Count:
# Time Complexity: O(n * k)
# Space Complexity: O(k)

# n = total number of characters
# k = number of unique characters

# Assumption:
# Characters are case-sensitive.
# Spaces and special characters are included.

# Recommended Interview Approach:
# Dictionary-based frequency counting
