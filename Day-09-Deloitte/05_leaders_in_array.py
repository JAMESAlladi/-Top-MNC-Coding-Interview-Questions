
# Company: Deloitte (Interview Practice)
# Day 09 - Question 05
# Question: Find Leaders in an Array
# Difficulty: Easy

import random
from itertools import accumulate


# Method 1: Brute Force Approach
def find_leaders_brute_force(arr):

    leaders = []

    for i in range(len(arr)):

        is_leader = True

        for j in range(i + 1, len(arr)):

            if arr[j] > arr[i]:

                is_leader = False
                break

        if is_leader:

            leaders.append(arr[i])

    return leaders


# Method 2: Using All Function
def find_leaders_all(arr):

    return [
        arr[i]
        for i in range(len(arr))
        if all(
            arr[i] >= arr[j]
            for j in range(i + 1, len(arr))
        )
    ]


# Method 3: Using Maximum Function
def find_leaders_max(arr):

    leaders = []

    for i in range(len(arr)):

        if arr[i] == max(arr[i:]):

            leaders.append(arr[i])

    return leaders


# Method 4: Reverse Traversal
# Recommended Interview Approach
def find_leaders_optimized(arr):

    if not arr:
        return []

    leaders = []

    maximum = arr[-1]

    for number in reversed(arr):

        if number >= maximum:

            leaders.append(number)

            maximum = number

    leaders.reverse()

    return leaders


# Method 5: Suffix Maximum Array
def find_leaders_suffix(arr):

    if not arr:
        return []

    n = len(arr)

    suffix = [0] * n

    suffix[-1] = arr[-1]

    for i in range(n - 2, -1, -1):

        suffix[i] = max(
            arr[i],
            suffix[i + 1]
        )

    return [
        arr[i]
        for i in range(n)
        if arr[i] == suffix[i]
    ]


# Method 6: Using Accumulate
def find_leaders_accumulate(arr):

    suffix = accumulate(
        reversed(arr),
        max
    )

    leaders = [
        number
        for number, maximum in zip(
            reversed(arr),
            suffix
        )
        if number == maximum
    ]

    leaders.reverse()

    return leaders


# Method 7: Monotonic Stack
def find_leaders_stack(arr):

    stack = []

    for number in arr:

        while stack and stack[-1] < number:

            stack.pop()

        stack.append(number)

    return stack


# Additional Function:
# Find Strict Leaders
# Must be strictly greater than
# every element on the right
def find_strict_leaders(arr):

    if not arr:
        return []

    leaders = [arr[-1]]

    maximum = arr[-1]

    for i in range(len(arr) - 2, -1, -1):

        if arr[i] > maximum:

            leaders.append(arr[i])

            maximum = arr[i]

    leaders.reverse()

    return leaders


# Additional Function:
# Find Leader Indices
# Returns zero-based indices
def find_leader_indices(arr):

    if not arr:
        return []

    indices = []

    maximum = arr[-1]

    for i in range(len(arr) - 1, -1, -1):

        if arr[i] >= maximum:

            indices.append(i)

            maximum = arr[i]

    indices.reverse()

    return indices


# Additional Function:
# Count Leaders Without Storing Them
def count_leaders(arr):

    if not arr:
        return 0

    count = 0

    maximum = arr[-1]

    for number in reversed(arr):

        if number >= maximum:

            count += 1

            maximum = number

    return count


# Additional Function:
# Find Largest Leader
def largest_leader(arr):

    return max(arr, default=None)


# Additional Function:
# Find Smallest Leader
def smallest_leader(arr):

    return arr[-1] if arr else None


# Additional Function:
# Sum of All Leaders
def sum_of_leaders(arr):

    if not arr:
        return 0

    total = 0

    maximum = arr[-1]

    for number in reversed(arr):

        if number >= maximum:

            total += number

            maximum = number

    return total


# Additional Function:
# Calculate Suffix Maximums
def suffix_maximums(arr):

    if not arr:
        return []

    result = [0] * len(arr)

    maximum = arr[-1]

    for i in range(len(arr) - 1, -1, -1):

        maximum = max(maximum, arr[i])

        result[i] = maximum

    return result


# Additional Function:
# Find Non-Leader Elements
def find_non_leaders(arr):

    indices = set(
        find_leader_indices(arr)
    )

    return [
        number
        for i, number in enumerate(arr)
        if i not in indices
    ]


# Additional Function:
# Check Whether an Index Is a Leader
def is_leader_at_index(arr, index):

    if not 0 <= index < len(arr):

        raise IndexError(
            "Index is outside the array"
        )

    return all(
        arr[index] >= arr[j]
        for j in range(index + 1, len(arr))
    )


# Additional Function:
# Calculate Leader Percentage
def leader_percentage(arr):

    if not arr:
        return 0.0

    return round(
        count_leaders(arr) / len(arr) * 100,
        2
    )


# Additional Function:
# Display Leader Details
def leader_details(arr):

    leaders = find_leaders_optimized(arr)

    return {
        "original_array": arr.copy(),
        "leaders": leaders,
        "leader_indices": find_leader_indices(arr),
        "leader_count": len(leaders),
        "non_leaders": find_non_leaders(arr),
        "largest_leader": largest_leader(arr),
        "smallest_leader": smallest_leader(arr),
        "sum_of_leaders": sum(leaders),
        "leader_percentage": leader_percentage(arr)
    }


# Additional Function:
# Record Reverse Traversal Steps
def leader_algorithm_steps(arr):

    if not arr:
        return []

    maximum = None

    leaders = []

    steps = []

    for i in range(len(arr) - 1, -1, -1):

        previous_maximum = maximum

        is_leader = (
            maximum is None
            or arr[i] >= maximum
        )

        if is_leader:

            leaders.append(arr[i])

            maximum = arr[i]

        steps.append({
            "index": i,
            "number": arr[i],
            "previous_maximum": previous_maximum,
            "current_maximum": maximum,
            "is_leader": is_leader,
            "leaders_found": leaders[::-1]
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [16, 17, 4, 3, 5, 2]

    print("Original Array:", arr)

    print("Brute Force:",
          find_leaders_brute_force(arr))

    print("All Function:",
          find_leaders_all(arr))

    print("Maximum Function:",
          find_leaders_max(arr))

    print("Optimized Approach:",
          find_leaders_optimized(arr))

    print("Suffix Maximum Approach:",
          find_leaders_suffix(arr))

    print("Accumulate Approach:",
          find_leaders_accumulate(arr))

    print("Monotonic Stack:",
          find_leaders_stack(arr))

    print("Strict Leaders:",
          find_strict_leaders(arr))

    print("Leader Indices:",
          find_leader_indices(arr))

    print("Leader Count:",
          count_leaders(arr))

    print("Largest Leader:",
          largest_leader(arr))

    print("Smallest Leader:",
          smallest_leader(arr))

    print("Sum of Leaders:",
          sum_of_leaders(arr))

    print("Suffix Maximums:",
          suffix_maximums(arr))

    print("Non-Leader Elements:",
          find_non_leaders(arr))

    print("Leader Percentage:",
          leader_percentage(arr))

    print("Leader Details:",
          leader_details(arr))

    print("\nAlgorithm Steps:")

    for step in leader_algorithm_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], []),
        ([8], [8]),
        ([1, 2], [2]),
        ([2, 1], [2, 1]),
        ([5, 5], [5, 5]),
        ([7, 7, 7], [7, 7, 7]),
        ([16, 17, 4, 3, 5, 2], [17, 5, 2]),
        ([1, 2, 3, 4, 5], [5]),
        ([5, 4, 3, 2, 1], [5, 4, 3, 2, 1]),
        ([-1, -2, -3], [-1, -2, -3]),
        ([-3, -2, -1], [-1]),
        ([-5, -2, -8, -3], [-2, -3]),
        ([10, 5, 10, 3], [10, 10, 3]),
        ([0, 0, 0], [0, 0, 0]),
        ([0, -1, 0, -2], [0, 0, -2]),
        ([9, 1, 8, 2, 7], [9, 8, 7]),
        ([100, 50, 75, 25], [100, 75, 25]),
        ([2, 4, 6, 8, 10], [10])
    ]


    # Test All Seven Methods
    methods = (
        find_leaders_brute_force,
        find_leaders_all,
        find_leaders_max,
        find_leaders_optimized,
        find_leaders_suffix,
        find_leaders_accumulate,
        find_leaders_stack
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


    # Strict Leader Tests
    assert find_strict_leaders(arr) == [17, 5, 2]

    assert find_strict_leaders([7, 7, 7]) == [7]

    assert find_strict_leaders(
        [10, 5, 10, 3]
    ) == [10, 3]

    assert find_strict_leaders([]) == []


    # Leader Index Tests
    assert find_leader_indices(arr) == [1, 4, 5]

    assert find_leader_indices([7, 7, 7]) == [
        0, 1, 2
    ]

    assert find_leader_indices([1, 2, 3]) == [2]

    assert find_leader_indices([]) == []


    # Count Tests
    assert count_leaders(arr) == 3

    assert count_leaders([5, 4, 3, 2, 1]) == 5

    assert count_leaders([1, 2, 3]) == 1

    assert count_leaders([]) == 0


    # Largest Leader Tests
    assert largest_leader(arr) == 17

    assert largest_leader([-5, -2, -8]) == -2

    assert largest_leader([]) is None


    # Smallest Leader Tests
    assert smallest_leader(arr) == 2

    assert smallest_leader([-1, -2, -3]) == -3

    assert smallest_leader([]) is None


    # Sum Tests
    assert sum_of_leaders(arr) == 24

    assert sum_of_leaders([7, 7, 7]) == 21

    assert sum_of_leaders([-1, -2, -3]) == -6

    assert sum_of_leaders([]) == 0


    # Suffix Maximum Tests
    assert suffix_maximums(arr) == [
        17, 17, 5, 5, 5, 2
    ]

    assert suffix_maximums([1, 2, 3]) == [
        3, 3, 3
    ]

    assert suffix_maximums([-1, -2, -3]) == [
        -1, -2, -3
    ]

    assert suffix_maximums([]) == []


    # Non-Leader Tests
    assert find_non_leaders(arr) == [16, 4, 3]

    assert find_non_leaders([1, 2, 3]) == [1, 2]

    assert find_non_leaders([7, 7, 7]) == []

    assert find_non_leaders([]) == []


    # Individual Leader Tests
    assert is_leader_at_index(arr, 1) is True

    assert is_leader_at_index(arr, 0) is False

    assert is_leader_at_index(arr, 4) is True

    assert is_leader_at_index(arr, 5) is True


    # Invalid Index Tests
    for index in (-1, len(arr)):

        try:

            is_leader_at_index(arr, index)

        except IndexError:

            pass

        else:

            raise AssertionError(
                "Expected IndexError"
            )


    # Percentage Tests
    assert leader_percentage(arr) == 50.0

    assert leader_percentage([1, 2, 3]) == 33.33

    assert leader_percentage([7, 7, 7]) == 100.0

    assert leader_percentage([]) == 0.0


    # Details Tests
    details = leader_details(arr)

    assert details["leaders"] == [17, 5, 2]

    assert details["leader_count"] == 3

    assert details["leader_indices"] == [1, 4, 5]

    assert details["sum_of_leaders"] == 24

    assert details["leader_percentage"] == 50.0


    # Algorithm Steps Tests
    steps = leader_algorithm_steps(arr)

    assert len(steps) == 6

    assert steps[0]["number"] == 2

    assert steps[0]["is_leader"] is True

    assert steps[1]["number"] == 5

    assert steps[1]["is_leader"] is True

    assert steps[2]["is_leader"] is False

    assert steps[4]["current_maximum"] == 17

    assert steps[-1]["leaders_found"] == [
        17, 5, 2
    ]

    assert leader_algorithm_steps([]) == []


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-100, 100)
            for _ in range(
                rng.randint(0, 50)
            )
        ]

        expected = find_leaders_brute_force(
            values
        )

        for method in methods:

            assert method(values) == expected

        assert count_leaders(values) == len(expected)

        assert sum_of_leaders(values) == sum(expected)

        indices = find_leader_indices(values)

        assert [
            values[i] for i in indices
        ] == expected

        assert all(
            is_leader_at_index(values, i)
            for i in indices
        )


    # Large Input Tests
    increasing = list(range(100000))

    decreasing = list(range(100000, 0, -1))

    duplicates = [7] * 100000

    assert find_leaders_optimized(
        increasing
    ) == [99999]

    assert find_leaders_optimized(
        decreasing
    ) == decreasing

    assert find_leaders_optimized(
        duplicates
    ) == duplicates

    assert count_leaders(increasing) == 1

    assert count_leaders(decreasing) == 100000

    assert count_leaders(duplicates) == 100000


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Reverse Traversal Approach
#
# Step 1: Return an empty list for empty input.
# Step 2: Initialize maximum with the last element.
# Step 3: Traverse the array from right to left.
# Step 4: Compare each element with maximum.
# Step 5: If the element is greater than or equal
#         to maximum, store it as a leader.
# Step 6: Update maximum.
# Step 7: Reverse the collected leaders.
# Step 8: Return the result.


# Complexity Analysis:
#
# n = number of elements
# k = number of leaders
#
# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Method 2 - All Function:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Method 3 - Maximum Function:
# Time Complexity: O(n^2)
# Auxiliary Space: O(n)
# Due to array slicing.
#
# Method 4 - Reverse Traversal:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
# Output storage: O(k)
#
# Method 5 - Suffix Maximum:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Method 6 - Accumulate:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
# Output storage: O(k)
#
# Method 7 - Monotonic Stack:
# Time Complexity: O(n)
# Working Space: O(n)
# The stack also becomes the returned result.
#
# Count Leaders:
# Time Complexity: O(n)
# Auxiliary Space: O(1)
#
# Algorithm Tracing:
# Worst-case Time Complexity: O(n^2)
# Worst-case Extra Space: O(n^2)
# Includes leader list snapshots.
#
# Output storage is excluded from auxiliary
# space unless otherwise stated.


# Assumptions:
# Input is a list of integers.
# Negative integers and zero are supported.
# Empty input returns an empty list.
# Equal values can both qualify as leaders.
# The rightmost element is always a leader.
# Leaders are returned in original order.
# The original input is not modified.
# Strict leaders use a separate function.


# Recommended Interview Approach:
# Reverse Traversal
# Time Complexity: O(n)
# Auxiliary Space: O(1)
# Output Space: O(k)
