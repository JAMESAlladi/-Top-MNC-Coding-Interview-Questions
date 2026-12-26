# Company: Wipro (Interview Practice)
# Question 08: Move Zeros to End
# Difficulty: Medium

# Problem Statement:
# Move all zeros to the end of an array
# while preserving the order of non-zero elements.


# Method 1: Using an Extra List
def move_zeros_extra_list(numbers):
    result = []

    for number in numbers:
        if number != 0:
            result.append(number)

    zero_count = len(numbers) - len(result)

    result.extend([0] * zero_count)

    return result


# Method 2: Using List Comprehension
def move_zeros_comprehension(numbers):
    non_zeros = [
        number
        for number in numbers
        if number != 0
    ]

    zero_count = numbers.count(0)

    return non_zeros + [0] * zero_count


# Method 3: Optimized Two-Pointer Algorithm
# Modifies the original list in place.
def move_zeros_two_pointer(numbers):
    position = 0

    for i in range(len(numbers)):
        if numbers[i] != 0:
            if position != i:
                numbers[position], numbers[i] = (
                    numbers[i], numbers[position]
                )

            position += 1

    return numbers


# Method 4: Using Overwriting
# Modifies the original list in place.
def move_zeros_overwriting(numbers):
    position = 0

    # Move non-zero elements forward
    for number in numbers:
        if number != 0:
            numbers[position] = number
            position += 1

    # Fill remaining positions with zeros
    while position < len(numbers):
        numbers[position] = 0
        position += 1

    return numbers


# Method 5: Using Stable Sorting
def move_zeros_sorting(numbers):
    return sorted(
        numbers,
        key=lambda number: number == 0
    )


# Sample Inputs and Outputs
numbers = [0, 1, 0, 3, 12]

print("Original Array:", numbers)

print("Using Extra List:",
      move_zeros_extra_list(numbers))

print("Using List Comprehension:",
      move_zeros_comprehension(numbers))

print("Using Two Pointers:",
      move_zeros_two_pointer(numbers.copy()))

print("Using Overwriting:",
      move_zeros_overwriting(numbers.copy()))

print("Using Stable Sorting:",
      move_zeros_sorting(numbers))


# Test Cases
for move_zeros in (
    move_zeros_extra_list,
    move_zeros_comprehension,
    move_zeros_two_pointer,
    move_zeros_overwriting,
    move_zeros_sorting
):
    assert move_zeros(
        [0, 1, 0, 3, 12]
    ) == [1, 3, 12, 0, 0]

    assert move_zeros(
        [0, 0, 5, 0, 8, 2]
    ) == [5, 8, 2, 0, 0, 0]

    assert move_zeros([]) == []
    assert move_zeros([0]) == [0]
    assert move_zeros([5]) == [5]

    assert move_zeros(
        [0, 0, 0]
    ) == [0, 0, 0]

    assert move_zeros(
        [1, 2, 3]
    ) == [1, 2, 3]

    assert move_zeros(
        [0, -1, 0, -5, 3]
    ) == [-1, -5, 3, 0, 0]

    assert move_zeros(
        [1, 0, 1, 0, 2]
    ) == [1, 1, 2, 0, 0]

    assert move_zeros(
        [1, 2, 3, 0, 0]
    ) == [1, 2, 3, 0, 0]


# Verify In-Place Modification
original = [0, 1, 0, 3, 12]

result = move_zeros_two_pointer(original)

assert result is original
assert original == [1, 3, 12, 0, 0]

original = [0, 5, 0, 8]

result = move_zeros_overwriting(original)

assert result is original
assert original == [5, 8, 0, 0]

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize position to zero.
# Step 2: Traverse the array.
# Step 3: Identify non-zero elements.
# Step 4: Swap each non-zero element into
#         the next available position.
# Step 5: Increment the position pointer.
# Step 6: Continue until all elements are processed.


# Complexity Analysis:

# Method 1 - Extra List:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 2 - List Comprehension:
# Time Complexity: O(n)
# Space Complexity: O(n)

# Method 3 - Two Pointers:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

# Method 4 - Overwriting:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

# Method 5 - Stable Sorting:
# Worst-case Time Complexity: O(n log n)
# Space Complexity: O(n)

# Assumptions:
# Input contains integers.
# Non-zero elements retain their relative order.
# Methods 3 and 4 modify the original list.

# Recommended Interview Approach:
# Optimized Two-Pointer Algorithm
