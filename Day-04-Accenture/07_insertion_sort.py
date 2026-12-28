# Company: Accenture (Interview Practice)
# Day 04 - Question 07
# Question: Insertion Sort
# Difficulty: Easy

# Problem Statement:
# Sort an array using the Insertion Sort algorithm.

from bisect import bisect_right


# Method 1: Standard Insertion Sort
def insertion_sort(numbers):
    arr = numbers.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Method 2: Insertion Sort in Descending Order
def insertion_sort_descending(numbers):
    arr = numbers.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Method 3: In-Place Insertion Sort
def insertion_sort_inplace(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Method 4: Recursive Insertion Sort
def insertion_sort_recursive(numbers):
    arr = numbers.copy()

    def sort(n):
        if n <= 1:
            return

        sort(n - 1)

        key = arr[n - 1]
        j = n - 2

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    sort(len(arr))

    return arr


# Method 5: Binary Insertion Sort
def binary_insertion_sort(numbers):
    arr = numbers.copy()

    for i in range(1, len(arr)):
        key = arr[i]

        position = bisect_right(
            arr, key, 0, i
        )

        j = i

        while j > position:
            arr[j] = arr[j - 1]
            j -= 1

        arr[position] = key

    return arr


# Method 6: Python Built-in Sorting
# Used for comparison.
def builtin_sort(numbers):
    return sorted(numbers)


# Additional Function:
# Check Whether an Array Is Sorted
def is_sorted(arr):
    return all(
        arr[i] <= arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Display Insertion Sort Steps
def insertion_sort_steps(numbers):
    arr = numbers.copy()

    print("Initial Array:", arr)

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

        print(f"Pass {i}: {arr}")

    return arr


# Sample Inputs and Outputs
numbers = [12, 11, 13, 5, 6]

print("Original Array:", numbers)

print("Standard Insertion Sort:",
      insertion_sort(numbers))

print("Descending Insertion Sort:",
      insertion_sort_descending(numbers))

print("In-Place Insertion Sort:",
      insertion_sort_inplace(numbers.copy()))

print("Recursive Insertion Sort:",
      insertion_sort_recursive(numbers))

print("Binary Insertion Sort:",
      binary_insertion_sort(numbers))

print("Built-in Sorting:",
      builtin_sort(numbers))

print("Is Original Array Sorted:",
      is_sorted(numbers))

print("\nInsertion Sort Steps:")
insertion_sort_steps(numbers)


# Test Cases
for sort_array in (
    insertion_sort,
    insertion_sort_recursive,
    binary_insertion_sort,
    builtin_sort
):
    assert sort_array(
        [12, 11, 13, 5, 6]
    ) == [5, 6, 11, 12, 13]

    assert sort_array([]) == []
    assert sort_array([1]) == [1]

    assert sort_array(
        [5, 4, 3, 2, 1]
    ) == [1, 2, 3, 4, 5]

    assert sort_array(
        [1, 2, 3, 4, 5]
    ) == [1, 2, 3, 4, 5]

    assert sort_array(
        [3, 1, 3, 2, 1]
    ) == [1, 1, 2, 3, 3]

    assert sort_array(
        [-5, -1, -10, 0]
    ) == [-10, -5, -1, 0]

    assert sort_array(
        [0, 0, 0]
    ) == [0, 0, 0]

    assert sort_array(
        [10, -5, 20, -10]
    ) == [-10, -5, 10, 20]

    assert sort_array(
        [2, 1]
    ) == [1, 2]

    # Verify original array is unchanged.
    original = [3, 2, 1]
    sort_array(original)

    assert original == [3, 2, 1]


# Descending Sort Tests
assert insertion_sort_descending(
    [1, 5, 3, 2, 4]
) == [5, 4, 3, 2, 1]

assert insertion_sort_descending([]) == []


# In-Place Sorting Tests
arr = [5, 3, 1, 4, 2]

result = insertion_sort_inplace(arr)

assert arr == [1, 2, 3, 4, 5]
assert result is arr

assert insertion_sort_inplace([]) == []


# Sorted Array Tests
assert is_sorted([1, 2, 3]) is True
assert is_sorted([3, 2, 1]) is False
assert is_sorted([]) is True
assert is_sorted([1]) is True

print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Consider the first element sorted.
# Step 2: Select the next element as the key.
# Step 3: Compare the key with previous elements.
# Step 4: Shift larger elements to the right.
# Step 5: Insert the key into its correct position.
# Step 6: Repeat until the entire array is sorted.


# Complexity Analysis:

# Standard Insertion Sort:
# Best-case Time Complexity: O(n)
# Average-case Time Complexity: O(n^2)
# Worst-case Time Complexity: O(n^2)
# Space Complexity: O(n), including copied array.

# In-Place Insertion Sort:
# Best-case Time Complexity: O(n)
# Average-case Time Complexity: O(n^2)
# Worst-case Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Recursive Insertion Sort:
# Best-case Time Complexity: O(n)
# Worst-case Time Complexity: O(n^2)
# Space Complexity: O(n)

# Binary Insertion Sort:
# Best-case Time Complexity: O(n log n)
# Worst-case Time Complexity: O(n^2)
# Space Complexity: O(n), including copied array.
# Binary search reduces comparisons,
# but shifting elements still takes time.

# Python Built-in Sorting:
# Best-case Time Complexity: O(n)
# Worst-case Time Complexity: O(n log n)
# Space Complexity: O(n)

# Properties of Insertion Sort:
# Stable: Yes
# Adaptive: Yes
# In-place: Yes, when modifying the original array.
# Suitable for small and nearly sorted arrays.

# Assumptions:
# Input is a list of integers.
# Sorting is ascending unless otherwise specified.
# Empty arrays and duplicate values are supported.

# Recommended Interview Approach:
# Standard In-Place Insertion Sort
