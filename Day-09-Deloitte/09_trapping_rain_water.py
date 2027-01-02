
# Company: Deloitte (Interview Practice)
# Day 09 - Question 09
# Question: Trapping Rain Water
# Difficulty: Hard

import random


# Helper Function: Input Validation
def validate_heights(heights):

    for height in heights:

        if type(height) is not int:
            raise TypeError(
                "Heights must be integers"
            )

        if height < 0:
            raise ValueError(
                "Heights cannot be negative"
            )


# Method 1: Brute Force Approach
def trap_brute_force(heights):

    validate_heights(heights)

    total = 0
    n = len(heights)

    for i in range(n):

        left_max = heights[i]
        right_max = heights[i]

        for j in range(i):

            left_max = max(
                left_max, heights[j]
            )

        for j in range(i + 1, n):

            right_max = max(
                right_max, heights[j]
            )

        total += (
            min(left_max, right_max)
            - heights[i]
        )

    return total


# Method 2: Using Maximum Function
def trap_using_max(heights):

    validate_heights(heights)

    total = 0

    for i in range(len(heights)):

        left_max = max(heights[:i + 1])

        right_max = max(heights[i:])

        total += (
            min(left_max, right_max)
            - heights[i]
        )

    return total


# Method 3: Prefix and Suffix Maximum
# Dynamic Programming Approach
def trap_dynamic_programming(heights):

    validate_heights(heights)

    n = len(heights)

    if n < 3:
        return 0

    left_max = [0] * n
    right_max = [0] * n

    left_max[0] = heights[0]

    right_max[-1] = heights[-1]

    for i in range(1, n):

        left_max[i] = max(
            left_max[i - 1],
            heights[i]
        )

    for i in range(n - 2, -1, -1):

        right_max[i] = max(
            right_max[i + 1],
            heights[i]
        )

    total = 0

    for i in range(n):

        total += (
            min(left_max[i], right_max[i])
            - heights[i]
        )

    return total


# Method 4: Two Pointers
# Recommended Interview Approach
def trap_two_pointers(heights):

    validate_heights(heights)

    if len(heights) < 3:
        return 0

    left = 0
    right = len(heights) - 1

    left_max = 0
    right_max = 0

    total = 0

    while left <= right:

        if heights[left] <= heights[right]:

            left_max = max(
                left_max,
                heights[left]
            )

            total += (
                left_max - heights[left]
            )

            left += 1

        else:

            right_max = max(
                right_max,
                heights[right]
            )

            total += (
                right_max - heights[right]
            )

            right -= 1

    return total


# Method 5: Monotonic Stack
def trap_monotonic_stack(heights):

    validate_heights(heights)

    stack = []

    total = 0

    for i, height in enumerate(heights):

        while (
            stack
            and height > heights[stack[-1]]
        ):

            bottom = stack.pop()

            if not stack:
                break

            left = stack[-1]

            width = i - left - 1

            bounded_height = (
                min(height, heights[left])
                - heights[bottom]
            )

            total += width * bounded_height

        stack.append(i)

    return total


# Method 6: Highest Bar Approach
def trap_highest_bar(heights):

    validate_heights(heights)

    if len(heights) < 3:
        return 0

    peak = max(
        range(len(heights)),
        key=lambda i: heights[i]
    )

    total = 0
    maximum = 0

    # Traverse towards highest bar from left
    for i in range(peak):

        maximum = max(
            maximum, heights[i]
        )

        total += maximum - heights[i]

    maximum = 0

    # Traverse towards highest bar from right
    for i in range(
        len(heights) - 1,
        peak,
        -1
    ):

        maximum = max(
            maximum, heights[i]
        )

        total += maximum - heights[i]

    return total


# Additional Function:
# Calculate Prefix Maximums
def prefix_maximums(heights):

    validate_heights(heights)

    result = []
    maximum = 0

    for height in heights:

        maximum = max(maximum, height)

        result.append(maximum)

    return result


# Additional Function:
# Calculate Suffix Maximums
def suffix_maximums(heights):

    validate_heights(heights)

    result = [0] * len(heights)

    maximum = 0

    for i in range(
        len(heights) - 1, -1, -1
    ):

        maximum = max(
            maximum, heights[i]
        )

        result[i] = maximum

    return result


# Additional Function:
# Calculate Water at Every Index
def water_at_each_index(heights):

    left = prefix_maximums(heights)

    right = suffix_maximums(heights)

    return [
        min(left[i], right[i]) - heights[i]
        for i in range(len(heights))
    ]


# Additional Function:
# Find Indices Containing Water
def water_indices(heights):

    return [
        i
        for i, water in enumerate(
            water_at_each_index(heights)
        )
        if water > 0
    ]


# Additional Function:
# Maximum Water Depth
def maximum_water_depth(heights):

    return max(
        water_at_each_index(heights),
        default=0
    )


# Additional Function:
# Count Positions Containing Water
def count_water_positions(heights):

    return sum(
        water > 0
        for water in water_at_each_index(
            heights
        )
    )


# Additional Function:
# Check Whether Water Can Be Trapped
def can_trap_water(heights):

    return trap_two_pointers(heights) > 0


# Additional Function:
# Find Final Water Surface Heights
def water_surface_heights(heights):

    water = water_at_each_index(heights)

    return [
        height + depth
        for height, depth in zip(
            heights, water
        )
    ]


# Additional Function:
# Find Maximum Water Depth Indices
def maximum_depth_indices(heights):

    water = water_at_each_index(heights)

    maximum = max(water, default=0)

    if maximum == 0:
        return []

    return [
        i
        for i, depth in enumerate(water)
        if depth == maximum
    ]


# Additional Function:
# Find Contiguous Water Regions
def water_regions(heights):

    water = water_at_each_index(heights)

    regions = []

    i = 0

    while i < len(water):

        if water[i] == 0:

            i += 1
            continue

        start = i
        total = 0

        while i < len(water) and water[i] > 0:

            total += water[i]

            i += 1

        regions.append({
            "start_index": start,
            "end_index": i - 1,
            "water_units": total
        })

    return regions


# Additional Function:
# Display Rainwater Details
def rainwater_details(heights):

    water = water_at_each_index(heights)

    return {
        "original_heights": heights.copy(),
        "total_water": sum(water),
        "water_at_each_index": water,
        "prefix_maximums":
            prefix_maximums(heights),
        "suffix_maximums":
            suffix_maximums(heights),
        "maximum_depth":
            max(water, default=0),
        "water_positions":
            count_water_positions(heights),
        "water_indices":
            water_indices(heights),
        "water_surface":
            water_surface_heights(heights),
        "water_regions":
            water_regions(heights)
    }


# Additional Function:
# Record Two Pointer Algorithm Steps
def trapping_water_steps(heights):

    validate_heights(heights)

    left = 0
    right = len(heights) - 1

    left_max = 0
    right_max = 0

    total = 0

    steps = []

    while left <= right:

        old_left = left
        old_right = right

        if heights[left] <= heights[right]:

            left_max = max(
                left_max, heights[left]
            )

            water = left_max - heights[left]

            index = left

            side = "left"

            left += 1

        else:

            right_max = max(
                right_max, heights[right]
            )

            water = right_max - heights[right]

            index = right

            side = "right"

            right -= 1

        total += water

        steps.append({
            "left": old_left,
            "right": old_right,
            "processed_index": index,
            "processed_side": side,
            "height": heights[index],
            "left_max": left_max,
            "right_max": right_max,
            "water_added": water,
            "total_water": total
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    heights = [
        0, 1, 0, 2, 1, 0,
        1, 3, 2, 1, 2, 1
    ]

    print("Original Heights:", heights)

    print("Brute Force:",
          trap_brute_force(heights))

    print("Maximum Function:",
          trap_using_max(heights))

    print("Dynamic Programming:",
          trap_dynamic_programming(heights))

    print("Two Pointers:",
          trap_two_pointers(heights))

    print("Monotonic Stack:",
          trap_monotonic_stack(heights))

    print("Highest Bar Approach:",
          trap_highest_bar(heights))

    print("Prefix Maximums:",
          prefix_maximums(heights))

    print("Suffix Maximums:",
          suffix_maximums(heights))

    print("Water at Each Index:",
          water_at_each_index(heights))

    print("Water Indices:",
          water_indices(heights))

    print("Maximum Water Depth:",
          maximum_water_depth(heights))

    print("Water Positions:",
          count_water_positions(heights))

    print("Can Trap Water:",
          can_trap_water(heights))

    print("Water Surface Heights:",
          water_surface_heights(heights))

    print("Maximum Depth Indices:",
          maximum_depth_indices(heights))

    print("Water Regions:",
          water_regions(heights))

    print("Rainwater Details:",
          rainwater_details(heights))

    print("\nAlgorithm Steps:")

    for step in trapping_water_steps(heights):

        print(step)


    # Test Cases
    test_cases = [
        ([], 0),
        ([5], 0),
        ([2, 3], 0),
        ([3, 0, 3], 3),
        ([2, 0, 2], 2),
        ([5, 0, 0, 0, 5], 15),
        ([1, 2, 3, 4, 5], 0),
        ([5, 4, 3, 2, 1], 0),
        ([3, 3, 3], 0),
        ([0, 0, 0], 0),
        ([4, 2, 0, 3, 2, 5], 9),
        ([3, 1, 2, 5, 2, 4], 5),
        ([5, 4, 1, 2], 1),
        ([2, 1, 0, 2], 3),
        ([3, 0, 2, 0, 4], 7),
        ([1, 0, 1, 0, 1], 2),
        ([0, 2, 0], 0),
        ([5, 1, 5], 4),
        ([4, 1, 3, 1, 4], 7),
        (
            [0, 1, 0, 2, 1, 0,
             1, 3, 2, 1, 2, 1],
            6
        )
    ]


    # Test All Six Methods
    methods = (
        trap_brute_force,
        trap_using_max,
        trap_dynamic_programming,
        trap_two_pointers,
        trap_monotonic_stack,
        trap_highest_bar
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Input must remain unchanged
            assert values == original


    # Prefix Maximum Tests
    assert prefix_maximums(heights) == [
        0, 1, 1, 2, 2, 2,
        2, 3, 3, 3, 3, 3
    ]

    assert prefix_maximums([]) == []


    # Suffix Maximum Tests
    assert suffix_maximums(heights) == [
        3, 3, 3, 3, 3, 3,
        3, 3, 2, 2, 2, 1
    ]

    assert suffix_maximums([]) == []


    # Water Distribution Tests
    assert water_at_each_index(heights) == [
        0, 0, 1, 0, 1, 2,
        1, 0, 0, 1, 0, 0
    ]

    assert water_at_each_index(
        [3, 0, 3]
    ) == [0, 3, 0]

    assert water_at_each_index([]) == []


    # Water Index Tests
    assert water_indices(heights) == [
        2, 4, 5, 6, 9
    ]

    assert water_indices([1, 2, 3]) == []

    assert water_indices([]) == []


    # Maximum Depth Tests
    assert maximum_water_depth(heights) == 2

    assert maximum_water_depth(
        [5, 0, 5]
    ) == 5

    assert maximum_water_depth([]) == 0


    # Water Position Tests
    assert count_water_positions(heights) == 5

    assert count_water_positions(
        [5, 0, 0, 5]
    ) == 2

    assert count_water_positions([]) == 0


    # Water Detection Tests
    assert can_trap_water(heights) is True

    assert can_trap_water(
        [1, 2, 3]
    ) is False

    assert can_trap_water([]) is False


    # Water Surface Tests
    assert water_surface_heights(heights) == [
        0, 1, 1, 2, 2, 2,
        2, 3, 2, 2, 2, 1
    ]

    assert water_surface_heights(
        [3, 0, 3]
    ) == [3, 3, 3]


    # Maximum Depth Index Tests
    assert maximum_depth_indices(
        heights
    ) == [5]

    assert maximum_depth_indices(
        [5, 0, 0, 5]
    ) == [1, 2]

    assert maximum_depth_indices(
        [1, 2, 3]
    ) == []


    # Water Region Tests
    assert water_regions(heights) == [
        {
            "start_index": 2,
            "end_index": 2,
            "water_units": 1
        },
        {
            "start_index": 4,
            "end_index": 6,
            "water_units": 4
        },
        {
            "start_index": 9,
            "end_index": 9,
            "water_units": 1
        }
    ]

    assert water_regions([]) == []


    # Details Tests
    details = rainwater_details(heights)

    assert details["total_water"] == 6

    assert details["maximum_depth"] == 2

    assert details["water_positions"] == 5


    # Algorithm Steps Tests
    steps = trapping_water_steps(heights)

    assert len(steps) == len(heights)

    assert steps[-1]["total_water"] == 6

    assert sum(
        step["water_added"]
        for step in steps
    ) == 6

    assert trapping_water_steps([]) == []


    # Invalid Input Tests
    for method in methods:

        try:

            method([3, -1, 3])

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )

        for invalid in (
            [1, 2.5, 3],
            [1, "2", 3],
            [1, True, 3]
        ):

            try:

                method(invalid)

            except TypeError:

                pass

            else:

                raise AssertionError(
                    "Expected TypeError"
                )


    # Randomized Verification
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(0, 20)
            for _ in range(
                rng.randint(0, 50)
            )
        ]

        expected = trap_brute_force(values)

        for method in methods:

            assert method(values) == expected

        assert sum(
            water_at_each_index(values)
        ) == expected

        assert sum(
            region["water_units"]
            for region in water_regions(values)
        ) == expected

        assert trap_two_pointers(
            values[::-1]
        ) == expected


    # Large Input Tests
    large_basin = (
        [100] + [0] * 100000 + [100]
    )

    assert trap_two_pointers(
        large_basin
    ) == 10000000

    assert trap_highest_bar(
        large_basin
    ) == 10000000

    assert trap_monotonic_stack(
        large_basin
    ) == 10000000

    assert trap_two_pointers(
        list(range(100000))
    ) == 0

    assert trap_two_pointers(
        [7] * 100000
    ) == 0

    print("\nAll test cases passed!")


# Algorithm Explanation:
# Two Pointer Approach
#
# Step 1: Initialize left and right pointers.
# Step 2: Initialize left_max and right_max.
# Step 3: Compare the heights at both pointers.
# Step 4: Process the side with smaller height.
# Step 5: Update the maximum for that side.
# Step 6: Calculate trapped water at that index.
# Step 7: Move the corresponding pointer.
# Step 8: Repeat until the pointers cross.
# Step 9: Return total trapped water.


# Complexity Analysis:
#
# n = number of elevation bars
#
# Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Maximum Function:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
# Due to list slicing.
#
# Dynamic Programming:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Two Pointers:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Monotonic Stack:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Highest Bar Approach:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Water Distribution:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Algorithm Tracing:
# Time Complexity: O(n)
# Trace Storage: O(n)
#
# Input validation takes O(n) time
# and O(1) auxiliary space.


# Assumptions:
# Input is a list of nonnegative integers.
# Each elevation bar has a width of one.
# Empty input returns zero.
# Fewer than three bars cannot trap water.
# Negative heights raise ValueError.
# Noninteger heights raise TypeError.
# Boolean heights are not accepted.
# Original input is not modified.


# Recommended Interview Approach:
# Two Pointers
# Time Complexity: O(n)
# Auxiliary Space: O(1)
