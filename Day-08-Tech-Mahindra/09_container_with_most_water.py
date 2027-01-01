
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 09
# Question: Container With Most Water
# Difficulty: Medium

import random
from itertools import combinations


# Helper Function:
# Validate Heights
def validate_heights(heights):

    if any(
        type(height) is not int or height < 0
        for height in heights
    ):

        raise ValueError(
            "Heights must be nonnegative integers"
        )


# Method 1: Brute Force Approach
def max_area_brute_force(heights):

    validate_heights(heights)

    maximum = 0

    for i in range(len(heights)):

        for j in range(i + 1, len(heights)):

            width = j - i

            height = min(
                heights[i],
                heights[j]
            )

            area = width * height

            maximum = max(maximum, area)

    return maximum


# Method 2: Using itertools.combinations
def max_area_combinations(heights):

    validate_heights(heights)

    return max(
        (
            (j - i) * min(
                heights[i],
                heights[j]
            )
            for i, j in combinations(
                range(len(heights)), 2
            )
        ),
        default=0
    )


# Method 3: Two Pointer Approach
# Recommended Interview Solution
def max_area_two_pointers(heights):

    validate_heights(heights)

    left = 0

    right = len(heights) - 1

    maximum = 0

    while left < right:

        width = right - left

        height = min(
            heights[left],
            heights[right]
        )

        area = width * height

        maximum = max(maximum, area)

        if heights[left] < heights[right]:

            left += 1

        else:

            right -= 1

    return maximum


# Method 4: Optimized Two Pointers
# Skip heights that cannot improve the area
def max_area_optimized(heights):

    validate_heights(heights)

    left = 0

    right = len(heights) - 1

    maximum = 0

    while left < right:

        left_height = heights[left]

        right_height = heights[right]

        area = (
            (right - left)
            * min(left_height, right_height)
        )

        maximum = max(maximum, area)

        if left_height <= right_height:

            while (
                left < right
                and heights[left] <= left_height
            ):

                left += 1

        else:

            while (
                left < right
                and heights[right] <= right_height
            ):

                right -= 1

    return maximum


# Method 5: Two Pointers With Upper Bound
def max_area_upper_bound(heights):

    validate_heights(heights)

    if len(heights) < 2:

        return 0

    left = 0

    right = len(heights) - 1

    maximum = 0

    tallest = max(heights)

    while left < right:

        width = right - left

        # No remaining container can
        # exceed this upper bound
        if width * tallest <= maximum:

            break

        area = width * min(
            heights[left],
            heights[right]
        )

        maximum = max(maximum, area)

        if heights[left] < heights[right]:

            left += 1

        else:

            right -= 1

    return maximum


# Additional Function:
# Calculate Area Between Two Indices
def calculate_container_area(
    heights, left, right
):

    validate_heights(heights)

    if not 0 <= left < right < len(heights):

        raise ValueError(
            "Invalid container indices"
        )

    return (
        (right - left)
        * min(heights[left], heights[right])
    )


# Additional Function:
# Find Maximum Area and Container Indices
# Keeps the first optimal pair encountered
# by the two-pointer traversal
def find_best_container(heights):

    validate_heights(heights)

    if len(heights) < 2:

        return 0, -1, -1

    left = 0

    right = len(heights) - 1

    maximum = -1

    best_left = -1

    best_right = -1

    while left < right:

        area = (
            (right - left)
            * min(heights[left], heights[right])
        )

        if area > maximum:

            maximum = area

            best_left = left

            best_right = right

        if heights[left] < heights[right]:

            left += 1

        else:

            right -= 1

    return maximum, best_left, best_right


# Additional Function:
# Find All Maximum-Area Containers
def find_all_best_containers(heights):

    maximum = max_area_two_pointers(heights)

    result = []

    for i in range(len(heights)):

        for j in range(i + 1, len(heights)):

            area = (
                (j - i)
                * min(heights[i], heights[j])
            )

            if area == maximum:

                result.append([i, j])

    return result


# Additional Function:
# Count Maximum-Area Containers
def count_best_containers(heights):

    return len(
        find_all_best_containers(heights)
    )


# Additional Function:
# Display Container Details
def container_details(heights):

    area, left, right = find_best_container(
        heights
    )

    if left == -1:

        return {
            "heights": heights.copy(),
            "maximum_area": 0,
            "left_index": None,
            "right_index": None,
            "left_height": None,
            "right_height": None,
            "width": 0,
            "effective_height": 0
        }

    return {
        "heights": heights.copy(),
        "maximum_area": area,
        "left_index": left,
        "right_index": right,
        "left_height": heights[left],
        "right_height": heights[right],
        "width": right - left,
        "effective_height": min(
            heights[left],
            heights[right]
        )
    }


# Additional Function:
# Record Two Pointer Algorithm Steps
def container_steps(heights):

    validate_heights(heights)

    left = 0

    right = len(heights) - 1

    maximum = 0

    steps = []

    while left < right:

        width = right - left

        height = min(
            heights[left],
            heights[right]
        )

        area = width * height

        maximum = max(maximum, area)

        if heights[left] < heights[right]:

            action = "Move left pointer right"

        else:

            action = "Move right pointer left"

        steps.append({
            "left_index": left,
            "right_index": right,
            "left_height": heights[left],
            "right_height": heights[right],
            "width": width,
            "effective_height": height,
            "current_area": area,
            "maximum_area": maximum,
            "action": action
        })

        if heights[left] < heights[right]:

            left += 1

        else:

            right -= 1

    return steps


# Additional Function:
# Calculate Algorithm Statistics
def container_statistics(heights):

    validate_heights(heights)

    n = len(heights)

    return {
        "total_elements": n,
        "brute_force_pairs": n * (n - 1) // 2,
        "two_pointer_iterations": max(0, n - 1),
        "maximum_area": max_area_two_pointers(
            heights
        )
    }


# Sample Inputs and Outputs
if __name__ == "__main__":

    heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

    print("Heights:", heights)

    print("Brute Force:",
          max_area_brute_force(heights))

    print("Using Combinations:",
          max_area_combinations(heights))

    print("Two Pointers:",
          max_area_two_pointers(heights))

    print("Optimized Two Pointers:",
          max_area_optimized(heights))

    print("Upper Bound Approach:",
          max_area_upper_bound(heights))

    print("Best Container:",
          find_best_container(heights))

    print("All Best Containers:",
          find_all_best_containers(heights))

    print("Number of Best Containers:",
          count_best_containers(heights))

    print("Area Between Indices 1 and 8:",
          calculate_container_area(
              heights, 1, 8
          ))

    print("Container Details:",
          container_details(heights))

    print("Algorithm Statistics:",
          container_statistics(heights))

    print("\nAlgorithm Steps:")

    for step in container_steps(heights):

        print(step)


    # Test Cases
    test_cases = [
        ([], 0),
        ([5], 0),
        ([0, 0], 0),
        ([1, 1], 1),
        ([1, 2], 1),
        ([2, 1], 1),
        ([1, 2, 1], 2),
        ([4, 3, 2, 1, 4], 16),
        ([5, 5, 5, 5], 15),
        ([0, 0, 0], 0),
        ([0, 5, 0, 5, 0], 10),
        ([1, 2, 3, 4, 5], 6),
        ([5, 4, 3, 2, 1], 6),
        (
            [1, 8, 6, 2, 5, 4, 8, 3, 7],
            49
        ),
        (
            [2, 3, 4, 5, 18, 17, 6],
            17
        ),
        ([1000000, 0, 1000000], 2000000)
    ]


    # Test All Five Methods
    methods = (
        max_area_brute_force,
        max_area_combinations,
        max_area_two_pointers,
        max_area_optimized,
        max_area_upper_bound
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


    # Calculate Container Area Tests
    assert calculate_container_area(
        heights, 1, 8
    ) == 49

    assert calculate_container_area(
        heights, 0, 8
    ) == 8

    assert calculate_container_area(
        [5, 5], 0, 1
    ) == 5


    # Invalid Index Tests
    for left, right in [
        (-1, 2),
        (2, 1),
        (1, 1),
        (0, 100)
    ]:

        try:

            calculate_container_area(
                heights, left, right
            )

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Best Container Tests
    assert find_best_container(
        heights
    ) == (49, 1, 8)

    assert find_best_container(
        [1, 1]
    ) == (1, 0, 1)

    assert find_best_container(
        [0, 0, 0]
    ) == (0, 0, 2)

    assert find_best_container(
        []
    ) == (0, -1, -1)

    assert find_best_container(
        [5]
    ) == (0, -1, -1)


    # All Best Containers Tests
    assert find_all_best_containers(
        heights
    ) == [[1, 8]]

    assert find_all_best_containers(
        [1, 2, 4, 3]
    ) == [[1, 3]]

    assert find_all_best_containers(
        [0, 0, 0]
    ) == [
        [0, 1],
        [0, 2],
        [1, 2]
    ]

    assert find_all_best_containers(
        []
    ) == []


    # Count Tests
    assert count_best_containers(
        heights
    ) == 1

    assert count_best_containers(
        [0, 0, 0]
    ) == 3

    assert count_best_containers(
        [1, 2, 3, 4, 5]
    ) == 2

    assert count_best_containers(
        []
    ) == 0


    # Container Details Tests
    details = container_details(heights)

    assert details["maximum_area"] == 49

    assert details["left_index"] == 1

    assert details["right_index"] == 8

    assert details["width"] == 7

    assert details["effective_height"] == 7

    assert container_details(
        []
    )["left_index"] is None


    # Algorithm Steps Tests
    steps = container_steps(heights)

    assert len(steps) == 8

    assert steps[0]["current_area"] == 8

    assert steps[1]["current_area"] == 49

    assert steps[-1]["maximum_area"] == 49

    assert container_steps([]) == []


    # Algorithm Statistics Tests
    statistics = container_statistics(heights)

    assert statistics == {
        "total_elements": 9,
        "brute_force_pairs": 36,
        "two_pointer_iterations": 8,
        "maximum_area": 49
    }


    # Invalid Height Tests
    invalid_arrays = [
        [-1, 2],
        [1, -5, 3],
        [1, "2", 3],
        [1, 2.5, 3],
        [True, 2]
    ]

    for method in methods:

        for values in invalid_arrays:

            try:

                method(values)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Large Array Test
    large_array = [5] * 10000

    assert max_area_two_pointers(
        large_array
    ) == 49995

    assert max_area_optimized(
        large_array
    ) == 49995

    assert max_area_upper_bound(
        large_array
    ) == 49995


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(0, 100)
            for _ in range(
                rng.randint(0, 50)
            )
        ]

        expected = max_area_brute_force(
            values
        )

        for method in methods:

            assert method(values) == expected

        area, left, right = find_best_container(
            values
        )

        assert area == expected

        if len(values) >= 2:

            assert 0 <= left < right < len(values)

            assert calculate_container_area(
                values, left, right
            ) == expected

        else:

            assert (left, right) == (-1, -1)

        expected_pairs = [
            [i, j]
            for i, j in combinations(
                range(len(values)), 2
            )
            if (
                (j - i)
                * min(values[i], values[j])
            ) == expected
        ]

        assert find_all_best_containers(
            values
        ) == expected_pairs


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Two Pointer Approach
#
# Step 1: Initialize left = 0.
# Step 2: Initialize right = n - 1.
# Step 3: Calculate width = right - left.
# Step 4: Find the smaller boundary height.
# Step 5: Calculate the container area.
# Step 6: Update the maximum area.
# Step 7: Move the shorter boundary inward.
# Step 8: Repeat while left < right.
# Step 9: Return the maximum area.


# Complexity Analysis:
#
# n = number of elements
# p = number of optimal container pairs
#
# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Method 2 - Combinations:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
#
# Method 3 - Two Pointers:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 4 - Optimized Two Pointers:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Method 5 - Upper Bound:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Find Best Container:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Find All Best Containers:
# Time Complexity: O(n^2)
# Extra Space: O(p), including output
#
# Algorithm Tracing:
# Time Complexity: O(n)
# Extra Space: O(n)


# Assumptions:
# Heights must be nonnegative integers.
# Adjacent lines are one unit apart.
# The container cannot be tilted.
# Two distinct indices are required.
# Empty and single-element arrays return 0.
# Original input is not modified.
# Invalid heights raise ValueError.


# Recommended Interview Approach:
# Two Pointer Algorithm
# Time Complexity: O(n)
# Auxiliary Space: O(1)
