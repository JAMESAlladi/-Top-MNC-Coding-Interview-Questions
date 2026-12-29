# Company: Cognizant (Interview Practice)
# Day 05 - Question 07
# Question: Merge Sort
# Difficulty: Medium

# Problem Statement:
# Sort an array using the Merge Sort algorithm.


# Helper Function: Merge Two Sorted Arrays
def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Method 1: Recursive Merge Sort
def merge_sort_recursive(arr):
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2

    left = merge_sort_recursive(arr[:mid])
    right = merge_sort_recursive(arr[mid:])

    return merge(left, right)


# Method 2: Iterative Merge Sort
# Bottom-Up Approach
def merge_sort_iterative(arr):
    result = arr[:]
    n = len(result)
    width = 1

    while width < n:

        for start in range(0, n, 2 * width):

            mid = min(start + width, n)
            end = min(start + 2 * width, n)

            result[start:end] = merge(
                result[start:mid],
                result[mid:end]
            )

        width *= 2

    return result


# Method 3: Merge Sort in Descending Order
def merge_sort_descending(arr):
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2

    left = merge_sort_descending(arr[:mid])
    right = merge_sort_descending(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] >= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Method 4: Merge Sort With Auxiliary Array
# Modifies the original array
def merge_sort_inplace(arr):
    temp = [0] * len(arr)

    def sort(start, end):

        if start >= end:
            return

        mid = (start + end) // 2

        sort(start, mid)
        sort(mid + 1, end)

        i = start
        j = mid + 1
        k = start

        while i <= mid and j <= end:

            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                j += 1

            k += 1

        while i <= mid:
            temp[k] = arr[i]
            i += 1
            k += 1

        while j <= end:
            temp[k] = arr[j]
            j += 1
            k += 1

        for index in range(start, end + 1):
            arr[index] = temp[index]

    sort(0, len(arr) - 1)

    return arr


# Method 5: Optimized Merge Sort
# Skip merging when subarrays are already ordered
def merge_sort_optimized(arr):
    result = arr[:]
    temp = [0] * len(result)

    def sort(start, end):

        if start >= end:
            return

        mid = (start + end) // 2

        sort(start, mid)
        sort(mid + 1, end)

        # Already sorted: skip merging
        if result[mid] <= result[mid + 1]:
            return

        i = start
        j = mid + 1
        k = start

        while i <= mid and j <= end:

            if result[i] <= result[j]:
                temp[k] = result[i]
                i += 1
            else:
                temp[k] = result[j]
                j += 1

            k += 1

        while i <= mid:
            temp[k] = result[i]
            i += 1
            k += 1

        while j <= end:
            temp[k] = result[j]
            j += 1
            k += 1

        for index in range(start, end + 1):
            result[index] = temp[index]

    sort(0, len(result) - 1)

    return result


# Method 6: Python Built-in Sorting
# Comparison method, not Merge Sort
def sort_builtin(arr):
    return sorted(arr)


# Additional Function:
# Check Whether an Array Is Sorted
def is_sorted(arr):
    return all(
        arr[i] <= arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Record Merge Sort Steps
def merge_sort_steps(arr):
    steps = []

    def sort(items):

        if len(items) <= 1:
            return items[:]

        mid = len(items) // 2

        left = sort(items[:mid])
        right = sort(items[mid:])

        result = merge(left, right)

        steps.append({
            "left": left,
            "right": right,
            "merged": result
        })

        return result

    sorted_arr = sort(arr)

    return sorted_arr, steps


# Additional Function:
# Count Inversions Using Merge Sort
def count_inversions(arr):

    def sort(items):

        if len(items) <= 1:
            return items[:], 0

        mid = len(items) // 2

        left, left_count = sort(items[:mid])
        right, right_count = sort(items[mid:])

        result = []
        i = 0
        j = 0

        inversions = left_count + right_count

        while i < len(left) and j < len(right):

            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

                inversions += len(left) - i

        result.extend(left[i:])
        result.extend(right[j:])

        return result, inversions

    return sort(arr)[1]


# Sample Inputs and Outputs
arr = [38, 27, 43, 3, 9, 82, 10]

print("Original Array:", arr)

print("Recursive Merge Sort:",
      merge_sort_recursive(arr))

print("Iterative Merge Sort:",
      merge_sort_iterative(arr))

print("Descending Merge Sort:",
      merge_sort_descending(arr))

print("In-place Merge Sort:",
      merge_sort_inplace(arr[:]))

print("Optimized Merge Sort:",
      merge_sort_optimized(arr))

print("Built-in Sorting:",
      sort_builtin(arr))

print("Is Original Array Sorted:",
      is_sorted(arr))

print("Is Result Sorted:",
      is_sorted(merge_sort_recursive(arr)))

print("Inversion Count:",
      count_inversions(arr))


# Display Merge Sort Steps
result, steps = merge_sort_steps(
    [38, 27, 43, 3]
)

print("\nMerge Sort Steps:")

for index, step in enumerate(steps, start=1):
    print(
        f"Step {index}: "
        f"{step['left']} + "
        f"{step['right']} = "
        f"{step['merged']}"
    )

print("Final Sorted Array:", result)


# Test Cases
for sort_array in (
    merge_sort_recursive,
    merge_sort_iterative,
    merge_sort_optimized,
    sort_builtin
):
    assert sort_array(
        [38, 27, 43, 3, 9, 82, 10]
    ) == [3, 9, 10, 27, 38, 43, 82]

    assert sort_array(
        [5, 4, 3, 2, 1]
    ) == [1, 2, 3, 4, 5]

    assert sort_array(
        [1, 2, 3, 4, 5]
    ) == [1, 2, 3, 4, 5]

    assert sort_array(
        [4, 2, 4, 1, 3]
    ) == [1, 2, 3, 4, 4]

    assert sort_array(
        [-3, 5, -1, 0]
    ) == [-3, -1, 0, 5]

    assert sort_array([5]) == [5]
    assert sort_array([]) == []
    assert sort_array([2, 2, 2]) == [2, 2, 2]
    assert sort_array([2, 1]) == [1, 2]

    # Verify original array remains unchanged
    original = [3, 1, 2]
    original_copy = original[:]

    assert sort_array(original) == [1, 2, 3]
    assert original == original_copy


# Descending Sort Tests
assert merge_sort_descending(
    [3, 1, 5, 2, 4]
) == [5, 4, 3, 2, 1]

assert merge_sort_descending([]) == []

assert merge_sort_descending(
    [-3, 0, -1]
) == [0, -1, -3]


# In-place Sorting Tests
original = [5, 3, 1, 4, 2]

sorted_result = merge_sort_inplace(original)

assert original == [1, 2, 3, 4, 5]
assert sorted_result is original

assert merge_sort_inplace([]) == []
assert merge_sort_inplace([5]) == [5]

assert merge_sort_inplace(
    [3, -1, 3, 0]
) == [-1, 0, 3, 3]


# Merge Function Tests
assert merge(
    [1, 3, 5],
    [2, 4, 6]
) == [1, 2, 3, 4, 5, 6]

assert merge([], [1, 2]) == [1, 2]
assert merge([1, 2], []) == [1, 2]
assert merge([], []) == []


# Sorted Array Tests
assert is_sorted([1, 2, 3]) is True
assert is_sorted([3, 2, 1]) is False
assert is_sorted([]) is True
assert is_sorted([1]) is True


# Inversion Count Tests
assert count_inversions([2, 4, 1, 3, 5]) == 3
assert count_inversions([5, 4, 3, 2, 1]) == 10
assert count_inversions([1, 2, 3, 4, 5]) == 0
assert count_inversions([2, 2, 2]) == 0
assert count_inversions([]) == 0


# Merge Steps Tests
result, steps = merge_sort_steps([4, 3, 2, 1])

assert result == [1, 2, 3, 4]
assert len(steps) == 3

print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Accept an array of integers.
# Step 2: Find the middle index.
# Step 3: Divide the array into two halves.
# Step 4: Recursively sort the left half.
# Step 5: Recursively sort the right half.
# Step 6: Merge both sorted halves.
# Step 7: Return the sorted array.


# Complexity Analysis:
# n = number of elements

# Method 1 - Recursive Merge Sort:
# Best Time: O(n log n)
# Average Time: O(n log n)
# Worst Time: O(n log n)
# Auxiliary Space: O(n)

# Method 2 - Iterative Merge Sort:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 3 - Descending Merge Sort:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 4 - In-place Modification:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)
# Modifies input but still requires a buffer.

# Method 5 - Optimized Merge Sort:
# Best Time: O(n)
# Average Time: O(n log n)
# Worst Time: O(n log n)
# Auxiliary Space: O(n)

# Method 6 - Python Built-in Sorting:
# Best Time: O(n)
# Worst Time: O(n log n)
# Auxiliary Space: O(n)

# Inversion Counting:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Merge Step Recording:
# Time Complexity: O(n log n)
# Space Complexity: O(n log n)
# Includes all recorded intermediate arrays.

# Assumptions:
# Input is a list of integers.
# Duplicate values are supported.
# Negative integers are supported.
# Empty arrays return empty arrays.
# Only the in-place method modifies the input.

# Recommended Interview Approach:
# Recursive Merge Sort
