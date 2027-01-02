
# Company: Deloitte (Interview Practice)
# Day 09 - Question 02
# Question: Find the First Repeating Element
# Difficulty: Easy

import random
from collections import Counter


# Method 1: Brute Force Approach
def first_repeating_brute_force(arr):

    for i in range(len(arr)):

        for j in range(i + 1, len(arr)):

            if arr[i] == arr[j]:

                return arr[i]

    return None


# Method 2: Frequency Dictionary
def first_repeating_dictionary(arr):

    frequency = {}

    for number in arr:

        frequency[number] = (
            frequency.get(number, 0) + 1
        )

    for number in arr:

        if frequency[number] > 1:

            return number

    return None


# Method 3: Using Counter
def first_repeating_counter(arr):

    frequency = Counter(arr)

    for number in arr:

        if frequency[number] > 1:

            return number

    return None


# Method 4: Reverse Traversal Using Set
# Recommended Interview Approach
def first_repeating_set(arr):

    seen = set()

    result = None

    for number in reversed(arr):

        if number in seen:

            result = number

        seen.add(number)

    return result


# Method 5: Using List Count
def first_repeating_count(arr):

    for number in arr:

        if arr.count(number) > 1:

            return number

    return None


# Method 6: First Occurrence Hash Map
def first_repeating_hashmap(arr):

    first_indices = {}

    minimum_index = len(arr)

    for index, number in enumerate(arr):

        if number in first_indices:

            minimum_index = min(
                minimum_index,
                first_indices[number]
            )

        else:

            first_indices[number] = index

    if minimum_index == len(arr):

        return None

    return arr[minimum_index]


# Method 7: Using Two Sets
def first_repeating_two_sets(arr):

    seen = set()

    repeated = set()

    for number in arr:

        if number in seen:

            repeated.add(number)

        seen.add(number)

    for number in arr:

        if number in repeated:

            return number

    return None


# Additional Function:
# Find First Repeating Element Index
# Returns zero-based index or -1
def first_repeating_index(arr):

    seen = set()

    result = -1

    for index in range(len(arr) - 1, -1, -1):

        if arr[index] in seen:

            result = index

        seen.add(arr[index])

    return result


# Additional Function:
# Return First Repeating Element Position
# Returns one-based position or -1
def first_repeating_position(arr):

    index = first_repeating_index(arr)

    return index + 1 if index != -1 else -1


# Additional Function:
# Find First Duplicate Encountered
# This is different from the main problem
def first_duplicate_encountered(arr):

    seen = set()

    for number in arr:

        if number in seen:

            return number

        seen.add(number)

    return None


# Additional Function:
# Find All Repeating Elements
# Preserves first-occurrence order
def find_all_repeating_elements(arr):

    frequency = Counter(arr)

    return [
        number
        for number in frequency
        if frequency[number] > 1
    ]


# Additional Function:
# Find First Non-Repeating Element
def first_non_repeating_element(arr):

    frequency = Counter(arr)

    for number in arr:

        if frequency[number] == 1:

            return number

    return None


# Additional Function:
# Count Distinct Repeating Elements
def count_repeating_elements(arr):

    return len(
        find_all_repeating_elements(arr)
    )


# Additional Function:
# Check Whether Array Contains Duplicates
def has_repeating_elements(arr):

    return len(set(arr)) != len(arr)


# Additional Function:
# Remove Duplicates
# Preserves original first-occurrence order
def remove_duplicates(arr):

    return list(dict.fromkeys(arr))


# Additional Function:
# Find Repeating Element Details
def repeating_element_details(arr):

    element = first_repeating_set(arr)

    if element is None:

        return {
            "element": None,
            "first_index": -1,
            "first_position": -1,
            "frequency": 0,
            "occurrence_indices": []
        }

    indices = [
        index
        for index, number in enumerate(arr)
        if number == element
    ]

    return {
        "element": element,
        "first_index": indices[0],
        "first_position": indices[0] + 1,
        "frequency": len(indices),
        "occurrence_indices": indices
    }


# Additional Function:
# Record Reverse Traversal Steps
def first_repeating_steps(arr):

    seen = set()

    result = None

    steps = []

    for index in range(len(arr) - 1, -1, -1):

        number = arr[index]

        already_seen = number in seen

        if already_seen:

            result = number

        seen.add(number)

        steps.append({
            "index": index,
            "number": number,
            "already_seen": already_seen,
            "seen": sorted(seen),
            "current_result": result
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [10, 5, 3, 4, 3, 5, 6]

    print("Original Array:", arr)

    print("Brute Force:",
          first_repeating_brute_force(arr))

    print("Frequency Dictionary:",
          first_repeating_dictionary(arr))

    print("Counter Approach:",
          first_repeating_counter(arr))

    print("Reverse Set Approach:",
          first_repeating_set(arr))

    print("List Count Approach:",
          first_repeating_count(arr))

    print("Hash Map Approach:",
          first_repeating_hashmap(arr))

    print("Two Sets Approach:",
          first_repeating_two_sets(arr))

    print("First Repeating Index:",
          first_repeating_index(arr))

    print("First Repeating Position:",
          first_repeating_position(arr))

    print("First Duplicate Encountered:",
          first_duplicate_encountered(arr))

    print("All Repeating Elements:",
          find_all_repeating_elements(arr))

    print("First Non-Repeating Element:",
          first_non_repeating_element(arr))

    print("Repeating Element Count:",
          count_repeating_elements(arr))

    print("Contains Duplicates:",
          has_repeating_elements(arr))

    print("After Removing Duplicates:",
          remove_duplicates(arr))

    print("Repeating Element Details:",
          repeating_element_details(arr))

    print("\nAlgorithm Steps:")

    for step in first_repeating_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], None),
        ([5], None),
        ([1, 2], None),
        ([1, 1], 1),
        ([1, 2, 3, 4, 5], None),
        ([7, 7, 7, 7], 7),
        ([1, 2, 3, 2, 1], 1),
        ([10, 5, 3, 4, 3, 5, 6], 5),
        ([-3, 2, -3, 2], -3),
        ([-1, -1, 2], -1),
        ([0, 1, 0], 0),
        ([0, 0, 0], 0),
        ([5, 4, 3, 2, 1, 5], 5),
        ([1, 2, 2, 3, 3], 2),
        ([9, 8, 7, 8, 9], 9),
        ([1000000, 1, 1000000], 1000000),
        ([4, 3, 2, 1], None)
    ]


    # Test All Seven Methods
    methods = (
        first_repeating_brute_force,
        first_repeating_dictionary,
        first_repeating_counter,
        first_repeating_set,
        first_repeating_count,
        first_repeating_hashmap,
        first_repeating_two_sets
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


    # Index Tests
    assert first_repeating_index(arr) == 1

    assert first_repeating_index(
        [1, 2, 3, 2, 1]
    ) == 0

    assert first_repeating_index(
        [1, 2, 3]
    ) == -1

    assert first_repeating_index([]) == -1


    # Position Tests
    assert first_repeating_position(arr) == 2

    assert first_repeating_position(
        [1, 1]
    ) == 1

    assert first_repeating_position(
        [1, 2, 3]
    ) == -1


    # First Duplicate Encountered Tests
    assert first_duplicate_encountered(arr) == 3

    assert first_duplicate_encountered(
        [1, 2, 3, 2, 1]
    ) == 2

    assert first_duplicate_encountered(
        [1, 2, 3]
    ) is None

    assert first_duplicate_encountered([]) is None


    # All Repeating Elements Tests
    assert find_all_repeating_elements(
        arr
    ) == [5, 3]

    assert find_all_repeating_elements(
        [1, 2, 1, 2, 3]
    ) == [1, 2]

    assert find_all_repeating_elements(
        [1, 2, 3]
    ) == []

    assert find_all_repeating_elements([]) == []


    # Non-Repeating Element Tests
    assert first_non_repeating_element(arr) == 10

    assert first_non_repeating_element(
        [1, 1, 2, 3, 3]
    ) == 2

    assert first_non_repeating_element(
        [1, 1, 2, 2]
    ) is None

    assert first_non_repeating_element([]) is None


    # Count Tests
    assert count_repeating_elements(arr) == 2

    assert count_repeating_elements(
        [7, 7, 7]
    ) == 1

    assert count_repeating_elements([]) == 0


    # Duplicate Detection Tests
    assert has_repeating_elements(arr) is True

    assert has_repeating_elements(
        [1, 2, 3]
    ) is False

    assert has_repeating_elements([]) is False


    # Remove Duplicate Tests
    assert remove_duplicates(arr) == [
        10, 5, 3, 4, 6
    ]

    assert remove_duplicates(
        [1, 1, 2, 2, 3]
    ) == [1, 2, 3]

    assert remove_duplicates([]) == []


    # Details Tests
    details = repeating_element_details(arr)

    assert details == {
        "element": 5,
        "first_index": 1,
        "first_position": 2,
        "frequency": 2,
        "occurrence_indices": [1, 5]
    }

    assert repeating_element_details(
        []
    )["element"] is None

    assert repeating_element_details(
        [0, 1, 0]
    )["element"] == 0

    assert repeating_element_details(
        [-1, -1]
    )["element"] == -1


    # Algorithm Steps Tests
    steps = first_repeating_steps(arr)

    assert len(steps) == len(arr)

    assert steps[0]["number"] == 6

    assert steps[2]["current_result"] is None

    assert steps[4]["current_result"] == 3

    assert steps[5]["current_result"] == 5

    assert steps[-1]["current_result"] == 5

    assert first_repeating_steps([]) == []


    # Large Array Tests
    large_array = list(range(10000))

    large_array.append(100)

    assert first_repeating_set(
        large_array
    ) == 100

    assert first_repeating_dictionary(
        large_array
    ) == 100

    assert first_repeating_hashmap(
        large_array
    ) == 100

    assert first_repeating_set(
        list(range(10000))
    ) is None


    # Randomized Tests
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-10, 10)
            for _ in range(
                rng.randint(0, 50)
            )
        ]

        expected = first_repeating_brute_force(
            values
        )

        for method in methods:

            assert method(values) == expected

        index = first_repeating_index(values)

        if expected is None:

            assert index == -1

        else:

            assert index == values.index(expected)

            assert values[index] == expected

            assert values.count(expected) > 1


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Reverse Traversal Using Set
#
# Step 1: Initialize an empty set.
# Step 2: Initialize result as None.
# Step 3: Traverse the array from right to left.
# Step 4: Check whether the element is in the set.
# Step 5: If present, update the result.
# Step 6: Add the element to the set.
# Step 7: Continue until the first index.
# Step 8: Return the result.
#
# The final result represents the repeating
# element with the smallest first index.


# Complexity Analysis:
#
# n = number of elements
# u = number of distinct elements
#
# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Method 2 - Dictionary:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(u)
#
# Method 3 - Counter:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(u)
#
# Method 4 - Reverse Set:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(u)
#
# Method 5 - List Count:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Method 6 - Hash Map:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(u)
#
# Method 7 - Two Sets:
# Expected Time Complexity: O(n)
# Auxiliary Space: O(u)
#
# Algorithm Tracing:
# Time Complexity: O(n * u * log(u + 1))
# Extra Space: O(n * (u + 1))
# Includes sorted set snapshots.


# Assumptions:
# Input contains integers.
# Negative integers and zero are supported.
# None indicates that no repeating element exists.
# Index functions return -1 when no result exists.
# First repeating element is determined by
# the smallest first-occurrence index.
# The original input is not modified.


# Recommended Interview Approach:
# Reverse Traversal Using Set
# Expected Time Complexity: O(n)
# Auxiliary Space: O(u)
