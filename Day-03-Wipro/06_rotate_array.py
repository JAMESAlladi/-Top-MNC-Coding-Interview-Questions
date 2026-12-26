# Company: Wipro (Interview Practice)
# Question 06: Rotate an Array
# Difficulty: Medium

# Problem Statement:
# Rotate an array to the right or left
# by k positions.

from collections import deque


# Method 1: Right Rotation Using Slicing
def rotate_right_slicing(numbers, k):
    if not numbers:
        return []

    k = k % len(numbers)

    return numbers[-k:] + numbers[:-k]


# Method 2: Left Rotation Using Slicing
def rotate_left_slicing(numbers, k):
    if not numbers:
        return []

    k = k % len(numbers)

    return numbers[k:] + numbers[:k]


# Method 3: Right Rotation Using Loops
def rotate_right_loop(numbers, k):
    if not numbers:
        return []

    result = numbers.copy()
    k = k % len(result)

    for _ in range(k):
        last_element = result.pop()
        result.insert(0, last_element)

    return result


# Method 4: Using Collections Deque
def rotate_using_deque(numbers, k):
    result = deque(numbers)

    result.rotate(k)

    return list(result)


# Helper Function: Reverse Array Section
def reverse_section(numbers, left, right):
    while left < right:
        numbers[left], numbers[right] = (
            numbers[right], numbers[left]
        )

        left += 1
        right -= 1


# Method 5: Optimized Reversal Algorithm
# Rotates the original list in place.
def rotate_right_inplace(numbers, k):
    if not numbers:
        return numbers

    n = len(numbers)
    k = k % n

    if k == 0:
        return numbers

    # Reverse the entire array
    reverse_section(numbers, 0, n - 1)

    # Reverse the first k elements
    reverse_section(numbers, 0, k - 1)

    # Reverse the remaining elements
    reverse_section(numbers, k, n - 1)

    return numbers


# Sample Inputs and Outputs
numbers = [1, 2, 3, 4, 5, 6, 7]
k = 3

print("Original Array:", numbers)
print("Rotation Positions:", k)

print("Right Rotation Using Slicing:",
      rotate_right_slicing(numbers, k))

print("Left Rotation Using Slicing:",
      rotate_left_slicing(numbers, k))

print("Right Rotation Using Loop:",
      rotate_right_loop(numbers, k))

print("Right Rotation Using Deque:",
      rotate_using_deque(numbers, k))

print("Using Reversal Algorithm:",
      rotate_right_inplace(numbers.copy(), k))


# Test Cases
for rotate in (
    rotate_right_slicing,
    rotate_right_loop,
    rotate_using_deque,
    rotate_right_inplace
):
    assert rotate(
        [1, 2, 3, 4, 5], 2
    ) == [4, 5, 1, 2, 3]

    assert rotate(
        [1, 2, 3], 0
    ) == [1, 2, 3]

    assert rotate(
        [1, 2, 3], 3
    ) == [1, 2, 3]

    assert rotate(
        [1, 2, 3], 4
    ) == [3, 1, 2]

    assert rotate([], 5) == []
    assert rotate([10], 100) == [10]

    assert rotate(
        [1, 2, 3], -1
    ) == [2, 3, 1]

    assert rotate(
        [5, 5, 5], 2
    ) == [5, 5, 5]


# Left Rotation Test Cases
assert rotate_left_slicing(
    [1, 2, 3, 4, 5], 2
) == [3, 4, 5, 1, 2]

assert rotate_left_slicing([], 2) == []

assert rotate_left_slicing(
    [1, 2, 3], 4
) == [2, 3, 1]


# Verify In-Place Rotation
original = [1, 2, 3, 4, 5]
result = rotate_right_inplace(original, 2)

assert result is original
assert original == [4, 5, 1, 2, 3]

print("All test cases passed!")


# Complexity Analysis:
# n = number of array elements
# r = normalized rotation count (k % n)

# Method 1 - Right Slicing:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 2 - Left Slicing:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 3 - Loop:
# Time Complexity: O(n + n*r)
# Space Complexity: O(n)

# Method 4 - Deque:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 5 - Reversal Algorithm:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

# Assumptions:
# k is an integer.
# Negative k reverses the rotation direction.
# Only Method 5 modifies the original list.

# Recommended Interview Approach:
# In-Place Reversal Algorithm
