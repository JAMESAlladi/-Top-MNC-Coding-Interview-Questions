
# Company: Capgemini (Interview Practice)
# Day 06 - Question 09
# Question: Find Subarray With Given Sum
# Difficulty: Medium

import random


# Method 1: Brute Force Using Slicing
def subarray_sum_brute_force(nums, target):

    n = len(nums)

    for end in range(n):

        for start in range(end + 1):

            if sum(nums[start:end + 1]) == target:

                return [start, end]

    return [-1, -1]


# Method 2: Optimized Nested Loops
def subarray_sum_nested_loops(nums, target):

    for start in range(len(nums)):

        current_sum = 0

        for end in range(start, len(nums)):

            current_sum += nums[end]

            if current_sum == target:

                return [start, end]

    return [-1, -1]


# Method 3: Using Prefix Sum Array
def subarray_sum_prefix_array(nums, target):

    prefix = [0]

    for number in nums:

        prefix.append(prefix[-1] + number)

    for end in range(1, len(prefix)):

        for start in range(end):

            if prefix[end] - prefix[start] == target:

                return [start, end - 1]

    return [-1, -1]


# Method 4: Using Prefix Sum and Hash Map
# Supports positive and negative numbers
def subarray_sum_hashmap(nums, target):

    prefix_map = {0: -1}

    current_sum = 0

    for i, number in enumerate(nums):

        current_sum += number

        required = current_sum - target

        if required in prefix_map:

            return [
                prefix_map[required] + 1,
                i
            ]

        if current_sum not in prefix_map:

            prefix_map[current_sum] = i

    return [-1, -1]


# Method 5: Sliding Window
# Works only for non-negative numbers
def subarray_sum_sliding_window(nums, target):

    if any(number < 0 for number in nums):

        raise ValueError(
            "Sliding window requires non-negative numbers"
        )

    if target < 0:

        return [-1, -1]

    left = 0

    current_sum = 0

    for right in range(len(nums)):

        current_sum += nums[right]

        while current_sum > target and left <= right:

            current_sum -= nums[left]

            left += 1

        if current_sum == target and left <= right:

            return [left, right]

    return [-1, -1]


# Additional Function:
# Find All Matching Subarrays
def find_all_subarrays(nums, target):

    result = []

    prefix_map = {0: [-1]}

    current_sum = 0

    for i, number in enumerate(nums):

        current_sum += number

        required = current_sum - target

        for previous in prefix_map.get(required, []):

            result.append([
                previous + 1,
                i
            ])

        prefix_map.setdefault(
            current_sum, []
        ).append(i)

    return result


# Additional Function:
# Count Subarrays With Given Sum
def count_subarrays(nums, target):

    frequency = {0: 1}

    current_sum = 0

    count = 0

    for number in nums:

        current_sum += number

        required = current_sum - target

        count += frequency.get(required, 0)

        frequency[current_sum] = (
            frequency.get(current_sum, 0) + 1
        )

    return count


# Additional Function:
# Find Actual Subarray Elements
def get_subarray(nums, target):

    start, end = subarray_sum_hashmap(
        nums, target
    )

    if start == -1:

        return []

    return nums[start:end + 1]


# Additional Function:
# Check Whether a Subarray Exists
def has_subarray(nums, target):

    return subarray_sum_hashmap(
        nums, target
    ) != [-1, -1]


# Additional Function:
# Find Longest Subarray With Given Sum
def longest_subarray_sum(nums, target):

    prefix_map = {0: -1}

    current_sum = 0

    max_length = 0

    result = [-1, -1]

    for i, number in enumerate(nums):

        current_sum += number

        required = current_sum - target

        if required in prefix_map:

            start = prefix_map[required] + 1

            length = i - start + 1

            if length > max_length:

                max_length = length

                result = [start, i]

        if current_sum not in prefix_map:

            prefix_map[current_sum] = i

    return result


# Additional Function:
# Find Shortest Subarray With Given Sum
def shortest_subarray_sum(nums, target):

    prefix_map = {0: -1}

    current_sum = 0

    min_length = float("inf")

    result = [-1, -1]

    for i, number in enumerate(nums):

        current_sum += number

        required = current_sum - target

        if required in prefix_map:

            start = prefix_map[required] + 1

            length = i - start + 1

            if length < min_length:

                min_length = length

                result = [start, i]

        # Store the latest index
        prefix_map[current_sum] = i

    return result


# Additional Function:
# Display Subarray Details
def subarray_details(nums, target):

    start, end = subarray_sum_hashmap(
        nums, target
    )

    found = start != -1

    elements = (
        nums[start:end + 1]
        if found else []
    )

    return {
        "original_array": nums[:],
        "target": target,
        "found": found,
        "indices": [start, end],
        "subarray": elements,
        "length": len(elements),
        "sum": sum(elements) if found else None,
        "matching_subarrays": count_subarrays(
            nums, target
        )
    }


# Additional Function:
# Record Prefix Sum Algorithm Steps
def subarray_algorithm_steps(nums, target):

    prefix_map = {0: -1}

    current_sum = 0

    steps = []

    for i, number in enumerate(nums):

        current_sum += number

        required = current_sum - target

        found = required in prefix_map

        indices = (
            [prefix_map[required] + 1, i]
            if found else [-1, -1]
        )

        steps.append({
            "index": i,
            "element": number,
            "prefix_sum": current_sum,
            "required_sum": required,
            "found": found,
            "indices": indices
        })

        if found:

            break

        if current_sum not in prefix_map:

            prefix_map[current_sum] = i

    return steps


# Helper Function:
# Validate a Returned Subarray
def is_valid_result(nums, target, result):

    if result == [-1, -1]:

        return False

    start, end = result

    return (
        0 <= start <= end < len(nums)
        and sum(nums[start:end + 1]) == target
    )


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [1, 2, 3, 7, 5]

    target = 12

    print("Original Array:", numbers)

    print("Target Sum:", target)

    print("Using Brute Force:",
          subarray_sum_brute_force(numbers, target))

    print("Using Nested Loops:",
          subarray_sum_nested_loops(numbers, target))

    print("Using Prefix Array:",
          subarray_sum_prefix_array(numbers, target))

    print("Using Hash Map:",
          subarray_sum_hashmap(numbers, target))

    print("Using Sliding Window:",
          subarray_sum_sliding_window(numbers, target))

    print("Actual Subarray:",
          get_subarray(numbers, target))

    print("Subarray Exists:",
          has_subarray(numbers, target))

    print("All Matching Subarrays:",
          find_all_subarrays(numbers, target))

    print("Total Matching Subarrays:",
          count_subarrays(numbers, target))

    print("Longest Matching Subarray:",
          longest_subarray_sum(numbers, target))

    print("Shortest Matching Subarray:",
          shortest_subarray_sum(numbers, target))

    print("Negative Number Example:",
          subarray_sum_hashmap(
              [10, 2, -2, -20, 10], -10
          ))

    print("Subarray Details:",
          subarray_details(numbers, target))

    print("\nAlgorithm Steps:")

    for step in subarray_algorithm_steps(
        numbers, target
    ):

        print(step)


    # Test Cases
    test_cases = [
        ([1, 2, 3, 7, 5], 12, True),
        ([10, 2, -2, -20, 10], -10, True),
        ([1, 2, 3, 4, 5], 9, True),
        ([1, 2, 3], 10, False),
        ([0, 0, 0], 0, True),
        ([5], 5, True),
        ([5], 10, False),
        ([], 5, False),
        ([], 0, False),
        ([1, -1], 0, True),
        ([-5, -2, -3], -5, True),
        ([1, 2, 3], 0, False),
        ([0], 0, True),
        ([2, 4, 6], 12, True),
        ([3, -2, 5], 3, True)
    ]


    # Test General Methods
    methods = (
        subarray_sum_brute_force,
        subarray_sum_nested_loops,
        subarray_sum_prefix_array,
        subarray_sum_hashmap
    )

    for method in methods:

        for arr, target, exists in test_cases:

            original = arr[:]

            result = method(arr, target)

            if exists:

                assert is_valid_result(
                    arr, target, result
                )

            else:

                assert result == [-1, -1]

            assert arr == original


    # Sliding Window Tests
    for arr, target, exists in test_cases:

        if all(number >= 0 for number in arr):

            result = subarray_sum_sliding_window(
                arr, target
            )

            if exists:

                assert is_valid_result(
                    arr, target, result
                )

            else:

                assert result == [-1, -1]


    # Invalid Sliding Window Input
    try:

        subarray_sum_sliding_window(
            [1, -2, 3], 2
        )

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Negative elements must raise ValueError"
        )


    # All Matching Subarrays Tests
    assert find_all_subarrays(
        [1, 1, 1], 2
    ) == [[0, 1], [1, 2]]

    assert find_all_subarrays(
        [0, 0], 0
    ) == [[0, 0], [0, 1], [1, 1]]

    assert find_all_subarrays([], 0) == []


    # Count Subarray Tests
    assert count_subarrays(
        [1, 1, 1], 2
    ) == 2

    assert count_subarrays(
        [0, 0, 0], 0
    ) == 6

    assert count_subarrays(
        [1, -1, 1], 0
    ) == 2

    assert count_subarrays([], 0) == 0


    # Actual Subarray Tests
    assert get_subarray(
        [1, 2, 3, 7, 5], 12
    ) == [2, 3, 7]

    assert get_subarray(
        [1, 2, 3], 10
    ) == []


    # Longest Subarray Tests
    assert longest_subarray_sum(
        [1, -1, 5, -2, 3], 3
    ) == [0, 3]

    assert longest_subarray_sum(
        [0, 0, 0], 0
    ) == [0, 2]

    assert longest_subarray_sum(
        [1, 2, 3], 10
    ) == [-1, -1]


    # Shortest Subarray Tests
    assert shortest_subarray_sum(
        [1, 2, 3], 3
    ) == [2, 2]

    assert shortest_subarray_sum(
        [0, 0, 0], 0
    ) == [0, 0]

    assert shortest_subarray_sum(
        [1, 2, 3], 10
    ) == [-1, -1]


    # Subarray Details Tests
    details = subarray_details(
        [1, 2, 3, 7, 5], 12
    )

    assert details["found"] is True
    assert details["sum"] == 12
    assert details["length"] == 3
    assert details["matching_subarrays"] == 2


    # Algorithm Steps Tests
    steps = subarray_algorithm_steps(
        [1, 2, 3, 7, 5], 12
    )

    assert len(steps) == 4

    assert steps[-1]["found"] is True

    assert steps[-1]["indices"] == [1, 3]


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        arr = [
            rng.randint(-5, 5)
            for _ in range(rng.randint(0, 15))
        ]

        target = rng.randint(-10, 10)

        expected = subarray_sum_brute_force(
            arr, target
        )

        result = subarray_sum_hashmap(
            arr, target
        )

        if expected == [-1, -1]:

            assert result == [-1, -1]

        else:

            assert is_valid_result(
                arr, target, result
            )

        matches = find_all_subarrays(
            arr, target
        )

        expected_count = sum(
            sum(arr[i:j + 1]) == target
            for i in range(len(arr))
            for j in range(i, len(arr))
        )

        assert len(matches) == expected_count

        assert count_subarrays(
            arr, target
        ) == expected_count


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize prefix sum to zero.
# Step 2: Store prefix sum 0 at index -1.
# Step 3: Traverse the input array.
# Step 4: Update the running prefix sum.
# Step 5: Calculate prefix_sum - target.
# Step 6: Search for this value in the hash map.
# Step 7: If found, return matching indices.
# Step 8: Otherwise, store the current prefix.
# Step 9: Return [-1, -1] if no match exists.


# Complexity Analysis:
# n = number of elements
# r = number of matching subarrays

# Method 1 - Brute Force:
# Time Complexity: O(n^3)
# Auxiliary Space: O(n)

# Method 2 - Nested Loops:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 3 - Prefix Array:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 4 - Prefix Sum and Hash Map:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - Sliding Window:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
# Only for non-negative elements.

# Find All Matching Subarrays:
# Average Time Complexity: O(n + r)
# Auxiliary Space: O(n), excluding output

# Count Matching Subarrays:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)

# Longest and Shortest Subarrays:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)


# Assumptions:
# Inputs are lists of integers.
# Subarrays must be contiguous and non-empty.
# Indices are zero-based and inclusive.
# Any valid matching subarray is acceptable.
# Different methods may return different matches.
# Negative numbers are supported by general methods.
# Sliding window requires non-negative numbers.
# Original input arrays remain unchanged.

# Recommended Interview Approach:
# Prefix Sum and Hash Map
