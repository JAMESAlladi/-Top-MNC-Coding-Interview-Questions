
# Company: Deloitte (Interview Practice)
# Day 09 - Question 06
# Question: Next Greater Element
# Difficulty: Medium

import random


# Method 1: Brute Force Approach
def next_greater_brute_force(arr):

    result = [-1] * len(arr)

    for i in range(len(arr)):

        for j in range(i + 1, len(arr)):

            if arr[j] > arr[i]:

                result[i] = arr[j]
                break

    return result


# Method 2: Using While Loop
def next_greater_while_loop(arr):

    result = [-1] * len(arr)

    for i in range(len(arr)):

        j = i + 1

        while j < len(arr):

            if arr[j] > arr[i]:

                result[i] = arr[j]
                break

            j += 1

    return result


# Method 3: Generator Expression
def next_greater_generator(arr):

    return [
        next(
            (
                arr[j]
                for j in range(i + 1, len(arr))
                if arr[j] > arr[i]
            ),
            -1
        )
        for i in range(len(arr))
    ]


# Method 4: Monotonic Stack
# Left-to-Right Traversal
def next_greater_stack_forward(arr):

    result = [-1] * len(arr)

    stack = []

    for i, number in enumerate(arr):

        while stack and arr[stack[-1]] < number:

            index = stack.pop()

            result[index] = number

        stack.append(i)

    return result


# Method 5: Monotonic Stack
# Right-to-Left Traversal
# Recommended Interview Approach
def next_greater_optimized(arr):

    result = [-1] * len(arr)

    stack = []

    for i in range(len(arr) - 1, -1, -1):

        while stack and stack[-1] <= arr[i]:

            stack.pop()

        if stack:

            result[i] = stack[-1]

        stack.append(arr[i])

    return result


# Method 6: Next Greater Index Approach
def next_greater_indices(arr):

    result = [-1] * len(arr)

    stack = []

    for i in range(len(arr) - 1, -1, -1):

        while stack and arr[stack[-1]] <= arr[i]:

            stack.pop()

        if stack:

            result[i] = stack[-1]

        stack.append(i)

    return result


# Method 7: Using Next Greater Indices
def next_greater_using_indices(arr):

    indices = next_greater_indices(arr)

    return [
        arr[index] if index != -1 else -1
        for index in indices
    ]


# Additional Function:
# Next Greater Element Using None
# Avoids ambiguity when -1 is an actual value
def next_greater_optional(arr):

    indices = next_greater_indices(arr)

    return [
        arr[index] if index != -1 else None
        for index in indices
    ]


# Additional Function:
# Previous Greater Element
def previous_greater_element(arr):

    result = [-1] * len(arr)

    stack = []

    for i, number in enumerate(arr):

        while stack and stack[-1] <= number:

            stack.pop()

        if stack:

            result[i] = stack[-1]

        stack.append(number)

    return result


# Additional Function:
# Next Smaller Element
def next_smaller_element(arr):

    result = [-1] * len(arr)

    stack = []

    for i in range(len(arr) - 1, -1, -1):

        while stack and stack[-1] >= arr[i]:

            stack.pop()

        if stack:

            result[i] = stack[-1]

        stack.append(arr[i])

    return result


# Additional Function:
# Previous Smaller Element
def previous_smaller_element(arr):

    result = [-1] * len(arr)

    stack = []

    for i, number in enumerate(arr):

        while stack and stack[-1] >= number:

            stack.pop()

        if stack:

            result[i] = stack[-1]

        stack.append(number)

    return result


# Additional Function:
# Next Greater Element in Circular Array
def next_greater_circular(arr):

    n = len(arr)

    result = [-1] * n

    stack = []

    for i in range(2 * n - 1, -1, -1):

        index = i % n

        number = arr[index]

        while stack and stack[-1] <= number:

            stack.pop()

        if i < n and stack:

            result[index] = stack[-1]

        stack.append(number)

    return result


# Additional Function:
# Distance to Next Greater Element
# Returns 0 when no greater element exists
def next_greater_distance(arr):

    indices = next_greater_indices(arr)

    return [
        index - i if index != -1 else 0
        for i, index in enumerate(indices)
    ]


# Additional Function:
# Count Elements Having a Greater Element
def count_next_greater(arr):

    return sum(
        index != -1
        for index in next_greater_indices(arr)
    )


# Additional Function:
# Find Elements Without Next Greater Element
def elements_without_next_greater(arr):

    indices = next_greater_indices(arr)

    return [
        arr[i]
        for i, index in enumerate(indices)
        if index == -1
    ]


# Additional Function:
# Display Next Greater Element Details
def next_greater_details(arr):

    indices = next_greater_indices(arr)

    return [
        {
            "index": i,
            "element": number,
            "next_greater_index": indices[i],
            "next_greater_value": (
                arr[indices[i]]
                if indices[i] != -1
                else None
            ),
            "distance": (
                indices[i] - i
                if indices[i] != -1
                else 0
            )
        }
        for i, number in enumerate(arr)
    ]


# Additional Function:
# Record Monotonic Stack Algorithm Steps
def next_greater_steps(arr):

    stack = []

    result = [-1] * len(arr)

    steps = []

    for i in range(len(arr) - 1, -1, -1):

        popped = []

        stack_before = stack.copy()

        while stack and stack[-1] <= arr[i]:

            popped.append(stack.pop())

        if stack:

            result[i] = stack[-1]

        stack.append(arr[i])

        steps.append({
            "index": i,
            "element": arr[i],
            "stack_before": stack_before,
            "popped_elements": popped,
            "next_greater": result[i],
            "stack_after": stack.copy(),
            "current_result": result.copy()
        })

    return steps


# Additional Function:
# Count Stack Operations
def next_greater_statistics(arr):

    stack = []

    pushes = 0

    pops = 0

    for number in reversed(arr):

        while stack and stack[-1] <= number:

            stack.pop()

            pops += 1

        stack.append(number)

        pushes += 1

    return {
        "elements": len(arr),
        "pushes": pushes,
        "pops": pops,
        "total_stack_operations": pushes + pops
    }


# Sample Inputs and Outputs
if __name__ == "__main__":

    arr = [4, 5, 2, 25]

    print("Original Array:", arr)

    print("Brute Force:",
          next_greater_brute_force(arr))

    print("While Loop:",
          next_greater_while_loop(arr))

    print("Generator Approach:",
          next_greater_generator(arr))

    print("Forward Stack:",
          next_greater_stack_forward(arr))

    print("Optimized Reverse Stack:",
          next_greater_optimized(arr))

    print("Using Greater Indices:",
          next_greater_using_indices(arr))

    print("Next Greater Indices:",
          next_greater_indices(arr))

    print("Previous Greater Elements:",
          previous_greater_element(arr))

    print("Next Smaller Elements:",
          next_smaller_element(arr))

    print("Previous Smaller Elements:",
          previous_smaller_element(arr))

    print("Circular Next Greater:",
          next_greater_circular(arr))

    print("Next Greater Distances:",
          next_greater_distance(arr))

    print("Elements Having Next Greater:",
          count_next_greater(arr))

    print("Elements Without Next Greater:",
          elements_without_next_greater(arr))

    print("Optional Results:",
          next_greater_optional(arr))

    print("Stack Statistics:",
          next_greater_statistics(arr))

    print("\nElement Details:")

    for detail in next_greater_details(arr):

        print(detail)

    print("\nAlgorithm Steps:")

    for step in next_greater_steps(arr):

        print(step)


    # Test Cases
    test_cases = [
        ([], []),
        ([8], [-1]),
        ([1, 2], [2, -1]),
        ([2, 1], [-1, -1]),
        ([5, 5], [-1, -1]),
        ([4, 5, 2, 25], [5, 25, 25, -1]),
        ([13, 7, 6, 12], [-1, 12, 12, -1]),
        ([1, 2, 3, 4, 5], [2, 3, 4, 5, -1]),
        ([5, 4, 3, 2, 1], [-1, -1, -1, -1, -1]),
        ([7, 7, 7], [-1, -1, -1]),
        ([2, 2, 3], [3, 3, -1]),
        ([-5, -3, -2], [-3, -2, -1]),
        ([-3, -5, -1], [-1, -1, -1]),
        ([0, 1, 0, 2], [1, 2, 2, -1]),
        ([3, 1, 3, 4], [4, 3, 4, -1]),
        ([6, 8, 0, 1, 3], [8, -1, 1, 3, -1]),
        ([2, 7, 3, 5, 4, 6, 8],
         [7, 8, 5, 6, 6, 8, -1]),
        ([100, 50, 75, 25], [-1, 75, -1, -1])
    ]


    # Test All Value-Returning Methods
    methods = (
        next_greater_brute_force,
        next_greater_while_loop,
        next_greater_generator,
        next_greater_stack_forward,
        next_greater_optimized,
        next_greater_using_indices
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


    # Next Greater Index Tests
    assert next_greater_indices(arr) == [
        1, 3, 3, -1
    ]

    assert next_greater_indices([2, 2, 3]) == [
        2, 2, -1
    ]

    assert next_greater_indices([]) == []


    # Optional Result Tests
    assert next_greater_optional(arr) == [
        5, 25, 25, None
    ]

    assert next_greater_optional([-3, -1]) == [
        -1, None
    ]

    assert next_greater_optional([]) == []


    # Previous Greater Tests
    assert previous_greater_element(arr) == [
        -1, -1, 5, -1
    ]

    assert previous_greater_element(
        [5, 4, 3, 2, 1]
    ) == [-1, 5, 4, 3, 2]

    assert previous_greater_element([]) == []


    # Next Smaller Tests
    assert next_smaller_element(arr) == [
        2, 2, -1, -1
    ]

    assert next_smaller_element(
        [5, 4, 3, 2, 1]
    ) == [4, 3, 2, 1, -1]

    assert next_smaller_element([]) == []


    # Previous Smaller Tests
    assert previous_smaller_element(arr) == [
        -1, 4, -1, 2
    ]

    assert previous_smaller_element(
        [1, 2, 3]
    ) == [-1, 1, 2]

    assert previous_smaller_element([]) == []


    # Circular Array Tests
    assert next_greater_circular(arr) == [
        5, 25, 25, -1
    ]

    assert next_greater_circular([1, 2, 1]) == [
        2, -1, 2
    ]

    assert next_greater_circular([3, 2, 1]) == [
        -1, 3, 3
    ]

    assert next_greater_circular([7, 7, 7]) == [
        -1, -1, -1
    ]

    assert next_greater_circular([8]) == [-1]

    assert next_greater_circular([]) == []


    # Distance Tests
    assert next_greater_distance(arr) == [
        1, 2, 1, 0
    ]

    assert next_greater_distance(
        [5, 4, 3]
    ) == [0, 0, 0]

    assert next_greater_distance([]) == []


    # Count Tests
    assert count_next_greater(arr) == 3

    assert count_next_greater([5, 4, 3]) == 0

    assert count_next_greater([-3, -1]) == 1

    assert count_next_greater([]) == 0


    # Elements Without Greater Value Tests
    assert elements_without_next_greater(arr) == [
        25
    ]

    assert elements_without_next_greater(
        [5, 4, 3]
    ) == [5, 4, 3]

    assert elements_without_next_greater(
        [7, 7, 7]
    ) == [7, 7, 7]

    assert elements_without_next_greater([]) == []


    # Details Tests
    details = next_greater_details(arr)

    assert details[0] == {
        "index": 0,
        "element": 4,
        "next_greater_index": 1,
        "next_greater_value": 5,
        "distance": 1
    }

    assert details[-1]["next_greater_value"] is None

    assert details[-1]["distance"] == 0


    # Algorithm Steps Tests
    steps = next_greater_steps(arr)

    assert len(steps) == 4

    assert steps[0]["element"] == 25

    assert steps[0]["next_greater"] == -1

    assert steps[1]["next_greater"] == 25

    assert steps[2]["popped_elements"] == [2]

    assert steps[-1]["current_result"] == [
        5, 25, 25, -1
    ]

    assert next_greater_steps([]) == []


    # Stack Statistics Tests
    statistics = next_greater_statistics(arr)

    assert statistics["pushes"] == 4

    assert statistics["pops"] == 1

    assert statistics["total_stack_operations"] == 5

    assert next_greater_statistics([]) == {
        "elements": 0,
        "pushes": 0,
        "pops": 0,
        "total_stack_operations": 0
    }


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(-20, 20)
            for _ in range(rng.randint(0, 50))
        ]

        expected = next_greater_brute_force(values)

        for method in methods:

            assert method(values) == expected

        indices = next_greater_indices(values)

        for i, index in enumerate(indices):

            expected_index = next(
                (
                    j
                    for j in range(i + 1, len(values))
                    if values[j] > values[i]
                ),
                -1
            )

            assert index == expected_index

        assert count_next_greater(values) == sum(
            index != -1 for index in indices
        )


    # Randomized Circular Array Verification
    for _ in range(100):

        values = [
            rng.randint(-10, 10)
            for _ in range(rng.randint(0, 20))
        ]

        n = len(values)

        expected = []

        for i in range(n):

            greater = -1

            for distance in range(1, n):

                number = values[(i + distance) % n]

                if number > values[i]:

                    greater = number
                    break

            expected.append(greater)

        assert next_greater_circular(values) == expected


    # Large Input Tests
    increasing = list(range(100000))

    decreasing = list(range(100000, 0, -1))

    duplicates = [7] * 100000

    assert next_greater_optimized(increasing) == (
        list(range(1, 100000)) + [-1]
    )

    assert next_greater_optimized(decreasing) == (
        [-1] * 100000
    )

    assert next_greater_optimized(duplicates) == (
        [-1] * 100000
    )

    print("\nAll test cases passed!")


# Algorithm Explanation:
# Monotonic Stack - Reverse Traversal
#
# Step 1: Initialize an empty stack.
# Step 2: Initialize result with -1 values.
# Step 3: Traverse the array from right to left.
# Step 4: Remove stack elements that are less
#         than or equal to the current element.
# Step 5: If the stack is not empty, its top
#         is the next greater element.
# Step 6: Push the current element.
# Step 7: Repeat for every array element.
# Step 8: Return the result.


# Complexity Analysis:
#
# n = number of array elements
#
# Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# While Loop:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Generator Approach:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)
#
# Forward Monotonic Stack:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Reverse Monotonic Stack:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Next Greater Indices:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Circular Next Greater:
# Time Complexity: O(n)
# Auxiliary Space: O(n)
#
# Algorithm Tracing:
# Time Complexity: O(n^2)
# Extra Space: O(n^2)
# Includes recorded stack and result snapshots.
#
# Output storage is excluded from auxiliary space.


# Assumptions:
# Input is a list of integers.
# Greater means strictly greater.
# Equal values do not qualify.
# Negative integers and zero are supported.
# Empty input returns an empty list.
# Original input is not modified.
# The standard result uses -1 for missing values.
# The optional result uses None to distinguish
# a missing result from an actual value of -1.
# Circular traversal is a separate function.


# Recommended Interview Approach:
# Monotonic Stack
# Time Complexity: O(n)
# Auxiliary Space: O(n)
