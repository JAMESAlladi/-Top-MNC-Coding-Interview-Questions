
# Company: HCLTech (Interview Practice)
# Day 07 - Question 09
# Question: Merge Overlapping Intervals
# Difficulty: Medium

import random


# Validate Input
def validate_intervals(intervals):

    for interval in intervals:

        if len(interval) != 2:

            raise ValueError(
                "Each interval must contain two values"
            )

        if interval[0] > interval[1]:

            raise ValueError(
                "Start cannot be greater than end"
            )


# Helper Function:
# Check Whether Two Intervals Overlap
def is_overlapping(first, second):

    return (
        first[0] <= second[1]
        and second[0] <= first[1]
    )


# Method 1: Brute Force
def merge_intervals_brute_force(intervals):

    validate_intervals(intervals)

    arr = [list(interval) for interval in intervals]

    i = 0

    while i < len(arr):

        j = i + 1

        while j < len(arr):

            if is_overlapping(arr[i], arr[j]):

                arr[i] = [
                    min(arr[i][0], arr[j][0]),
                    max(arr[i][1], arr[j][1])
                ]

                arr.pop(j)

                # Restart after expanding interval
                j = i + 1

            else:

                j += 1

        i += 1

    return sorted(arr)


# Method 2: Sorting and Greedy Algorithm
# Recommended Interview Approach
def merge_intervals_greedy(intervals):

    validate_intervals(intervals)

    if not intervals:
        return []

    arr = sorted(
        intervals,
        key=lambda interval: interval[0]
    )

    merged = []

    for start, end in arr:

        if not merged or start > merged[-1][1]:

            merged.append([start, end])

        else:

            merged[-1][1] = max(
                merged[-1][1], end
            )

    return merged


# Method 3: Using a Stack
def merge_intervals_stack(intervals):

    validate_intervals(intervals)

    arr = sorted(intervals)

    stack = []

    for start, end in arr:

        if stack and start <= stack[-1][1]:

            previous = stack.pop()

            stack.append([
                previous[0],
                max(previous[1], end)
            ])

        else:

            stack.append([start, end])

    return stack


# Method 4: Using While Loop
def merge_intervals_while_loop(intervals):

    validate_intervals(intervals)

    arr = sorted(intervals)

    result = []

    i = 0

    while i < len(arr):

        start, end = arr[i]

        i += 1

        while (
            i < len(arr)
            and arr[i][0] <= end
        ):

            end = max(end, arr[i][1])

            i += 1

        result.append([start, end])

    return result


# Method 5: Sweep Line Algorithm
def merge_intervals_sweep_line(intervals):

    validate_intervals(intervals)

    events = []

    for start, end in intervals:

        events.append((start, 1))
        events.append((end, -1))

    # Process starting events before ending
    # events at the same coordinate.
    events.sort(
        key=lambda event: (event[0], -event[1])
    )

    active = 0

    current_start = None

    merged = []

    for position, event_type in events:

        if active == 0:

            current_start = position

        active += event_type

        if active == 0:

            merged.append([
                current_start, position
            ])

    return merged


# Method 6: In-place Merging
# Modifies the original outer list
def merge_intervals_inplace(intervals):

    validate_intervals(intervals)

    if not intervals:
        return intervals

    intervals.sort(
        key=lambda interval: interval[0]
    )

    write = 0

    intervals[0] = list(intervals[0])

    for read in range(1, len(intervals)):

        start, end = intervals[read]

        if start <= intervals[write][1]:

            intervals[write][1] = max(
                intervals[write][1], end
            )

        else:

            write += 1

            intervals[write] = [start, end]

    del intervals[write + 1:]

    return intervals


# Additional Function:
# Insert and Merge a New Interval
def insert_interval(intervals, new_interval):

    return merge_intervals_greedy(
        list(intervals) + [new_interval]
    )


# Additional Function:
# Find Intersection of Two Intervals
def interval_intersection(first, second):

    validate_intervals([first, second])

    start = max(first[0], second[0])

    end = min(first[1], second[1])

    if start <= end:

        return [start, end]

    return None


# Additional Function:
# Count Merged Intervals
def count_merged_intervals(intervals):

    return len(
        merge_intervals_greedy(intervals)
    )


# Additional Function:
# Calculate Total Covered Length
def total_covered_length(intervals):

    merged = merge_intervals_greedy(intervals)

    return sum(
        end - start
        for start, end in merged
    )


# Additional Function:
# Find Gaps Between Merged Intervals
def find_interval_gaps(intervals):

    merged = merge_intervals_greedy(intervals)

    return [
        [merged[i][1], merged[i + 1][0]]
        for i in range(len(merged) - 1)
    ]


# Additional Function:
# Find Longest Merged Interval
def longest_merged_interval(intervals):

    merged = merge_intervals_greedy(intervals)

    if not merged:
        return None

    return max(
        merged,
        key=lambda interval: (
            interval[1] - interval[0]
        )
    )


# Additional Function:
# Check Whether Any Intervals Overlap
def has_overlapping_intervals(intervals):

    validate_intervals(intervals)

    arr = sorted(intervals)

    for i in range(1, len(arr)):

        if arr[i][0] <= arr[i - 1][1]:

            return True

    return False


# Additional Function:
# Display Interval Details
def interval_details(intervals):

    merged = merge_intervals_greedy(intervals)

    return {
        "original_intervals": [
            list(interval)
            for interval in intervals
        ],
        "merged_intervals": merged,
        "original_count": len(intervals),
        "merged_count": len(merged),
        "intervals_removed": (
            len(intervals) - len(merged)
        ),
        "total_covered_length": sum(
            end - start
            for start, end in merged
        ),
        "gaps": find_interval_gaps(intervals)
    }


# Additional Function:
# Record Greedy Algorithm Steps
def merge_interval_steps(intervals):

    validate_intervals(intervals)

    arr = sorted(intervals)

    merged = []

    steps = []

    for start, end in arr:

        if not merged or start > merged[-1][1]:

            merged.append([start, end])

            action = "Add New Interval"

        else:

            merged[-1][1] = max(
                merged[-1][1], end
            )

            action = "Merge Overlap"

        steps.append({
            "current_interval": [start, end],
            "action": action,
            "merged_intervals": [
                interval.copy()
                for interval in merged
            ]
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    intervals = [
        [1, 3],
        [2, 6],
        [8, 10],
        [15, 18]
    ]

    print("Original Intervals:", intervals)

    print("Using Brute Force:",
          merge_intervals_brute_force(intervals))

    print("Using Greedy Algorithm:",
          merge_intervals_greedy(intervals))

    print("Using Stack:",
          merge_intervals_stack(intervals))

    print("Using While Loop:",
          merge_intervals_while_loop(intervals))

    print("Using Sweep Line:",
          merge_intervals_sweep_line(intervals))

    print("Using In-place Merging:",
          merge_intervals_inplace([
              interval.copy()
              for interval in intervals
          ]))

    print("Insert New Interval:",
          insert_interval(intervals, [5, 9]))

    print("Interval Intersection:",
          interval_intersection([1, 5], [3, 7]))

    print("Merged Interval Count:",
          count_merged_intervals(intervals))

    print("Total Covered Length:",
          total_covered_length(intervals))

    print("Interval Gaps:",
          find_interval_gaps(intervals))

    print("Longest Merged Interval:",
          longest_merged_interval(intervals))

    print("Has Overlapping Intervals:",
          has_overlapping_intervals(intervals))

    print("Interval Details:",
          interval_details(intervals))

    print("\nAlgorithm Steps:")

    for step in merge_interval_steps(intervals):

        print(step)


    # Test Cases
    test_cases = [
        (
            [[1, 3], [2, 6], [8, 10], [15, 18]],
            [[1, 6], [8, 10], [15, 18]]
        ),
        ([[1, 4], [4, 5]], [[1, 5]]),
        ([[1, 4], [2, 3]], [[1, 4]]),
        ([[1, 3], [5, 7]], [[1, 3], [5, 7]]),
        ([[5, 7], [1, 6]], [[1, 7]]),
        ([[1, 5], [1, 5]], [[1, 5]]),
        ([], []),
        ([[1, 2]], [[1, 2]]),
        ([[1, 10], [2, 5], [3, 7]], [[1, 10]]),
        ([[1, 2], [2, 3], [3, 4]], [[1, 4]]),
        ([[-5, -2], [-3, 1]], [[-5, 1]]),
        ([[0, 0], [0, 1]], [[0, 1]]),
        ([[1, 1], [2, 2]], [[1, 1], [2, 2]]),
        ([[1, 3], [6, 9], [2, 7]], [[1, 9]]),
        ([[10, 12], [1, 3]], [[1, 3], [10, 12]])
    ]


    # Test All Non-mutating Methods
    methods = (
        merge_intervals_brute_force,
        merge_intervals_greedy,
        merge_intervals_stack,
        merge_intervals_while_loop,
        merge_intervals_sweep_line
    )

    for method in methods:

        for values, expected in test_cases:

            original = [
                interval.copy()
                for interval in values
            ]

            assert method(values) == expected

            assert values == original


    # In-place Method Tests
    for values, expected in test_cases:

        arr = [
            interval.copy()
            for interval in values
        ]

        result = merge_intervals_inplace(arr)

        assert result == expected

        assert result is arr


    # Overlapping Tests
    assert is_overlapping(
        [1, 3], [2, 6]
    ) is True

    assert is_overlapping(
        [1, 3], [4, 6]
    ) is False

    assert is_overlapping(
        [1, 4], [4, 5]
    ) is True


    # Insert Interval Tests
    assert insert_interval(
        [[1, 3], [6, 9]], [2, 5]
    ) == [[1, 5], [6, 9]]

    assert insert_interval(
        [], [1, 5]
    ) == [[1, 5]]


    # Intersection Tests
    assert interval_intersection(
        [1, 5], [3, 7]
    ) == [3, 5]

    assert interval_intersection(
        [1, 2], [3, 4]
    ) is None

    assert interval_intersection(
        [1, 3], [3, 5]
    ) == [3, 3]


    # Covered Length Tests
    assert total_covered_length(intervals) == 10

    assert total_covered_length([]) == 0


    # Gap Tests
    assert find_interval_gaps(intervals) == [
        [6, 8], [10, 15]
    ]


    # Longest Interval Tests
    assert longest_merged_interval(
        intervals
    ) == [1, 6]

    assert longest_merged_interval([]) is None


    # Overlap Detection Tests
    assert has_overlapping_intervals(
        intervals
    ) is True

    assert has_overlapping_intervals(
        [[1, 2], [3, 4]]
    ) is False


    # Details Tests
    details = interval_details(intervals)

    assert details["original_count"] == 4

    assert details["merged_count"] == 3

    assert details["intervals_removed"] == 1


    # Algorithm Steps Tests
    steps = merge_interval_steps(intervals)

    assert len(steps) == 4

    assert steps[-1]["merged_intervals"] == [
        [1, 6], [8, 10], [15, 18]
    ]


    # Invalid Input Tests
    for method in methods + (
        merge_intervals_inplace,
    ):

        for invalid in (
            [[5, 1]],
            [[1]],
            [[1, 2, 3]]
        ):

            try:

                method(invalid)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = []

        for _ in range(rng.randint(0, 30)):

            start = rng.randint(-50, 50)

            end = start + rng.randint(0, 20)

            values.append([start, end])

        expected = merge_intervals_brute_force(
            values
        )

        for method in methods:

            assert method(values) == expected

        assert merge_intervals_inplace([
            interval.copy()
            for interval in values
        ]) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Sort intervals by starting value.
# Step 2: Create an empty result list.
# Step 3: Traverse the sorted intervals.
# Step 4: If the current interval does not
#         overlap, append it to the result.
# Step 5: Otherwise, update the ending value
#         of the last merged interval.
# Step 6: Return all merged intervals.


# Complexity Analysis:
# n = number of input intervals

# Method 1 - Brute Force:
# Worst Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 2 - Greedy Algorithm:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 3 - Stack:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 4 - While Loop:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 5 - Sweep Line:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 6 - In-place Merging:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n) worst case
# because Python sorting and interval
# replacement may allocate extra memory.

# Merging already sorted intervals:
# Time Complexity: O(n)

# Recording complete interval snapshots:
# Time and Storage: O(n^2)


# Assumptions:
# Each interval contains two integers.
# Starting value must not exceed ending value.
# Intervals are closed.
# Intervals sharing endpoints are merged.
# Negative coordinates are supported.
# Empty input returns an empty list.
# Only the in-place method modifies its input.
# Covered length measures continuous length,
# not the number of integer coordinates.
# Gap pairs describe boundaries of open gaps.

# Recommended Interview Approach:
# Sorting and Greedy Algorithm
