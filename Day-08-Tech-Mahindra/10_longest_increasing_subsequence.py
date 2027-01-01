
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 10
# Question: Longest Increasing Subsequence
# Difficulty: Medium

import random
from bisect import bisect_left, bisect_right
from functools import lru_cache


# Method 1: Brute Force Recursion
def lis_recursive(arr):

    def solve(index, previous):

        if index == len(arr):
            return 0

        # Exclude current element
        exclude = solve(index + 1, previous)

        include = 0

        # Include current element if increasing
        if previous == -1 or arr[index] > arr[previous]:

            include = 1 + solve(index + 1, index)

        return max(include, exclude)

    return solve(0, -1)


# Method 2: Recursion With Memoization
def lis_memoization(arr):

    @lru_cache(maxsize=None)
    def solve(index, previous):

        if index == len(arr):
            return 0

        exclude = solve(index + 1, previous)

        include = 0

        if previous == -1 or arr[index] > arr[previous]:

            include = 1 + solve(index + 1, index)

        return max(include, exclude)

    return solve(0, -1)


# Method 3: Dynamic Programming
def lis_dynamic_programming(arr):

    if not arr:
        return 0

    n = len(arr)

    dp = [1] * n

    for i in range(1, n):

        for j in range(i):

            if arr[i] > arr[j]:

                dp[i] = max(
                    dp[i],
                    dp[j] + 1
                )

    return max(dp)


# Method 4: Binary Search
# Recommended Interview Approach
def lis_binary_search(arr):

    tails = []

    for number in arr:

        position = bisect_left(
            tails, number
        )

        if position == len(tails):

            tails.append(number)

        else:

            tails[position] = number

    return len(tails)


# Method 5: Manual Binary Search
def lis_manual_binary_search(arr):

    tails = []

    for number in arr:

        left = 0

        right = len(tails)

        while left < right:

            middle = (left + right) // 2

            if tails[middle] < number:

                left = middle + 1

            else:

                right = middle

        if left == len(tails):

            tails.append(number)

        else:

            tails[left] = number

    return len(tails)


# Method 6: Space-Optimized Tabulation
def lis_tabulation(arr):

    n = len(arr)

    next_row = [0] * (n + 1)

    for index in range(n - 1, -1, -1):

        current = [0] * (n + 1)

        for previous in range(index - 1, -2, -1):

            exclude = next_row[previous + 1]

            include = 0

            if (
                previous == -1
                or arr[index] > arr[previous]
            ):

                include = 1 + next_row[index + 1]

            current[previous + 1] = max(
                include,
                exclude
            )

        next_row = current

    return next_row[0]


# Additional Function:
# Reconstruct an Actual LIS Using DP
def find_longest_increasing_subsequence(arr):

    if not arr:
        return []

    n = len(arr)

    dp = [1] * n

    parent = [-1] * n

    best_index = 0

    for i in range(n):

        for j in range(i):

            if (
                arr[i] > arr[j]
                and dp[j] + 1 > dp[i]
            ):

                dp[i] = dp[j] + 1

                parent[i] = j

        if dp[i] > dp[best_index]:

            best_index = i

    result = []

    while best_index != -1:

        result.append(arr[best_index])

        best_index = parent[best_index]

    return result[::-1]


# Additional Function:
# Reconstruct an Actual LIS in O(n log n)
def reconstruct_lis_binary_search(arr):

    if not arr:
        return []

    tails = []

    tail_indices = []

    parent = [-1] * len(arr)

    for index, number in enumerate(arr):

        position = bisect_left(
            tails, number
        )

        if position > 0:

            parent[index] = tail_indices[position - 1]

        if position == len(tails):

            tails.append(number)

            tail_indices.append(index)

        else:

            tails[position] = number

            tail_indices[position] = index

    result = []

    index = tail_indices[-1]

    while index != -1:

        result.append(arr[index])

        index = parent[index]

    return result[::-1]


# Additional Function:
# Longest Decreasing Subsequence
def longest_decreasing_subsequence(arr):

    return lis_binary_search([
        -number for number in arr
    ])


# Additional Function:
# Longest Non-Decreasing Subsequence
# Equal adjacent values are allowed
def longest_non_decreasing_subsequence(arr):

    tails = []

    for number in arr:

        position = bisect_right(
            tails, number
        )

        if position == len(tails):

            tails.append(number)

        else:

            tails[position] = number

    return len(tails)


# Additional Function:
# Count Longest Increasing Subsequences
# Different index selections are counted separately
def count_longest_increasing_subsequences(arr):

    if not arr:
        return 0

    n = len(arr)

    lengths = [1] * n

    counts = [1] * n

    for i in range(n):

        for j in range(i):

            if arr[j] < arr[i]:

                if lengths[j] + 1 > lengths[i]:

                    lengths[i] = lengths[j] + 1

                    counts[i] = counts[j]

                elif lengths[j] + 1 == lengths[i]:

                    counts[i] += counts[j]

    maximum = max(lengths)

    return sum(
        counts[i]
        for i in range(n)
        if lengths[i] == maximum
    )


# Additional Function:
# Check Whether Values Are Strictly Increasing
def is_strictly_increasing(arr):

    return all(
        arr[i] < arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Check Whether a Sequence Is a Subsequence
def is_subsequence(sequence, arr):

    index = 0

    for number in arr:

        if (
            index < len(sequence)
            and number == sequence[index]
        ):

            index += 1

    return index == len(sequence)


# Additional Function:
# Minimum Removals to Make Array Increasing
def minimum_removals(arr):

    return len(arr) - lis_binary_search(arr)


# Additional Function:
# Display LIS Details
def lis_details(arr):

    sequence = reconstruct_lis_binary_search(arr)

    return {
        "original_array": arr.copy(),
        "lis_length": len(sequence),
        "longest_increasing_subsequence": sequence,
        "number_of_longest_subsequences":
            count_longest_increasing_subsequences(arr),
        "minimum_removals":
            len(arr) - len(sequence),
        "already_strictly_increasing":
            is_strictly_increasing(arr)
    }


# Additional Function:
# Record Binary Search Algorithm Steps
def lis_binary_search_steps(arr):

    tails = []

    steps = []

    for index, number in enumerate(arr):

        position = bisect_left(
            tails, number
        )

        if position == len(tails):

            tails.append(number)

            action = "Append"

        else:

            tails[position] = number

            action = "Replace"

        steps.append({
            "index": index,
            "number": number,
            "position": position,
            "action": action,
            "tails": tails.copy(),
            "lis_length": len(tails)
        })

    return steps


# Additional Function:
# Record Dynamic Programming Steps
def lis_dp_steps(arr):

    dp = [1] * len(arr)

    steps = []

    for i in range(len(arr)):

        for j in range(i):

            if arr[j] < arr[i]:

                dp[i] = max(
                    dp[i],
                    dp[j] + 1
                )

        steps.append({
            "index": i,
            "number": arr[i],
            "dp": dp.copy(),
            "length_ending_here": dp[i]
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [10, 9, 2, 5, 3, 7, 101, 18]

    print("Original Array:", arr)

    print("Recursive Approach:",
          lis_recursive(arr))

    print("Memoization:",
          lis_memoization(arr))

    print("Dynamic Programming:",
          lis_dynamic_programming(arr))

    print("Binary Search:",
          lis_binary_search(arr))

    print("Manual Binary Search:",
          lis_manual_binary_search(arr))

    print("Space-Optimized Tabulation:",
          lis_tabulation(arr))

    print("Reconstructed LIS Using DP:",
          find_longest_increasing_subsequence(arr))

    print("Reconstructed LIS Using Binary Search:",
          reconstruct_lis_binary_search(arr))

    print("Longest Decreasing Subsequence Length:",
          longest_decreasing_subsequence(arr))

    print("Longest Non-Decreasing Subsequence Length:",
          longest_non_decreasing_subsequence(arr))

    print("Number of Longest Subsequences:",
          count_longest_increasing_subsequences(arr))

    print("Minimum Removals:",
          minimum_removals(arr))

    print("LIS Details:",
          lis_details(arr))

    print("\nBinary Search Algorithm Steps:")

    for step in lis_binary_search_steps(arr):

        print(step)

    print("\nDynamic Programming Steps:")

    for step in lis_dp_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], 0),
        ([1], 1),
        ([1, 2], 2),
        ([2, 1], 1),
        ([1, 1], 1),
        ([7, 7, 7, 7, 7], 1),
        ([1, 2, 3, 4, 5], 5),
        ([5, 4, 3, 2, 1], 1),
        ([0, 1, 0, 3, 2, 3], 4),
        ([3, 10, 2, 1, 20], 3),
        ([3, 2, 6, 4, 5, 1], 3),
        ([-5, -3, -1, 0, 2], 5),
        ([-1, -2, -3], 1),
        ([2, 2, 3, 3, 4], 3),
        ([4, 10, 4, 3, 8, 9], 3),
        ([1, 3, 5, 4, 7], 4),
        ([10, 9, 2, 5, 3, 7, 101, 18], 4)
    ]


    # Test All Six Methods
    methods = (
        lis_recursive,
        lis_memoization,
        lis_dynamic_programming,
        lis_binary_search,
        lis_manual_binary_search,
        lis_tabulation
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Ensure input is not modified
            assert values == original


    # Reconstruction Tests
    reconstruction_methods = (
        find_longest_increasing_subsequence,
        reconstruct_lis_binary_search
    )

    for method in reconstruction_methods:

        for values, expected in test_cases:

            sequence = method(values)

            assert len(sequence) == expected

            assert is_strictly_increasing(sequence)

            assert is_subsequence(sequence, values)


    # Decreasing Subsequence Tests
    assert longest_decreasing_subsequence(
        [5, 4, 3, 2, 1]
    ) == 5

    assert longest_decreasing_subsequence(
        [1, 2, 3, 4, 5]
    ) == 1

    assert longest_decreasing_subsequence(
        [7, 7, 7]
    ) == 1

    assert longest_decreasing_subsequence([]) == 0


    # Non-Decreasing Subsequence Tests
    assert longest_non_decreasing_subsequence(
        [7, 7, 7, 7]
    ) == 4

    assert longest_non_decreasing_subsequence(
        [1, 2, 2, 3]
    ) == 4

    assert longest_non_decreasing_subsequence(
        [3, 2, 2, 1]
    ) == 2

    assert longest_non_decreasing_subsequence([]) == 0


    # Count LIS Tests
    assert count_longest_increasing_subsequences(
        [1, 3, 5, 4, 7]
    ) == 2

    assert count_longest_increasing_subsequences(
        [2, 2, 2, 2, 2]
    ) == 5

    assert count_longest_increasing_subsequences(
        [1, 2, 3]
    ) == 1

    assert count_longest_increasing_subsequences(
        [5, 4, 3, 2, 1]
    ) == 5

    assert count_longest_increasing_subsequences(
        arr
    ) == 4

    assert count_longest_increasing_subsequences([]) == 0


    # Minimum Removal Tests
    assert minimum_removals(arr) == 4

    assert minimum_removals([1, 2, 3]) == 0

    assert minimum_removals([3, 2, 1]) == 2

    assert minimum_removals([]) == 0


    # Strictly Increasing Tests
    assert is_strictly_increasing(
        [1, 2, 3]
    ) is True

    assert is_strictly_increasing(
        [1, 1, 2]
    ) is False

    assert is_strictly_increasing(
        []
    ) is True


    # Subsequence Tests
    assert is_subsequence(
        [2, 3, 7, 18], arr
    ) is True

    assert is_subsequence(
        [18, 2], arr
    ) is False

    assert is_subsequence([], arr) is True

    assert is_subsequence([1], []) is False


    # Details Tests
    details = lis_details(arr)

    assert details["lis_length"] == 4

    assert details["minimum_removals"] == 4

    assert details["number_of_longest_subsequences"] == 4

    assert details["already_strictly_increasing"] is False


    # Binary Search Steps Tests
    steps = lis_binary_search_steps(arr)

    assert len(steps) == len(arr)

    assert steps[-1]["tails"] == [2, 3, 7, 18]

    assert steps[-1]["lis_length"] == 4

    assert lis_binary_search_steps([]) == []


    # Dynamic Programming Steps Tests
    dp_steps = lis_dp_steps(arr)

    assert dp_steps[-1]["dp"] == [
        1, 1, 1, 2, 2, 3, 4, 4
    ]

    assert lis_dp_steps([]) == []


    # Large Array Tests
    large_array = list(range(10000))

    assert lis_binary_search(
        large_array
    ) == 10000

    assert lis_manual_binary_search(
        large_array
    ) == 10000

    assert lis_binary_search(
        large_array[::-1]
    ) == 1

    assert lis_binary_search(
        [5] * 10000
    ) == 1


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-10, 10)
            for _ in range(rng.randint(0, 12))
        ]

        expected = lis_recursive(values)

        for method in methods:

            assert method(values) == expected

        for method in reconstruction_methods:

            sequence = method(values)

            assert len(sequence) == expected

            assert is_strictly_increasing(sequence)

            assert is_subsequence(sequence, values)

        assert minimum_removals(values) == (
            len(values) - expected
        )


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Binary Search Approach
#
# Step 1: Initialize an empty tails array.
# Step 2: Traverse the input array.
# Step 3: Find the first tail >= current number.
# Step 4: Replace that tail if it exists.
# Step 5: Otherwise append the current number.
# Step 6: Continue until all elements are processed.
# Step 7: Return the length of tails.
#
# tails[i] represents the smallest known ending
# value of an increasing subsequence of length i+1.
#
# Important:
# The tails array itself is not necessarily
# a valid subsequence of the original input.
# Parent pointers are required for reconstruction.


# Complexity Analysis:
#
# n = number of elements
# L = length of longest increasing subsequence
#
# Method 1 - Recursion:
# Time Complexity: O(2^n)
# Auxiliary Space: O(n)
#
# Method 2 - Memoization:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n^2)
#
# Method 3 - Dynamic Programming:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Method 4 - Binary Search:
# Time Complexity: O(n log(L + 1))
# Auxiliary Space: O(L)
#
# Method 5 - Manual Binary Search:
# Time Complexity: O(n log(L + 1))
# Auxiliary Space: O(L)
#
# Method 6 - Space-Optimized Tabulation:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# DP Reconstruction:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Binary Search Reconstruction:
# Time Complexity: O(n log(L + 1))
# Auxiliary Space: O(n)
#
# Count LIS:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
# Assuming unit-cost integer arithmetic.
#
# Algorithm tracing stores snapshots and
# requires additional time and memory.


# Assumptions:
# Input contains integers.
# Subsequence must be strictly increasing.
# Equal values cannot extend a strict LIS.
# Empty arrays return length zero.
# Negative numbers are supported.
# Original input is not modified.
# Multiple valid longest subsequences may exist.
# Recursive methods are intended for small inputs.


# Recommended Interview Approach:
# Binary Search
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n) worst case
