# Company: Accenture (Interview Practice)
# Day 04 - Question 06
# Question: Check Array Equality
# Difficulty: Easy

# Problem Statement:
# Check whether two arrays contain the same
# elements with the same frequencies,
# regardless of their order.

from collections import Counter


# Method 1: Using Sorting
def check_equality_sorting(arr1, arr2):
    if len(arr1) != len(arr2):
        return False

    return sorted(arr1) == sorted(arr2)


# Method 2: Using Counter
def check_equality_counter(arr1, arr2):
    if len(arr1) != len(arr2):
        return False

    return Counter(arr1) == Counter(arr2)


# Method 3: Using Dictionaries
def check_equality_dictionary(arr1, arr2):
    if len(arr1) != len(arr2):
        return False

    frequency1 = {}
    frequency2 = {}

    for number in arr1:
        frequency1[number] = (
            frequency1.get(number, 0) + 1
        )

    for number in arr2:
        frequency2[number] = (
            frequency2.get(number, 0) + 1
        )

    return frequency1 == frequency2


# Method 4: Using Optimized Hash Map
def check_equality_optimized(arr1, arr2):
    if len(arr1) != len(arr2):
        return False

    frequency = {}

    for number in arr1:
        frequency[number] = (
            frequency.get(number, 0) + 1
        )

    for number in arr2:
        if frequency.get(number, 0) == 0:
            return False

        frequency[number] -= 1

        if frequency[number] == 0:
            del frequency[number]

    return not frequency


# Method 5: Using Brute Force
def check_equality_brute_force(arr1, arr2):
    if len(arr1) != len(arr2):
        return False

    remaining = arr2.copy()

    for number in arr1:
        if number not in remaining:
            return False

        remaining.remove(number)

    return not remaining


# Additional Function:
# Check Equality with the Same Order
def check_ordered_equality(arr1, arr2):
    return arr1 == arr2


# Additional Function:
# Check Unique Element Equality
def check_unique_equality(arr1, arr2):
    return set(arr1) == set(arr2)


# Additional Function:
# Find Missing and Extra Elements
def find_array_differences(arr1, arr2):
    counter1 = Counter(arr1)
    counter2 = Counter(arr2)

    missing = counter1 - counter2
    extra = counter2 - counter1

    return {
        "missing": dict(missing),
        "extra": dict(extra)
    }


# Sample Inputs and Outputs
arr1 = [1, 2, 3, 4, 5]
arr2 = [5, 4, 3, 2, 1]

print("Array 1:", arr1)
print("Array 2:", arr2)

print("Using Sorting:",
      check_equality_sorting(arr1, arr2))

print("Using Counter:",
      check_equality_counter(arr1, arr2))

print("Using Dictionaries:",
      check_equality_dictionary(arr1, arr2))

print("Using Optimized Hash Map:",
      check_equality_optimized(arr1, arr2))

print("Using Brute Force:",
      check_equality_brute_force(arr1, arr2))

print("Ordered Equality:",
      check_ordered_equality(arr1, arr2))

print("Unique Element Equality:",
      check_unique_equality(arr1, arr2))

print("Array Differences:",
      find_array_differences(
          [1, 2, 2, 3],
          [1, 2, 3, 4]
      ))


# Test Cases
for check_equality in (
    check_equality_sorting,
    check_equality_counter,
    check_equality_dictionary,
    check_equality_optimized,
    check_equality_brute_force
):
    assert check_equality(
        [1, 2, 3], [3, 2, 1]
    ) is True

    assert check_equality(
        [1, 2, 2], [2, 1, 2]
    ) is True

    assert check_equality(
        [1, 2, 2], [1, 1, 2]
    ) is False

    assert check_equality(
        [], []
    ) is True

    assert check_equality(
        [1], []
    ) is False

    assert check_equality(
        [1], [1]
    ) is True

    assert check_equality(
        [1], [2]
    ) is False

    assert check_equality(
        [-1, -2, -3], [-3, -1, -2]
    ) is True

    assert check_equality(
        [0, 0, 0], [0, 0, 0]
    ) is True

    assert check_equality(
        [1, 2, 3], [1, 2, 3, 4]
    ) is False

    assert check_equality(
        [10, 20, 30], [10, 20, 40]
    ) is False

    assert check_equality(
        [5, 5, 5, 2], [2, 5, 5, 5]
    ) is True


# Additional Test Cases
assert check_ordered_equality(
    [1, 2, 3], [1, 2, 3]
) is True

assert check_ordered_equality(
    [1, 2, 3], [3, 2, 1]
) is False

assert check_unique_equality(
    [1, 1, 2], [1, 2, 2]
) is True

assert find_array_differences(
    [1, 2, 2, 3],
    [1, 2, 3, 4]
) == {
    "missing": {2: 1},
    "extra": {4: 1}
}

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Compare the lengths of both arrays.
# Step 2: Create an empty frequency dictionary.
# Step 3: Count elements from the first array.
# Step 4: Traverse the second array.
# Step 5: Decrease each element's frequency.
# Step 6: Return False if an element is missing.
# Step 7: Return True if all frequencies match.


# Complexity Analysis:
# n = number of elements in each array
# k = number of distinct elements

# Method 1 - Sorting:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 2 - Counter:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 3 - Dictionaries:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 4 - Optimized Hash Map:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 5 - Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Assumptions:
# Input arrays are Python lists of integers.
# Element order does not matter.
# Duplicate frequencies must match.
# Original arrays are not modified.
# Two empty arrays are considered equal.

# Recommended Interview Approach:
# Optimized Hash Map or Counter
