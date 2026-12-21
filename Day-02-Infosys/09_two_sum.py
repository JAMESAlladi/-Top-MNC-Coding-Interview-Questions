# Company: Infosys (Interview Practice)
# Question 09: Two Sum Problem
# Difficulty: Medium

# Problem Statement:
# Find the indices of two elements
# whose sum equals the target value.

# Example:
# Input: [2, 7, 11, 15]
# Target: 9
# Output: [0, 1]


# Method 1: Brute Force
def two_sum_brute_force(numbers, target):
    n = len(numbers)

    for i in range(n):
        for j in range(i + 1, n):

            if numbers[i] + numbers[j] == target:
                return [i, j]

    return []


# Method 2: Optimized Hash Map
def two_sum_hashmap(numbers, target):
    seen = {}

    for index, number in enumerate(numbers):
        complement = target - number

        if complement in seen:
            return [seen[complement], index]

        seen[number] = index

    return []


# Method 3: Sorting and Two Pointers
def two_sum_pointers(numbers, target):
    indexed = sorted(
        (number, index)
        for index, number in enumerate(numbers)
    )

    left = 0
    right = len(indexed) - 1

    while left < right:
        current_sum = indexed[left][0] + indexed[right][0]

        if current_sum == target:
            return sorted([
                indexed[left][1],
                indexed[right][1]
            ])

        elif current_sum < target:
            left += 1

        else:
            right -= 1

    return []


# Sample Inputs and Outputs
numbers = [2, 7, 11, 15]
target = 9

print("Original Array:", numbers)
print("Target:", target)

print("Brute Force:",
      two_sum_brute_force(numbers, target))

print("Hash Map:",
      two_sum_hashmap(numbers, target))

print("Two Pointers:",
      two_sum_pointers(numbers, target))


# Test Cases
for two_sum in (
    two_sum_brute_force,
    two_sum_hashmap,
    two_sum_pointers
):
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3], -5) == [1, 2]
    assert two_sum([0, 4, 3], 0) == []
    assert two_sum([], 10) == []
    assert two_sum([5], 10) == []
    assert two_sum([0, 0], 0) == [0, 1]

print("All test cases passed!")


# Explanation:
# Method 1 checks every possible pair.

# Method 2 stores previously visited
# elements in a dictionary.

# Complement = Target - Current Number

# Method 3 sorts the values while preserving
# their original indices and uses two pointers.

# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Space Complexity: O(1)

# Method 2 - Hash Map:
# Average Time Complexity: O(n)
# Space Complexity: O(n)

# Method 3 - Two Pointers:
# Time Complexity: O(n log n)
# Space Complexity: O(n)

# Assumptions:
# The same element cannot be used twice.
# Return any valid pair if multiple pairs exist.
# Return an empty list if no solution exists.

# Recommended Interview Approach:
# Optimized Hash Map
