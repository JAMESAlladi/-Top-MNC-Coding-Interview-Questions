
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 07
# Question: Sort Array of 0s, 1s and 2s
# Difficulty: Medium

import random
from collections import Counter


# Helper Function:
# Validate Input Array
def validate_array(arr):

    if any(
        type(number) is not int
        or number not in (0, 1, 2)
        for number in arr
    ):

        raise ValueError(
            "Array must contain only integers 0, 1 and 2"
        )


# Method 1: Counting Approach
def sort_colors_counting(arr):

    validate_array(arr)

    zeros = 0
    ones = 0
    twos = 0

    for number in arr:

        if number == 0:
            zeros += 1

        elif number == 1:
            ones += 1

        else:
            twos += 1

    return (
        [0] * zeros
        + [1] * ones
        + [2] * twos
    )


# Method 2: Dutch National Flag Algorithm
# Recommended Interview Approach
# Modifies the original array
def sort_colors_inplace(arr):

    validate_array(arr)

    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:

        if arr[mid] == 0:

            arr[low], arr[mid] = (
                arr[mid], arr[low]
            )

            low += 1
            mid += 1

        elif arr[mid] == 1:

            mid += 1

        else:

            arr[mid], arr[high] = (
                arr[high], arr[mid]
            )

            high -= 1

    return arr


# Method 3: Dutch National Flag Without Mutation
def sort_colors_dutch_flag(arr):

    result = arr.copy()

    return sort_colors_inplace(result)


# Method 4: Using Counter
def sort_colors_counter(arr):

    validate_array(arr)

    counts = Counter(arr)

    return (
        [0] * counts[0]
        + [1] * counts[1]
        + [2] * counts[2]
    )


# Method 5: Using List Comprehension
def sort_colors_comprehension(arr):

    validate_array(arr)

    return (
        [number for number in arr if number == 0]
        + [number for number in arr if number == 1]
        + [number for number in arr if number == 2]
    )


# Method 6: Two-Pass Counting Sort
# Modifies the original array
def sort_colors_two_pass(arr):

    validate_array(arr)

    counts = [0, 0, 0]

    for number in arr:

        counts[number] += 1

    index = 0

    for number in range(3):

        for _ in range(counts[number]):

            arr[index] = number

            index += 1

    return arr


# Method 7: Built-in Sorting
# Used only for comparison
def sort_colors_builtin(arr):

    validate_array(arr)

    return sorted(arr)


# Additional Function:
# Sort in Descending Order
def sort_colors_descending(arr):

    validate_array(arr)

    counts = Counter(arr)

    return (
        [2] * counts[2]
        + [1] * counts[1]
        + [0] * counts[0]
    )


# Additional Function:
# Count Zeros, Ones and Twos
def count_colors(arr):

    validate_array(arr)

    counts = Counter(arr)

    return {
        0: counts[0],
        1: counts[1],
        2: counts[2]
    }


# Additional Function:
# Check Whether Array Is Sorted
def is_sorted(arr):

    return all(
        arr[i] <= arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Calculate Color Percentages
def color_percentages(arr):

    counts = count_colors(arr)

    if not arr:

        return {
            0: 0.0,
            1: 0.0,
            2: 0.0
        }

    return {
        number: round(
            frequency / len(arr) * 100,
            2
        )
        for number, frequency in counts.items()
    }


# Additional Function:
# Display Sorting Details
def sort_colors_details(arr):

    validate_array(arr)

    return {
        "original_array": arr.copy(),
        "sorted_array": sort_colors_dutch_flag(arr),
        "descending_array": sort_colors_descending(arr),
        "frequencies": count_colors(arr),
        "percentages": color_percentages(arr),
        "total_elements": len(arr),
        "already_sorted": is_sorted(arr)
    }


# Additional Function:
# Record Dutch National Flag Algorithm Steps
def dutch_flag_steps(arr):

    validate_array(arr)

    result = arr.copy()

    low = 0
    mid = 0
    high = len(result) - 1

    steps = []

    while mid <= high:

        number = result[mid]

        if number == 0:

            result[low], result[mid] = (
                result[mid], result[low]
            )

            low += 1
            mid += 1

            action = "Move 0 to the left"

        elif number == 1:

            mid += 1

            action = "Keep 1 in the middle"

        else:

            result[mid], result[high] = (
                result[high], result[mid]
            )

            high -= 1

            action = "Move 2 to the right"

        steps.append({
            "processed_value": number,
            "action": action,
            "low": low,
            "mid": mid,
            "high": high,
            "array": result.copy()
        })

    return steps


# Additional Function:
# Calculate Algorithm Statistics
def dutch_flag_statistics(arr):

    validate_array(arr)

    result = arr.copy()

    low = 0
    mid = 0
    high = len(result) - 1

    iterations = 0
    swaps = 0

    while mid <= high:

        iterations += 1

        if result[mid] == 0:

            if low != mid:
                swaps += 1

            result[low], result[mid] = (
                result[mid], result[low]
            )

            low += 1
            mid += 1

        elif result[mid] == 1:

            mid += 1

        else:

            if mid != high:
                swaps += 1

            result[mid], result[high] = (
                result[high], result[mid]
            )

            high -= 1

    return {
        "sorted_array": result,
        "iterations": iterations,
        "swaps": swaps
    }


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [2, 0, 2, 1, 1, 0]

    print("Original Array:", arr)

    print("Counting Approach:",
          sort_colors_counting(arr))

    print("Dutch National Flag:",
          sort_colors_dutch_flag(arr))

    print("In-place Sorting:",
          sort_colors_inplace(arr.copy()))

    print("Using Counter:",
          sort_colors_counter(arr))

    print("Using List Comprehension:",
          sort_colors_comprehension(arr))

    print("Two-Pass Counting Sort:",
          sort_colors_two_pass(arr.copy()))

    print("Built-in Sorting:",
          sort_colors_builtin(arr))

    print("Descending Order:",
          sort_colors_descending(arr))

    print("Color Frequencies:",
          count_colors(arr))

    print("Color Percentages:",
          color_percentages(arr))

    print("Is Original Array Sorted:",
          is_sorted(arr))

    print("Sorting Details:",
          sort_colors_details(arr))

    print("Algorithm Statistics:",
          dutch_flag_statistics(arr))

    print("\nDutch National Flag Algorithm Steps:")

    for step in dutch_flag_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], []),
        ([0], [0]),
        ([1], [1]),
        ([2], [2]),
        ([0, 0, 0], [0, 0, 0]),
        ([1, 1, 1], [1, 1, 1]),
        ([2, 2, 2], [2, 2, 2]),
        ([2, 0, 1], [0, 1, 2]),
        ([0, 1, 2], [0, 1, 2]),
        ([2, 1, 0], [0, 1, 2]),
        (
            [2, 0, 2, 1, 1, 0],
            [0, 0, 1, 1, 2, 2]
        ),
        (
            [1, 2, 0, 1, 2, 0],
            [0, 0, 1, 1, 2, 2]
        ),
        ([1, 0, 1, 0], [0, 0, 1, 1]),
        ([2, 0, 2, 0], [0, 0, 2, 2]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
        (
            [2, 2, 1, 1, 0, 0],
            [0, 0, 1, 1, 2, 2]
        )
    ]


    # Non-Mutating Methods
    methods = (
        sort_colors_counting,
        sort_colors_dutch_flag,
        sort_colors_counter,
        sort_colors_comprehension,
        sort_colors_builtin
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            assert values == original


    # In-place Sorting Tests
    inplace_methods = (
        sort_colors_inplace,
        sort_colors_two_pass
    )

    for method in inplace_methods:

        for values, expected in test_cases:

            copied = values.copy()

            result = method(copied)

            assert copied == expected

            assert result is copied


    # Descending Sorting Tests
    for values, expected in test_cases:

        assert sort_colors_descending(
            values
        ) == expected[::-1]


    # Frequency Tests
    assert count_colors(arr) == {
        0: 2,
        1: 2,
        2: 2
    }

    assert count_colors([]) == {
        0: 0,
        1: 0,
        2: 0
    }

    assert count_colors([0, 0, 1]) == {
        0: 2,
        1: 1,
        2: 0
    }


    # Percentage Tests
    assert color_percentages(arr) == {
        0: 33.33,
        1: 33.33,
        2: 33.33
    }

    assert color_percentages([0, 0, 1, 2]) == {
        0: 50.0,
        1: 25.0,
        2: 25.0
    }

    assert color_percentages([]) == {
        0: 0.0,
        1: 0.0,
        2: 0.0
    }


    # Sorted Array Tests
    assert is_sorted([0, 1, 2]) is True

    assert is_sorted([2, 1, 0]) is False

    assert is_sorted([]) is True

    assert is_sorted([1, 1, 1]) is True


    # Details Tests
    details = sort_colors_details(arr)

    assert details["total_elements"] == 6

    assert details["already_sorted"] is False

    assert details["sorted_array"] == [
        0, 0, 1, 1, 2, 2
    ]


    # Algorithm Steps Tests
    steps = dutch_flag_steps(arr)

    assert len(steps) == len(arr)

    assert steps[-1]["array"] == sorted(arr)

    assert dutch_flag_steps([]) == []


    # Algorithm Statistics Tests
    statistics = dutch_flag_statistics(arr)

    assert statistics["iterations"] == 6

    assert statistics["swaps"] == 2

    assert statistics["sorted_array"] == sorted(arr)

    assert dutch_flag_statistics([]) == {
        "sorted_array": [],
        "iterations": 0,
        "swaps": 0
    }


    # Invalid Input Tests
    all_methods = methods + inplace_methods

    invalid_arrays = [
        [0, 1, 3],
        [-1, 0, 2],
        [0, "1", 2],
        [0, 1.5, 2],
        [True, 0, 2]
    ]

    for method in all_methods:

        for values in invalid_arrays:

            try:

                method(values.copy())

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Large Array Test
    large_array = [2, 1, 0] * 10000

    assert sort_colors_dutch_flag(
        large_array
    ) == (
        [0] * 10000
        + [1] * 10000
        + [2] * 10000
    )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(0, 2)
            for _ in range(rng.randint(0, 100))
        ]

        expected = sorted(values)

        for method in methods:

            assert method(values) == expected

        for method in inplace_methods:

            assert method(
                values.copy()
            ) == expected

        assert sort_colors_descending(
            values
        ) == expected[::-1]

        assert dutch_flag_statistics(
            values
        )["iterations"] == len(values)


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Dutch National Flag Algorithm
#
# Step 1: Initialize low = 0.
# Step 2: Initialize mid = 0.
# Step 3: Initialize high = len(arr) - 1.
# Step 4: If arr[mid] == 0:
#         Swap arr[low] and arr[mid].
#         Increment low and mid.
# Step 5: If arr[mid] == 1:
#         Increment mid.
# Step 6: If arr[mid] == 2:
#         Swap arr[mid] and arr[high].
#         Decrement high.
#         Do not increment mid.
# Step 7: Repeat while mid <= high.


# Complexity Analysis:
# n = number of array elements

# Method 1 - Counting Approach:
# Time Complexity: O(n)
# Extra Space: O(n), including output

# Method 2 - In-place Dutch National Flag:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 3 - Non-Mutating Dutch National Flag:
# Time Complexity: O(n)
# Extra Space: O(n), including copied output

# Method 4 - Counter:
# Time Complexity: O(n)
# Extra Space: O(n), including output

# Method 5 - List Comprehension:
# Time Complexity: O(n)
# Extra Space: O(n)

# Method 6 - Two-Pass Counting Sort:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 7 - Built-in Sorting:
# Worst Time Complexity: O(n log n)
# Extra Space: O(n), including output

# Algorithm tracing:
# Time Complexity: O(n^2)
# Space Complexity: O(n^2)
# Because full array snapshots are stored.


# Assumptions:
# Input is a list of integers.
# Only integers 0, 1 and 2 are accepted.
# Invalid elements raise ValueError.
# Empty arrays are supported.
# Duplicate elements are preserved.
# In-place methods modify the input.
# Other sorting methods preserve the input.
# Rounded percentages may not sum to 100 exactly.


# Recommended Interview Approach:
# Dutch National Flag Algorithm
# Time: O(n)
# Auxiliary Space: O(1)
