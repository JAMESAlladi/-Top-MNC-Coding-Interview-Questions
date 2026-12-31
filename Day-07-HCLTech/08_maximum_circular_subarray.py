
# Company: HCLTech (Interview Practice)
# Day 07 - Question 08
# Question: Maximum Sum Circular Subarray
# Difficulty: Medium

import random


# Validate Input
def validate_array(nums):

    if not nums:

        raise ValueError("Array cannot be empty")


# Method 1: Brute Force
def max_circular_brute_force(nums):

    validate_array(nums)

    n = len(nums)

    maximum = nums[0]

    for start in range(n):

        for length in range(1, n + 1):

            current_sum = sum(
                nums[(start + i) % n]
                for i in range(length)
            )

            maximum = max(
                maximum, current_sum
            )

    return maximum


# Method 2: Optimized Nested Loops
def max_circular_nested_loops(nums):

    validate_array(nums)

    n = len(nums)

    maximum = nums[0]

    for start in range(n):

        current_sum = 0

        for length in range(n):

            index = (start + length) % n

            current_sum += nums[index]

            maximum = max(
                maximum, current_sum
            )

    return maximum


# Method 3: Using Doubled Array
def max_circular_doubled_array(nums):

    validate_array(nums)

    n = len(nums)

    doubled = nums + nums

    maximum = nums[0]

    for start in range(n):

        current_sum = 0

        for end in range(start, start + n):

            current_sum += doubled[end]

            maximum = max(
                maximum, current_sum
            )

    return maximum


# Helper Function:
# Maximum Subarray Sum
def kadane_max(nums):

    validate_array(nums)

    current_max = nums[0]

    maximum = nums[0]

    for i in range(1, len(nums)):

        number = nums[i]

        current_max = max(
            number,
            current_max + number
        )

        maximum = max(
            maximum, current_max
        )

    return maximum


# Helper Function:
# Minimum Subarray Sum
def kadane_min(nums):

    validate_array(nums)

    current_min = nums[0]

    minimum = nums[0]

    for i in range(1, len(nums)):

        number = nums[i]

        current_min = min(
            number,
            current_min + number
        )

        minimum = min(
            minimum, current_min
        )

    return minimum


# Method 4: Using Kadane's Algorithm
def max_circular_kadane(nums):

    validate_array(nums)

    maximum = kadane_max(nums)

    # Handle all-negative arrays
    if maximum < 0:

        return maximum

    minimum = kadane_min(nums)

    total_sum = sum(nums)

    circular_sum = total_sum - minimum

    return max(maximum, circular_sum)


# Method 5: Dynamic Programming
def max_circular_dp(nums):

    validate_array(nums)

    n = len(nums)

    max_dp = [0] * n

    min_dp = [0] * n

    max_dp[0] = nums[0]

    min_dp[0] = nums[0]

    for i in range(1, n):

        max_dp[i] = max(
            nums[i],
            max_dp[i - 1] + nums[i]
        )

        min_dp[i] = min(
            nums[i],
            min_dp[i - 1] + nums[i]
        )

    maximum = max(max_dp)

    minimum = min(min_dp)

    if maximum < 0:

        return maximum

    return max(
        maximum,
        sum(nums) - minimum
    )


# Method 6: Single-Pass Kadane
# Recommended Interview Approach
def max_circular_optimized(nums):

    validate_array(nums)

    total_sum = 0

    current_max = 0

    current_min = 0

    maximum = nums[0]

    minimum = nums[0]

    for number in nums:

        current_max = max(
            number,
            current_max + number
        )

        maximum = max(
            maximum, current_max
        )

        current_min = min(
            number,
            current_min + number
        )

        minimum = min(
            minimum, current_min
        )

        total_sum += number

    # Prevent selecting an empty subarray
    if maximum < 0:

        return maximum

    return max(
        maximum,
        total_sum - minimum
    )


# Additional Function:
# Find Actual Maximum Circular Subarray
def find_max_circular_subarray(nums):

    validate_array(nums)

    n = len(nums)

    best_sum = nums[0]

    best_start = 0

    best_length = 1

    for start in range(n):

        current_sum = 0

        for length in range(1, n + 1):

            index = (start + length - 1) % n

            current_sum += nums[index]

            if current_sum > best_sum:

                best_sum = current_sum

                best_start = start

                best_length = length

    return [
        nums[(best_start + i) % n]
        for i in range(best_length)
    ]


# Additional Function:
# Maximum Non-Circular Subarray
def max_normal_subarray(nums):

    return kadane_max(nums)


# Additional Function:
# Minimum Subarray Sum
def min_normal_subarray(nums):

    return kadane_min(nums)


# Additional Function:
# Check Whether Wrapping Improves Result
def is_wrapping_better(nums):

    validate_array(nums)

    return (
        max_circular_optimized(nums)
        > kadane_max(nums)
    )


# Additional Function:
# Display Circular Subarray Details
def circular_subarray_details(nums):

    validate_array(nums)

    maximum = kadane_max(nums)

    minimum = kadane_min(nums)

    total = sum(nums)

    result = max_circular_optimized(nums)

    return {
        "original_array": nums.copy(),
        "total_sum": total,
        "maximum_normal_sum": maximum,
        "minimum_subarray_sum": minimum,
        "maximum_circular_sum": result,
        "best_subarray": (
            find_max_circular_subarray(nums)
        ),
        "wrapping_is_better": result > maximum
    }


# Additional Function:
# Record Kadane Algorithm Steps
def circular_algorithm_steps(nums):

    validate_array(nums)

    current_max = 0

    current_min = 0

    maximum = nums[0]

    minimum = nums[0]

    total = 0

    steps = []

    for index, number in enumerate(nums):

        current_max = max(
            number,
            current_max + number
        )

        current_min = min(
            number,
            current_min + number
        )

        maximum = max(
            maximum, current_max
        )

        minimum = min(
            minimum, current_min
        )

        total += number

        steps.append({
            "index": index,
            "number": number,
            "current_max": current_max,
            "current_min": current_min,
            "maximum_sum": maximum,
            "minimum_sum": minimum,
            "running_total": total
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [5, -3, 5]

    print("Original Array:", numbers)

    print("Using Brute Force:",
          max_circular_brute_force(numbers))

    print("Using Nested Loops:",
          max_circular_nested_loops(numbers))

    print("Using Doubled Array:",
          max_circular_doubled_array(numbers))

    print("Using Kadane's Algorithm:",
          max_circular_kadane(numbers))

    print("Using Dynamic Programming:",
          max_circular_dp(numbers))

    print("Using Optimized Kadane:",
          max_circular_optimized(numbers))

    print("Total Array Sum:",
          sum(numbers))

    print("Maximum Normal Sum:",
          max_normal_subarray(numbers))

    print("Minimum Subarray Sum:",
          min_normal_subarray(numbers))

    print("Best Circular Subarray:",
          find_max_circular_subarray(numbers))

    print("Is Wrapping Better:",
          is_wrapping_better(numbers))

    print("Circular Subarray Details:",
          circular_subarray_details(numbers))

    print("\nAlgorithm Steps:")

    for step in circular_algorithm_steps(numbers):

        print(step)


    # Test Cases
    test_cases = [
        ([5, -3, 5], 10),
        ([1, -2, 3, -2], 3),
        ([8, -1, 3, 4], 15),
        ([-3, -2, -5], -2),
        ([1, 2, 3, 4], 10),
        ([10, -12, 11], 21),
        ([0, 0, 0], 0),
        ([7], 7),
        ([-7], -7),
        ([0], 0),
        ([5, -5, 5], 10),
        ([-1, 0, -2], 0),
        ([2, -1, 2, -1], 3),
        ([3, -1, 2, -1], 4),
        ([9, -4, -7, 9], 18),
        ([4, 4, 4, 4], 16),
        ([-4, -4, -4], -4),
        ([100, -200, 100], 200)
    ]


    # Test All Six Methods
    methods = (
        max_circular_brute_force,
        max_circular_nested_loops,
        max_circular_doubled_array,
        max_circular_kadane,
        max_circular_dp,
        max_circular_optimized
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected

            assert values == original


    # Maximum Subarray Tests
    assert kadane_max([5, -3, 5]) == 7

    assert kadane_max([-3, -2, -5]) == -2

    assert kadane_max([1, 2, 3]) == 6


    # Minimum Subarray Tests
    assert kadane_min([5, -3, 5]) == -3

    assert kadane_min([-3, -2, -5]) == -10

    assert kadane_min([1, 2, 3]) == 1


    # Actual Subarray Tests
    assert find_max_circular_subarray(
        [5, -3, 5]
    ) == [5, 5]

    assert find_max_circular_subarray(
        [-3, -2, -5]
    ) == [-2]

    assert find_max_circular_subarray(
        [1, 2, 3]
    ) == [1, 2, 3]


    # Wrapping Tests
    assert is_wrapping_better(
        [5, -3, 5]
    ) is True

    assert is_wrapping_better(
        [1, 2, 3]
    ) is False

    assert is_wrapping_better(
        [-3, -2, -5]
    ) is False


    # Details Tests
    details = circular_subarray_details(
        [5, -3, 5]
    )

    assert details["total_sum"] == 7

    assert details["maximum_normal_sum"] == 7

    assert details["minimum_subarray_sum"] == -3

    assert details["maximum_circular_sum"] == 10


    # Algorithm Steps Tests
    steps = circular_algorithm_steps(
        [5, -3, 5]
    )

    assert len(steps) == 3

    assert steps[-1]["running_total"] == 7

    assert steps[-1]["maximum_sum"] == 7

    assert steps[-1]["minimum_sum"] == -3


    # Empty Array Tests
    for method in methods:

        try:

            method([])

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
            rng.randint(-20, 20)
            for _ in range(rng.randint(1, 15))
        ]

        expected = max_circular_nested_loops(
            values
        )

        for method in methods:

            assert method(values) == expected

        subarray = find_max_circular_subarray(
            values
        )

        assert sum(subarray) == expected

        assert 1 <= len(subarray) <= len(values)


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Calculate the maximum normal
#         subarray sum using Kadane.
#
# Step 2: Calculate the minimum normal
#         subarray sum.
#
# Step 3: Calculate the total array sum.
#
# Step 4: Calculate the wrapping sum:
#         total_sum - minimum_sum
#
# Step 5: Handle all-negative arrays.
#
# Step 6: Return the maximum of the normal
#         and wrapping sums.


# Complexity Analysis:
# n = number of array elements

# Method 1 - Brute Force:
# Time Complexity: O(n^3)
# Auxiliary Space: O(1)

# Method 2 - Nested Loops:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 3 - Doubled Array:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 4 - Kadane's Algorithm:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 5 - Dynamic Programming:
# Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 6 - Optimized Kadane:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Finding actual circular subarray:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1), excluding output

# Recording algorithm steps:
# Time Complexity: O(n)
# Space Complexity: O(n)


# Assumptions:
# Input is a nonempty list of integers.
# Empty arrays raise ValueError.
# Negative numbers and zeros are supported.
# Subarrays must contain at least one element.
# Each array position can be used only once.
# Original arrays are not modified.

# Recommended Interview Approach:
# Single-Pass Optimized Kadane's Algorithm
