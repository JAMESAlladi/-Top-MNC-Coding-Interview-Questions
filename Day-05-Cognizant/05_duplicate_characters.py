# Company: Cognizant (Interview Practice)
# Day 05 - Question 05
# Question: Find Duplicate Characters in a String
# Difficulty: Easy

# Problem Statement:
# Find all characters appearing more than once
# in a given string with their frequencies.

from collections import Counter


# Method 1: Using Dictionary
def find_duplicates_dictionary(text):
    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    return {
        char: count
        for char, count in frequency.items()
        if count > 1
    }


# Method 2: Using Counter
def find_duplicates_counter(text):
    frequency = Counter(text)

    return {
        char: count
        for char, count in frequency.items()
        if count > 1
    }


# Method 3: Using Nested Loops
def find_duplicates_brute_force(text):
    duplicates = {}

    for char in text:
        count = 0

        for current in text:
            if char == current:
                count += 1

        if count > 1:
            duplicates[char] = count

    return duplicates


# Method 4: Using Count Function
def find_duplicates_count(text):
    duplicates = {}

    for char in dict.fromkeys(text):
        count = text.count(char)

        if count > 1:
            duplicates[char] = count

    return duplicates


# Method 5: Using Sets
def find_duplicates_set(text):
    seen = set()
    duplicates = {}

    for char in text:
        if char in seen:
            duplicates[char] = (
                duplicates.get(char, 1) + 1
            )
        else:
            seen.add(char)

    return duplicates


# Method 6: Using Sorting
def find_duplicates_sorting(text):
    characters = sorted(text)
    duplicates = {}

    i = 0

    while i < len(characters):
        j = i + 1

        while (
            j < len(characters)
            and characters[j] == characters[i]
        ):
            j += 1

        count = j - i

        if count > 1:
            duplicates[characters[i]] = count

        i = j

    return duplicates


# Additional Function:
# Find Duplicate Characters Without Case Sensitivity
def find_duplicates_ignore_case(text):
    return find_duplicates_counter(text.lower())


# Additional Function:
# Find Duplicates While Ignoring Whitespace
def find_duplicates_ignore_spaces(text):
    cleaned_text = "".join(
        char
        for char in text
        if not char.isspace()
    )

    return find_duplicates_counter(cleaned_text)


# Additional Function:
# Remove Duplicate Characters
def remove_duplicate_characters(text):
    return "".join(dict.fromkeys(text))


# Additional Function:
# Find the First Repeated Character
def first_repeated_character(text):
    seen = set()

    for char in text:
        if char in seen:
            return char

        seen.add(char)

    return None


# Additional Function:
# Find the Most Frequent Character
def most_frequent_character(text):
    if not text:
        return None

    return Counter(text).most_common(1)[0]


# Additional Function:
# Count Distinct Duplicate Characters
def count_duplicate_characters(text):
    return len(find_duplicates_counter(text))


# Additional Function:
# Display Character Analysis
def character_analysis(text):
    frequency = Counter(text)

    duplicates = {
        char: count
        for char, count in frequency.items()
        if count > 1
    }

    return {
        "original_text": text,
        "total_characters": len(text),
        "unique_characters": len(frequency),
        "duplicate_characters": duplicates,
        "duplicate_count": len(duplicates),
        "without_duplicates":
            remove_duplicate_characters(text)
    }


# Sample Inputs and Outputs
text = "programming"

print("Original String:", text)

print("Using Dictionary:",
      find_duplicates_dictionary(text))

print("Using Counter:",
      find_duplicates_counter(text))

print("Using Brute Force:",
      find_duplicates_brute_force(text))

print("Using Count Function:",
      find_duplicates_count(text))

print("Using Set:",
      find_duplicates_set(text))

print("Using Sorting:",
      find_duplicates_sorting(text))

print("Ignoring Case:",
      find_duplicates_ignore_case("PythonPYTHON"))

print("Ignoring Spaces:",
      find_duplicates_ignore_spaces("hello world"))

print("Without Duplicates:",
      remove_duplicate_characters(text))

print("First Repeated Character:",
      first_repeated_character(text))

print("Most Frequent Character:",
      most_frequent_character(text))

print("Duplicate Character Count:",
      count_duplicate_characters(text))

print("Character Analysis:",
      character_analysis(text))


# Test Cases
for find_duplicates in (
    find_duplicates_dictionary,
    find_duplicates_counter,
    find_duplicates_brute_force,
    find_duplicates_count,
    find_duplicates_set,
    find_duplicates_sorting
):
    assert find_duplicates("programming") == {
        "r": 2,
        "g": 2,
        "m": 2
    }

    assert find_duplicates("hello") == {
        "l": 2
    }

    assert find_duplicates("banana") == {
        "a": 3,
        "n": 2
    }

    assert find_duplicates("aabbcc") == {
        "a": 2,
        "b": 2,
        "c": 2
    }

    assert find_duplicates("aaaa") == {"a": 4}
    assert find_duplicates("python") == {}
    assert find_duplicates("") == {}
    assert find_duplicates("a") == {}
    assert find_duplicates("aA") == {}
    assert find_duplicates("112233") == {
        "1": 2,
        "2": 2,
        "3": 2
    }

    assert find_duplicates("!!@@") == {
        "!": 2,
        "@": 2
    }

    assert find_duplicates("  ") == {" ": 2}
    assert find_duplicates("ééà") == {"é": 2}


# Case Insensitive Tests
assert find_duplicates_ignore_case("aA") == {
    "a": 2
}

assert find_duplicates_ignore_case("HelloHELLO") == {
    "h": 2,
    "e": 2,
    "l": 4,
    "o": 2
}


# Whitespace Tests
assert find_duplicates_ignore_spaces("a a b b") == {
    "a": 2,
    "b": 2
}


# Remove Duplicate Tests
assert remove_duplicate_characters(
    "programming"
) == "progamin"

assert remove_duplicate_characters(
    "banana"
) == "ban"

assert remove_duplicate_characters("") == ""


# First Repeated Character Tests
assert first_repeated_character("programming") == "r"
assert first_repeated_character("hello") == "l"
assert first_repeated_character("python") is None
assert first_repeated_character("") is None


# Most Frequent Character Tests
assert most_frequent_character("banana") == ("a", 3)
assert most_frequent_character("aaaa") == ("a", 4)
assert most_frequent_character("") is None


# Duplicate Count Tests
assert count_duplicate_characters("programming") == 3
assert count_duplicate_characters("python") == 0


# Character Analysis Test
assert character_analysis("banana") == {
    "original_text": "banana",
    "total_characters": 6,
    "unique_characters": 3,
    "duplicate_characters": {"a": 3, "n": 2},
    "duplicate_count": 2,
    "without_duplicates": "ban"
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a string.
# Step 2: Create an empty frequency dictionary.
# Step 3: Iterate through each character.
# Step 4: Increase its frequency.
# Step 5: Select characters with frequency > 1.
# Step 6: Return the duplicate characters.


# Complexity Analysis:
# n = length of input string
# k = number of distinct characters

# Method 1 - Dictionary:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 2 - Counter:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 3 - Brute Force:
# Time Complexity: O(n^2)
# Space Complexity: O(k), including output

# Method 4 - Count Function:
# Time Complexity: O(n*k)
# Auxiliary Space: O(k)

# Method 5 - Set:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 6 - Sorting:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Assumptions:
# Input must be a string.
# Default comparison is case-sensitive.
# Spaces, numbers and symbols are included.
# Unicode characters are supported.
# Empty strings return an empty dictionary.
# Dictionary display order may vary by method.

# Recommended Interview Approach:
# Dictionary or Collections Counter
