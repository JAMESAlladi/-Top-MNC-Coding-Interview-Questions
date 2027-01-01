
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 06
# Question: Counting Sort Algorithm
# Difficulty: Medium

import random
from collections import Counter


# Method 1: Basic Counting Sort
# Supports nonnegative integers
def counting_sort_basic(arr):

    if not arr:
        return []

    if min(arr) < 0:
        raise ValueError(
            "Basic counting sort requires nonnegative integers"
        )

    counts = [0] * (max(arr) + 1)

    for number in arr:
        counts[number] += 1

    result = []

    for number, frequency in enumerate(counts):

        result.extend([number] * frequency)

    return result


# Method 2: Counting Sort with Negative Numbers
# Recommended Interview Approach
def counting_sort(arr):

    if not arr:
        return []

    minimum = min(arr)
    maximum = max(arr)

    counts = [0] * (maximum - minimum + 1)

    for number in arr:

        counts[number - minimum] += 1

    result = []

    for index, frequency in enumerate(counts):

        result.extend(
            [index + minimum] * frequency
        )

    return result


# Method 3: Stable Counting Sort
def counting_sort_stable(arr):

    if not arr:
        return []

    minimum = min(arr)
    maximum = max(arr)

    counts = [0] * (maximum - minimum + 1)

    for number in arr:

        counts[number - minimum] += 1

    # Calculate cumulative frequencies
    for i in range(1, len(counts)):

        counts[i] += counts[i - 1]

    result = [0] * len(arr)

    # Reverse traversal preserves stability
    for number in reversed(arr):

        index = number - minimum

        counts[index] -= 1

        result[counts[index]] = number

    return result


# Method 4: Counting Sort in Descending Order
def counting_sort_descending(arr):

    if not arr:
        return []

    minimum = min(arr)
    maximum = max(arr)

    counts = [0] * (maximum - minimum + 1)

    for number in arr:

        counts[number - minimum] += 1

    result = []

    for index in range(len(counts) - 1, -1, -1):

        result.extend(
            [index + minimum] * counts[index]
        )

    return result


# Method 5: Input-Modifying Counting Sort
def counting_sort_inplace(arr):

    if not arr:
        return arr

    minimum = min(arr)
    maximum = max(arr)

    counts = [0] * (maximum - minimum + 1)

    for number in arr:

        counts[number - minimum] += 1

    position = 0

    for index, frequency in enumerate(counts):

        for _ in range(frequency):

            arr[position] = index + minimum

            position += 1

    return arr


# Method 6: Sparse Frequency Sorting
# Useful when the value range is very large
def counting_sort_counter(arr):

    counts = Counter(arr)

    result = []

    for number in sorted(counts):

        result.extend(
            [number] * counts[number]
        )

    return result


# Method 7: Built-in Sorting
# Used for comparison
def builtin_sort(arr):

    return sorted(arr)


# Additional Function:
# Calculate Element Frequencies
def calculate_frequency(arr):

    return dict(sorted(Counter(arr).items()))


# Additional Function:
# Calculate Cumulative Frequencies
def cumulative_frequency(arr):

    if not arr:
        return {}

    minimum = min(arr)
    maximum = max(arr)

    counts = Counter(arr)

    result = {}

    total = 0

    for number in range(minimum, maximum + 1):

        total += counts[number]

        result[number] = total

    return result


# Additional Function:
# Check Whether an Array Is Sorted
def is_sorted(arr):

    return all(
        arr[i] <= arr[i + 1]
        for i in range(len(arr) - 1)
    )


# Additional Function:
# Find the Most Frequent Element
# Returns smallest element when frequencies tie
def most_frequent_element(arr):

    if not arr:
        return None

    counts = Counter(arr)

    return min(
        counts,
        key=lambda number: (
            -counts[number],
            number
        )
    )


# Additional Function:
# Stable Counting Sort for Records
# Each record is a tuple: (integer_key, value)
def counting_sort_records(records):

    if not records:
        return []

    minimum = min(
        record[0] for record in records
    )

    maximum = max(
        record[0] for record in records
    )

    counts = [0] * (maximum - minimum + 1)

    for key, value in records:

        counts[key - minimum] += 1

    for i in range(1, len(counts)):

        counts[i] += counts[i - 1]

    result = [None] * len(records)

    for record in reversed(records):

        key = record[0]

        index = key - minimum

        counts[index] -= 1

        result[counts[index]] = record

    return result


# Additional Function:
# Display Counting Sort Details
def counting_sort_details(arr):

    if not arr:

        return {
            "original_array": [],
            "sorted_array": [],
            "minimum": None,
            "maximum": None,
            "range_size": 0,
            "frequency": {},
            "total_elements": 0
        }

    return {
        "original_array": arr.copy(),
        "sorted_array": counting_sort(arr),
        "minimum": min(arr),
        "maximum": max(arr),
        "range_size": max(arr) - min(arr) + 1,
        "frequency": calculate_frequency(arr),
        "total_elements": len(arr)
    }


# Additional Function:
# Record Counting Sort Algorithm Steps
def counting_sort_steps(arr):

    if not arr:
        return []

    minimum = min(arr)
    maximum = max(arr)

    counts = [0] * (maximum - minimum + 1)

    steps = []

    # Frequency counting phase
    for number in arr:

        counts[number - minimum] += 1

        steps.append({
            "phase": "Counting",
            "number": number,
            "counts": counts.copy()
        })

    result = []

    # Reconstruction phase
    for index, frequency in enumerate(counts):

        if frequency > 0:

            number = index + minimum

            result.extend(
                [number] * frequency
            )

            steps.append({
                "phase": "Reconstruction",
                "number": number,
                "frequency": frequency,
                "result": result.copy()
            })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [4, 2, 2, 8, 3, 3, 1]

    print("Original Array:", arr)

    print("Basic Counting Sort:",
          counting_sort_basic(arr))

    print("Counting Sort:",
          counting_sort(arr))

    print("Stable Counting Sort:",
          counting_sort_stable(arr))

    print("Descending Counting Sort:",
          counting_sort_descending(arr))

    print("Input-Modifying Counting Sort:",
          counting_sort_inplace(arr.copy()))

    print("Counter-Based Sorting:",
          counting_sort_counter(arr))

    print("Built-in Sorting:",
          builtin_sort(arr))

    print("Element Frequencies:",
          calculate_frequency(arr))

    print("Cumulative Frequencies:",
          cumulative_frequency(arr))

    print("Most Frequent Element:",
          most_frequent_element(arr))

    print("Is Original Array Sorted:",
          is_sorted(arr))

    print("Is Result Sorted:",
          is_sorted(counting_sort(arr)))

    print("Negative Number Sorting:",
          counting_sort([-5, -2, 0, 3, -1]))

    records = [
        (3, "Alice"),
        (1, "Bob"),
        (3, "Charlie"),
        (2, "David"),
        (1, "Eva")
    ]

    print("Stable Record Sorting:",
          counting_sort_records(records))

    print("Counting Sort Details:",
          counting_sort_details(arr))

    print("\nAlgorithm Steps:")

    for step in counting_sort_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], []),
        ([1], [1]),
        ([3, 3, 3], [3, 3, 3]),
        ([2, 1], [1, 2]),
        ([1, 2, 3], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        (
            [4, 2, 2, 8, 3, 3, 1],
            [1, 2, 2, 3, 3, 4, 8]
        ),
        ([0, 1, 0, 1], [0, 0, 1, 1]),
        ([0, 0, 0], [0, 0, 0]),
        ([-3, -1, -2], [-3, -2, -1]),
        (
            [-5, -2, 0, 3, -1],
            [-5, -2, -1, 0, 3]
        ),
        ([-1, -1, 0, 1], [-1, -1, 0, 1]),
        ([100, 1, 50], [1, 50, 100]),
        ([-10, -10], [-10, -10])
    ]


    # Test All General Ascending Methods
    methods = (
        counting_sort,
        counting_sort_stable,
        counting_sort_counter,
        builtin_sort
    )

    for method in methods:

        for values, expected in test_cases:

            original = values.copy()

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Ensure original array is unchanged
            assert values == original


    # Basic Counting Sort Tests
    for values, expected in test_cases:

        if all(number >= 0 for number in values):

            assert counting_sort_basic(values) == expected


    # Negative Input Validation
    try:

        counting_sort_basic([-1, 2])

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Expected ValueError"
        )


    # Descending Sort Tests
    for values, expected in test_cases:

        assert counting_sort_descending(
            values
        ) == expected[::-1]


    # Input-Modifying Sort Tests
    for values, expected in test_cases:

        copied = values.copy()

        result = counting_sort_inplace(copied)

        assert copied == expected

        assert result is copied


    # Frequency Tests
    assert calculate_frequency(arr) == {
        1: 1,
        2: 2,
        3: 2,
        4: 1,
        8: 1
    }

    assert calculate_frequency([]) == {}


    # Cumulative Frequency Tests
    assert cumulative_frequency(arr) == {
        1: 1,
        2: 3,
        3: 5,
        4: 6,
        5: 6,
        6: 6,
        7: 6,
        8: 7
    }

    assert cumulative_frequency([]) == {}


    # Sorted Array Tests
    assert is_sorted([1, 2, 3]) is True

    assert is_sorted([3, 2, 1]) is False

    assert is_sorted([]) is True

    assert is_sorted([1, 1, 1]) is True


    # Most Frequent Element Tests
    assert most_frequent_element(arr) == 2

    assert most_frequent_element(
        [3, 3, 2, 2]
    ) == 2

    assert most_frequent_element([]) is None


    # Stable Record Sorting Tests
    assert counting_sort_records(records) == [
        (1, "Bob"),
        (1, "Eva"),
        (2, "David"),
        (3, "Alice"),
        (3, "Charlie")
    ]

    assert counting_sort_records([]) == []

    assert counting_sort_records([
        (-1, "A"),
        (0, "B"),
        (-1, "C")
    ]) == [
        (-1, "A"),
        (-1, "C"),
        (0, "B")
    ]


    # Details Tests
    details = counting_sort_details(arr)

    assert details["minimum"] == 1

    assert details["maximum"] == 8

    assert details["range_size"] == 8

    assert details["total_elements"] == 7

    assert details["sorted_array"] == sorted(arr)


    # Algorithm Steps Tests
    steps = counting_sort_steps(arr)

    assert steps[-1]["result"] == sorted(arr)

    assert counting_sort_steps([]) == []


    # Large Sparse Range Test
    # Avoid allocating a huge counting array
    sparse = [
        -1000000000,
        5,
        1000000000,
        5
    ]

    assert counting_sort_counter(sparse) == sorted(sparse)


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-100, 100)
            for _ in range(rng.randint(0, 100))
        ]

        expected = sorted(values)

        for method in methods:

            assert method(values) == expected

        assert counting_sort_descending(
            values
        ) == expected[::-1]

        copied = values.copy()

        assert counting_sort_inplace(
            copied
        ) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Find the minimum and maximum values.
# Step 2: Calculate the value range.
# Step 3: Create a frequency array.
# Step 4: Count each element's occurrence.
# Step 5: Traverse the frequency array.
# Step 6: Reconstruct the sorted result.
# Step 7: Return the sorted array.


# Complexity Analysis:
#
# n = number of elements
# k = maximum - minimum + 1
# u = number of distinct elements
#
# Method 1 - Basic Counting Sort:
# Time Complexity: O(n + max(arr) + 1)
# Auxiliary Space: O(max(arr) + 1 + n)
#
# Method 2 - Counting Sort:
# Time Complexity: O(n + k)
# Auxiliary Space: O(k + n)
#
# Method 3 - Stable Counting Sort:
# Time Complexity: O(n + k)
# Auxiliary Space: O(k), excluding output
#
# Method 4 - Descending Counting Sort:
# Time Complexity: O(n + k)
# Auxiliary Space: O(k + n)
#
# Method 5 - Input-Modifying Counting Sort:
# Time Complexity: O(n + k)
# Auxiliary Space: O(k)
#
# Method 6 - Counter-Based Sorting:
# Expected Time: O(n + u log(u + 1))
# Auxiliary Space: O(u + n)
#
# Method 7 - Built-in Sorting:
# Worst Time Complexity: O(n log n)
# Auxiliary Space: O(n)
#
# Stable Record Sorting:
# Time Complexity: O(n + k)
# Auxiliary Space: O(k), excluding output
#
# Algorithm tracing stores full snapshots
# and requires additional time and memory.


# Assumptions:
# Input contains integers.
# Empty arrays return empty arrays.
# Duplicate elements are preserved.
# Negative numbers are supported except
# in the basic counting sort method.
# Original arrays remain unchanged except
# when using counting_sort_inplace().
# Dense counting sort is suitable when
# the range of values is reasonably small.
# Sparse frequency sorting is preferable
# when the range is extremely large.


# Recommended Interview Approach:
# Counting Sort with Minimum Value Offset
# Time: O(n + k)
