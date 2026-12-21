# Company: TCS (Interview Practice)
# Question 07: Second Largest Number
# Difficulty: Medium

# Problem Statement:
# Find the second-largest distinct number
# in a given array.

# Example:
# Input: [10, 20, 4, 45, 99]
# Output: 45


# Method 1: Using Sorting
def second_largest_sorting(numbers):
    unique_numbers = sorted(set(numbers), reverse=True)

    if len(unique_numbers) < 2:
        return None

    return unique_numbers[1]


# Method 2: Optimized Single Pass
def second_largest_optimized(numbers):
    largest = None
    second_largest = None

    for number in numbers:
        if largest is None or number > largest:
            second_largest = largest
            largest = number

        elif number != largest:
            if second_largest is None or number > second_largest:
                second_largest = number

    return second_largest


# Sample Inputs and Outputs
numbers = [10, 20, 4, 45, 99]

print("Original Array:", numbers)
print("Using Sorting:", second_largest_sorting(numbers))
print("Optimized Method:", second_largest_optimized(numbers))


# Test Cases
for find_second in (
    second_largest_sorting,
    second_largest_optimized
):
    assert find_second([10, 20, 4, 45, 99]) == 45
    assert find_second([5, 5, 4, 3]) == 4
    assert find_second([1, 2]) == 1
    assert find_second([-10, -20, -30]) == -20
    assert find_second([7, 7, 7]) is None
    assert find_second([10]) is None
    assert find_second([]) is None
    assert find_second([0, -1, -2]) == -1

print("All test cases passed!")


# Explanation:
# Method 1 removes duplicates using set(),
# sorts the numbers, and returns the second element.

# Method 2 maintains the largest and second-largest
# values while traversing the array only once.

# Return None when fewer than two distinct
# numbers are available.

# Method 1 - Sorting:
# Time Complexity: O(n log n)
# Space Complexity: O(n)

# Method 2 - Optimized:
# Time Complexity: O(n)
# Space Complexity: O(1)

# Recommended Interview Approach:
# Optimized Single Pass
