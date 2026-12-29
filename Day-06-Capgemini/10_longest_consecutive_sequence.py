
# Company: Capgemini (Interview Practice)
# Day 06 - Question 10
# Question: Longest Consecutive Sequence
# Difficulty: Medium

import random


# Method 1: Brute Force
def longest_consecutive_brute_force(nums):

    max_length = 0

    for number in nums:

        current = number
        length = 1

        while current + 1 in nums:

            current += 1
            length += 1

        max_length = max(max_length, length)

    return max_length


# Method 2: Using Sorting
def longest_consecutive_sorting(nums):

    if not nums:
        return 0

    numbers = sorted(nums)

    max_length = 1
    current_length = 1

    for i in range(1, len(numbers)):

        if numbers[i] == numbers[i - 1]:

            continue

        elif numbers[i] == numbers[i - 1] + 1:

            current_length += 1

        else:

            current_length = 1

        max_length = max(
            max_length,
            current_length
        )

    return max_length


# Method 3: Using Set and Sorting
def longest_consecutive_set_sorting(nums):

    numbers = sorted(set(nums))

    if not numbers:
        return 0

    max_length = 1
    current_length = 1

    for i in range(1, len(numbers)):

        if numbers[i] == numbers[i - 1] + 1:

            current_length += 1

        else:

            current_length = 1

        max_length = max(
            max_length,
            current_length
        )

    return max_length


# Method 4: Optimized Hash Set
# Recommended O(n) average-time solution
def longest_consecutive_hashset(nums):

    numbers = set(nums)

    max_length = 0

    for number in numbers:

        # Check whether this is the
        # beginning of a sequence
        if number - 1 not in numbers:

            current = number
            length = 1

            while current + 1 in numbers:

                current += 1
                length += 1

            max_length = max(
                max_length,
                length
            )

    return max_length


# Method 5: Using Hash Map
# Merge consecutive sequence boundaries
def longest_consecutive_hashmap(nums):

    lengths = {}

    max_length = 0

    for number in nums:

        if number in lengths:

            continue

        left = lengths.get(number - 1, 0)
        right = lengths.get(number + 1, 0)

        total = left + right + 1

        lengths[number] = total

        lengths[number - left] = total
        lengths[number + right] = total

        max_length = max(
            max_length,
            total
        )

    return max_length


# Method 6: Using Set Removal
def longest_consecutive_set_removal(nums):

    numbers = set(nums)

    max_length = 0

    while numbers:

        number = numbers.pop()

        left = number - 1
        right = number + 1

        while left in numbers:

            numbers.remove(left)
            left -= 1

        while right in numbers:

            numbers.remove(right)
            right += 1

        length = right - left - 1

        max_length = max(
            max_length,
            length
        )

    return max_length


# Additional Function:
# Return the Actual Longest Sequence
# Choose the smallest starting value
# when multiple sequences have equal length
def find_longest_sequence(nums):

    numbers = set(nums)

    best_start = None
    best_length = 0

    for number in numbers:

        if number - 1 not in numbers:

            current = number

            while current + 1 in numbers:

                current += 1

            length = current - number + 1

            if (
                length > best_length
                or (
                    length == best_length
                    and (
                        best_start is None
                        or number < best_start
                    )
                )
            ):

                best_start = number
                best_length = length

    if best_start is None:

        return []

    return list(
        range(
            best_start,
            best_start + best_length
        )
    )


# Additional Function:
# Find All Consecutive Sequences
def find_all_sequences(nums):

    numbers = sorted(set(nums))

    if not numbers:

        return []

    sequences = []
    current = [numbers[0]]

    for number in numbers[1:]:

        if number == current[-1] + 1:

            current.append(number)

        else:

            sequences.append(current)

            current = [number]

    sequences.append(current)

    return sequences


# Additional Function:
# Find All Longest Sequences
def find_all_longest_sequences(nums):

    sequences = find_all_sequences(nums)

    if not sequences:

        return []

    max_length = max(
        len(sequence)
        for sequence in sequences
    )

    return [
        sequence
        for sequence in sequences
        if len(sequence) == max_length
    ]


# Additional Function:
# Count Consecutive Sequences
def count_consecutive_sequences(nums):

    numbers = set(nums)

    return sum(
        number - 1 not in numbers
        for number in numbers
    )


# Additional Function:
# Check Whether All Unique Numbers
# Form One Consecutive Sequence
def is_consecutive_array(nums):

    numbers = set(nums)

    if not numbers:

        return False

    return (
        max(numbers) - min(numbers) + 1
        == len(numbers)
    )


# Additional Function:
# Display Sequence Details
def sequence_details(nums):

    sequence = find_longest_sequence(nums)

    return {
        "original_array": nums[:],
        "unique_elements": len(set(nums)),
        "longest_sequence": sequence,
        "length": len(sequence),
        "start": sequence[0] if sequence else None,
        "end": sequence[-1] if sequence else None,
        "total_sequences": (
            count_consecutive_sequences(nums)
        )
    }


# Additional Function:
# Record Algorithm Steps
def consecutive_sequence_steps(nums):

    numbers = set(nums)

    steps = []

    max_length = 0

    for number in sorted(numbers):

        is_start = number - 1 not in numbers

        length = 0

        if is_start:

            current = number

            length = 1

            while current + 1 in numbers:

                current += 1
                length += 1

            max_length = max(
                max_length,
                length
            )

        steps.append({
            "number": number,
            "is_sequence_start": is_start,
            "sequence_length": length,
            "maximum_length": max_length
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [100, 4, 200, 1, 3, 2]

    print("Original Array:", numbers)

    print("Using Brute Force:",
          longest_consecutive_brute_force(numbers))

    print("Using Sorting:",
          longest_consecutive_sorting(numbers))

    print("Using Set and Sorting:",
          longest_consecutive_set_sorting(numbers))

    print("Using Hash Set:",
          longest_consecutive_hashset(numbers))

    print("Using Hash Map:",
          longest_consecutive_hashmap(numbers))

    print("Using Set Removal:",
          longest_consecutive_set_removal(numbers))

    print("Longest Sequence:",
          find_longest_sequence(numbers))

    print("All Consecutive Sequences:",
          find_all_sequences(numbers))

    print("All Longest Sequences:",
          find_all_longest_sequences(numbers))

    print("Total Consecutive Sequences:",
          count_consecutive_sequences(numbers))

    print("Is Consecutive Array:",
          is_consecutive_array(numbers))

    print("Negative Number Example:",
          longest_consecutive_hashset(
              [-3, -2, -1, 0, 1]
          ))

    print("Sequence Details:",
          sequence_details(numbers))

    print("\nAlgorithm Steps:")

    for step in consecutive_sequence_steps(numbers):

        print(step)


    # Test Cases
    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),

        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),

        ([1, 2, 2, 3], 3),

        ([-3, -2, -1, 0, 1], 5),

        ([10, 20, 30], 1),

        ([7, 7, 7], 1),

        ([], 0),

        ([5], 1),

        ([1, 2, 3, 4, 5], 5),

        ([5, 4, 3, 2, 1], 5),

        ([9, 1, 8, 2, 7, 3], 3),

        ([-5, -4, -3, 10, 11], 3),

        ([0, 0, 1, 1, 2, 2], 3),

        ([1, 3, 5, 7], 1),

        ([1000, 1001, 1002], 3),

        ([1, 2, 4, 5, 6], 3),

        ([-1, 0, 1, 2, 3], 5),

        ([2, 2, 2, 3, 4, 5], 4)
    ]


    # Test All Six Methods
    methods = (
        longest_consecutive_brute_force,
        longest_consecutive_sorting,
        longest_consecutive_set_sorting,
        longest_consecutive_hashset,
        longest_consecutive_hashmap,
        longest_consecutive_set_removal
    )

    for method in methods:

        for arr, expected in test_cases:

            original = arr[:]

            assert method(arr) == expected

            # Verify original input is unchanged
            assert arr == original


    # Actual Sequence Tests
    assert find_longest_sequence(
        [100, 4, 200, 1, 3, 2]
    ) == [1, 2, 3, 4]

    assert find_longest_sequence(
        [-3, -2, -1, 0]
    ) == [-3, -2, -1, 0]

    assert find_longest_sequence(
        [1, 2, 10, 11]
    ) == [1, 2]

    assert find_longest_sequence([]) == []

    assert find_longest_sequence(
        [7, 7, 7]
    ) == [7]


    # All Sequences Tests
    assert find_all_sequences(
        [100, 4, 200, 1, 3, 2]
    ) == [
        [1, 2, 3, 4],
        [100],
        [200]
    ]

    assert find_all_sequences(
        [1, 2, 5, 6, 9]
    ) == [
        [1, 2],
        [5, 6],
        [9]
    ]

    assert find_all_sequences([]) == []


    # All Longest Sequences Tests
    assert find_all_longest_sequences(
        [1, 2, 5, 6, 9]
    ) == [
        [1, 2],
        [5, 6]
    ]

    assert find_all_longest_sequences([]) == []


    # Count Sequences Tests
    assert count_consecutive_sequences(
        [1, 2, 5, 6, 9]
    ) == 3

    assert count_consecutive_sequences(
        [1, 2, 3]
    ) == 1

    assert count_consecutive_sequences([]) == 0


    # Consecutive Array Tests
    assert is_consecutive_array(
        [3, 1, 2]
    ) is True

    assert is_consecutive_array(
        [1, 2, 4]
    ) is False

    assert is_consecutive_array(
        [1, 1, 2, 3]
    ) is True

    assert is_consecutive_array([]) is False


    # Sequence Details Tests
    details = sequence_details(numbers)

    assert details["length"] == 4
    assert details["start"] == 1
    assert details["end"] == 4
    assert details["total_sequences"] == 3


    # Algorithm Steps Tests
    steps = consecutive_sequence_steps(numbers)

    assert steps[0]["number"] == 1

    assert steps[0]["is_sequence_start"] is True

    assert steps[0]["sequence_length"] == 4

    assert steps[-1]["maximum_length"] == 4


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        arr = [
            rng.randint(-20, 20)
            for _ in range(rng.randint(0, 30))
        ]

        expected = longest_consecutive_sorting(arr)

        for method in methods:

            assert method(arr) == expected

        sequence = find_longest_sequence(arr)

        assert len(sequence) == expected

        assert all(
            number in arr
            for number in sequence
        )

        assert all(
            sequence[i] == sequence[i - 1] + 1
            for i in range(1, len(sequence))
        )


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Convert the array into a set.
# Step 2: Remove duplicate elements.
# Step 3: Traverse each unique number.
# Step 4: Check whether number - 1 exists.
# Step 5: If not, start a new sequence.
# Step 6: Count consecutive elements.
# Step 7: Update the maximum sequence length.
# Step 8: Return the maximum length.


# Complexity Analysis:
# n = number of input elements
# u = number of unique elements

# Method 1 - Brute Force:
# Worst Time Complexity: O(n^3)
# Auxiliary Space: O(1)

# Method 2 - Sorting:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 3 - Set and Sorting:
# Average Time: O(n + u log u)
# Auxiliary Space: O(u)

# Method 4 - Hash Set:
# Average Time Complexity: O(n)
# Auxiliary Space: O(u)

# Method 5 - Hash Map:
# Average Time Complexity: O(n)
# Auxiliary Space: O(u)

# Method 6 - Set Removal:
# Average Time Complexity: O(n)
# Auxiliary Space: O(u)

# Hash-based complexities assume
# average-case constant-time lookups.


# Assumptions:
# Inputs are lists of integers.
# Negative integers are supported.
# Duplicate numbers are ignored.
# Empty arrays return length zero.
# Consecutive numbers need not occupy
# adjacent positions in the input.
# Original input arrays remain unchanged.

# Recommended Interview Approach:
# Optimized Hash Set
