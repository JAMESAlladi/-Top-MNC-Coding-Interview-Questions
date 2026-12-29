
# Company: Capgemini (Interview Practice)
# Day 06 - Question 06
# Question: Quick Sort Algorithm
# Difficulty: Medium

import random


# Method 1: Recursive Quick Sort
def quick_sort_recursive(arr):

    if len(arr) <= 1:
        return arr[:]

    pivot = arr[len(arr) // 2]

    left = [
        num for num in arr
        if num < pivot
    ]

    middle = [
        num for num in arr
        if num == pivot
    ]

    right = [
        num for num in arr
        if num > pivot
    ]

    return (
        quick_sort_recursive(left)
        + middle
        + quick_sort_recursive(right)
    )


# Lomuto Partition Algorithm
def partition(arr, low, high):

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = (
        arr[high], arr[i + 1]
    )

    return i + 1


# Method 2: In-Place Quick Sort
def quick_sort_inplace(arr):

    def sort(low, high):

        if low < high:

            pivot_index = partition(
                arr, low, high
            )

            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)

    sort(0, len(arr) - 1)

    return arr


# Method 3: Iterative Quick Sort
def quick_sort_iterative(arr):

    result = arr[:]

    if len(result) <= 1:
        return result

    stack = [(0, len(result) - 1)]

    while stack:

        low, high = stack.pop()

        if low < high:

            pivot_index = partition(
                result, low, high
            )

            if low < pivot_index - 1:

                stack.append(
                    (low, pivot_index - 1)
                )

            if pivot_index + 1 < high:

                stack.append(
                    (pivot_index + 1, high)
                )

    return result


# Method 4: Randomized Quick Sort
def quick_sort_randomized(arr):

    result = arr[:]

    def sort(low, high):

        if low < high:

            random_index = random.randint(
                low, high
            )

            result[random_index], result[high] = (
                result[high],
                result[random_index]
            )

            pivot_index = partition(
                result, low, high
            )

            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)

    sort(0, len(result) - 1)

    return result


# Method 5: Descending Quick Sort
def quick_sort_descending(arr):

    if len(arr) <= 1:
        return arr[:]

    pivot = arr[len(arr) // 2]

    greater = [
        num for num in arr
        if num > pivot
    ]

    equal = [
        num for num in arr
        if num == pivot
    ]

    smaller = [
        num for num in arr
        if num < pivot
    ]

    return (
        quick_sort_descending(greater)
        + equal
        + quick_sort_descending(smaller)
    )


# Method 6: Three-Way In-Place Quick Sort
# Efficient for arrays with many duplicates
def quick_sort_three_way(arr):

    result = arr[:]

    def sort(low, high):

        if low >= high:
            return

        pivot = result[low]

        lt = low
        i = low
        gt = high

        while i <= gt:

            if result[i] < pivot:

                result[lt], result[i] = (
                    result[i], result[lt]
                )

                lt += 1
                i += 1

            elif result[i] > pivot:

                result[i], result[gt] = (
                    result[gt], result[i]
                )

                gt -= 1

            else:

                i += 1

        sort(low, lt - 1)
        sort(gt + 1, high)

    sort(0, len(result) - 1)

    return result


# Method 7: Python Built-in Sorting
# Comparison only - Python uses Timsort
def builtin_sort(arr):

    return sorted(arr)


# Additional Function:
# Check Whether an Array Is Sorted
def is_sorted(arr):

    return all(
        arr[i] <= arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Record Quick Sort Partition Steps
def quick_sort_steps(arr):

    result = arr[:]
    steps = []

    def sort(low, high):

        if low < high:

            pivot = result[high]

            pivot_index = partition(
                result, low, high
            )

            steps.append({
                "pivot": pivot,
                "pivot_index": pivot_index,
                "array": result[:]
            })

            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)

    sort(0, len(result) - 1)

    return steps


# Additional Function:
# Count Comparisons and Swaps
def quick_sort_statistics(arr):

    result = arr[:]

    comparisons = 0
    swaps = 0

    def swap(i, j):

        nonlocal swaps

        if i != j:

            result[i], result[j] = (
                result[j], result[i]
            )

            swaps += 1

    def sort(low, high):

        nonlocal comparisons

        if low >= high:
            return

        pivot = result[high]
        i = low - 1

        for j in range(low, high):

            comparisons += 1

            if result[j] <= pivot:

                i += 1
                swap(i, j)

        swap(i + 1, high)

        pivot_index = i + 1

        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, len(result) - 1)

    return {
        "original_array": arr[:],
        "sorted_array": result,
        "comparisons": comparisons,
        "swaps": swaps
    }


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [10, 7, 8, 9, 1, 5]

    print("Original Array:", numbers)

    print("Recursive Quick Sort:",
          quick_sort_recursive(numbers))

    print("In-Place Quick Sort:",
          quick_sort_inplace(numbers[:]))

    print("Iterative Quick Sort:",
          quick_sort_iterative(numbers))

    print("Randomized Quick Sort:",
          quick_sort_randomized(numbers))

    print("Descending Quick Sort:",
          quick_sort_descending(numbers))

    print("Three-Way Quick Sort:",
          quick_sort_three_way(numbers))

    print("Built-in Sorting:",
          builtin_sort(numbers))

    print("Is Original Array Sorted:",
          is_sorted(numbers))

    print("Is Result Sorted:",
          is_sorted(quick_sort_recursive(numbers)))

    print("Sorting Statistics:",
          quick_sort_statistics(numbers))

    print("\nPartition Steps:")

    for step in quick_sort_steps(numbers):
        print(step)


    # Test Cases
    test_cases = [
        (
            [10, 7, 8, 9, 1, 5],
            [1, 5, 7, 8, 9, 10]
        ),
        (
            [5, 4, 3, 2, 1],
            [1, 2, 3, 4, 5]
        ),
        (
            [1, 2, 3, 4, 5],
            [1, 2, 3, 4, 5]
        ),
        (
            [4, 2, 4, 1, 2],
            [1, 2, 2, 4, 4]
        ),
        (
            [-5, 3, -2, 0],
            [-5, -2, 0, 3]
        ),
        (
            [7, 7, 7, 7],
            [7, 7, 7, 7]
        ),
        ([1], [1]),
        ([], []),
        ([2, 1], [1, 2]),
        ([0, -1, 1], [-1, 0, 1]),
        (
            [100, 10, 50, 20],
            [10, 20, 50, 100]
        )
    ]


    # Test All Ascending Methods
    for sort_function in (
        quick_sort_recursive,
        quick_sort_inplace,
        quick_sort_iterative,
        quick_sort_randomized,
        quick_sort_three_way,
        builtin_sort
    ):

        for original, expected in test_cases:

            assert sort_function(
                original[:]
            ) == expected


    # Descending Sort Tests
    assert quick_sort_descending(
        [5, 1, 3, 2, 4]
    ) == [5, 4, 3, 2, 1]

    assert quick_sort_descending([]) == []

    assert quick_sort_descending(
        [2, 1, 2]
    ) == [2, 2, 1]


    # Original Array Preservation Tests
    for sort_function in (
        quick_sort_recursive,
        quick_sort_iterative,
        quick_sort_randomized,
        quick_sort_three_way,
        quick_sort_descending,
        builtin_sort
    ):

        original = [3, 1, 2]

        sort_function(original)

        assert original == [3, 1, 2]


    # In-Place Sorting Test
    original = [3, 1, 2]

    result = quick_sort_inplace(original)

    assert original == [1, 2, 3]
    assert result is original


    # Partition Test
    original = [10, 7, 8, 9, 1, 5]

    index = partition(
        original, 0, len(original) - 1
    )

    assert index == 1
    assert original[index] == 5

    assert all(
        value <= 5
        for value in original[:index]
    )

    assert all(
        value > 5
        for value in original[index + 1:]
    )


    # Sorted Array Tests
    assert is_sorted([1, 2, 3]) is True
    assert is_sorted([3, 2, 1]) is False
    assert is_sorted([1, 1, 2]) is True
    assert is_sorted([]) is True
    assert is_sorted([5]) is True


    # Algorithm Steps Tests
    steps = quick_sort_steps(numbers)

    assert steps[0]["pivot"] == 5
    assert steps[0]["pivot_index"] == 1

    assert steps[-1]["array"] == [
        1, 5, 7, 8, 9, 10
    ]

    assert quick_sort_steps([]) == []


    # Statistics Tests
    stats = quick_sort_statistics(numbers)

    assert stats["sorted_array"] == [
        1, 5, 7, 8, 9, 10
    ]

    assert stats["comparisons"] == 11
    assert stats["swaps"] == 5


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        sample = [
            rng.randint(-100, 100)
            for _ in range(rng.randint(0, 50))
        ]

        expected = sorted(sample)

        assert quick_sort_recursive(
            sample
        ) == expected

        assert quick_sort_inplace(
            sample[:]
        ) == expected

        assert quick_sort_iterative(
            sample
        ) == expected

        assert quick_sort_randomized(
            sample
        ) == expected

        assert quick_sort_three_way(
            sample
        ) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Select a pivot element.
# Step 2: Partition the array.
# Step 3: Place smaller elements on the left.
# Step 4: Place greater elements on the right.
# Step 5: Recursively sort both partitions.
# Step 6: Stop when a partition has at most
# one element.


# Complexity Analysis:

# Recursive List-Based Quick Sort:
# Average Time: O(n log n)
# Worst Time: O(n^2)
# Average Peak Space: O(n)
# Worst Peak Space: O(n^2)

# In-Place Recursive Quick Sort:
# Average Time: O(n log n)
# Worst Time: O(n^2)
# Average Stack Space: O(log n)
# Worst Stack Space: O(n)

# Iterative Quick Sort:
# Average Time: O(n log n)
# Worst Time: O(n^2)
# Auxiliary Space: O(n)
# Includes the copied input array.

# Randomized Quick Sort:
# Expected Time: O(n log n) for distinct keys
# Worst Time: O(n^2)
# Auxiliary Space: O(n)
# Includes the copied input array.
# Duplicate-heavy inputs can still cause
# poor Lomuto partition performance.

# Three-Way Quick Sort:
# Average Time: O(n log n)
# Worst Time: O(n^2)
# All Equal Elements: O(n)
# Auxiliary Space: O(n)
# Includes the copied input array.

# Python Built-in Sorting:
# Best Time: O(n)
# Worst Time: O(n log n)
# Auxiliary Space: O(n)


# Assumptions:
# Inputs are lists of integers.
# Duplicate and negative values are supported.
# Empty arrays return empty arrays.
# Only quick_sort_inplace modifies its input.
# Recursive methods may encounter Python's
# recursion limit for highly unbalanced inputs.

# Recommended Interview Approach:
# In-Place Quick Sort with Lomuto Partition
# or Three-Way Partition for many duplicates.
