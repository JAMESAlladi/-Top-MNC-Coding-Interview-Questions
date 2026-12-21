# Company: TCS (Interview Practice)
# Question 02: Palindrome Check
# Difficulty: Easy

# Problem Statement:
# Write a Python program to check whether
# a given string is a palindrome.

# Example:
# Input: "madam"
# Output: True


# Method 1: Using String Slicing
def is_palindrome(text):
    text = text.lower()
    return text == text[::-1]


# Method 2: Using Two Pointers
def palindrome_two_pointers(text):
    text = text.lower()

    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False

        left += 1
        right -= 1

    return True


# Sample Inputs and Outputs
print("madam:", is_palindrome("madam"))
print("Python:", is_palindrome("Python"))
print("Racecar:", is_palindrome("Racecar"))
print("level:", palindrome_two_pointers("level"))


# Test Cases
assert is_palindrome("madam") == True
assert is_palindrome("hello") == False
assert is_palindrome("Racecar") == True
assert is_palindrome("12321") == True
assert is_palindrome("") == True

assert palindrome_two_pointers("level") == True
assert palindrome_two_pointers("Python") == False

print("All test cases passed!")


# Explanation:
# Method 1 compares the original string
# with its reversed version.

# Method 2 compares characters from both
# ends and moves towards the center.

# Method 1:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 2:
# Time Complexity: O(n)
# Space Complexity: O(n) due to lower().
# Pointer traversal alone uses O(1) space.
