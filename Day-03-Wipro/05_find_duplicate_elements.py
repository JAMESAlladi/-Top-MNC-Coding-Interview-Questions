# Company: Wipro (Interview Practice)
# Question 05: Find Duplicate Elements
# Difficulty: Easy

# Problem Statement:
# Find all duplicate elements in a list.
# Return each duplicate only once in sorted order.

from collections import Counter


# Method 1: Using Nested Loops
def find_duplicates_brute_force(numbers):
    duplicates = set()

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                duplicates.add(numbers[i])

    return sorted(duplicates)


# Method 2: Using Sets
def find_duplicates_set(numbers):
    seen = set()
    duplicates = set()

    for number in numbers:
        if number in seen:
            duplicates.add(number)
        else:
            seen.add(number)

    return sorted(duplicates)


# Method 3: Using Dictionary
def find_duplicates_dictionary(numbers):
    frequency = {}

    for number in numbers:
        frequency[number] = frequency.get(number, 0) + 1

    return sorted(
        number
        for number, count in frequency.items()
        if count > 1
    )


# Method 4: Using Counter
def find_duplicates_counter(numbers):
    frequency = Counter(numbers)

    return sorted(
        number
        for number, count in frequency.items()
        if count > 1
    )


# Method 5: Using Sorting
def find_duplicates_sorting(numbers):
    sorted_numbers = sorted(numbers)
    duplicates = []

    for i in range(1, len(sorted_numbers)):
        if sorted_numbers[i] == sorted_numbers[i - 1]:
            if not duplicates or duplicates[-1] != sorted_numbers[i]:
                duplicates.append(sorted_numbers[i])

    return duplicates


# Sample Inputs and Outputs
numbers = [1, 2, 3, 2, 4, 5, 1, 3]

print("Original List:", numbers)

print("Using Brute Force:",
      find_duplicates_brute_force(numbers))

print("Using Sets:",
      find_duplicates_set(numbers))

print("Using Dictionary:",
      find_duplicates_dictionary(numbers))

print("Using Counter:",
      find_duplicates_counter(numbers))

print("Using Sorting:",
      find_duplicates_sorting(numbers))


# Test Cases
for find_duplicates in (
    find_duplicates_brute_force,
    find_duplicates_set,
    find_duplicates_dictionary,
    find_duplicates_counter,
    find_duplicates_sorting
):
    assert find_duplicates(
        [1, 2, 3, 2, 4, 5, 1, 3]
    ) == [1, 2, 3]

    assert find_duplicates([1, 2, 3]) == []
    assert find_duplicates([5, 5, 5]) == [5]
    assert find_duplicates([]) == []
    assert find_duplicates([10]) == []
    assert find_duplicates([0, 0, 1]) == [0]
    assert find_duplicates([-1, -2, -1]) == [-1]

    assert find_duplicates(
        [4, 3, 2, 4, 3, 2]
    ) == [2, 3, 4]

    assert find_duplicates(
        [10, 20, 10, 30, 20]
    ) == [10, 20]

    assert find_duplicates(
        [100, 100, 200, 200]
    ) == [100, 200]

print("All test cases passed!")


# Complexity Analysis:
# n = total number of elements
# k = number of distinct elements
# d = number of distinct duplicate elements

# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Space Complexity: O(d)

# Method 2 - Sets:
# Average Time: O(n + d log d)
# Space Complexity: O(k)

# Method 3 - Dictionary:
# Average Time: O(n + d log d)
# Space Complexity: O(k)

# Method 4 - Counter:
# Average Time: O(n + d log d)
# Space Complexity: O(k)

# Method 5 - Sorting:
# Time Complexity: O(n log n)
# Space Complexity: O(n)

# Sorting the duplicate results adds
# O(d log d) time to hash-based methods.

# Assumptions:
# Input contains integers.
# Duplicate results are returned in sorted order.
# The original list is not modified.

# Recommended Interview Approach:
# Hash Set or Dictionary
