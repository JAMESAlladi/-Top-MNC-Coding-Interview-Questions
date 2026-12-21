# Company: Infosys (Interview Practice)
# Question 03: Find Largest and Smallest Element
# Difficulty: Easy

# Problem Statement:
# Find the largest and smallest elements
# in a given array.

# Example:
# Input: [10, 25, 3, 99, 45]
# Output: Largest = 99, Smallest = 3


# Method 1: Using Built-in Functions
def find_using_builtin(numbers):
    if not numbers:
        return None, None

    return max(numbers), min(numbers)


# Method 2: Using Sorting
def find_using_sorting(numbers):
    if not numbers:
        return None, None

    sorted_numbers = sorted(numbers)

    return sorted_numbers[-1], sorted_numbers[0]


# Method 3: Optimized Single Pass
def find_using_loop(numbers):
    if not numbers:
        return None, None

    largest = numbers[0]
    smallest = numbers[0]

    for number in numbers:
        if number > largest:
            largest = number

        if number < smallest:
            smallest = number

    return largest, smallest


# Sample Inputs and Outputs
numbers = [10, 25, 3, 99, 45]

print("Original Array:", numbers)

print("Using Built-in Functions:",
      find_using_builtin(numbers))

print("Using Sorting:",
      find_using_sorting(numbers))

print("Using Loop:",
      find_using_loop(numbers))


# Test Cases
for find_elements in (
    find_using_builtin,
    find_using_sorting,
    find_using_loop
):
    assert find_elements([10, 25, 3, 99, 45]) == (99, 3)
    assert find_elements([1, 2, 3, 4, 5]) == (5, 1)
    assert find_elements([-10, -20, -5]) == (-5, -20)
    assert find_elements([7, 7, 7]) == (7, 7)
    assert find_elements([10]) == (10, 10)
    assert find_elements([]) == (None, None)
    assert find_elements([0, -1, 1]) == (1, -1)
    assert find_elements([100, 50, 200]) == (200, 50)

print("All test cases passed!")


# Explanation:
# Method 1 uses Python's max() and min()
# functions to find the required elements.

# Method 2 sorts the array and retrieves
# the first and last elements.

# Method 3 traverses the array once and
# updates the largest and smallest values.

# Method 1 - Built-in Functions:
# Time Complexity: O(n)
# Space Complexity: O(1)

# Method 2 - Sorting:
# Time Complexity: O(n log n)
# Space Complexity: O(n)

# Method 3 - Single Pass:
# Time Complexity: O(n)
# Space Complexity: O(1)

# Assumption:
# Input contains comparable integers.
# Empty arrays return (None, None).

# Recommended Interview Approach:
# Optimized Single Pass
