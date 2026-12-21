# Company: TCS (Interview Practice)
# Question 10: Find the Missing Number
# Difficulty: Medium

# Problem Statement:
# Given distinct integers from 1 to n,
# find the one missing number.

# Example:
# Input: [1, 2, 3, 5, 6]
# Output: 4


# Method 1: Using a Set
def missing_number_set(numbers):
    n = len(numbers) + 1
    existing_numbers = set(numbers)

    for number in range(1, n + 1):
        if number not in existing_numbers:
            return number


# Method 2: Using Mathematical Formula
def missing_number_sum(numbers):
    n = len(numbers) + 1

    expected_sum = n * (n + 1) // 2
    actual_sum = sum(numbers)

    return expected_sum - actual_sum


# Method 3: Using XOR
def missing_number_xor(numbers):
    n = len(numbers) + 1
    result = 0

    for number in range(1, n + 1):
        result ^= number

    for number in numbers:
        result ^= number

    return result


# Sample Inputs and Outputs
numbers = [1, 2, 3, 5, 6]

print("Original Array:", numbers)

print("Using Set:",
      missing_number_set(numbers))

print("Using Sum Formula:",
      missing_number_sum(numbers))

print("Using XOR:",
      missing_number_xor(numbers))


# Test Cases
for find_missing in (
    missing_number_set,
    missing_number_sum,
    missing_number_xor
):
    assert find_missing([1, 2, 3, 5, 6]) == 4
    assert find_missing([1, 2, 4, 5]) == 3
    assert find_missing([2, 3, 4, 5]) == 1
    assert find_missing([1, 2, 3, 4]) == 5
    assert find_missing([2]) == 1
    assert find_missing([1]) == 2
    assert find_missing([]) == 1
    assert find_missing([5, 2, 1, 4]) == 3

print("All test cases passed!")


# Explanation:
# Method 1 stores existing numbers in a set
# and searches for the missing number.

# Method 2 calculates the expected sum
# using the formula n * (n + 1) / 2
# and subtracts the actual array sum.

# Method 3 uses XOR properties:
# a ^ a = 0
# a ^ 0 = a
# Duplicate values cancel each other,
# leaving only the missing number.

# Method 1 - Set:
# Average Time Complexity: O(n)
# Space Complexity: O(n)

# Method 2 - Sum Formula:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

# Method 3 - XOR:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

# Recommended Interview Approach:
# Mathematical Formula or XOR

# Assumption:
# Exactly one number is missing.
# All input numbers are distinct and valid.
# Invalid inputs are not validated.
