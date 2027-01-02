
# Company: Deloitte (Interview Practice)
# Day 09 - Question 04
# Question: Find the Missing and Repeating Number
# Difficulty: Easy

import random
from collections import Counter


# Helper Function:
# Validate Input Array
def validate_array(arr):

    n = len(arr)

    if n < 2:
        raise ValueError(
            "Array must contain at least two elements"
        )

    if any(
        type(number) is not int
        or not 1 <= number <= n
        for number in arr
    ):
        raise ValueError(
            "Elements must be integers from 1 to n"
        )

    frequency = Counter(arr)

    missing = [
        number
        for number in range(1, n + 1)
        if frequency[number] == 0
    ]

    repeating = [
        number
        for number in frequency
        if frequency[number] == 2
    ]

    if (
        len(missing) != 1
        or len(repeating) != 1
        or any(count > 2 for count in frequency.values())
    ):
        raise ValueError(
            "Exactly one missing and one repeating number required"
        )


# Method 1: Brute Force Approach
def find_missing_repeating_brute_force(arr):

    validate_array(arr)

    missing = None
    repeating = None

    for number in range(1, len(arr) + 1):

        count = arr.count(number)

        if count == 0:
            missing = number

        elif count == 2:
            repeating = number

    return repeating, missing


# Method 2: Frequency Array
def find_missing_repeating_frequency(arr):

    validate_array(arr)

    n = len(arr)

    frequency = [0] * (n + 1)

    for number in arr:

        frequency[number] += 1

    repeating = None
    missing = None

    for number in range(1, n + 1):

        if frequency[number] == 2:
            repeating = number

        elif frequency[number] == 0:
            missing = number

    return repeating, missing


# Method 3: Using Counter
def find_missing_repeating_counter(arr):

    validate_array(arr)

    frequency = Counter(arr)

    repeating = None
    missing = None

    for number in range(1, len(arr) + 1):

        if frequency[number] == 2:
            repeating = number

        elif frequency[number] == 0:
            missing = number

    return repeating, missing


# Method 4: Using Hash Set
def find_missing_repeating_set(arr):

    validate_array(arr)

    seen = set()

    repeating = None

    for number in arr:

        if number in seen:
            repeating = number

        seen.add(number)

    missing = next(
        number
        for number in range(1, len(arr) + 1)
        if number not in seen
    )

    return repeating, missing


# Method 5: Sorting Approach
def find_missing_repeating_sorting(arr):

    validate_array(arr)

    values = sorted(arr)

    repeating = None

    for index in range(1, len(values)):

        if values[index] == values[index - 1]:

            repeating = values[index]

            break

    expected_sum = (
        len(arr) * (len(arr) + 1) // 2
    )

    missing = expected_sum - sum(arr) + repeating

    return repeating, missing


# Method 6: Mathematical Core
# Assumes the input satisfies the problem constraints
def missing_repeating_math_core(arr):

    n = len(arr)

    expected_sum = n * (n + 1) // 2

    expected_square_sum = (
        n * (n + 1) * (2 * n + 1) // 6
    )

    actual_sum = sum(arr)

    actual_square_sum = sum(
        number * number
        for number in arr
    )

    # repeating - missing
    difference = actual_sum - expected_sum

    # repeating^2 - missing^2
    square_difference = (
        actual_square_sum - expected_square_sum
    )

    # repeating + missing
    total = square_difference // difference

    repeating = (total + difference) // 2

    missing = total - repeating

    return repeating, missing


# Method 6: Validated Mathematical Approach
def find_missing_repeating_math(arr):

    validate_array(arr)

    return missing_repeating_math_core(arr)


# Method 7: XOR Core
# Assumes valid input
def missing_repeating_xor_core(arr):

    n = len(arr)

    xor_value = 0

    for number in arr:
        xor_value ^= number

    for number in range(1, n + 1):
        xor_value ^= number

    # Find rightmost set bit
    rightmost_bit = xor_value & -xor_value

    first = 0
    second = 0

    for number in arr:

        if number & rightmost_bit:
            first ^= number

        else:
            second ^= number

    for number in range(1, n + 1):

        if number & rightmost_bit:
            first ^= number

        else:
            second ^= number

    # Determine which number repeats
    if arr.count(first) == 2:

        return first, second

    return second, first


# Method 7: Validated XOR Approach
def find_missing_repeating_xor(arr):

    validate_array(arr)

    return missing_repeating_xor_core(arr)


# Method 8: Negative Marking Approach
# Uses a copy to preserve original input
def find_missing_repeating_marking(arr):

    validate_array(arr)

    values = arr.copy()

    repeating = None

    for number in values:

        index = abs(number) - 1

        if values[index] < 0:

            repeating = abs(number)

        else:

            values[index] = -values[index]

    missing = next(
        index + 1
        for index, number in enumerate(values)
        if number > 0
    )

    return repeating, missing


# Additional Function:
# Find Only Missing Number
def find_missing_number(arr):

    _, missing = find_missing_repeating_math(arr)

    return missing


# Additional Function:
# Find Only Repeating Number
def find_repeating_number(arr):

    repeating, _ = find_missing_repeating_math(arr)

    return repeating


# Additional Function:
# Calculate Number Frequencies
def calculate_frequency(arr):

    validate_array(arr)

    frequency = Counter(arr)

    return {
        number: frequency[number]
        for number in range(1, len(arr) + 1)
    }


# Additional Function:
# Restore Correct Array
def restore_array(arr):

    repeating, missing = find_missing_repeating_math(arr)

    result = arr.copy()

    index = result.index(repeating)

    result[index] = missing

    return result


# Additional Function:
# Display Mathematical Details
def missing_repeating_details(arr):

    validate_array(arr)

    n = len(arr)

    repeating, missing = missing_repeating_math_core(arr)

    expected_sum = n * (n + 1) // 2

    expected_square_sum = (
        n * (n + 1) * (2 * n + 1) // 6
    )

    actual_sum = sum(arr)

    actual_square_sum = sum(
        number ** 2
        for number in arr
    )

    return {
        "array": arr.copy(),
        "length": n,
        "expected_sum": expected_sum,
        "actual_sum": actual_sum,
        "sum_difference": actual_sum - expected_sum,
        "expected_square_sum": expected_square_sum,
        "actual_square_sum": actual_square_sum,
        "square_difference": (
            actual_square_sum - expected_square_sum
        ),
        "repeating_number": repeating,
        "missing_number": missing
    }


# Additional Function:
# Record Frequency Counting Steps
def missing_repeating_steps(arr):

    validate_array(arr)

    frequency = [0] * (len(arr) + 1)

    steps = []

    for index, number in enumerate(arr):

        frequency[number] += 1

        steps.append({
            "index": index,
            "number": number,
            "current_frequency": frequency[number],
            "is_repeated": frequency[number] == 2,
            "frequency_array": frequency[1:].copy()
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [1, 2, 2, 4, 5]

    print("Original Array:", arr)

    print("Brute Force:",
          find_missing_repeating_brute_force(arr))

    print("Frequency Array:",
          find_missing_repeating_frequency(arr))

    print("Counter Approach:",
          find_missing_repeating_counter(arr))

    print("Hash Set Approach:",
          find_missing_repeating_set(arr))

    print("Sorting Approach:",
          find_missing_repeating_sorting(arr))

    print("Mathematical Approach:",
          find_missing_repeating_math(arr))

    print("XOR Approach:",
          find_missing_repeating_xor(arr))

    print("Negative Marking:",
          find_missing_repeating_marking(arr))

    print("Missing Number:",
          find_missing_number(arr))

    print("Repeating Number:",
          find_repeating_number(arr))

    print("Frequency:",
          calculate_frequency(arr))

    print("Restored Array:",
          restore_array(arr))

    print("Mathematical Details:",
          missing_repeating_details(arr))

    print("\nAlgorithm Steps:")

    for step in missing_repeating_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([1, 2, 2, 4, 5], (2, 3)),
        ([3, 1, 3], (3, 2)),
        ([1, 1], (1, 2)),
        ([2, 2], (2, 1)),
        ([4, 3, 6, 2, 1, 1], (1, 5)),
        ([1, 2, 3, 4, 4], (4, 5)),
        ([2, 3, 4, 5, 5], (5, 1)),
        ([1, 3, 3, 4], (3, 2)),
        ([4, 2, 3, 4], (4, 1)),
        ([2, 2, 3, 4], (2, 1)),
        ([1, 1, 3, 4], (1, 2)),
        ([1, 2, 3, 3], (3, 4)),
        ([5, 4, 3, 2, 2], (2, 1)),
        ([1, 2, 3, 4, 5, 6, 6], (6, 7))
    ]


    # Test All Eight Methods
    methods = (
        find_missing_repeating_brute_force,
        find_missing_repeating_frequency,
        find_missing_repeating_counter,
        find_missing_repeating_set,
        find_missing_repeating_sorting,
        find_missing_repeating_math,
        find_missing_repeating_xor,
        find_missing_repeating_marking
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Ensure original input is unchanged
            assert values == original


    # Mathematical Core Tests
    for values, expected in test_cases:

        assert missing_repeating_math_core(
            values
        ) == expected

        assert missing_repeating_xor_core(
            values
        ) == expected


    # Missing Number Tests
    assert find_missing_number(arr) == 3

    assert find_missing_number([1, 1]) == 2

    assert find_missing_number([2, 2]) == 1


    # Repeating Number Tests
    assert find_repeating_number(arr) == 2

    assert find_repeating_number([1, 1]) == 1

    assert find_repeating_number([2, 2]) == 2


    # Frequency Tests
    assert calculate_frequency(arr) == {
        1: 1,
        2: 2,
        3: 0,
        4: 1,
        5: 1
    }


    # Restore Array Tests
    assert sorted(restore_array(arr)) == [
        1, 2, 3, 4, 5
    ]

    assert sorted(restore_array([3, 1, 3])) == [
        1, 2, 3
    ]

    assert arr == [1, 2, 2, 4, 5]


    # Mathematical Details Tests
    details = missing_repeating_details(arr)

    assert details["expected_sum"] == 15

    assert details["actual_sum"] == 14

    assert details["sum_difference"] == -1

    assert details["expected_square_sum"] == 55

    assert details["actual_square_sum"] == 50

    assert details["square_difference"] == -5

    assert details["repeating_number"] == 2

    assert details["missing_number"] == 3


    # Algorithm Steps Tests
    steps = missing_repeating_steps(arr)

    assert len(steps) == 5

    assert steps[2]["is_repeated"] is True

    assert steps[-1]["frequency_array"] == [
        1, 2, 0, 1, 1
    ]


    # Invalid Input Tests
    invalid_arrays = [
        [],
        [1],
        [1, 2, 3],
        [1, 1, 1],
        [1, 1, 2, 2],
        [0, 1, 1],
        [-1, 2, 2],
        [1, 2, 4],
        [1, 2, 2.0],
        [True, 1]
    ]

    for method in methods:

        for values in invalid_arrays:

            try:

                method(values)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError",
                    method.__name__,
                    values
                )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        n = rng.randint(2, 100)

        missing, repeating = rng.sample(
            range(1, n + 1),
            2
        )

        values = list(range(1, n + 1))

        values[missing - 1] = repeating

        rng.shuffle(values)

        expected = (repeating, missing)

        for method in methods:

            assert method(values) == expected

        assert missing_repeating_math_core(
            values
        ) == expected

        assert missing_repeating_xor_core(
            values
        ) == expected

        assert sorted(restore_array(values)) == (
            list(range(1, n + 1))
        )


    # Large Input Tests
    n = 100000

    large_array = list(range(1, n + 1))

    large_array[49999] = 12345

    expected = (12345, 50000)

    assert missing_repeating_math_core(
        large_array
    ) == expected

    assert missing_repeating_xor_core(
        large_array
    ) == expected

    assert find_missing_repeating_frequency(
        large_array
    ) == expected

    assert find_missing_repeating_set(
        large_array
    ) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Mathematical Approach
#
# Let R = repeating number
# Let M = missing number
#
# Step 1: Calculate expected sum.
# Step 2: Calculate actual sum.
# Step 3: Find R - M.
# Step 4: Calculate expected sum of squares.
# Step 5: Calculate actual sum of squares.
# Step 6: Find R^2 - M^2.
# Step 7: Divide square difference by difference
#         to obtain R + M.
# Step 8: Solve both equations.
# Step 9: Return (R, M).


# Complexity Analysis:
#
# n = length of the array
#
# Core algorithms, excluding input validation:
#
# Brute Force:
# Time: O(n^2)
# Auxiliary Space: O(1)
#
# Frequency Array:
# Time: O(n)
# Auxiliary Space: O(n)
#
# Counter:
# Expected Time: O(n)
# Auxiliary Space: O(n)
#
# Hash Set:
# Expected Time: O(n)
# Auxiliary Space: O(n)
#
# Sorting:
# Time: O(n log n)
# Auxiliary Space: O(n)
#
# Mathematical Core:
# Time: O(n)
# Auxiliary Space: O(1)
#
# XOR Core:
# Time: O(n)
# Auxiliary Space: O(1)
#
# Negative Marking Using Copy:
# Time: O(n)
# Auxiliary Space: O(n)
#
# Full Input Validation:
# Expected Time: O(n)
# Auxiliary Space: O(n)
#
# Therefore, all validated public methods
# use at least O(n) auxiliary space.
#
# Algorithm Tracing:
# Time: O(n^2)
# Extra Space: O(n^2)
# Includes frequency array snapshots.
#
# Arithmetic complexity assumes unit-cost
# integer operations.


# Assumptions:
# Input is a list of integers.
# Array length must be at least two.
# All elements must be between 1 and n.
# Exactly one number occurs twice.
# Exactly one number is missing.
# Return order: (repeating, missing).
# Invalid arrays raise ValueError.
# Original input is not modified.
#
# Mathematical and XOR core functions
# assume valid input without validation.


# Recommended Interview Approach:
# Mathematical Core or XOR Core
# Time Complexity: O(n)
# Auxiliary Space: O(1)
