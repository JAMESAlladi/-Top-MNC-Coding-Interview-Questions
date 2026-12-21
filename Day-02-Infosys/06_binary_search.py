# Company: Infosys (Interview Practice)
# Question 06: Binary Search Algorithm
# Difficulty: Medium

# Problem Statement:
# Find the index of a target element
# in a sorted array using binary search.

# Example:
# Input: [10, 20, 30, 40, 50, 60, 70]
# Target: 50
# Output: 4


# Method 1: Iterative Binary Search
def binary_search_iterative(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if numbers[mid] == target:
            return mid

        elif numbers[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1


# Method 2: Recursive Binary Search
def binary_search_recursive(numbers, target):

    def search(left, right):
        if left > right:
            return -1

        mid = left + (right - left) // 2

        if numbers[mid] == target:
            return mid

        elif numbers[mid] < target:
            return search(mid + 1, right)

        else:
            return search(left, mid - 1)

    return search(0, len(numbers) - 1)


# Method 3: Linear Search for Comparison
def linear_search(numbers, target):
    for index, number in enumerate(numbers):
        if number == target:
            return index

    return -1


# Sample Inputs and Outputs
numbers = [10, 20, 30, 40, 50, 60, 70]
target = 50

print("Sorted Array:", numbers)
print("Target:", target)

print("Iterative Binary Search:",
      binary_search_iterative(numbers, target))

print("Recursive Binary Search:",
      binary_search_recursive(numbers, target))

print("Linear Search:",
      linear_search(numbers, target))


# Test Cases
for search in (
    binary_search_iterative,
    binary_search_recursive,
    linear_search
):
    assert search([10, 20, 30, 40, 50], 30) == 2
    assert search([1, 2, 3, 4, 5], 1) == 0
    assert search([1, 2, 3, 4, 5], 5) == 4
    assert search([1, 2, 3, 4, 5], 10) == -1
    assert search([], 10) == -1
    assert search([7], 7) == 0
    assert search([7], 8) == -1
    assert search([-10, -5, 0, 5], -5) == 1

print("All test cases passed!")


# Explanation:
# Binary search repeatedly divides the
# search space into two halves.

# If the middle element equals the target,
# return its index.

# If the target is greater than the middle
# element, search the right half.

# Otherwise, search the left half.

# Method 1 - Iterative Binary Search:
# Time Complexity: O(log n)
# Space Complexity: O(1)

# Method 2 - Recursive Binary Search:
# Time Complexity: O(log n)
# Space Complexity: O(log n)

# Method 3 - Linear Search:
# Time Complexity: O(n)
# Space Complexity: O(1)

# Assumption:
# Binary search requires an array sorted
# in ascending order.
# If duplicates exist, binary search may
# return any matching index.

# Recommended Interview Approach:
# Iterative Binary Search
