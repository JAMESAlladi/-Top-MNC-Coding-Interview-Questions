# Company: Accenture (Interview Practice)
# Day 04 - Question 10
# Question: Longest Substring Without Repeating Characters
# Difficulty: Medium

# Problem Statement:
# Find the length of the longest substring
# containing no repeating characters.


# Method 1: Brute Force
def longest_substring_brute_force(text):
    max_length = 0

    for i in range(len(text)):
        for j in range(i + 1, len(text) + 1):
            substring = text[i:j]

            if len(set(substring)) == len(substring):
                max_length = max(
                    max_length,
                    len(substring)
                )

    return max_length


# Method 2: Optimized Nested Loops
def longest_substring_nested(text):
    max_length = 0

    for i in range(len(text)):
        seen = set()

        for j in range(i, len(text)):
            if text[j] in seen:
                break

            seen.add(text[j])

            max_length = max(
                max_length,
                j - i + 1
            )

    return max_length


# Method 3: Sliding Window Using Set
def longest_substring_set(text):
    seen = set()

    left = 0
    max_length = 0

    for right in range(len(text)):

        while text[right] in seen:
            seen.remove(text[left])
            left += 1

        seen.add(text[right])

        max_length = max(
            max_length,
            right - left + 1
        )

    return max_length


# Method 4: Optimized Sliding Window Using Hash Map
def longest_substring_hashmap(text):
    last_seen = {}

    left = 0
    max_length = 0

    for right, char in enumerate(text):

        if char in last_seen:
            left = max(
                left,
                last_seen[char] + 1
            )

        last_seen[char] = right

        max_length = max(
            max_length,
            right - left + 1
        )

    return max_length


# Method 5: Sliding Window Using Frequency Dictionary
def longest_substring_frequency(text):
    frequency = {}

    left = 0
    max_length = 0

    for right, char in enumerate(text):

        frequency[char] = (
            frequency.get(char, 0) + 1
        )

        while frequency[char] > 1:
            left_char = text[left]

            frequency[left_char] -= 1

            if frequency[left_char] == 0:
                del frequency[left_char]

            left += 1

        max_length = max(
            max_length,
            right - left + 1
        )

    return max_length


# Additional Function:
# Return the Actual Longest Substring
def find_longest_substring(text):
    last_seen = {}

    left = 0
    best_start = 0
    max_length = 0

    for right, char in enumerate(text):

        if char in last_seen:
            left = max(
                left,
                last_seen[char] + 1
            )

        last_seen[char] = right

        current_length = right - left + 1

        if current_length > max_length:
            max_length = current_length
            best_start = left

    return text[
        best_start:best_start + max_length
    ]


# Additional Function:
# Return Substring Details
def substring_details(text):
    substring = find_longest_substring(text)

    return {
        "original_string": text,
        "longest_substring": substring,
        "length": len(substring)
    }


# Additional Function:
# Check Whether All Characters Are Unique
def has_unique_characters(text):
    return len(set(text)) == len(text)


# Sample Inputs and Outputs
text = "abcabcbb"

print("Original String:", text)

print("Using Brute Force:",
      longest_substring_brute_force(text))

print("Using Nested Loops:",
      longest_substring_nested(text))

print("Using Sliding Window Set:",
      longest_substring_set(text))

print("Using Optimized Hash Map:",
      longest_substring_hashmap(text))

print("Using Frequency Dictionary:",
      longest_substring_frequency(text))

print("Longest Substring:",
      find_longest_substring(text))

print("Substring Details:",
      substring_details(text))

print("Has Unique Characters:",
      has_unique_characters(text))


# Test Cases
for find_length in (
    longest_substring_brute_force,
    longest_substring_nested,
    longest_substring_set,
    longest_substring_hashmap,
    longest_substring_frequency
):
    assert find_length("abcabcbb") == 3
    assert find_length("bbbbb") == 1
    assert find_length("pwwkew") == 3
    assert find_length("") == 0
    assert find_length("a") == 1
    assert find_length("abcdef") == 6
    assert find_length("abba") == 2
    assert find_length("dvdf") == 3
    assert find_length("tmmzuxt") == 5
    assert find_length("aab") == 2
    assert find_length("123123") == 3
    assert find_length("aA") == 2
    assert find_length(" ") == 1
    assert find_length("     ") == 1
    assert find_length("a b c") == 3
    assert find_length("!@#$%") == 5
    assert find_length("éàé") == 2


# Actual Substring Tests
assert find_longest_substring(
    "abcabcbb"
) == "abc"

assert find_longest_substring(
    "pwwkew"
) == "wke"

assert find_longest_substring(
    "bbbbb"
) == "b"

assert find_longest_substring("") == ""

assert find_longest_substring(
    "abcdef"
) == "abcdef"

assert find_longest_substring(
    "abba"
) == "ab"


# Unique Character Tests
assert has_unique_characters("abc") is True
assert has_unique_characters("aabc") is False
assert has_unique_characters("") is True


# Substring Details Test
assert substring_details("abcabcbb") == {
    "original_string": "abcabcbb",
    "longest_substring": "abc",
    "length": 3
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize the left pointer to zero.
# Step 2: Move the right pointer through the string.
# Step 3: Track the last index of each character.
# Step 4: If a duplicate appears inside the window,
#         move the left pointer past its last index.
# Step 5: Calculate the current window length.
# Step 6: Update the maximum substring length.
# Step 7: Return the maximum length.


# Complexity Analysis:
# n = length of the input string
# k = number of distinct characters

# Method 1 - Brute Force:
# Average Time Complexity: O(n^3)
# Auxiliary Space: O(n)

# Method 2 - Nested Loops:
# Average Time Complexity: O(n^2)
# Auxiliary Space: O(k)

# Method 3 - Sliding Window Set:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 4 - Optimized Hash Map:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 5 - Frequency Dictionary:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Assumptions:
# Input must be a string.
# Character comparison is case-sensitive.
# Spaces and special characters are included.
# Empty strings return zero.
# If multiple longest substrings exist,
# the first one is returned by find_longest_substring.

# Recommended Interview Approach:
# Optimized Sliding Window Using Hash Map
