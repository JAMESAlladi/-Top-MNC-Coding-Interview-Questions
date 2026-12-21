# Company: TCS (Interview Practice)
# Question 09: Remove Duplicates from an Array
# Difficulty: Easy

# Problem Statement:
# Remove duplicate elements from an integer array
# while preserving the original order.

# Example:
# Input: [1, 2, 2, 3, 4, 4, 5]
# Output: [1, 2, 3, 4, 5]


# Method 1: Using a For Loop
def remove_duplicates_loop(numbers):
    result = []

    for number in numbers:
        if number not in result:
            result.append(number)

    return result


# Method 2: Using a Set
def remove_duplicates_set(numbers):
    seen = set()
    result = []

    for number in numbers:
        if number not in seen:
            seen.add(number)
            result.append(number)

    return result


# Method 3: Using Dictionary
def remove_duplicates_dictionary(numbers):
    return list(dict.fromkeys(numbers))


# Sample Inputs and Outputs
numbers = [1, 2, 2, 3, 4, 4, 5]

print("Original Array:", numbers)

print("Using Loop:",
      remove_duplicates_loop(numbers))

print("Using Set:",
      remove_duplicates_set(numbers))

print("Using Dictionary:",
      remove_duplicates_dictionary(numbers))


# Test Cases
for remove_duplicates in (
    remove_duplicates_loop,
    remove_duplicates_set,
    remove_duplicates_dictionary
):
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]
    assert remove_duplicates([5, 5, 5]) == [5]
    assert remove_duplicates([]) == []
    assert remove_duplicates([1]) == [1]
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
    assert remove_duplicates([3, 1, 3, 2]) == [3, 1, 2]
    assert remove_duplicates([-1, -1, 0]) == [-1, 0]
    assert remove_duplicates([0, 0, 0]) == [0]

print("All test cases passed!")


# Explanation:
# Method 1 checks whether each element
# already exists in the result list.

# Method 2 uses a set to track previously
# encountered elements efficiently.

# Method 3 uses dictionary keys to remove
# duplicates while preserving insertion order.

# Method 1 - Loop:
# Time Complexity: O(n^2)
# Space Complexity: O(n)

# Method 2 - Set:
# Average Time Complexity: O(n)
# Space Complexity: O(n)

# Method 3 - Dictionary:
# Average Time Complexity: O(n)
# Space Complexity: O(n)

# Recommended Interview Approach:
# Set-based approach
