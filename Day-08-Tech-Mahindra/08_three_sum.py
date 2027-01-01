
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 08
# Question: Find Triplets With Zero Sum
# Difficulty: Medium

import random
from itertools import combinations


# Method 1: Brute Force Approach
def three_sum_brute_force(arr):

    result = set()

    n = len(arr)

    for i in range(n - 2):

        for j in range(i + 1, n - 1):

            for k in range(j + 1, n):

                if arr[i] + arr[j] + arr[k] == 0:

                    triplet = tuple(sorted([
                        arr[i],
                        arr[j],
                        arr[k]
                    ]))

                    result.add(triplet)

    return [
        list(triplet)
        for triplet in sorted(result)
    ]


# Method 2: Using Hash Set
def three_sum_hashset(arr):

    result = set()

    for i in range(len(arr) - 2):

        seen = set()

        for j in range(i + 1, len(arr)):

            required = -arr[i] - arr[j]

            if required in seen:

                triplet = tuple(sorted([
                    arr[i],
                    arr[j],
                    required
                ]))

                result.add(triplet)

            seen.add(arr[j])

    return [
        list(triplet)
        for triplet in sorted(result)
    ]


# Method 3: Sorting and Two Pointers
# Recommended Interview Approach
def three_sum_two_pointers(arr):

    nums = sorted(arr)

    result = []

    n = len(nums)

    for i in range(n - 2):

        # Skip duplicate first elements
        if i > 0 and nums[i] == nums[i - 1]:

            continue

        # Positive first element cannot
        # produce a zero-sum triplet
        if nums[i] > 0:

            break

        left = i + 1
        right = n - 1

        while left < right:

            total = (
                nums[i]
                + nums[left]
                + nums[right]
            )

            if total == 0:

                result.append([
                    nums[i],
                    nums[left],
                    nums[right]
                ])

                left += 1
                right -= 1

                # Skip duplicate left elements
                while (
                    left < right
                    and nums[left] == nums[left - 1]
                ):

                    left += 1

                # Skip duplicate right elements
                while (
                    left < right
                    and nums[right] == nums[right + 1]
                ):

                    right -= 1

            elif total < 0:

                left += 1

            else:

                right -= 1

    return result


# Method 4: Using itertools.combinations
def three_sum_combinations(arr):

    result = {
        tuple(sorted(triplet))
        for triplet in combinations(arr, 3)
        if sum(triplet) == 0
    }

    return [
        list(triplet)
        for triplet in sorted(result)
    ]


# Method 5: Optimized Two Pointers
# Uses minimum and maximum sum pruning
def three_sum_optimized(arr):

    nums = sorted(arr)

    result = []

    n = len(nums)

    for i in range(n - 2):

        if i > 0 and nums[i] == nums[i - 1]:

            continue

        minimum_sum = (
            nums[i]
            + nums[i + 1]
            + nums[i + 2]
        )

        if minimum_sum > 0:

            break

        maximum_sum = (
            nums[i]
            + nums[n - 2]
            + nums[n - 1]
        )

        if maximum_sum < 0:

            continue

        left = i + 1
        right = n - 1

        while left < right:

            total = (
                nums[i]
                + nums[left]
                + nums[right]
            )

            if total < 0:

                left += 1

            elif total > 0:

                right -= 1

            else:

                result.append([
                    nums[i],
                    nums[left],
                    nums[right]
                ])

                left += 1
                right -= 1

                while (
                    left < right
                    and nums[left] == nums[left - 1]
                ):

                    left += 1

                while (
                    left < right
                    and nums[right] == nums[right + 1]
                ):

                    right -= 1

    return result


# Additional Function:
# Find Triplets With Any Target Sum
def three_sum_target(arr, target):

    nums = sorted(arr)

    result = []

    for i in range(len(nums) - 2):

        if i > 0 and nums[i] == nums[i - 1]:

            continue

        left = i + 1
        right = len(nums) - 1

        while left < right:

            total = (
                nums[i]
                + nums[left]
                + nums[right]
            )

            if total == target:

                result.append([
                    nums[i],
                    nums[left],
                    nums[right]
                ])

                left += 1
                right -= 1

                while (
                    left < right
                    and nums[left] == nums[left - 1]
                ):

                    left += 1

                while (
                    left < right
                    and nums[right] == nums[right + 1]
                ):

                    right -= 1

            elif total < target:

                left += 1

            else:

                right -= 1

    return result


# Additional Function:
# Count Unique Zero-Sum Triplets
def count_triplets(arr):

    return len(
        three_sum_two_pointers(arr)
    )


# Additional Function:
# Check Whether a Target Triplet Exists
def has_triplet(arr, target=0):

    nums = sorted(arr)

    for i in range(len(nums) - 2):

        left = i + 1
        right = len(nums) - 1

        while left < right:

            total = (
                nums[i]
                + nums[left]
                + nums[right]
            )

            if total == target:

                return True

            if total < target:

                left += 1

            else:

                right -= 1

    return False


# Additional Function:
# Find All Zero-Sum Index Triplets
# Different index combinations are preserved
def three_sum_indices(arr):

    result = []

    for i, j, k in combinations(
        range(len(arr)), 3
    ):

        if arr[i] + arr[j] + arr[k] == 0:

            result.append([i, j, k])

    return result


# Additional Function:
# Find Three Sum Closest to Target
# Returns smaller sum when distances tie
def three_sum_closest(arr, target):

    if len(arr) < 3:

        raise ValueError(
            "At least three elements are required"
        )

    nums = sorted(arr)

    closest = sum(nums[:3])

    for i in range(len(nums) - 2):

        left = i + 1
        right = len(nums) - 1

        while left < right:

            total = (
                nums[i]
                + nums[left]
                + nums[right]
            )

            if (
                abs(total - target),
                total
            ) < (
                abs(closest - target),
                closest
            ):

                closest = total

            if total == target:

                return total

            if total < target:

                left += 1

            else:

                right -= 1

    return closest


# Additional Function:
# Display Three Sum Details
def three_sum_details(arr):

    triplets = three_sum_two_pointers(arr)

    return {
        "original_array": arr.copy(),
        "sorted_array": sorted(arr),
        "target": 0,
        "triplets": triplets,
        "total_unique_triplets": len(triplets),
        "has_triplet": bool(triplets)
    }


# Additional Function:
# Record Two Pointer Algorithm Steps
def three_sum_steps(arr):

    nums = sorted(arr)

    steps = []

    for i in range(len(nums) - 2):

        if i > 0 and nums[i] == nums[i - 1]:

            continue

        if nums[i] > 0:

            break

        left = i + 1
        right = len(nums) - 1

        while left < right:

            total = (
                nums[i]
                + nums[left]
                + nums[right]
            )

            if total == 0:

                action = "Triplet found"

            elif total < 0:

                action = "Move left pointer right"

            else:

                action = "Move right pointer left"

            steps.append({
                "fixed_index": i,
                "left_index": left,
                "right_index": right,
                "values": [
                    nums[i],
                    nums[left],
                    nums[right]
                ],
                "sum": total,
                "action": action
            })

            if total == 0:

                left += 1
                right -= 1

                while (
                    left < right
                    and nums[left] == nums[left - 1]
                ):

                    left += 1

                while (
                    left < right
                    and nums[right] == nums[right + 1]
                ):

                    right -= 1

            elif total < 0:

                left += 1

            else:

                right -= 1

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [-1, 0, 1, 2, -1, -4]

    print("Original Array:", arr)

    print("Sorted Array:", sorted(arr))

    print("Brute Force:",
          three_sum_brute_force(arr))

    print("Hash Set:",
          three_sum_hashset(arr))

    print("Two Pointers:",
          three_sum_two_pointers(arr))

    print("Using Combinations:",
          three_sum_combinations(arr))

    print("Optimized Two Pointers:",
          three_sum_optimized(arr))

    print("Total Unique Triplets:",
          count_triplets(arr))

    print("Has Zero-Sum Triplet:",
          has_triplet(arr))

    print("Triplets With Target 2:",
          three_sum_target(arr, 2))

    print("Index Triplets:",
          three_sum_indices(arr))

    print("Closest Sum to Target 1:",
          three_sum_closest(
              [-1, 2, 1, -4], 1
          ))

    print("Three Sum Details:",
          three_sum_details(arr))

    print("\nAlgorithm Steps:")

    for step in three_sum_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], []),
        ([0], []),
        ([0, 0], []),
        ([0, 0, 0], [[0, 0, 0]]),
        ([0, 0, 0, 0], [[0, 0, 0]]),
        ([1, 2, 3], []),
        ([-1, -2, -3], []),
        ([-1, 0, 1], [[-1, 0, 1]]),
        (
            [-1, 0, 1, 2, -1, -4],
            [[-1, -1, 2], [-1, 0, 1]]
        ),
        (
            [-2, 0, 1, 1, 2],
            [[-2, 0, 2], [-2, 1, 1]]
        ),
        (
            [-2, 0, 0, 2, 2],
            [[-2, 0, 2]]
        ),
        ([-2, 1, 1], [[-2, 1, 1]]),
        ([-1, -1, 2], [[-1, -1, 2]]),
        (
            [-3, -2, -1, 0, 1, 2, 3],
            [
                [-3, 0, 3],
                [-3, 1, 2],
                [-2, -1, 3],
                [-2, 0, 2],
                [-1, 0, 1]
            ]
        ),
        ([5, 5, 5], []),
        (
            [-1000000, 0, 1000000],
            [[-1000000, 0, 1000000]]
        )
    ]


    # Test All Five Methods
    methods = (
        three_sum_brute_force,
        three_sum_hashset,
        three_sum_two_pointers,
        three_sum_combinations,
        three_sum_optimized
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Original array must remain unchanged
            assert values == original


    # Target Sum Tests
    assert three_sum_target(
        [1, 2, 3, 4, 5], 9
    ) == [
        [1, 3, 5],
        [2, 3, 4]
    ]

    assert three_sum_target(
        [1, 1, 1, 1], 3
    ) == [[1, 1, 1]]

    assert three_sum_target(
        [-3, -2, -1, 0], -6
    ) == [[-3, -2, -1]]

    assert three_sum_target(
        [1, 2, 3], 100
    ) == []

    assert three_sum_target([], 0) == []


    # Count Triplets Tests
    assert count_triplets(arr) == 2

    assert count_triplets([0, 0, 0, 0]) == 1

    assert count_triplets([1, 2, 3]) == 0

    assert count_triplets([]) == 0


    # Triplet Existence Tests
    assert has_triplet(arr) is True

    assert has_triplet([1, 2, 3]) is False

    assert has_triplet([1, 2, 3], 6) is True

    assert has_triplet([]) is False


    # Index Triplet Tests
    assert three_sum_indices(arr) == [
        [0, 1, 2],
        [0, 3, 4],
        [1, 2, 4]
    ]

    assert three_sum_indices(
        [0, 0, 0, 0]
    ) == [
        [0, 1, 2],
        [0, 1, 3],
        [0, 2, 3],
        [1, 2, 3]
    ]

    assert three_sum_indices([]) == []


    # Closest Sum Tests
    assert three_sum_closest(
        [-1, 2, 1, -4], 1
    ) == 2

    assert three_sum_closest(
        [0, 0, 0], 1
    ) == 0

    assert three_sum_closest(
        [1, 2, 3, 4], 9
    ) == 9

    # Equal distance: choose smaller sum
    assert three_sum_closest(
        [0, 2, 4, 6], 7
    ) == 6

    try:

        three_sum_closest([1, 2], 3)

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Expected ValueError"
        )


    # Details Tests
    details = three_sum_details(arr)

    assert details["total_unique_triplets"] == 2

    assert details["has_triplet"] is True

    assert details["triplets"] == [
        [-1, -1, 2],
        [-1, 0, 1]
    ]


    # Algorithm Steps Tests
    steps = three_sum_steps(arr)

    found = [
        step["values"]
        for step in steps
        if step["action"] == "Triplet found"
    ]

    assert found == three_sum_two_pointers(arr)

    assert three_sum_steps([]) == []


    # Large Duplicate Array Test
    assert three_sum_optimized(
        [0] * 10000
    ) == [[0, 0, 0]]


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-10, 10)
            for _ in range(rng.randint(0, 20))
        ]

        expected = three_sum_brute_force(values)

        for method in methods:

            assert method(values) == expected

        assert count_triplets(
            values
        ) == len(expected)

        assert has_triplet(
            values
        ) == bool(expected)

        # Verify arbitrary target sums
        target = rng.randint(-10, 10)

        expected_target = [
            list(triplet)
            for triplet in sorted({
                tuple(sorted(triplet))
                for triplet in combinations(values, 3)
                if sum(triplet) == target
            })
        ]

        assert three_sum_target(
            values, target
        ) == expected_target

        # Verify closest sum against brute force
        if len(values) >= 3:

            expected_closest = min(
                (
                    sum(triplet)
                    for triplet in combinations(
                        values, 3
                    )
                ),
                key=lambda total: (
                    abs(total - target),
                    total
                )
            )

            assert three_sum_closest(
                values, target
            ) == expected_closest


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Sorting and Two Pointers
#
# Step 1: Sort the input array.
# Step 2: Fix the first element at index i.
# Step 3: Initialize left = i + 1.
# Step 4: Initialize right = n - 1.
# Step 5: Calculate the sum of three elements.
# Step 6: If sum is zero, store the triplet.
# Step 7: If sum is negative, increment left.
# Step 8: If sum is positive, decrement right.
# Step 9: Skip duplicate elements.
# Step 10: Repeat for each valid fixed index.


# Complexity Analysis:
#
# n = number of elements
# t = number of unique result triplets
#
# Method 1 - Brute Force:
# Time: O(n^3 + t log(t + 1))
# Extra Space: O(t)
#
# Method 2 - Hash Set:
# Expected Time: O(n^2 + t log(t + 1))
# Extra Space: O(n + t)
#
# Method 3 - Two Pointers:
# Time: O(n^2)
# Extra Space: O(n + t), including output
#
# Method 4 - Combinations:
# Time: O(n^3 + t log(t + 1))
# Extra Space: O(n + t)
#
# Method 5 - Optimized Two Pointers:
# Worst Time: O(n^2)
# Extra Space: O(n + t), including output
#
# Three Sum Closest:
# Time: O(n^2)
# Extra Space: O(n)
#
# Algorithm Tracing:
# Time: O(n^2)
# Extra Space: O(n^2) worst case
#
# The two-pointer scan itself uses O(1)
# auxiliary space, excluding sorting
# and the returned triplets.


# Assumptions:
# Input contains integers.
# Three distinct indices are required.
# Duplicate value triplets are removed.
# Triplets are returned in sorted order.
# Original array is not modified.
# Arrays with fewer than three elements
# return an empty list.
# Closest sum requires at least 3 elements.


# Recommended Interview Approach:
# Sorting and Two Pointers
# Time Complexity: O(n^2)
