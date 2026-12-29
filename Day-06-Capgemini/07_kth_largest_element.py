
# Company: Capgemini (Interview Practice)
# Day 06 - Question 07
# Question: Find Kth Largest Element
# Difficulty: Medium

import heapq
import random


# Input Validation
def validate_input(arr, k):

    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k must be an integer")

    if not 1 <= k <= len(arr):
        raise ValueError(
            "k must be between 1 and array length"
        )


# Method 1: Using Descending Sorting
def kth_largest_sorting(arr, k):

    validate_input(arr, k)

    result = sorted(arr, reverse=True)

    return result[k - 1]


# Method 2: Using Ascending Sorting
def kth_largest_ascending(arr, k):

    validate_input(arr, k)

    result = sorted(arr)

    return result[-k]


# Method 3: Using Min Heap
def kth_largest_min_heap(arr, k):

    validate_input(arr, k)

    heap = []

    for number in arr:

        if len(heap) < k:

            heapq.heappush(heap, number)

        elif number > heap[0]:

            heapq.heapreplace(heap, number)

    return heap[0]


# Method 4: Using Max Heap
def kth_largest_max_heap(arr, k):

    validate_input(arr, k)

    # Negative values simulate a max heap
    heap = [-number for number in arr]

    heapq.heapify(heap)

    for _ in range(k - 1):

        heapq.heappop(heap)

    return -heap[0]


# Method 5: Using heapq.nlargest
def kth_largest_builtin_heap(arr, k):

    validate_input(arr, k)

    return heapq.nlargest(k, arr)[-1]


# Method 6: Using Quickselect
def kth_largest_quickselect(arr, k):

    validate_input(arr, k)

    numbers = arr[:]

    target = len(numbers) - k

    low = 0
    high = len(numbers) - 1

    while low <= high:

        pivot_index = random.randint(low, high)

        numbers[pivot_index], numbers[high] = (
            numbers[high],
            numbers[pivot_index]
        )

        pivot = numbers[high]

        position = low

        for i in range(low, high):

            if numbers[i] < pivot:

                numbers[position], numbers[i] = (
                    numbers[i],
                    numbers[position]
                )

                position += 1

        numbers[position], numbers[high] = (
            numbers[high],
            numbers[position]
        )

        if position == target:

            return numbers[position]

        elif position < target:

            low = position + 1

        else:

            high = position - 1


# Method 7: Three-Way Quickselect
# Handles duplicate-heavy arrays efficiently
def kth_largest_three_way(arr, k):

    validate_input(arr, k)

    numbers = arr[:]

    target = len(numbers) - k

    low = 0
    high = len(numbers) - 1

    while low <= high:

        pivot = numbers[
            random.randint(low, high)
        ]

        lt = low
        i = low
        gt = high

        while i <= gt:

            if numbers[i] < pivot:

                numbers[lt], numbers[i] = (
                    numbers[i],
                    numbers[lt]
                )

                lt += 1
                i += 1

            elif numbers[i] > pivot:

                numbers[i], numbers[gt] = (
                    numbers[gt],
                    numbers[i]
                )

                gt -= 1

            else:

                i += 1

        if target < lt:

            high = lt - 1

        elif target > gt:

            low = gt + 1

        else:

            return pivot


# Additional Function:
# Find Kth Distinct Largest Element
def kth_distinct_largest(arr, k):

    unique = sorted(
        set(arr),
        reverse=True
    )

    validate_input(unique, k)

    return unique[k - 1]


# Additional Function:
# Find Kth Smallest Element
def kth_smallest(arr, k):

    validate_input(arr, k)

    return sorted(arr)[k - 1]


# Additional Function:
# Find Top K Largest Elements
def top_k_largest(arr, k):

    validate_input(arr, k)

    return heapq.nlargest(k, arr)


# Additional Function:
# Find Top K Smallest Elements
def top_k_smallest(arr, k):

    validate_input(arr, k)

    return heapq.nsmallest(k, arr)


# Additional Function:
# Display Kth Largest Element Details
def kth_largest_details(arr, k):

    validate_input(arr, k)

    ordered = sorted(arr, reverse=True)

    result = ordered[k - 1]

    return {
        "original_array": arr[:],
        "sorted_array": ordered,
        "k": k,
        "kth_largest": result,
        "frequency": arr.count(result),
        "greater_elements": sum(
            number > result
            for number in arr
        ),
        "smaller_elements": sum(
            number < result
            for number in arr
        )
    }


# Additional Function:
# Record Min Heap Algorithm Steps
def kth_largest_heap_steps(arr, k):

    validate_input(arr, k)

    heap = []
    steps = []

    for number in arr:

        if len(heap) < k:

            heapq.heappush(heap, number)

            action = "Insert"

        elif number > heap[0]:

            heapq.heapreplace(heap, number)

            action = "Replace minimum"

        else:

            action = "Ignore"

        steps.append({
            "number": number,
            "action": action,
            "heap": heap[:],
            "current_kth_largest": (
                heap[0]
                if len(heap) == k
                else None
            )
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [3, 2, 1, 5, 6, 4]
    k = 2

    print("Original Array:", numbers)
    print("Value of K:", k)

    print("Using Descending Sorting:",
          kth_largest_sorting(numbers, k))

    print("Using Ascending Sorting:",
          kth_largest_ascending(numbers, k))

    print("Using Min Heap:",
          kth_largest_min_heap(numbers, k))

    print("Using Max Heap:",
          kth_largest_max_heap(numbers, k))

    print("Using Built-in Heap:",
          kth_largest_builtin_heap(numbers, k))

    print("Using Quickselect:",
          kth_largest_quickselect(numbers, k))

    print("Using Three-Way Quickselect:",
          kth_largest_three_way(numbers, k))

    print("Kth Smallest Element:",
          kth_smallest(numbers, k))

    print("Top 3 Largest Elements:",
          top_k_largest(numbers, 3))

    print("Top 3 Smallest Elements:",
          top_k_smallest(numbers, 3))

    print("Kth Distinct Largest:",
          kth_distinct_largest(
              [5, 5, 4, 3, 2], 2
          ))

    print("Element Details:",
          kth_largest_details(numbers, k))

    print("\nMin Heap Algorithm Steps:")

    for step in kth_largest_heap_steps(numbers, k):

        print(step)


    # Test Cases
    test_cases = [
        ([3, 2, 1, 5, 6, 4], 2, 5),

        (
            [3, 2, 3, 1, 2, 4, 5, 5, 6],
            4,
            4
        ),

        ([10, 20, 30, 40, 50], 3, 30),

        ([7, 7, 7, 7], 2, 7),

        ([-5, -2, -8, -1], 2, -2),

        ([100], 1, 100),

        ([1, 2, 3, 4, 5], 1, 5),

        ([1, 2, 3, 4, 5], 5, 1),

        ([5, 4, 3, 2, 1], 3, 3),

        ([0, -1, 1], 2, 0),

        ([5, 5, 4, 3], 2, 5),

        ([100, 200], 1, 200),

        ([100, 200], 2, 100)
    ]


    # Test All Seven Methods
    methods = (
        kth_largest_sorting,
        kth_largest_ascending,
        kth_largest_min_heap,
        kth_largest_max_heap,
        kth_largest_builtin_heap,
        kth_largest_quickselect,
        kth_largest_three_way
    )

    for method in methods:

        for arr, k, expected in test_cases:

            original = arr[:]

            assert method(arr, k) == expected

            # Verify input remains unchanged
            assert arr == original


    # Invalid Input Tests
    invalid_cases = [
        ([], 1),
        ([1, 2, 3], 0),
        ([1, 2, 3], -1),
        ([1, 2, 3], 4),
        ([1, 2, 3], 1.5),
        ([1, 2, 3], True)
    ]

    for method in methods:

        for arr, k in invalid_cases:

            try:

                method(arr, k)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Invalid input must raise ValueError"
                )


    # Distinct Largest Tests
    assert kth_distinct_largest(
        [5, 5, 4, 3, 2], 2
    ) == 4

    assert kth_distinct_largest(
        [7, 7, 7], 1
    ) == 7


    # Kth Smallest Tests
    assert kth_smallest(
        [3, 2, 1, 5, 6, 4], 2
    ) == 2

    assert kth_smallest(
        [-5, -2, -8, -1], 1
    ) == -8


    # Top K Largest Tests
    assert top_k_largest(
        [3, 2, 1, 5, 6, 4], 3
    ) == [6, 5, 4]


    # Top K Smallest Tests
    assert top_k_smallest(
        [3, 2, 1, 5, 6, 4], 3
    ) == [1, 2, 3]


    # Details Tests
    details = kth_largest_details(
        [3, 2, 1, 5, 6, 4], 2
    )

    assert details["kth_largest"] == 5
    assert details["frequency"] == 1
    assert details["greater_elements"] == 1
    assert details["smaller_elements"] == 4


    # Heap Steps Tests
    steps = kth_largest_heap_steps(
        [3, 2, 1, 5, 6, 4], 2
    )

    assert len(steps) == 6

    assert steps[0]["current_kth_largest"] is None

    assert steps[-1]["current_kth_largest"] == 5

    assert steps[-1]["heap"] == [5, 6]


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        arr = [
            rng.randint(-100, 100)
            for _ in range(rng.randint(1, 50))
        ]

        k = rng.randint(1, len(arr))

        expected = sorted(
            arr, reverse=True
        )[k - 1]

        for method in methods:

            assert method(arr, k) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation - Min Heap:
# Step 1: Validate the value of k.
# Step 2: Create an empty min heap.
# Step 3: Traverse the input array.
# Step 4: Insert elements until heap size is k.
# Step 5: If a new element is greater than
# the heap minimum, replace the minimum.
# Step 6: Continue until all elements are processed.
# Step 7: Return the root of the min heap.


# Complexity Analysis:
# n = number of elements
# k = requested rank

# Method 1 - Descending Sorting:
# Time: O(n log n)
# Auxiliary Space: O(n)

# Method 2 - Ascending Sorting:
# Time: O(n log n)
# Auxiliary Space: O(n)

# Method 3 - Min Heap:
# Time: O(n log(k + 1))
# Auxiliary Space: O(k)

# Method 4 - Max Heap:
# Time: O(n + k log n)
# Auxiliary Space: O(n)

# Method 5 - Built-in Heap:
# Time: O(n log(k + 1))
# Auxiliary Space: O(k)

# Method 6 - Quickselect:
# Expected Time: O(n) for distinct keys
# Worst Time: O(n^2)
# Auxiliary Space: O(n)
# Includes the copied input array.
# Duplicate-heavy arrays can degrade performance.

# Method 7 - Three-Way Quickselect:
# Expected Time: O(n)
# Worst Time: O(n^2)
# All Equal Elements: O(n)
# Auxiliary Space: O(n)
# Includes the copied input array.

# Quickselect partitioning can use O(1)
# auxiliary space if input mutation is allowed.


# Assumptions:
# Input is a list of integers.
# Duplicate elements count separately.
# Negative numbers are supported.
# k must be between 1 and array length.
# Invalid inputs raise ValueError.
# Original input arrays remain unchanged.

# Recommended Interview Approach:
# Min Heap or Three-Way Quickselect
