
# Company: HCLTech (Interview Practice)
# Day 07 - Question 06
# Question: Heap Sort
# Difficulty: Medium

import heapq
import random


# Helper Function:
# Recursive Max Heapify
def heapify(arr, n, i):

    largest = i

    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:

        arr[i], arr[largest] = (
            arr[largest], arr[i]
        )

        heapify(arr, n, largest)


# Helper Function:
# Iterative Max Heapify
def heapify_iterative(arr, n, i):

    while True:

        largest = i

        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and arr[left] > arr[largest]:
            largest = left

        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest == i:
            break

        arr[i], arr[largest] = (
            arr[largest], arr[i]
        )

        i = largest


# Method 1: Recursive Heap Sort
def heap_sort_recursive(nums):

    arr = nums.copy()

    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):

        heapify(arr, n, i)

    # Extract elements from heap
    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        heapify(arr, i, 0)

    return arr


# Method 2: Iterative Heap Sort
def heap_sort_iterative(nums):

    arr = nums.copy()

    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):

        heapify_iterative(arr, n, i)

    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        heapify_iterative(arr, i, 0)

    return arr


# Method 3: In-place Heap Sort
# Recommended Interview Approach
def heap_sort_inplace(arr):

    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):

        heapify_iterative(arr, n, i)

    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        heapify_iterative(arr, i, 0)

    return arr


# Method 4: Using Python heapq
def heap_sort_heapq(nums):

    heap = nums.copy()

    heapq.heapify(heap)

    return [
        heapq.heappop(heap)
        for _ in range(len(heap))
    ]


# Method 5: Using Heap Push and Pop
def heap_sort_push_pop(nums):

    heap = []

    for number in nums:

        heapq.heappush(heap, number)

    result = []

    while heap:

        result.append(
            heapq.heappop(heap)
        )

    return result


# Helper Function:
# Min Heapify
def min_heapify(arr, n, i):

    while True:

        smallest = i

        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and arr[left] < arr[smallest]:
            smallest = left

        if right < n and arr[right] < arr[smallest]:
            smallest = right

        if smallest == i:
            break

        arr[i], arr[smallest] = (
            arr[smallest], arr[i]
        )

        i = smallest


# Method 6: Descending Heap Sort
def heap_sort_descending(nums):

    arr = nums.copy()

    n = len(arr)

    # Build min heap
    for i in range(n // 2 - 1, -1, -1):

        min_heapify(arr, n, i)

    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        min_heapify(arr, i, 0)

    return arr


# Method 7: Built-in Sorting
# Used for comparison
def builtin_sort(nums):

    return sorted(nums)


# Additional Function:
# Build Max Heap
def build_max_heap(nums):

    arr = nums.copy()

    for i in range(len(arr) // 2 - 1, -1, -1):

        heapify_iterative(arr, len(arr), i)

    return arr


# Additional Function:
# Build Min Heap
def build_min_heap(nums):

    arr = nums.copy()

    for i in range(len(arr) // 2 - 1, -1, -1):

        min_heapify(arr, len(arr), i)

    return arr


# Additional Function:
# Validate Max Heap
def is_max_heap(arr):

    for i in range(1, len(arr)):

        parent = (i - 1) // 2

        if arr[i] > arr[parent]:

            return False

    return True


# Additional Function:
# Validate Min Heap
def is_min_heap(arr):

    for i in range(1, len(arr)):

        parent = (i - 1) // 2

        if arr[i] < arr[parent]:

            return False

    return True


# Additional Function:
# Check Sorted Array
def is_sorted(arr):

    return all(
        arr[i] <= arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Find K Largest Elements
def find_k_largest(nums, k):

    if not 0 <= k <= len(nums):

        raise ValueError("Invalid value of k")

    return heapq.nlargest(k, nums)


# Additional Function:
# Find K Smallest Elements
def find_k_smallest(nums, k):

    if not 0 <= k <= len(nums):

        raise ValueError("Invalid value of k")

    return heapq.nsmallest(k, nums)


# Additional Function:
# Record Heap Sort Steps
def heap_sort_steps(nums):

    arr = build_max_heap(nums)

    steps = [{
        "phase": "Build Max Heap",
        "array": arr.copy(),
        "heap_size": len(arr)
    }]

    for i in range(len(arr) - 1, 0, -1):

        extracted = arr[0]

        arr[0], arr[i] = arr[i], arr[0]

        heapify_iterative(arr, i, 0)

        steps.append({
            "phase": "Extract Maximum",
            "extracted": extracted,
            "array": arr.copy(),
            "heap_size": i
        })

    return steps


# Additional Function:
# Heap Sort Statistics
def heap_sort_statistics(nums):

    arr = nums.copy()

    comparisons = 0
    swaps = 0

    def sift_down(n, i):

        nonlocal comparisons, swaps

        while True:

            largest = i

            left = 2 * i + 1
            right = 2 * i + 2

            if left < n:

                comparisons += 1

                if arr[left] > arr[largest]:

                    largest = left

            if right < n:

                comparisons += 1

                if arr[right] > arr[largest]:

                    largest = right

            if largest == i:
                break

            arr[i], arr[largest] = (
                arr[largest], arr[i]
            )

            swaps += 1

            i = largest

    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):

        sift_down(n, i)

    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        swaps += 1

        sift_down(i, 0)

    return {
        "original_array": nums.copy(),
        "sorted_array": arr,
        "comparisons": comparisons,
        "swaps": swaps
    }


# Additional Function:
# Display Heap Sort Details
def heap_sort_details(nums):

    return {
        "original_array": nums.copy(),
        "max_heap": build_max_heap(nums),
        "min_heap": build_min_heap(nums),
        "ascending": heap_sort_iterative(nums),
        "descending": heap_sort_descending(nums),
        "total_elements": len(nums)
    }


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [12, 11, 13, 5, 6, 7]

    print("Original Array:", numbers)

    print("Recursive Heap Sort:",
          heap_sort_recursive(numbers))

    print("Iterative Heap Sort:",
          heap_sort_iterative(numbers))

    print("In-place Heap Sort:",
          heap_sort_inplace(numbers.copy()))

    print("Using Heapq:",
          heap_sort_heapq(numbers))

    print("Using Heap Push and Pop:",
          heap_sort_push_pop(numbers))

    print("Descending Heap Sort:",
          heap_sort_descending(numbers))

    print("Built-in Sorting:",
          builtin_sort(numbers))

    print("Max Heap:",
          build_max_heap(numbers))

    print("Min Heap:",
          build_min_heap(numbers))

    print("Top 3 Largest:",
          find_k_largest(numbers, 3))

    print("Top 3 Smallest:",
          find_k_smallest(numbers, 3))

    print("Heap Sort Statistics:",
          heap_sort_statistics(numbers))

    print("Heap Sort Details:",
          heap_sort_details(numbers))

    print("\nAlgorithm Steps:")

    for step in heap_sort_steps(numbers):

        print(step)


    # Test Cases
    test_cases = [
        [],
        [1],
        [2, 1],
        [12, 11, 13, 5, 6, 7],
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 1, 3, 2],
        [5, 5, 5, 5],
        [-5, 3, -1, 0],
        [-4, -2, -9, -1],
        [100, 0, -100, 50],
        [0, 0, 0]
    ]


    # Test All Ascending Methods
    methods = (
        heap_sort_recursive,
        heap_sort_iterative,
        heap_sort_heapq,
        heap_sort_push_pop,
        builtin_sort
    )

    for method in methods:

        for values in test_cases:

            original = values.copy()

            assert method(values) == sorted(values)

            # Ensure input is not modified
            assert values == original


    # In-place Sorting Tests
    for values in test_cases:

        arr = values.copy()

        result = heap_sort_inplace(arr)

        assert arr == sorted(values)

        assert result is arr


    # Descending Sorting Tests
    for values in test_cases:

        assert heap_sort_descending(values) == (
            sorted(values, reverse=True)
        )


    # Max Heap Tests
    assert build_max_heap(numbers) == [
        13, 11, 12, 5, 6, 7
    ]

    assert is_max_heap(
        build_max_heap(numbers)
    ) is True

    assert is_max_heap([1, 5, 3]) is False

    assert is_max_heap([]) is True


    # Min Heap Tests
    assert is_min_heap(
        build_min_heap(numbers)
    ) is True

    assert is_min_heap([5, 1, 3]) is False

    assert is_min_heap([]) is True


    # Sorted Array Tests
    assert is_sorted([1, 2, 3]) is True

    assert is_sorted([3, 2, 1]) is False

    assert is_sorted([]) is True


    # K Largest Tests
    assert find_k_largest(numbers, 3) == [
        13, 12, 11
    ]

    assert find_k_largest(numbers, 0) == []


    # K Smallest Tests
    assert find_k_smallest(numbers, 3) == [
        5, 6, 7
    ]

    assert find_k_smallest(numbers, 0) == []


    # Algorithm Steps Tests
    steps = heap_sort_steps(numbers)

    assert len(steps) == len(numbers)

    assert steps[-1]["array"] == sorted(numbers)


    # Statistics Tests
    statistics = heap_sort_statistics(numbers)

    assert statistics["sorted_array"] == (
        sorted(numbers)
    )

    assert statistics["comparisons"] > 0

    assert statistics["swaps"] > 0


    # Invalid K Tests
    for function in (
        find_k_largest,
        find_k_smallest
    ):

        for k in (-1, len(numbers) + 1):

            try:

                function(numbers, k)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-1000, 1000)
            for _ in range(rng.randint(0, 100))
        ]

        expected = sorted(values)

        for method in methods:

            assert method(values) == expected

        assert heap_sort_inplace(
            values.copy()
        ) == expected

        assert heap_sort_descending(values) == (
            sorted(values, reverse=True)
        )

        assert is_max_heap(
            build_max_heap(values)
        )

        assert is_min_heap(
            build_min_heap(values)
        )


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Build a max heap.
# Step 2: The largest element is at the root.
# Step 3: Swap the root with the last element.
# Step 4: Reduce the active heap size.
# Step 5: Restore the max heap property.
# Step 6: Repeat until the array is sorted.


# Complexity Analysis:
# n = number of elements

# Building a Heap:
# Time Complexity: O(n)

# Heapify:
# Worst Time Complexity: O(log n)

# Recursive Heap Sort:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n) including input copy

# Iterative Heap Sort:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n) including input copy

# In-place Iterative Heap Sort:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(1)

# Heapq Approach:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Heap Push and Pop:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Descending Heap Sort:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Recording complete array snapshots:
# Time and Storage: O(n^2)


# Assumptions:
# Input is a list of integers.
# Negative values and duplicates are supported.
# Empty lists return empty lists.
# Heap Sort is generally not stable.
# Only the in-place method modifies its input.

# Recommended Interview Approach:
# In-place Iterative Heap Sort
