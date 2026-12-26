# Company: Wipro (Interview Practice)
# Question 07: Selection Sort
# Difficulty: Easy

# Problem Statement:
# Sort an array using the Selection Sort
# algorithm in ascending and descending order.


# Method 1: Ascending Selection Sort
def selection_sort_ascending(numbers):
    result = numbers.copy()
    n = len(result)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if result[j] < result[min_index]:
                min_index = j

        result[i], result[min_index] = (
            result[min_index], result[i]
        )

    return result


# Method 2: Descending Selection Sort
def selection_sort_descending(numbers):
    result = numbers.copy()
    n = len(result)

    for i in range(n - 1):
        max_index = i

        for j in range(i + 1, n):
            if result[j] > result[max_index]:
                max_index = j

        result[i], result[max_index] = (
            result[max_index], result[i]
        )

    return result


# Method 3: In-Place Selection Sort
def selection_sort_inplace(numbers):
    n = len(numbers)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j

        # Avoid unnecessary swaps
        if min_index != i:
            numbers[i], numbers[min_index] = (
                numbers[min_index], numbers[i]
            )

    return numbers


# Method 4: Recursive Selection Sort
def selection_sort_recursive(numbers):
    result = numbers.copy()

    def sort(start):
        if start >= len(result) - 1:
            return

        min_index = start

        for j in range(start + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j

        result[start], result[min_index] = (
            result[min_index], result[start]
        )

        sort(start + 1)

    sort(0)

    return result


# Method 5: Python Built-in Sorting
# Used for comparison with Selection Sort.
def builtin_sort(numbers):
    return sorted(numbers)


# Sample Inputs and Outputs
numbers = [64, 25, 12, 22, 11]

print("Original Array:", numbers)

print("Ascending Selection Sort:",
      selection_sort_ascending(numbers))

print("Descending Selection Sort:",
      selection_sort_descending(numbers))

print("In-Place Selection Sort:",
      selection_sort_inplace(numbers.copy()))

print("Recursive Selection Sort:",
      selection_sort_recursive(numbers))

print("Using Built-in Sorting:",
      builtin_sort(numbers))


# Test Cases
for sort_array in (
    selection_sort_ascending,
    selection_sort_inplace,
    selection_sort_recursive,
    builtin_sort
):
    assert sort_array(
        [64, 25, 12, 22, 11]
    ) == [11, 12, 22, 25, 64]

    assert sort_array([]) == []
    assert sort_array([10]) == [10]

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
        [-5, 3, -2, 0]
    ) == [-5, -2, 0, 3]

    assert sort_array(
        [7, 7, 7]
    ) == [7, 7, 7]

    assert sort_array(
        [100, 10, 50]
    ) == [10, 50, 100]


# Descending Order Tests
assert selection_sort_descending(
    [1, 5, 3, 2, 4]
) == [5, 4, 3, 2, 1]

assert selection_sort_descending([]) == []

assert selection_sort_descending(
    [-3, -1, -2]
) == [-1, -2, -3]


# Verify In-Place Sorting
original = [5, 3, 1, 4, 2]
result = selection_sort_inplace(original)

assert result is original
assert original == [1, 2, 3, 4, 5]

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Start from the first element.
# Step 2: Find the minimum unsorted element.
# Step 3: Swap it with the current element.
# Step 4: Move to the next position.
# Step 5: Repeat until the array is sorted.


# Complexity Analysis:

# Selection Sort:
# Best Case: O(n^2)
# Average Case: O(n^2)
# Worst Case: O(n^2)

# Ascending and Descending Methods:
# Space Complexity: O(n), due to copying.

# In-Place Selection Sort:
# Auxiliary Space Complexity: O(1)

# Recursive Selection Sort:
# Space Complexity: O(n)

# Python Built-in Sorting:
# Best Case: O(n)
# Average Case: O(n log n)
# Worst Case: O(n log n)
# Space Complexity: O(n)

# Selection Sort Properties:
# In-place algorithm: Yes, when no copy is used.
# Stable algorithm: No, standard swap-based version.
# Maximum swaps: n - 1.

# Recommended Interview Approach:
# In-Place Selection Sort
