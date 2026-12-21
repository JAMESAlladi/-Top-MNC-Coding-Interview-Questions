# Company: Infosys (Interview Practice)
# Question 08: Merge Two Sorted Arrays
# Difficulty: Medium

# Problem Statement:
# Merge two sorted arrays into a single
# sorted array in ascending order.

# Example:
# Array 1: [1, 3, 5, 7]
# Array 2: [2, 4, 6, 8]
# Output: [1, 2, 3, 4, 5, 6, 7, 8]

import heapq


# Method 1: Using Built-in Sorting
def merge_using_sorting(arr1, arr2):
    return sorted(arr1 + arr2)


# Method 2: Two-Pointer Algorithm
def merge_using_pointers(arr1, arr2):
    result = []

    i = 0
    j = 0

    while i < len(arr1) and j < len(arr2):

        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1

        else:
            result.append(arr2[j])
            j += 1

    # Add remaining elements
    while i < len(arr1):
        result.append(arr1[i])
        i += 1

    while j < len(arr2):
        result.append(arr2[j])
        j += 1

    return result


# Method 3: Using Heapq
def merge_using_heapq(arr1, arr2):
    return list(heapq.merge(arr1, arr2))


# Sample Inputs and Outputs
arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]

print("First Array:", arr1)
print("Second Array:", arr2)

print("Using Sorting:",
      merge_using_sorting(arr1, arr2))

print("Using Two Pointers:",
      merge_using_pointers(arr1, arr2))

print("Using Heapq:",
      merge_using_heapq(arr1, arr2))


# Test Cases
for merge in (
    merge_using_sorting,
    merge_using_pointers,
    merge_using_heapq
):
    assert merge([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge([], [1, 2]) == [1, 2]
    assert merge([1, 2], []) == [1, 2]
    assert merge([], []) == []
    assert merge([1, 1], [1, 1]) == [1, 1, 1, 1]
    assert merge([-5, -2], [-3, 0]) == [-5, -3, -2, 0]
    assert merge([1, 2], [3, 4, 5]) == [1, 2, 3, 4, 5]
    assert merge([10], [5]) == [5, 10]

print("All test cases passed!")


# Explanation:
# Method 1 combines both arrays and sorts
# the resulting list.

# Method 2 uses two pointers to compare
# elements from both arrays.

# The smaller element is added to the
# result, and its pointer moves forward.

# Method 3 uses Python's heapq.merge()
# function to merge sorted sequences.

# Method 1 - Built-in Sorting:
# General Worst Case: O((n + m) log(n + m))
# For two sorted lists, Python's adaptive
# sorting can merge them in O(n + m) time.
# Space Complexity: O(n + m)

# Method 2 - Two Pointers:
# Time Complexity: O(n + m)
# Output Space: O(n + m)
# Auxiliary Space: O(1)

# Method 3 - Heapq:
# Time Complexity: O(n + m)
# Output Space: O(n + m)
# Auxiliary Space: O(1) for two arrays

# Assumption:
# Both input arrays are sorted in
# ascending order.

# Duplicate elements are preserved.

# Recommended Interview Approach:
# Two-Pointer Algorithm
