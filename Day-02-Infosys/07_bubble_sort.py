# Company: Infosys (Interview Practice)
# Question 07: Bubble Sort Algorithm
# Difficulty: Easy-Medium

# Problem Statement:
# Sort an array in ascending order
# using the Bubble Sort algorithm.

# Example:
# Input: [64, 34, 25, 12, 22, 11, 90]
# Output: [11, 12, 22, 25, 34, 64, 90]


# Method 1: Basic Bubble Sort
def bubble_sort(numbers):
    arr = numbers.copy()
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# Method 2: Optimized Bubble Sort
def optimized_bubble_sort(numbers):
    arr = numbers.copy()
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# Method 3: Python Built-in Sorting
def builtin_sort(numbers):
    return sorted(numbers)


# Sample Inputs and Outputs
numbers = [64, 34, 25, 12, 22, 11, 90]

print("Original Array:", numbers)

print("Basic Bubble Sort:",
      bubble_sort(numbers))

print("Optimized Bubble Sort:",
      optimized_bubble_sort(numbers))

print("Built-in Sorting:",
      builtin_sort(numbers))


# Test Cases
for sort_array in (
    bubble_sort,
    optimized_bubble_sort,
    builtin_sort
):
    assert sort_array([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
    assert sort_array([1, 2, 3]) == [1, 2, 3]
    assert sort_array([3, 2, 1]) == [1, 2, 3]
    assert sort_array([]) == []
    assert sort_array([10]) == [10]
    assert sort_array([5, 5, 5]) == [5, 5, 5]
    assert sort_array([-3, 0, -1]) == [-3, -1, 0]
    assert sort_array([4, 2, 4, 1]) == [1, 2, 4, 4]

print("All test cases passed!")


# Explanation:
# Bubble Sort compares adjacent elements
# and swaps them if they are in the wrong order.

# After each pass, the largest remaining
# element moves to its correct position.

# Optimized Bubble Sort stops early when
# no swaps occur during a complete pass.

# Method 1 - Basic Bubble Sort:
# Best Case: O(n^2)
# Average Case: O(n^2)
# Worst Case: O(n^2)

# Method 2 - Optimized Bubble Sort:
# Best Case: O(n)
# Average Case: O(n^2)
# Worst Case: O(n^2)

# Method 3 - Python Built-in Sorting:
# Best Case: O(n)
# Worst Case: O(n log n)

# Space Complexity:
# All implementations use O(n) space
# because they return a new list.

# In-place Bubble Sort uses O(1)
# auxiliary space without copying.

# Recommended Interview Approach:
# Optimized Bubble Sort
