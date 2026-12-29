# Company: Cognizant (Interview Practice)
# Day 05 - Question 08
# Question: Find Equilibrium Index
# Difficulty: Medium

# Problem Statement:
# Find an index where the sum of elements
# on the left equals the sum on the right.


# Method 1: Brute Force
def equilibrium_brute_force(arr):

    for i in range(len(arr)):
        left_sum = 0
        right_sum = 0

        for j in range(i):
            left_sum += arr[j]

        for j in range(i + 1, len(arr)):
            right_sum += arr[j]

        if left_sum == right_sum:
            return i

    return -1


# Method 2: Using List Slicing
def equilibrium_slicing(arr):

    for i in range(len(arr)):

        left_sum = sum(arr[:i])
        right_sum = sum(arr[i + 1:])

        if left_sum == right_sum:
            return i

    return -1


# Method 3: Using Prefix Sum
def equilibrium_prefix_sum(arr):

    n = len(arr)

    prefix = [0] * (n + 1)

    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]

    for i in range(n):

        left_sum = prefix[i]

        right_sum = prefix[n] - prefix[i + 1]

        if left_sum == right_sum:
            return i

    return -1


# Method 4: Using Prefix and Suffix Arrays
def equilibrium_prefix_suffix(arr):

    n = len(arr)

    if n == 0:
        return -1

    prefix = [0] * n
    suffix = [0] * n

    for i in range(1, n):
        prefix[i] = prefix[i - 1] + arr[i - 1]

    for i in range(n - 2, -1, -1):
        suffix[i] = suffix[i + 1] + arr[i + 1]

    for i in range(n):

        if prefix[i] == suffix[i]:
            return i

    return -1


# Method 5: Optimized Running Sum
def equilibrium_optimized(arr):

    total_sum = sum(arr)
    left_sum = 0

    for i, element in enumerate(arr):

        right_sum = total_sum - left_sum - element

        if left_sum == right_sum:
            return i

        left_sum += element

    return -1


# Method 6: Using Decreasing Right Sum
def equilibrium_running_sum(arr):

    right_sum = sum(arr)
    left_sum = 0

    for i, element in enumerate(arr):

        right_sum -= element

        if left_sum == right_sum:
            return i

        left_sum += element

    return -1


# Additional Function:
# Find All Equilibrium Indices
def find_all_equilibrium_indices(arr):

    total_sum = sum(arr)
    left_sum = 0
    indices = []

    for i, element in enumerate(arr):

        right_sum = total_sum - left_sum - element

        if left_sum == right_sum:
            indices.append(i)

        left_sum += element

    return indices


# Additional Function:
# Find Equilibrium Element
def equilibrium_element(arr):

    index = equilibrium_optimized(arr)

    if index == -1:
        return None

    return arr[index]


# Additional Function:
# Check Whether Equilibrium Index Exists
def has_equilibrium_index(arr):

    return equilibrium_optimized(arr) != -1


# Additional Function:
# Display Equilibrium Index Details
def equilibrium_details(arr):

    index = equilibrium_optimized(arr)

    if index == -1:
        return {
            "array": arr,
            "equilibrium_index": -1,
            "exists": False
        }

    return {
        "array": arr,
        "equilibrium_index": index,
        "equilibrium_element": arr[index],
        "left_elements": arr[:index],
        "right_elements": arr[index + 1:],
        "left_sum": sum(arr[:index]),
        "right_sum": sum(arr[index + 1:]),
        "exists": True
    }


# Additional Function:
# Record Algorithm Steps
def equilibrium_steps(arr):

    total_sum = sum(arr)
    left_sum = 0
    steps = []

    for i, element in enumerate(arr):

        right_sum = total_sum - left_sum - element

        steps.append({
            "index": i,
            "element": element,
            "left_sum": left_sum,
            "right_sum": right_sum,
            "is_equilibrium": left_sum == right_sum
        })

        left_sum += element

    return steps


# Sample Inputs and Outputs
arr = [-7, 1, 5, 2, -4, 3, 0]

print("Original Array:", arr)

print("Using Brute Force:",
      equilibrium_brute_force(arr))

print("Using List Slicing:",
      equilibrium_slicing(arr))

print("Using Prefix Sum:",
      equilibrium_prefix_sum(arr))

print("Using Prefix and Suffix:",
      equilibrium_prefix_suffix(arr))

print("Using Optimized Approach:",
      equilibrium_optimized(arr))

print("Using Running Sum:",
      equilibrium_running_sum(arr))

print("All Equilibrium Indices:",
      find_all_equilibrium_indices(arr))

print("Equilibrium Element:",
      equilibrium_element(arr))

print("Has Equilibrium Index:",
      has_equilibrium_index(arr))

print("Equilibrium Details:",
      equilibrium_details(arr))

print("Array Without Equilibrium:",
      equilibrium_optimized([1, 2, 3]))

print("\nAlgorithm Steps:")

for step in equilibrium_steps(arr):
    print(step)


# Test Cases
for find_equilibrium in (
    equilibrium_brute_force,
    equilibrium_slicing,
    equilibrium_prefix_sum,
    equilibrium_prefix_suffix,
    equilibrium_optimized,
    equilibrium_running_sum
):

    assert find_equilibrium(
        [-7, 1, 5, 2, -4, 3, 0]
    ) == 3

    assert find_equilibrium(
        [1, 3, 5, 2, 2]
    ) == 2

    assert find_equilibrium(
        [1, 7, 3, 6, 5, 6]
    ) == 3

    assert find_equilibrium(
        [1, 2, 3]
    ) == -1

    assert find_equilibrium(
        [2, 1, -1]
    ) == 0

    assert find_equilibrium(
        [1, -1, 2]
    ) == 2

    assert find_equilibrium(
        [-1, -1, -1]
    ) == 1

    assert find_equilibrium([10]) == 0
    assert find_equilibrium([0]) == 0
    assert find_equilibrium([0, 0, 0]) == 0
    assert find_equilibrium([]) == -1
    assert find_equilibrium([1, 1]) == -1
    assert find_equilibrium([1, 0]) == 0

    # Verify original array remains unchanged
    original = [1, 3, 5, 2, 2]
    original_copy = original[:]

    assert find_equilibrium(original) == 2
    assert original == original_copy


# All Equilibrium Indices Tests
assert find_all_equilibrium_indices(
    [0, 0, 0]
) == [0, 1, 2]

assert find_all_equilibrium_indices(
    [-7, 1, 5, 2, -4, 3, 0]
) == [3, 6]

assert find_all_equilibrium_indices(
    [1, 2, 3]
) == []

assert find_all_equilibrium_indices([]) == []


# Equilibrium Element Tests
assert equilibrium_element(
    [1, 3, 5, 2, 2]
) == 5

assert equilibrium_element(
    [1, 2, 3]
) is None

assert equilibrium_element([]) is None


# Equilibrium Existence Tests
assert has_equilibrium_index([1, 2, 1]) is True
assert has_equilibrium_index([1, 2, 3]) is False
assert has_equilibrium_index([]) is False


# Equilibrium Details Test
assert equilibrium_details([1, 2, 1]) == {
    "array": [1, 2, 1],
    "equilibrium_index": 1,
    "equilibrium_element": 2,
    "left_elements": [1],
    "right_elements": [1],
    "left_sum": 1,
    "right_sum": 1,
    "exists": True
}


# Algorithm Steps Test
steps = equilibrium_steps([1, 2, 1])

assert len(steps) == 3
assert steps[1]["is_equilibrium"] is True

print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Calculate the total array sum.
# Step 2: Initialize left_sum to zero.
# Step 3: Traverse the array.
# Step 4: Calculate the right sum using:
# right_sum = total_sum - left_sum - arr[i]
# Step 5: Compare left_sum and right_sum.
# Step 6: Return the index if they are equal.
# Step 7: Otherwise, update left_sum.
# Step 8: Return -1 if no equilibrium exists.


# Complexity Analysis:
# n = number of array elements

# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 2 - List Slicing:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 3 - Prefix Sum:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 4 - Prefix and Suffix:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - Optimized Running Sum:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 6 - Decreasing Right Sum:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Find All Equilibrium Indices:
# Time Complexity: O(n)
# Auxiliary Space: O(1), excluding output

# Algorithm Step Recording:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Assumptions:
# Input is a list of integers.
# Indexing starts from zero.
# The first equilibrium index is returned.
# The current element is excluded from both sums.
# Empty arrays return -1.
# Negative numbers and zero are supported.
# The original array is not modified.

# Recommended Interview Approach:
# Optimized Running Sum
