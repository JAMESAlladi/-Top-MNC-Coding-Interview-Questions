# Company: Infosys (Interview Practice)
# Question 10: First Non-Repeating Character
# Difficulty: Medium

# Problem Statement:
# Find the first character in a string
# that appears exactly once.

# Example:
# Input: "swiss"
# Output: "w"

from collections import Counter


# Method 1: Using String Count
def first_unique_brute_force(text):
    for char in text:
        if text.count(char) == 1:
            return char

    return None


# Method 2: Using Dictionary
def first_unique_dictionary(text):
    frequency = {}

    # Count character frequencies
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    # Find the first unique character
    for char in text:
        if frequency[char] == 1:
            return char

    return None


# Method 3: Using Counter
def first_unique_counter(text):
    frequency = Counter(text)

    for char in text:
        if frequency[char] == 1:
            return char

    return None


# Sample Inputs and Outputs
text = "swiss"

print("Original String:", text)

print("Using String Count:",
      first_unique_brute_force(text))

print("Using Dictionary:",
      first_unique_dictionary(text))

print("Using Counter:",
      first_unique_counter(text))


# Test Cases
for find_unique in (
    first_unique_brute_force,
    first_unique_dictionary,
    first_unique_counter
):
    assert find_unique("swiss") == "w"
    assert find_unique("leetcode") == "l"
    assert find_unique("loveleetcode") == "v"
    assert find_unique("aabbcc") is None
    assert find_unique("") is None
    assert find_unique("a") == "a"
    assert find_unique("aabbc") == "c"
    assert find_unique("aAb") == "a"
    assert find_unique("1122334") == "4"
    assert find_unique("aabbccdd") is None

print("All test cases passed!")


# Explanation:
# Method 1 checks the occurrence count
# of every character individually.

# Method 2 creates a frequency dictionary
# and finds the first character with count 1.

# Method 3 uses collections.Counter
# to calculate character frequencies.

# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Space Complexity: O(1)

# Method 2 - Dictionary:
# Average Time Complexity: O(n)
# Space Complexity: O(k)

# Method 3 - Counter:
# Average Time Complexity: O(n)
# Space Complexity: O(k)

# n = length of the string
# k = number of distinct characters

# Assumptions:
# Character matching is case-sensitive.
# Spaces, numbers and special characters
# are also counted.
# Return None if no unique character exists.

# Recommended Interview Approach:
# Dictionary or Hash Map
