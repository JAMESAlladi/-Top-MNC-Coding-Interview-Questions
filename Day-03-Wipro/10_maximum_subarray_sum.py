# Company: Wipro (Interview Practice)
# Question 10: Maximum Subarray Sum
# Difficulty: Medium

# Problem Statement:
# Find the contiguous non-empty subarray
# with the maximum possible sum.


# Method 1: Brute Force
def max_subarray_brute_force(numbers):
    if not numbers:
        raise ValueError("Array cannot be empty")

    maximum_sum = float("-inf")

    for i in range(len(numbers)):
        for j in range(i, len(numbers)):
            current_sum = sum(numbers[i:j + 1])

            maximum_sum = max(
                maximum_sum, current_sum
            )

    return maximum_sum


# Method 2: Optimized Nested Loops
def max_subarray_nested_loop(numbers):
    if not numbers:
        raise ValueError("Array cannot be empty")

    maximum_sum = float("-inf")

    for i in range(len(numbers)):
        current_sum = 0

        for j in range(i, len(numbers)):
            current_sum += numbers[j]

            maximum_sum = max(
                maximum_sum, current_sum
            )

    return maximum_sum


# Method 3: Kadane's Algorithm
def max_subarray_kadane(numbers):
    if not numbers:
        raise ValueError("Array cannot be empty")

    current_sum = numbers[0]
    maximum_sum = numbers[0]

    for i in range(1, len(numbers)):
        current_sum = max(
            numbers[i],
            current_sum + numbers[i]
        )

        maximum_sum = max(
            maximum_sum,
            current_sum
        )

    return maximum_sum


# Method 4: Dynamic Programming
def max_subarray_dp(numbers):
    if not numbers:
        raise ValueError("Array cannot be empty")

    dp = [0] * len(numbers)
    dp[0] = numbers[0]

    for i in range(1, len(numbers)):
        dp[i] = max(
            numbers[i],
            dp[i - 1] + numbers[i]
        )

    return max(dp)


# Method 5: Find Maximum Sum and Subarray
def find_maximum_subarray(numbers):
    if not numbers:
        raise ValueError("Array cannot be empty")

    current_sum = numbers[0]
    maximum_sum = numbers[0]

    start = 0
    end = 0
    temporary_start = 0

    for i in range(1, len(numbers)):
        if numbers[i] > current_sum + numbers[i]:
            current_sum = numbers[i]
            temporary_start = i

        else:
            current_sum += numbers[i]

        if current_sum > maximum_sum:
            maximum_sum = current_sum
            start = temporary_start
            end = i

    return maximum_sum, numbers[start:end + 1]


# Sample Inputs and Outputs
numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print("Original Array:", numbers)

print("Using Brute Force:",
      max_subarray_brute_force(numbers))

print("Using Nested Loops:",
      max_subarray_nested_loop(numbers))

print("Using Kadane's Algorithm:",
      max_subarray_kadane(numbers))

print("Using Dynamic Programming:",
      max_subarray_dp(numbers))

maximum_sum, subarray = find_maximum_subarray(
    numbers
)

print("Maximum Subarray:", subarray)
print("Maximum Sum:", maximum_sum)


# Test Cases
for find_maximum in (
    max_subarray_brute_force,
    max_subarray_nested_loop,
    max_subarray_kadane,
    max_subarray_dp
):
    assert find_maximum(
        [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    ) == 6

    assert find_maximum([1]) == 1
    assert find_maximum([-1]) == -1
    assert find_maximum([0]) == 0

    assert find_maximum(
        [1, 2, 3, 4, 5]
    ) == 15

    assert find_maximum(
        [-5, -2, -8, -1]
    ) == -1

    assert find_maximum(
        [5, -3, 5]
    ) == 7

    assert find_maximum(
        [0, 0, 0]
    ) == 0

    assert find_maximum(
        [-2, 3, -1, 5, -6]
    ) == 7

    assert find_maximum(
        [4, -1, 2, 1]
    ) == 6

    # Empty Array Test
    try:
        find_maximum([])
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")


# Maximum Subarray Tests
assert find_maximum_subarray(
    [-2, 1, -3, 4, -1, 2, 1, -5, 4]
) == (6, [4, -1, 2, 1])

assert find_maximum_subarray(
    [-5, -2, -8, -1]
) == (-1, [-1])

assert find_maximum_subarray(
    [1, 2, 3]
) == (6, [1, 2, 3])

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize current_sum and maximum_sum
#         with the first element.
# Step 2: Traverse the remaining elements.
# Step 3: Decide whether to start a new subarray
#         or extend the existing subarray.
# Step 4: Update the maximum sum.
# Step 5: Return the maximum sum.


# Complexity Analysis:

# Method 1 - Brute Force:
# Time Complexity: O(n^3)
# Auxiliary Space: O(n), due to slicing.

# Method 2 - Nested Loops:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 3 - Kadane's Algorithm:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 4 - Dynamic Programming:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - Maximum Sum and Subarray:
# Time Complexity: O(n)
# Auxiliary Space: O(1), excluding output.
# Output Space: O(k), for the returned subarray.

# Assumptions:
# Input contains integers.
# The subarray must be contiguous and non-empty.
# Empty input raises ValueError.
# Negative numbers are supported.

# Recommended Interview Approach:
# Kadane's Algorithm
