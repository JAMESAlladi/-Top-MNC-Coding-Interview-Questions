# Company: Cognizant (Interview Practice)
# Day 05 - Question 09
# Question: Maximum Product Subarray
# Difficulty: Medium

# Problem Statement:
# Find the contiguous subarray with
# the maximum product.

import math


# Method 1: Brute Force
def max_product_brute_force(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    maximum = arr[0]

    for i in range(len(arr)):
        for j in range(i, len(arr)):

            product = math.prod(arr[i:j + 1])

            maximum = max(maximum, product)

    return maximum


# Method 2: Optimized Brute Force
def max_product_nested_loop(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    maximum = arr[0]

    for i in range(len(arr)):
        product = 1

        for j in range(i, len(arr)):
            product *= arr[j]

            maximum = max(maximum, product)

    return maximum


# Method 3: Dynamic Programming
def max_product_dp(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    n = len(arr)

    max_dp = [0] * n
    min_dp = [0] * n

    max_dp[0] = arr[0]
    min_dp[0] = arr[0]

    for i in range(1, n):

        num = arr[i]

        max_dp[i] = max(
            num,
            num * max_dp[i - 1],
            num * min_dp[i - 1]
        )

        min_dp[i] = min(
            num,
            num * max_dp[i - 1],
            num * min_dp[i - 1]
        )

    return max(max_dp)


# Method 4: Space-Optimized Dynamic Programming
def max_product_optimized(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    current_max = arr[0]
    current_min = arr[0]
    result = arr[0]

    for i in range(1, len(arr)):

        num = arr[i]

        previous_max = current_max
        previous_min = current_min

        current_max = max(
            num,
            num * previous_max,
            num * previous_min
        )

        current_min = min(
            num,
            num * previous_max,
            num * previous_min
        )

        result = max(result, current_max)

    return result


# Method 5: Kadane's Algorithm Variation
def max_product_kadane(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    current_max = arr[0]
    current_min = arr[0]
    result = arr[0]

    for i in range(1, len(arr)):

        num = arr[i]

        # Negative numbers reverse the
        # minimum and maximum products.
        if num < 0:
            current_max, current_min = (
                current_min, current_max
            )

        current_max = max(
            num,
            current_max * num
        )

        current_min = min(
            num,
            current_min * num
        )

        result = max(result, current_max)

    return result


# Method 6: Prefix and Suffix Products
def max_product_prefix_suffix(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    prefix = 1
    suffix = 1
    result = arr[0]

    n = len(arr)

    for i in range(n):

        if prefix == 0:
            prefix = 1

        if suffix == 0:
            suffix = 1

        prefix *= arr[i]
        suffix *= arr[n - i - 1]

        result = max(result, prefix, suffix)

    return result


# Additional Function:
# Find Maximum Product and Actual Subarray
def find_max_product_subarray(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    best_product = arr[0]
    start = 0
    end = 0

    for i in range(len(arr)):

        product = 1

        for j in range(i, len(arr)):

            product *= arr[j]

            if product > best_product:

                best_product = product
                start = i
                end = j

    return best_product, arr[start:end + 1]


# Additional Function:
# Display Maximum Product Details
def max_product_details(arr):

    product, subarray = find_max_product_subarray(arr)

    return {
        "original_array": arr,
        "maximum_product": product,
        "subarray": subarray,
        "subarray_length": len(subarray)
    }


# Additional Function:
# Record Dynamic Programming Steps
def max_product_steps(arr):

    if not arr:
        raise ValueError("Array cannot be empty")

    current_max = arr[0]
    current_min = arr[0]
    result = arr[0]

    steps = [{
        "index": 0,
        "element": arr[0],
        "current_max": current_max,
        "current_min": current_min,
        "maximum_product": result
    }]

    for i in range(1, len(arr)):

        num = arr[i]

        candidates = (
            num,
            num * current_max,
            num * current_min
        )

        current_max = max(candidates)
        current_min = min(candidates)

        result = max(result, current_max)

        steps.append({
            "index": i,
            "element": num,
            "current_max": current_max,
            "current_min": current_min,
            "maximum_product": result
        })

    return steps


# Sample Inputs and Outputs
arr = [-2, 3, -4]

print("Original Array:", arr)

print("Using Brute Force:",
      max_product_brute_force(arr))

print("Using Nested Loop:",
      max_product_nested_loop(arr))

print("Using Dynamic Programming:",
      max_product_dp(arr))

print("Using Optimized DP:",
      max_product_optimized(arr))

print("Using Kadane's Variation:",
      max_product_kadane(arr))

print("Using Prefix and Suffix:",
      max_product_prefix_suffix(arr))

print("Maximum Product and Subarray:",
      find_max_product_subarray(arr))

print("Maximum Product Details:",
      max_product_details(arr))

print("Array With Zero:",
      max_product_optimized([-2, 0, -1]))

print("All Negative Numbers:",
      max_product_optimized([-2, -3, -4]))

print("\nDynamic Programming Steps:")

for step in max_product_steps(arr):
    print(step)


# Test Cases
for find_product in (
    max_product_brute_force,
    max_product_nested_loop,
    max_product_dp,
    max_product_optimized,
    max_product_kadane,
    max_product_prefix_suffix
):

    assert find_product([2, 3, -2, 4]) == 6

    assert find_product([-2, 0, -1]) == 0

    assert find_product([-2, 3, -4]) == 24

    assert find_product([-2, -3, -4]) == 12

    assert find_product([-2, -3]) == 6

    assert find_product([1, 2, 3, 4]) == 24

    assert find_product([0, 0, 0]) == 0

    assert find_product([5]) == 5

    assert find_product([-5]) == -5

    assert find_product([0]) == 0

    assert find_product([1, -2, -3, 4]) == 24

    assert find_product([0, 2, 3, 0, 4]) == 6

    assert find_product([-1, -1, -1, -1]) == 1

    assert find_product([2, -5, -2, -4, 3]) == 24

    assert find_product([-2, 3, -4, 2]) == 48

    # Empty Array Test
    try:
        find_product([])
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Empty array should raise ValueError"
        )

    # Verify original array remains unchanged
    original = [-2, 3, -4]
    original_copy = original[:]

    assert find_product(original) == 24
    assert original == original_copy


# Subarray Tests
assert find_max_product_subarray(
    [2, 3, -2, 4]
) == (6, [2, 3])

assert find_max_product_subarray(
    [-2, 3, -4]
) == (24, [-2, 3, -4])

assert find_max_product_subarray(
    [-5]
) == (-5, [-5])

assert find_max_product_subarray(
    [-2, 0, -1]
) == (0, [-2, 0])


# Product Details Test
assert max_product_details([-2, 3, -4]) == {
    "original_array": [-2, 3, -4],
    "maximum_product": 24,
    "subarray": [-2, 3, -4],
    "subarray_length": 3
}


# Algorithm Steps Tests
steps = max_product_steps([-2, 3, -4])

assert len(steps) == 3
assert steps[-1]["maximum_product"] == 24
assert steps[-1]["current_min"] == -12

print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize maximum and minimum
# products using the first element.
# Step 2: Traverse the remaining elements.
# Step 3: Calculate three possible products:
# - Current element
# - Current element * previous maximum
# - Current element * previous minimum
# Step 4: Update maximum and minimum products.
# Step 5: Update the global maximum product.
# Step 6: Return the global maximum.


# Complexity Analysis:
# n = number of array elements

# Method 1 - Brute Force:
# Time Complexity: O(n^3)
# Auxiliary Space: O(n)

# Method 2 - Nested Loop:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 3 - Dynamic Programming:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 4 - Optimized DP:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 5 - Kadane's Variation:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 6 - Prefix and Suffix:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Find Actual Subarray:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1), excluding output

# Algorithm Step Recording:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Complexity assumes unit-cost arithmetic.

# Assumptions:
# Input is a list of integers.
# Subarrays must be contiguous and non-empty.
# Negative numbers and zeros are supported.
# Empty arrays raise ValueError.
# Original arrays are not modified.
# For tied subarrays, the subarray function
# returns the first encountered maximum.

# Recommended Interview Approach:
# Space-Optimized Dynamic Programming
