# Company: Accenture (Interview Practice)
# Day 04 - Question 05
# Question: Reverse Words in a String
# Difficulty: Easy

# Problem Statement:
# Reverse the order of words in a given string
# without reversing individual characters.


# Method 1: Using List Slicing
def reverse_words_slicing(text):
    words = text.split()

    return " ".join(words[::-1])


# Method 2: Using Reversed Function
def reverse_words_builtin(text):
    words = text.split()

    return " ".join(reversed(words))


# Method 3: Using For Loop
def reverse_words_loop(text):
    words = text.split()
    result = []

    for i in range(len(words) - 1, -1, -1):
        result.append(words[i])

    return " ".join(result)


# Method 4: Using Stack
def reverse_words_stack(text):
    stack = text.split()
    result = []

    while stack:
        result.append(stack.pop())

    return " ".join(result)


# Method 5: Using Two Pointers
def reverse_words_two_pointers(text):
    words = text.split()

    left = 0
    right = len(words) - 1

    while left < right:
        words[left], words[right] = (
            words[right],
            words[left]
        )

        left += 1
        right -= 1

    return " ".join(words)


# Additional Function:
# Reverse Characters of Each Word
def reverse_each_word(text):
    return " ".join(
        word[::-1]
        for word in text.split()
    )


# Additional Function: Count Words
def count_words(text):
    return len(text.split())


# Additional Function: Find Longest Word
def longest_word(text):
    words = text.split()

    return max(words, key=len, default="")


# Additional Function: Word Frequency
def word_frequency(text):
    frequency = {}

    for word in text.lower().split():
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


# Sample Inputs and Outputs
text = "Python is a powerful language"

print("Original String:", text)

print("Using List Slicing:",
      reverse_words_slicing(text))

print("Using Reversed Function:",
      reverse_words_builtin(text))

print("Using For Loop:",
      reverse_words_loop(text))

print("Using Stack:",
      reverse_words_stack(text))

print("Using Two Pointers:",
      reverse_words_two_pointers(text))

print("Reverse Each Word:",
      reverse_each_word(text))

print("Total Words:", count_words(text))

print("Longest Word:", longest_word(text))

print("Word Frequency:",
      word_frequency(text))


# Test Cases
for reverse_words in (
    reverse_words_slicing,
    reverse_words_builtin,
    reverse_words_loop,
    reverse_words_stack,
    reverse_words_two_pointers
):
    assert reverse_words(
        "Hello World"
    ) == "World Hello"

    assert reverse_words(
        "Python is easy"
    ) == "easy is Python"

    assert reverse_words(
        "  Learn   Python  "
    ) == "Python Learn"

    assert reverse_words("") == ""

    assert reverse_words("   ") == ""

    assert reverse_words("Python") == "Python"

    assert reverse_words(
        "one two three four"
    ) == "four three two one"

    assert reverse_words(
        "123 456 789"
    ) == "789 456 123"

    assert reverse_words(
        "Hello\tWorld"
    ) == "World Hello"

    assert reverse_words(
        "Hello\nPython"
    ) == "Python Hello"

    assert reverse_words(
        "Hello, World!"
    ) == "World! Hello,"

    assert reverse_words(
        "AI ML Data Science"
    ) == "Science Data ML AI"


# Additional Test Cases
assert reverse_each_word(
    "Hello World"
) == "olleH dlroW"

assert count_words("Python is easy") == 3
assert count_words("") == 0
assert count_words("   ") == 0

assert longest_word(
    "Python is powerful"
) == "powerful"

assert longest_word("") == ""

assert word_frequency(
    "Python Java Python"
) == {
    "python": 2,
    "java": 1
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a string as input.
# Step 2: Split the string into individual words.
# Step 3: Reverse the order of words.
# Step 4: Join the words using a single space.
# Step 5: Return the reversed string.


# Complexity Analysis:
# n = number of characters in the input string
# w = number of words

# Method 1 - List Slicing:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 2 - Reversed Function:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 3 - For Loop:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 4 - Stack:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - Two Pointers:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
# Word swapping alone requires O(1) extra space,
# but splitting the string requires O(n) space.

# Assumptions:
# Input must be a string.
# Multiple spaces are normalized to one space.
# Leading and trailing spaces are removed.
# Punctuation remains attached to its word.
# Original character case is preserved
# when reversing words.

# Recommended Interview Approach:
# List Slicing or Two-Pointer Algorithm
