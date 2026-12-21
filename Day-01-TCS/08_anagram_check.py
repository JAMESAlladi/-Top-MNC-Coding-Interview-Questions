# Company: TCS (Interview Practice)
# Question 08: Anagram Check
# Difficulty: Easy

# Problem Statement:
# Write a Python program to check whether
# two strings are anagrams.

# Example:
# Input: "listen", "silent"
# Output: True

from collections import Counter


# Method 1: Using Sorting
def is_anagram_sorting(str1, str2):
    str1 = str1.lower().replace(" ", "")
    str2 = str2.lower().replace(" ", "")

    return sorted(str1) == sorted(str2)


# Method 2: Using Counter
def is_anagram_counter(str1, str2):
    str1 = str1.lower().replace(" ", "")
    str2 = str2.lower().replace(" ", "")

    return Counter(str1) == Counter(str2)


# Method 3: Using Dictionary
def is_anagram_dictionary(str1, str2):
    str1 = str1.lower().replace(" ", "")
    str2 = str2.lower().replace(" ", "")

    if len(str1) != len(str2):
        return False

    frequency = {}

    for char in str1:
        frequency[char] = frequency.get(char, 0) + 1

    for char in str2:
        if frequency.get(char, 0) == 0:
            return False

        frequency[char] -= 1

    return True


# Sample Inputs and Outputs
print("Using Sorting:",
      is_anagram_sorting("listen", "silent"))

print("Using Counter:",
      is_anagram_counter("earth", "heart"))

print("Using Dictionary:",
      is_anagram_dictionary("hello", "world"))


# Test Cases
for check in (
    is_anagram_sorting,
    is_anagram_counter,
    is_anagram_dictionary
):
    assert check("listen", "silent") is True
    assert check("earth", "heart") is True
    assert check("hello", "world") is False
    assert check("Dormitory", "Dirty room") is True
    assert check("abc", "abcd") is False
    assert check("aab", "abb") is False
    assert check("aabb", "bbaa") is True
    assert check("", "") is True
    assert check("Python", "python") is True

print("All test cases passed!")


# Explanation:
# Method 1 sorts both strings and compares them.
# Method 2 counts character frequencies using Counter.
# Method 3 manually tracks character frequencies
# using a Python dictionary.

# Assumption:
# Letter case and ordinary spaces are ignored.
# Other characters are preserved.

# Method 1 - Sorting:
# Time Complexity: O(n log n)
# Space Complexity: O(n)

# Method 2 - Counter:
# Average Time Complexity: O(n)
# Space Complexity: O(n)

# Method 3 - Dictionary:
# Average Time Complexity: O(n)
# Space Complexity: O(n)

# n represents the combined input length.
# Space includes normalized string copies.

# Recommended Interview Approach:
# Character Frequency Dictionary
