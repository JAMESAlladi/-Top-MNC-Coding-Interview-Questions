# Company: Accenture (Interview Practice)
# Day 04 - Question 08
# Question: Intersection of Two Arrays
# Difficulty: Medium

# Problem Statement:
# Find the common elements between two arrays.

from collections import Counter


# Method 1: Using Nested Loops
def intersection_brute_force(arr1, arr2):
    result = set()

    for number1 in arr1:
        for number2 in arr2:
            if number1 == number2:
                result.add(number1)
                break

    return sorted(result)


# Method 2: Using Sets
def intersection_sets(arr1, arr2):
    return sorted(set(arr1) & set(arr2))


# Method 3: Using Set Intersection Method
def intersection_builtin(arr1, arr2):
    return sorted(
        set(arr1).intersection(arr2)
    )


# Method 4: Using Hash Map
def intersection_hashmap(arr1, arr2):
    frequency = {}

    for number in arr1:
        frequency[number] = True

    result = []

    for number in arr2:
        if number in frequency:
            result.append(number)
            del frequency[number]

    return sorted(result)


# Method 5: Using Two Pointers
def intersection_two_pointers(arr1, arr2):
    arr1 = sorted(arr1)
    arr2 = sorted(arr2)

    i = 0
    j = 0
    result = []

    while i < len(arr1) and j < len(arr2):

        if arr1[i] == arr2[j]:

            if not result or result[-1] != arr1[i]:
                result.append(arr1[i])

            i += 1
            j += 1

        elif arr1[i] < arr2[j]:
            i += 1

        else:
            j += 1

    return result


# Method 6: Using Counter
# Includes duplicate elements in the intersection.
def intersection_with_duplicates(arr1, arr2):
    counter1 = Counter(arr1)
    counter2 = Counter(arr2)

    common = counter1 & counter2

    return sorted(common.elements())


# Additional Function: Union of Two Arrays
def array_union(arr1, arr2):
    return sorted(set(arr1) | set(arr2))


# Additional Function: Array Difference
def array_difference(arr1, arr2):
    return sorted(set(arr1) - set(arr2))


# Additional Function: Symmetric Difference
def symmetric_difference(arr1, arr2):
    return sorted(set(arr1) ^ set(arr2))


# Additional Function: Check Disjoint Arrays
def are_disjoint(arr1, arr2):
    return set(arr1).isdisjoint(arr2)


# Sample Inputs and Outputs
arr1 = [1, 2, 2, 3, 4, 5]
arr2 = [2, 2, 4, 6, 7]

print("Array 1:", arr1)
print("Array 2:", arr2)

print("Using Brute Force:",
      intersection_brute_force(arr1, arr2))

print("Using Sets:",
      intersection_sets(arr1, arr2))

print("Using Built-in Intersection:",
      intersection_builtin(arr1, arr2))

print("Using Hash Map:",
      intersection_hashmap(arr1, arr2))

print("Using Two Pointers:",
      intersection_two_pointers(arr1, arr2))

print("Intersection With Duplicates:",
      intersection_with_duplicates(arr1, arr2))

print("Union:",
      array_union(arr1, arr2))

print("Array Difference:",
      array_difference(arr1, arr2))

print("Symmetric Difference:",
      symmetric_difference(arr1, arr2))

print("Are Disjoint:",
      are_disjoint(arr1, arr2))


# Test Cases
for find_intersection in (
    intersection_brute_force,
    intersection_sets,
    intersection_builtin,
    intersection_hashmap,
    intersection_two_pointers
):
    assert find_intersection(
        [1, 2, 3], [2, 3, 4]
    ) == [2, 3]

    assert find_intersection(
        [1, 2, 2, 3], [2, 2, 4]
    ) == [2]

    assert find_intersection(
        [], []
    ) == []

    assert find_intersection(
        [1, 2, 3], []
    ) == []

    assert find_intersection(
        [1, 2], [3, 4]
    ) == []

    assert find_intersection(
        [1, 2, 3], [1, 2, 3]
    ) == [1, 2, 3]

    assert find_intersection(
        [-3, -2, -1], [-2, -1, 0]
    ) == [-2, -1]

    assert find_intersection(
        [0, 0, 0], [0, 0]
    ) == [0]

    assert find_intersection(
        [5], [5]
    ) == [5]

    assert find_intersection(
        [5], [6]
    ) == []

    assert find_intersection(
        [9, 5, 3, 1], [5, 9, 2]
    ) == [5, 9]

    # Verify original arrays are unchanged.
    original1 = [3, 2, 1]
    original2 = [2, 1, 4]

    find_intersection(original1, original2)

    assert original1 == [3, 2, 1]
    assert original2 == [2, 1, 4]


# Duplicate Intersection Tests
assert intersection_with_duplicates(
    [1, 2, 2, 3], [2, 2, 4]
) == [2, 2]

assert intersection_with_duplicates(
    [1, 1, 1], [1, 1]
) == [1, 1]

assert intersection_with_duplicates(
    [], [1, 2]
) == []


# Union Tests
assert array_union(
    [1, 2, 3], [2, 3, 4]
) == [1, 2, 3, 4]


# Difference Tests
assert array_difference(
    [1, 2, 3], [2, 4]
) == [1, 3]


# Symmetric Difference Tests
assert symmetric_difference(
    [1, 2, 3], [2, 3, 4]
) == [1, 4]


# Disjoint Array Tests
assert are_disjoint([1, 2], [3, 4]) is True
assert are_disjoint([1, 2], [2, 3]) is False

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept two arrays as input.
# Step 2: Convert the arrays into sets.
# Step 3: Find their common elements.
# Step 4: Remove duplicate elements.
# Step 5: Sort the resulting intersection.
# Step 6: Return the final result.


# Complexity Analysis:
# n = length of first array
# m = length of second array
# k = number of unique common elements
# r = number of common elements with duplicates

# Method 1 - Brute Force:
# Average Time: O(n*m + k log k)
# Space: O(k)

# Method 2 - Sets:
# Average Time: O(n + m + k log k)
# Space: O(n + m)

# Method 3 - Built-in Intersection:
# Average Time: O(n + m + k log k)
# Space: O(n + k)

# Method 4 - Hash Map:
# Average Time: O(n + m + k log k)
# Space: O(n + k)

# Method 5 - Two Pointers:
# Time: O(n log n + m log m + n + m)
# Space: O(n + m)

# If arrays are already sorted, the two-pointer
# traversal takes O(n + m) time.

# Method 6 - Counter:
# Average Time: O(n + m + r log r)
# Space: O(n + m + r)

# Assumptions:
# Input arrays contain integers.
# Unique intersection is returned in sorted order.
# Original arrays are not modified.
# Empty arrays are supported.

# Recommended Interview Approach:
# Sets or Hash Map
