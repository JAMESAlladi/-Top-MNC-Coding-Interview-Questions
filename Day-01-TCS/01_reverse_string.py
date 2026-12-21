# Company: TCS (Interview Practice)
# Question 01: Reverse a String
# Difficulty: Easy

# Problem Statement:
# Write a Python program to reverse a given string.

# Example:
# Input: "Python"
# Output: "nohtyP"


# Method 1: Using String Slicing
def reverse_string(text):
    return text[::-1]


# Method 2: Using a For Loop
def reverse_using_loop(text):
    result = []

    for char in text:
        result.append(char)

    return "".join(result[::-1])


# Sample Input
text = "Python"

# Sample Output
print("Original String:", text)
print("Reversed String:", reverse_string(text))
print("Using Loop:", reverse_using_loop(text))


# Test Cases
assert reverse_string("Python") == "nohtyP"
assert reverse_string("Hello") == "olleH"
assert reverse_string("") == ""
assert reverse_string("12345") == "54321"
assert reverse_string("a") == "a"

assert reverse_using_loop("Python") == "nohtyP"

print("All test cases passed!")


# Explanation:
# Python slicing [::-1] traverses the string
# in reverse order.

# Time Complexity: O(n)
# Space Complexity: O(n)
