
# Company: Deloitte (Interview Practice)
# Day 09 - Question 08
# Question: Maximum Sum Increasing Subsequence
# Difficulty: Medium

import random

from functools import lru_cache
from itertools import combinations


# Method 1: Brute Force
def max_sum_brute_force(arr):

    if not arr:
        return 0

    maximum = max(arr)

    for length in range(1, len(arr) + 1):

        for subsequence in combinations(arr, length):

            if all(
                subsequence[i] < subsequence[i + 1]
                for i in range(length - 1)
            ):

                maximum = max(
                    maximum,
                    sum(subsequence)
                )

    return maximum


# Method 2: Recursive Approach
def max_sum_recursive(arr):

    if not arr:
        return 0

    def ending_at(i):

        maximum = arr[i]

        for j in range(i):

            if arr[j] < arr[i]:

                maximum = max(
                    maximum,
                    ending_at(j) + arr[i]
                )

        return maximum

    return max(
        ending_at(i)
        for i in range(len(arr))
    )


# Method 3: Memoization
# Top-Down Dynamic Programming
def max_sum_memoization(arr):

    if not arr:
        return 0

    @lru_cache(maxsize=None)
    def ending_at(i):

        maximum = arr[i]

        for j in range(i):

            if arr[j] < arr[i]:

                maximum = max(
                    maximum,
                    ending_at(j) + arr[i]
                )

        return maximum

    return max(
        ending_at(i)
        for i in range(len(arr))
    )


# Method 4: Bottom-Up Dynamic Programming
# Recommended Interview Approach
def max_sum_increasing_subsequence(arr):

    if not arr:
        return 0

    n = len(arr)

    dp = arr.copy()

    for i in range(1, n):

        for j in range(i):

            if arr[j] < arr[i]:

                dp[i] = max(
                    dp[i],
                    dp[j] + arr[i]
                )

    return max(dp)


# Method 5: Dynamic Programming
# Reverse Traversal
def max_sum_reverse_dp(arr):

    if not arr:
        return 0

    n = len(arr)

    dp = arr.copy()

    for i in range(n - 2, -1, -1):

        for j in range(i + 1, n):

            if arr[i] < arr[j]:

                dp[i] = max(
                    dp[i],
                    arr[i] + dp[j]
                )

    return max(dp)


# Method 6: Fenwick Tree
# Optimized O(n log n) Approach
def max_sum_fenwick(arr):

    if not arr:
        return 0

    values = sorted(set(arr))

    ranks = {
        value: i + 1
        for i, value in enumerate(values)
    }

    size = len(values)

    tree = [0] * (size + 1)

    def query(index):

        maximum = 0

        while index > 0:

            maximum = max(
                maximum,
                tree[index]
            )

            index -= index & -index

        return maximum

    def update(index, value):

        while index <= size:

            tree[index] = max(
                tree[index],
                value
            )

            index += index & -index

    maximum = max(arr)

    for number in arr:

        rank = ranks[number]

        # Query only strictly smaller values
        previous_sum = query(rank - 1)

        current_sum = number + previous_sum

        update(rank, current_sum)

        maximum = max(
            maximum,
            current_sum
        )

    return maximum


# Additional Function:
# Return Actual Maximum Sum Subsequence
def find_max_sum_subsequence(arr):

    if not arr:
        return []

    n = len(arr)

    dp = arr.copy()

    parent = [-1] * n

    for i in range(1, n):

        for j in range(i):

            if (
                arr[j] < arr[i]
                and dp[j] + arr[i] > dp[i]
            ):

                dp[i] = dp[j] + arr[i]

                parent[i] = j

    index = max(
        range(n),
        key=lambda i: dp[i]
    )

    result = []

    while index != -1:

        result.append(arr[index])

        index = parent[index]

    result.reverse()

    return result


# Additional Function:
# Maximum Sum Decreasing Subsequence
def max_sum_decreasing_subsequence(arr):

    if not arr:
        return 0

    dp = arr.copy()

    for i in range(1, len(arr)):

        for j in range(i):

            if arr[j] > arr[i]:

                dp[i] = max(
                    dp[i],
                    dp[j] + arr[i]
                )

    return max(dp)


# Additional Function:
# Maximum Sum Non-Decreasing Subsequence
def max_sum_non_decreasing(arr):

    if not arr:
        return 0

    dp = arr.copy()

    for i in range(1, len(arr)):

        for j in range(i):

            if arr[j] <= arr[i]:

                dp[i] = max(
                    dp[i],
                    dp[j] + arr[i]
                )

    return max(dp)


# Additional Function:
# Longest Increasing Subsequence Length
def longest_increasing_subsequence_length(arr):

    if not arr:
        return 0

    dp = [1] * len(arr)

    for i in range(1, len(arr)):

        for j in range(i):

            if arr[j] < arr[i]:

                dp[i] = max(
                    dp[i],
                    dp[j] + 1
                )

    return max(dp)


# Additional Function:
# Check Strictly Increasing Sequence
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
# Return Dynamic Programming Array
def max_sum_dp_array(arr):

    dp = arr.copy()

    for i in range(1, len(arr)):

        for j in range(i):

            if arr[j] < arr[i]:

                dp[i] = max(
                    dp[i],
                    dp[j] + arr[i]
                )

    return dp


# Additional Function:
# Display Subsequence Details
def max_sum_details(arr):

    subsequence = find_max_sum_subsequence(arr)

    return {
        "original_array": arr.copy(),
        "maximum_sum": sum(subsequence),
        "subsequence": subsequence,
        "subsequence_length": len(subsequence),
        "longest_increasing_length":
            longest_increasing_subsequence_length(arr),
        "dp_array": max_sum_dp_array(arr),
        "maximum_decreasing_sum":
            max_sum_decreasing_subsequence(arr),
        "maximum_non_decreasing_sum":
            max_sum_non_decreasing(arr)
    }


# Additional Function:
# Record Dynamic Programming Steps
def max_sum_algorithm_steps(arr):

    dp = arr.copy()

    steps = []

    for i in range(len(arr)):

        updates = []

        for j in range(i):

            if arr[j] < arr[i]:

                candidate = dp[j] + arr[i]

                if candidate > dp[i]:

                    updates.append({
                        "previous_index": j,
                        "previous_sum": dp[i],
                        "updated_sum": candidate
                    })

                    dp[i] = candidate

        steps.append({
            "index": i,
            "element": arr[i],
            "maximum_ending_sum": dp[i],
            "updates": updates,
            "dp_array": dp.copy()
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [1, 101, 2, 3, 100, 4, 5]

    print("Original Array:", arr)

    print("Brute Force:",
          max_sum_brute_force(arr))

    print("Recursive Approach:",
          max_sum_recursive(arr))

    print("Memoization:",
          max_sum_memoization(arr))

    print("Dynamic Programming:",
          max_sum_increasing_subsequence(arr))

    print("Reverse Dynamic Programming:",
          max_sum_reverse_dp(arr))

    print("Fenwick Tree:",
          max_sum_fenwick(arr))

    print("Maximum Sum Subsequence:",
          find_max_sum_subsequence(arr))

    print("Maximum Decreasing Sum:",
          max_sum_decreasing_subsequence(arr))

    print("Maximum Non-Decreasing Sum:",
          max_sum_non_decreasing(arr))

    print("Longest Increasing Length:",
          longest_increasing_subsequence_length(arr))

    print("DP Array:",
          max_sum_dp_array(arr))

    print("Subsequence Details:",
          max_sum_details(arr))

    print("\nAlgorithm Steps:")

    for step in max_sum_algorithm_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], 0),
        ([7], 7),
        ([-7], -7),
        ([0], 0),
        ([1, 2], 3),
        ([2, 1], 2),
        ([10, 10, 10], 10),
        ([1, 101, 2, 3, 100, 4, 5], 106),
        ([1, 2, 3, 4, 5], 15),
        ([5, 4, 3, 2, 1], 5),
        ([4, 6, 1, 3, 8, 4, 6], 18),
        ([-5, -2, -8], -2),
        ([-5, -4, -3], -3),
        ([-5, 1, 2, 3], 6),
        ([0, 1, 2], 3),
        ([0, 0, 0], 0),
        ([3, 3, 4], 7),
        ([10, 1, 2, 3], 10),
        ([2, 5, 3, 7, 11, 8], 25),
        ([100, 1, 2, 3, 4], 100)
    ]


    # Test All Six Methods
    methods = (
        max_sum_brute_force,
        max_sum_recursive,
        max_sum_memoization,
        max_sum_increasing_subsequence,
        max_sum_reverse_dp,
        max_sum_fenwick
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Original input must remain unchanged
            assert values == original


    # Subsequence Reconstruction Tests
    assert find_max_sum_subsequence(arr) == [
        1, 2, 3, 100
    ]

    assert find_max_sum_subsequence(
        [5, 4, 3, 2, 1]
    ) == [5]

    assert find_max_sum_subsequence(
        [-5, -2, -8]
    ) == [-2]

    assert find_max_sum_subsequence(
        [10, 10, 10]
    ) == [10]

    assert find_max_sum_subsequence([]) == []


    # Decreasing Subsequence Tests
    assert max_sum_decreasing_subsequence(arr) == 206

    assert max_sum_decreasing_subsequence(
        [5, 4, 3, 2, 1]
    ) == 15

    assert max_sum_decreasing_subsequence(
        [1, 2, 3]
    ) == 3

    assert max_sum_decreasing_subsequence([]) == 0


    # Non-Decreasing Subsequence Tests
    assert max_sum_non_decreasing(
        [10, 10, 10]
    ) == 30

    assert max_sum_non_decreasing(
        [1, 2, 2, 3]
    ) == 8

    assert max_sum_non_decreasing(
        [-5, -2, -2]
    ) == -2

    assert max_sum_non_decreasing([]) == 0


    # Longest Increasing Subsequence Tests
    assert longest_increasing_subsequence_length(
        arr
    ) == 5

    assert longest_increasing_subsequence_length(
        [1, 2, 3, 4, 5]
    ) == 5

    assert longest_increasing_subsequence_length(
        [5, 4, 3, 2, 1]
    ) == 1

    assert longest_increasing_subsequence_length([]) == 0


    # Increasing Sequence Tests
    assert is_strictly_increasing(
        [1, 2, 3]
    ) is True

    assert is_strictly_increasing(
        [1, 1, 2]
    ) is False

    assert is_strictly_increasing(
        [3, 2, 1]
    ) is False

    assert is_strictly_increasing([]) is True


    # Subsequence Validation Tests
    assert is_subsequence(
        [1, 2, 3, 100],
        arr
    ) is True

    assert is_subsequence(
        [100, 101],
        arr
    ) is False

    assert is_subsequence([], arr) is True


    # Dynamic Programming Array Tests
    assert max_sum_dp_array(arr) == [
        1, 102, 3, 6, 106, 10, 15
    ]

    assert max_sum_dp_array(
        [1, 2, 3]
    ) == [1, 3, 6]

    assert max_sum_dp_array(
        [-5, -4, -3]
    ) == [-5, -4, -3]

    assert max_sum_dp_array([]) == []


    # Details Tests
    details = max_sum_details(arr)

    assert details["maximum_sum"] == 106

    assert details["subsequence"] == [
        1, 2, 3, 100
    ]

    assert details["subsequence_length"] == 4

    assert details["longest_increasing_length"] == 5


    # Algorithm Steps Tests
    steps = max_sum_algorithm_steps(arr)

    assert len(steps) == len(arr)

    assert steps[0]["maximum_ending_sum"] == 1

    assert steps[4]["maximum_ending_sum"] == 106

    assert steps[-1]["dp_array"] == [
        1, 102, 3, 6, 106, 10, 15
    ]

    assert max_sum_algorithm_steps([]) == []


    # Randomized Verification
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-20, 20)
            for _ in range(rng.randint(0, 10))
        ]

        expected = max_sum_brute_force(values)

        for method in methods:

            assert method(values) == expected

        subsequence = find_max_sum_subsequence(
            values
        )

        assert sum(subsequence) == expected

        assert is_strictly_increasing(subsequence)

        assert is_subsequence(subsequence, values)

        if values:

            assert subsequence


    # Large Input Tests
    increasing = list(range(1, 10001))

    decreasing = list(range(10000, 0, -1))

    duplicates = [7] * 10000

    assert max_sum_fenwick(increasing) == 50005000

    assert max_sum_fenwick(decreasing) == 10000

    assert max_sum_fenwick(duplicates) == 7

    assert max_sum_fenwick(
        [-10] * 10000
    ) == -10

    print("\nAll test cases passed!")


# Algorithm Explanation:
# Bottom-Up Dynamic Programming
#
# Step 1: Initialize dp as a copy of the array.
#
# Step 2: For every index i, examine all
#         previous indices j.
#
# Step 3: If arr[j] < arr[i], the current
#         element can extend that subsequence.
#
# Step 4: Update:
#         dp[i] = max(dp[i], dp[j] + arr[i])
#
# Step 5: Return the maximum value in dp.
#
# Step 6: Use a parent array if the actual
#         subsequence must be reconstructed.


# Complexity Analysis:
#
# n = number of elements
# u = number of distinct elements
#
# Brute Force:
# Time Complexity: O(n * 2^n)
# Auxiliary Space: O(n)
#
# Recursive Approach:
# Time Complexity: O(2^n)
# Auxiliary Space: O(n)
#
# Memoization:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Bottom-Up Dynamic Programming:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Reverse Dynamic Programming:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Fenwick Tree:
# Expected Time: O(n log(u + 1))
# Auxiliary Space: O(u)
# Includes coordinate compression.
#
# Subsequence Reconstruction:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Algorithm Tracing:
# Time Complexity: O(n^2)
# Trace Storage: O(n^2)


# Assumptions:
# Input is a list of integers.
# Subsequence must be strictly increasing.
# Original element order is preserved.
# Equal elements cannot extend the sequence.
# Negative numbers and zero are supported.
# Empty input returns zero.
# Nonempty input requires a nonempty subsequence.
# Original input is not modified.
# If several optimal subsequences exist,
# reconstruction returns one of them.


# Recommended Interview Approach:
# Bottom-Up Dynamic Programming
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Advanced Optimization:
# Fenwick Tree with Coordinate Compression
# Expected Time Complexity: O(n log n)
