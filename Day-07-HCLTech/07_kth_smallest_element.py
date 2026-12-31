
# Company: HCLTech (Interview Practice)
# Day 07 - Question 07
# Question: Find Kth Smallest Element
# Difficulty: Medium

import heapq
import random


# Validate Input
def validate_k(nums, k):

    if isinstance(k, bool) or not isinstance(k, int):

        raise ValueError("k must be an integer")

    if not 1 <= k <= len(nums):

        raise ValueError("Invalid value of k")


# Method 1: Using Sorting
def kth_smallest_sorting(nums, k):

    validate_k(nums, k)

    return sorted(nums)[k - 1]


# Method 2: Using Selection Sort
def kth_smallest_selection(nums, k):

    validate_k(nums, k)

    arr = nums.copy()

    for i in range(k):

        smallest = i

        for j in range(i + 1, len(arr)):

            if arr[j] < arr[smallest]:

                smallest = j

        arr[i], arr[smallest] = (
            arr[smallest], arr[i]
        )

    return arr[k - 1]


# Method 3: Using Min Heap
def kth_smallest_min_heap(nums, k):

    validate_k(nums, k)

    heap = nums.copy()

    heapq.heapify(heap)

    for _ in range(k - 1):

        heapq.heappop(heap)

    return heap[0]


# Method 4: Using Max Heap
# Recommended for small k
def kth_smallest_max_heap(nums, k):

    validate_k(nums, k)

    heap = []

    for number in nums:

        if len(heap) < k:

            heapq.heappush(heap, -number)

        elif number < -heap[0]:

            heapq.heapreplace(heap, -number)

    return -heap[0]


# Method 5: Using Built-in Heap Function
def kth_smallest_builtin(nums, k):

    validate_k(nums, k)

    return heapq.nsmallest(k, nums)[-1]


# Helper Function:
# Lomuto Partition
def partition(arr, low, high):

    pivot = arr[high]

    i = low

    for j in range(low, high):

        if arr[j] <= pivot:

            arr[i], arr[j] = arr[j], arr[i]

            i += 1

    arr[i], arr[high] = arr[high], arr[i]

    return i


# Method 6: Randomized Quickselect
def kth_smallest_quickselect(nums, k):

    validate_k(nums, k)

    arr = nums.copy()

    target = k - 1

    low = 0
    high = len(arr) - 1

    while low <= high:

        pivot_index = random.randint(low, high)

        arr[pivot_index], arr[high] = (
            arr[high], arr[pivot_index]
        )

        position = partition(arr, low, high)

        if position == target:

            return arr[position]

        elif position < target:

            low = position + 1

        else:

            high = position - 1


# Method 7: Three-Way Quickselect
# Recommended for arrays with duplicates
def kth_smallest_three_way(nums, k):

    validate_k(nums, k)

    arr = nums.copy()

    target = k - 1

    low = 0
    high = len(arr) - 1

    while low <= high:

        pivot = arr[random.randint(low, high)]

        left = low
        right = high
        i = low

        while i <= right:

            if arr[i] < pivot:

                arr[left], arr[i] = (
                    arr[i], arr[left]
                )

                left += 1
                i += 1

            elif arr[i] > pivot:

                arr[i], arr[right] = (
                    arr[right], arr[i]
                )

                right -= 1

            else:

                i += 1

        if target < left:

            high = left - 1

        elif target > right:

            low = right + 1

        else:

            return pivot


# Additional Function:
# Find Kth Distinct Smallest Element
def kth_distinct_smallest(nums, k):

    unique = sorted(set(nums))

    validate_k(unique, k)

    return unique[k - 1]


# Additional Function:
# Find Kth Largest Element
def kth_largest(nums, k):

    validate_k(nums, k)

    return sorted(nums, reverse=True)[k - 1]


# Additional Function:
# Find Top K Smallest Elements
def top_k_smallest(nums, k):

    if not 0 <= k <= len(nums):

        raise ValueError("Invalid value of k")

    return heapq.nsmallest(k, nums)


# Additional Function:
# Find Top K Largest Elements
def top_k_largest(nums, k):

    if not 0 <= k <= len(nums):

        raise ValueError("Invalid value of k")

    return heapq.nlargest(k, nums)


# Additional Function:
# Find Median Using Selection
def find_median(nums):

    if not nums:

        raise ValueError("Array cannot be empty")

    n = len(nums)

    if n % 2 == 1:

        return kth_smallest_three_way(
            nums, n // 2 + 1
        )

    first = kth_smallest_three_way(
        nums, n // 2
    )

    second = kth_smallest_three_way(
        nums, n // 2 + 1
    )

    return (first + second) / 2


# Additional Function:
# Display Kth Smallest Details
def kth_smallest_details(nums, k):

    result = kth_smallest_sorting(nums, k)

    return {
        "original_array": nums.copy(),
        "sorted_array": sorted(nums),
        "k": k,
        "kth_smallest": result,
        "frequency": nums.count(result),
        "smaller_elements": sum(
            number < result for number in nums
        ),
        "greater_elements": sum(
            number > result for number in nums
        )
    }


# Additional Function:
# Record Max Heap Algorithm Steps
def kth_smallest_heap_steps(nums, k):

    validate_k(nums, k)

    heap = []

    steps = []

    for number in nums:

        if len(heap) < k:

            heapq.heappush(heap, -number)

            action = "Insert"

        elif number < -heap[0]:

            heapq.heapreplace(heap, -number)

            action = "Replace Maximum"

        else:

            action = "Ignore"

        steps.append({
            "number": number,
            "action": action,
            "heap": sorted(-x for x in heap),
            "current_kth_smallest": (
                -heap[0]
                if len(heap) == k
                else None
            )
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [7, 10, 4, 3, 20, 15]

    k = 3

    print("Original Array:", numbers)

    print("Value of K:", k)

    print("Using Sorting:",
          kth_smallest_sorting(numbers, k))

    print("Using Selection Sort:",
          kth_smallest_selection(numbers, k))

    print("Using Min Heap:",
          kth_smallest_min_heap(numbers, k))

    print("Using Max Heap:",
          kth_smallest_max_heap(numbers, k))

    print("Using Built-in Heap:",
          kth_smallest_builtin(numbers, k))

    print("Using Quickselect:",
          kth_smallest_quickselect(numbers, k))

    print("Using Three-Way Quickselect:",
          kth_smallest_three_way(numbers, k))

    print("Top 3 Smallest:",
          top_k_smallest(numbers, 3))

    print("Top 3 Largest:",
          top_k_largest(numbers, 3))

    print("Third Largest:",
          kth_largest(numbers, 3))

    print("Median:",
          find_median(numbers))

    print("Kth Distinct Smallest:",
          kth_distinct_smallest(
              [1, 1, 2, 3, 3], 2
          ))

    print("Kth Smallest Details:",
          kth_smallest_details(numbers, k))

    print("\nAlgorithm Steps:")

    for step in kth_smallest_heap_steps(
        numbers, k
    ):

        print(step)


    # Test Cases
    test_cases = [
        ([7, 10, 4, 3, 20, 15], 3, 7),
        ([7, 10, 4, 3, 20, 15], 4, 10),
        ([5, 2, 8, 1, 9], 2, 2),
        ([1, 2, 3, 4, 5], 1, 1),
        ([1, 2, 3, 4, 5], 5, 5),
        ([5, 4, 3, 2, 1], 3, 3),
        ([1, 1, 2, 3], 2, 1),
        ([5, 5, 5, 5], 3, 5),
        ([-5, -2, -8, 0], 1, -8),
        ([-5, -2, -8, 0], 3, -2),
        ([10], 1, 10),
        ([0, 0, 0], 2, 0),
        ([100, -100, 0], 2, 0),
        ([3, 1, 3, 2, 2], 4, 3)
    ]


    # Test All Seven Methods
    methods = (
        kth_smallest_sorting,
        kth_smallest_selection,
        kth_smallest_min_heap,
        kth_smallest_max_heap,
        kth_smallest_builtin,
        kth_smallest_quickselect,
        kth_smallest_three_way
    )

    for method in methods:

        for values, rank, expected in test_cases:

            original = values.copy()

            assert method(values, rank) == expected

            # Verify original array is unchanged
            assert values == original


    # Distinct Element Tests
    assert kth_distinct_smallest(
        [1, 1, 2, 3, 3], 2
    ) == 2

    assert kth_distinct_smallest(
        [5, 5, 5], 1
    ) == 5


    # Kth Largest Tests
    assert kth_largest(numbers, 3) == 10

    assert kth_largest(numbers, 1) == 20


    # Top K Smallest Tests
    assert top_k_smallest(numbers, 3) == [
        3, 4, 7
    ]

    assert top_k_smallest(numbers, 0) == []


    # Top K Largest Tests
    assert top_k_largest(numbers, 3) == [
        20, 15, 10
    ]

    assert top_k_largest(numbers, 0) == []


    # Median Tests
    assert find_median([3, 1, 2]) == 2

    assert find_median([1, 2, 3, 4]) == 2.5

    assert find_median(numbers) == 8.5

    assert find_median([10]) == 10


    # Details Tests
    details = kth_smallest_details(numbers, 3)

    assert details["kth_smallest"] == 7

    assert details["smaller_elements"] == 2

    assert details["greater_elements"] == 3

    assert details["frequency"] == 1


    # Algorithm Steps Tests
    steps = kth_smallest_heap_steps(numbers, 3)

    assert len(steps) == len(numbers)

    assert steps[-1]["current_kth_smallest"] == 7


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

        for values, rank in invalid_cases:

            try:

                method(values, rank)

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
            rng.randint(-100, 100)
            for _ in range(rng.randint(1, 100))
        ]

        rank = rng.randint(1, len(values))

        expected = sorted(values)[rank - 1]

        for method in methods:

            assert method(values, rank) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Max Heap Approach
#
# Step 1: Validate the value of k.
# Step 2: Create a max heap of size k.
# Step 3: Traverse all array elements.
# Step 4: Insert elements until heap size is k.
# Step 5: Replace the maximum whenever a
#         smaller element is encountered.
# Step 6: The heap contains the k smallest
#         elements processed so far.
# Step 7: Return the maximum element in the heap.


# Complexity Analysis:
# n = number of array elements
# k = requested rank

# Method 1 - Sorting:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 2 - Selection Sort:
# Time Complexity: O(n * k)
# Auxiliary Space: O(n)

# Method 3 - Min Heap:
# Time Complexity: O(n + k log n)
# Auxiliary Space: O(n)

# Method 4 - Max Heap:
# Time Complexity: O(n log(k + 1))
# Auxiliary Space: O(k)

# Method 5 - Built-in Heap:
# Time Complexity: O(n log(k + 1))
# Auxiliary Space: O(k)

# Method 6 - Randomized Quickselect:
# Expected Time: O(n) for distinct elements
# Worst Time: O(n^2)
# Auxiliary Space: O(n) including input copy

# Method 7 - Three-Way Quickselect:
# Expected Time: O(n)
# Worst Time: O(n^2)
# Auxiliary Space: O(n) including input copy

# Recording sorted heap snapshots:
# Time Complexity: O(n * k * log(k + 1))
# Storage Complexity: O(n * k)


# Assumptions:
# Input is a list of integers.
# k uses one-based indexing.
# Duplicate elements are counted separately.
# Negative numbers are supported.
# Invalid k values raise ValueError.
# Original arrays are not modified.

# Recommended Interview Approaches:
# 1. Sorting for simplicity.
# 2. Max Heap for small k.
# 3. Three-Way Quickselect for expected
#    linear-time selection.
