# Company: Wipro (Interview Practice)
# Question 09: Valid Parentheses
# Difficulty: Medium

# Problem Statement:
# Check whether a string contains
# correctly matched and nested brackets.

from collections import deque


# Method 1: Using Stack and Dictionary
def is_valid_stack(text):
    stack = []

    brackets = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in text:
        if char in "([{":
            stack.append(char)

        elif char in brackets:
            if not stack:
                return False

            if stack.pop() != brackets[char]:
                return False

        else:
            return False

    return len(stack) == 0


# Method 2: Using String Replacement
def is_valid_replacement(text):
    while True:
        previous = text

        text = (
            text.replace("()", "")
                .replace("[]", "")
                .replace("{}", "")
        )

        if text == previous:
            break

    return text == ""


# Method 3: Using Collections Deque
def is_valid_deque(text):
    stack = deque()

    pairs = {
        "(": ")",
        "[": "]",
        "{": "}"
    }

    for char in text:
        if char in pairs:
            stack.append(pairs[char])

        elif char in ")]}":
            if not stack or stack.pop() != char:
                return False

        else:
            return False

    return not stack


# Method 4: Using Expected Closing Brackets
def is_valid_optimized(text):
    if len(text) % 2 != 0:
        return False

    stack = []

    for char in text:
        if char == "(":
            stack.append(")")

        elif char == "[":
            stack.append("]")

        elif char == "{":
            stack.append("}")

        elif char in ")]}":
            if not stack or stack.pop() != char:
                return False

        else:
            return False

    return not stack


# Sample Inputs and Outputs
text = "({[]})"

print("Original String:", text)

print("Using Stack:",
      is_valid_stack(text))

print("Using String Replacement:",
      is_valid_replacement(text))

print("Using Deque:",
      is_valid_deque(text))

print("Using Optimized Stack:",
      is_valid_optimized(text))


# Test Cases
for validate in (
    is_valid_stack,
    is_valid_replacement,
    is_valid_deque,
    is_valid_optimized
):
    assert validate("()") is True
    assert validate("()[]{}") is True
    assert validate("({[]})") is True
    assert validate("([{}])") is True
    assert validate("") is True
    assert validate("(())") is True
    assert validate("([)]") is False
    assert validate("(]") is False
    assert validate("(((") is False
    assert validate(")))") is False
    assert validate(")(") is False
    assert validate("{[}") is False
    assert validate("abc") is False
    assert validate("(a)") is False
    assert validate("() ") is False

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize an empty stack.
# Step 2: Traverse each character.
# Step 3: Push opening brackets onto the stack.
# Step 4: For a closing bracket, check whether
#         it matches the top of the stack.
# Step 5: Pop the matching opening bracket.
# Step 6: Return True if the stack is empty.


# Complexity Analysis:

# Method 1 - Stack and Dictionary:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 2 - String Replacement:
# Worst-case Time Complexity: O(n^2)
# Space Complexity: O(n)

# Method 3 - Collections Deque:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 4 - Optimized Stack:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Assumptions:
# Empty strings are considered valid.
# Non-bracket characters are considered invalid.
# All three bracket types are supported.

# Recommended Interview Approach:
# Stack and Dictionary
