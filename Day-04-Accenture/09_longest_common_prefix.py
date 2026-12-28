# Company: Accenture (Interview Practice)
# Day 04 - Question 09
# Question: Longest Common Prefix
# Difficulty: Medium

# Problem Statement:
# Find the longest common prefix among
# an array of strings.

import os


# Method 1: Horizontal Scanning
def longest_prefix_horizontal(words):
    if not words:
        return ""

    prefix = words[0]

    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix


# Method 2: Vertical Scanning
def longest_prefix_vertical(words):
    if not words:
        return ""

    for i, char in enumerate(words[0]):
        for word in words[1:]:
            if i >= len(word) or word[i] != char:
                return words[0][:i]

    return words[0]


# Method 3: Using Sorting
def longest_prefix_sorting(words):
    if not words:
        return ""

    sorted_words = sorted(words)

    first = sorted_words[0]
    last = sorted_words[-1]

    i = 0

    while (
        i < len(first)
        and i < len(last)
        and first[i] == last[i]
    ):
        i += 1

    return first[:i]


# Method 4: Using Zip Function
def longest_prefix_zip(words):
    if not words:
        return ""

    prefix = []

    for characters in zip(*words):
        if len(set(characters)) == 1:
            prefix.append(characters[0])
        else:
            break

    return "".join(prefix)


# Method 5: Using Binary Search
def longest_prefix_binary_search(words):
    if not words:
        return ""

    min_length = min(map(len, words))

    low = 0
    high = min_length

    while low < high:
        mid = (low + high + 1) // 2

        prefix = words[0][:mid]

        if all(
            word.startswith(prefix)
            for word in words
        ):
            low = mid
        else:
            high = mid - 1

    return words[0][:low]


# Method 6: Using Python Built-in Module
def longest_prefix_builtin(words):
    return os.path.commonprefix(words)


# Additional Function:
# Find Longest Common Suffix
def longest_common_suffix(words):
    reversed_words = [
        word[::-1]
        for word in words
    ]

    return longest_prefix_vertical(
        reversed_words
    )[::-1]


# Additional Function:
# Find Common Prefix Length
def common_prefix_length(words):
    return len(longest_prefix_vertical(words))


# Additional Function:
# Case-Insensitive Common Prefix
def longest_prefix_case_insensitive(words):
    lowercase_words = [
        word.lower()
        for word in words
    ]

    return longest_prefix_vertical(
        lowercase_words
    )


# Sample Inputs and Outputs
words = ["flower", "flow", "flight"]

print("Original Words:", words)

print("Horizontal Scanning:",
      longest_prefix_horizontal(words))

print("Vertical Scanning:",
      longest_prefix_vertical(words))

print("Using Sorting:",
      longest_prefix_sorting(words))

print("Using Zip:",
      longest_prefix_zip(words))

print("Using Binary Search:",
      longest_prefix_binary_search(words))

print("Using Built-in Module:",
      longest_prefix_builtin(words))

print("Common Prefix Length:",
      common_prefix_length(words))

print("Common Suffix:",
      longest_common_suffix(
          ["running", "walking", "talking"]
      ))

print("Case-Insensitive Prefix:",
      longest_prefix_case_insensitive(
          ["Python", "PYTHONIC", "pythonista"]
      ))


# Test Cases
for find_prefix in (
    longest_prefix_horizontal,
    longest_prefix_vertical,
    longest_prefix_sorting,
    longest_prefix_zip,
    longest_prefix_binary_search,
    longest_prefix_builtin
):
    assert find_prefix(
        ["flower", "flow", "flight"]
    ) == "fl"

    assert find_prefix(
        ["dog", "racecar", "car"]
    ) == ""

    assert find_prefix(
        ["interview", "internet", "internal"]
    ) == "inter"

    assert find_prefix(
        ["apple", "application", "app"]
    ) == "app"

    assert find_prefix(
        ["Python", "Pythonista", "Pythonic"]
    ) == "Python"

    assert find_prefix([]) == ""

    assert find_prefix(["hello"]) == "hello"

    assert find_prefix(
        ["", "hello"]
    ) == ""

    assert find_prefix(
        ["", "", ""]
    ) == ""

    assert find_prefix(
        ["same", "same", "same"]
    ) == "same"

    assert find_prefix(
        ["abc", "abcd", "abcde"]
    ) == "abc"

    assert find_prefix(
        ["Python", "python"]
    ) == ""

    assert find_prefix(
        ["12345", "12367", "12389"]
    ) == "123"

    # Verify original list is unchanged.
    original = ["flower", "flow", "flight"]

    find_prefix(original)

    assert original == [
        "flower", "flow", "flight"
    ]


# Additional Test Cases
assert longest_common_suffix(
    ["running", "walking", "talking"]
) == "ing"

assert longest_common_suffix(
    ["hello", "world"]
) == ""

assert longest_common_suffix([]) == ""

assert common_prefix_length(
    ["flower", "flow", "flight"]
) == 2

assert common_prefix_length([]) == 0

assert longest_prefix_case_insensitive(
    ["Python", "PYTHONIC", "pythonista"]
) == "python"

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a list of strings.
# Step 2: Handle an empty input list.
# Step 3: Select the first string as reference.
# Step 4: Compare characters at each position.
# Step 5: Stop when a character does not match.
# Step 6: Return the common prefix.


# Complexity Analysis:
# n = number of strings
# m = maximum string length
# p = minimum string length

# Method 1 - Horizontal Scanning:
# Worst-case Time: O(n*m + m^2)
# Auxiliary Space: O(n + m)
# Repeated Python string slicing adds overhead.

# Method 2 - Vertical Scanning:
# Time Complexity: O(n*(p+1))
# Auxiliary Space: O(n), due to words[1:]
# Output Space: O(p)

# Method 3 - Sorting:
# Time Complexity: O(n*m*log(n) + m)
# Auxiliary Space: O(n)

# Method 4 - Zip:
# Time Complexity: O(n*(p+1))
# Auxiliary Space: O(n + p)

# Method 5 - Binary Search:
# Time Complexity: O(n*p*log(p+1) + n)
# Auxiliary Space: O(p)

# Method 6 - Built-in Module:
# Time Complexity: O(n*m + m)
# Auxiliary Space: O(p), for the result

# Assumptions:
# Input contains strings only.
# Character comparison is case-sensitive.
# Empty input returns an empty string.
# Original list is not modified.

# Recommended Interview Approach:
# Vertical Scanning
