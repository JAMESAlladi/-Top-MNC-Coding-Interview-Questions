
# Company: HCLTech (Interview Practice)
# Day 07 - Question 10
# Question: Search in Rotated Sorted Array
# Difficulty: Medium

import random


# Method 1: Linear Search
def search_linear(nums, target):

    for index, number in enumerate(nums):

        if number == target:

            return index

    return -1


# Method 2: Using Built-in Index
def search_builtin(nums, target):

    try:

        return nums.index(target)

    except ValueError:

        return -1


# Method 3: Modified Binary Search
# Recommended Interview Approach
def search_rotated_binary(nums, target):

    left = 0

    right = len(nums) - 1

    while left <= right:

        mid = (left + right) // 2

        if nums[mid] == target:

            return mid

        # Check whether left half is sorted
        if nums[left] <= nums[mid]:

            if nums[left] <= target < nums[mid]:

                right = mid - 1

            else:

                left = mid + 1

        # Otherwise right half is sorted
        else:

            if nums[mid] < target <= nums[right]:

                left = mid + 1

            else:

                right = mid - 1

    return -1


# Method 4: Recursive Binary Search
def search_rotated_recursive(nums, target):

    def search(left, right):

        if left > right:

            return -1

        mid = (left + right) // 2

        if nums[mid] == target:

            return mid

        if nums[left] <= nums[mid]:

            if nums[left] <= target < nums[mid]:

                return search(left, mid - 1)

            return search(mid + 1, right)

        if nums[mid] < target <= nums[right]:

            return search(mid + 1, right)

        return search(left, mid - 1)

    return search(0, len(nums) - 1)


# Helper Function:
# Find Rotation Pivot
def find_rotation_pivot(nums):

    if not nums:

        return -1

    left = 0

    right = len(nums) - 1

    while left < right:

        mid = (left + right) // 2

        if nums[mid] > nums[right]:

            left = mid + 1

        else:

            right = mid

    return left


# Helper Function:
# Standard Binary Search
def binary_search(nums, target, left, right):

    while left <= right:

        mid = (left + right) // 2

        if nums[mid] == target:

            return mid

        if nums[mid] < target:

            left = mid + 1

        else:

            right = mid - 1

    return -1


# Method 5: Pivot and Binary Search
def search_rotated_pivot(nums, target):

    if not nums:

        return -1

    pivot = find_rotation_pivot(nums)

    if nums[pivot] <= target <= nums[-1]:

        return binary_search(
            nums,
            target,
            pivot,
            len(nums) - 1
        )

    return binary_search(
        nums,
        target,
        0,
        pivot - 1
    )


# Method 6: Virtual Unrotated Binary Search
def search_rotated_virtual(nums, target):

    if not nums:

        return -1

    n = len(nums)

    pivot = find_rotation_pivot(nums)

    left = 0

    right = n - 1

    while left <= right:

        mid = (left + right) // 2

        actual_index = (mid + pivot) % n

        if nums[actual_index] == target:

            return actual_index

        if nums[actual_index] < target:

            left = mid + 1

        else:

            right = mid - 1

    return -1


# Additional Function:
# Search Rotated Array With Duplicates
def search_rotated_duplicates(nums, target):

    left = 0

    right = len(nums) - 1

    while left <= right:

        mid = (left + right) // 2

        if nums[mid] == target:

            return mid

        # Handle ambiguous duplicate values
        if nums[left] == nums[mid] == nums[right]:

            left += 1

            right -= 1

        elif nums[left] <= nums[mid]:

            if nums[left] <= target < nums[mid]:

                right = mid - 1

            else:

                left = mid + 1

        else:

            if nums[mid] < target <= nums[right]:

                left = mid + 1

            else:

                right = mid - 1

    return -1


# Additional Function:
# Find Minimum Element
def find_minimum(nums):

    if not nums:

        raise ValueError("Array cannot be empty")

    return nums[find_rotation_pivot(nums)]


# Additional Function:
# Find Maximum Element
def find_maximum(nums):

    if not nums:

        raise ValueError("Array cannot be empty")

    pivot = find_rotation_pivot(nums)

    return nums[(pivot - 1) % len(nums)]


# Additional Function:
# Count Right Rotations
def count_rotations(nums):

    if not nums:

        return 0

    return find_rotation_pivot(nums)


# Additional Function:
# Rotate Array to the Right
def rotate_array(nums, k):

    if not nums:

        return []

    k %= len(nums)

    return nums[-k:] + nums[:-k]


# Additional Function:
# Restore Original Sorted Array
def restore_sorted_array(nums):

    if not nums:

        return []

    pivot = find_rotation_pivot(nums)

    return nums[pivot:] + nums[:pivot]


# Additional Function:
# Validate Rotated Sorted Array
def is_rotated_sorted(nums):

    if len(nums) <= 1:

        return True

    if len(set(nums)) != len(nums):

        return False

    drops = 0

    for i in range(len(nums)):

        next_index = (i + 1) % len(nums)

        if nums[i] > nums[next_index]:

            drops += 1

    return drops == 1


# Additional Function:
# Display Search Details
def search_details(nums, target):

    index = search_rotated_binary(
        nums, target
    )

    return {
        "original_array": nums.copy(),
        "sorted_array": restore_sorted_array(nums),
        "target": target,
        "found": index != -1,
        "target_index": index,
        "rotation_pivot": find_rotation_pivot(nums),
        "rotation_count": count_rotations(nums),
        "minimum": find_minimum(nums) if nums else None,
        "maximum": find_maximum(nums) if nums else None
    }


# Additional Function:
# Record Modified Binary Search Steps
def search_algorithm_steps(nums, target):

    left = 0

    right = len(nums) - 1

    steps = []

    while left <= right:

        mid = (left + right) // 2

        step = {
            "left": left,
            "right": right,
            "mid": mid,
            "mid_value": nums[mid]
        }

        if nums[mid] == target:

            step["action"] = "Target Found"

            steps.append(step)

            break

        if nums[left] <= nums[mid]:

            step["sorted_half"] = "Left"

            if nums[left] <= target < nums[mid]:

                right = mid - 1

                step["action"] = "Search Left"

            else:

                left = mid + 1

                step["action"] = "Search Right"

        else:

            step["sorted_half"] = "Right"

            if nums[mid] < target <= nums[right]:

                left = mid + 1

                step["action"] = "Search Right"

            else:

                right = mid - 1

                step["action"] = "Search Left"

        steps.append(step)

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [4, 5, 6, 7, 0, 1, 2]

    target = 0

    print("Original Array:", numbers)

    print("Target:", target)

    print("Using Linear Search:",
          search_linear(numbers, target))

    print("Using Built-in Index:",
          search_builtin(numbers, target))

    print("Using Modified Binary Search:",
          search_rotated_binary(numbers, target))

    print("Using Recursive Binary Search:",
          search_rotated_recursive(numbers, target))

    print("Using Pivot Search:",
          search_rotated_pivot(numbers, target))

    print("Using Virtual Binary Search:",
          search_rotated_virtual(numbers, target))

    print("Rotation Pivot:",
          find_rotation_pivot(numbers))

    print("Minimum Element:",
          find_minimum(numbers))

    print("Maximum Element:",
          find_maximum(numbers))

    print("Rotation Count:",
          count_rotations(numbers))

    print("Restored Sorted Array:",
          restore_sorted_array(numbers))

    print("Valid Rotated Array:",
          is_rotated_sorted(numbers))

    print("Search With Duplicates:",
          search_rotated_duplicates(
              [2, 5, 6, 0, 0, 1, 2], 0
          ))

    print("Search Details:",
          search_details(numbers, target))

    print("\nAlgorithm Steps:")

    for step in search_algorithm_steps(
        numbers, target
    ):

        print(step)


    # Test Cases
    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([4, 5, 6, 7, 0, 1, 2], 4, 0),
        ([4, 5, 6, 7, 0, 1, 2], 2, 6),
        ([6, 7, 8, 1, 2, 3, 4, 5], 8, 2),
        ([1, 2, 3, 4, 5], 4, 3),
        ([1, 2, 3, 4, 5], 6, -1),
        ([3, 1], 1, 1),
        ([3, 1], 3, 0),
        ([1], 1, 0),
        ([1], 0, -1),
        ([], 5, -1),
        ([5, 1, 2, 3, 4], 5, 0),
        ([2, 3, 4, 5, 1], 1, 4),
        ([0, 2, 4, -5, -3, -1], -3, 4),
        ([0, 2, 4, -5, -3, -1], 10, -1)
    ]


    # Test All Six Search Methods
    methods = (
        search_linear,
        search_builtin,
        search_rotated_binary,
        search_rotated_recursive,
        search_rotated_pivot,
        search_rotated_virtual
    )

    for method in methods:

        for values, key, expected in test_cases:

            original = values.copy()

            assert method(values, key) == expected

            assert values == original


    # Rotation Pivot Tests
    assert find_rotation_pivot(numbers) == 4

    assert find_rotation_pivot([1, 2, 3]) == 0

    assert find_rotation_pivot([3, 1, 2]) == 1

    assert find_rotation_pivot([]) == -1


    # Minimum and Maximum Tests
    assert find_minimum(numbers) == 0

    assert find_maximum(numbers) == 7

    assert find_minimum([5]) == 5

    assert find_maximum([5]) == 5


    # Rotation Tests
    assert count_rotations(numbers) == 4

    assert count_rotations([1, 2, 3]) == 0

    assert rotate_array([1, 2, 3, 4, 5], 2) == [
        4, 5, 1, 2, 3
    ]

    assert rotate_array([1, 2, 3], 0) == [
        1, 2, 3
    ]

    assert rotate_array([], 5) == []


    # Restore Sorted Array Tests
    assert restore_sorted_array(numbers) == [
        0, 1, 2, 4, 5, 6, 7
    ]

    assert restore_sorted_array([]) == []


    # Validation Tests
    assert is_rotated_sorted(numbers) is True

    assert is_rotated_sorted([1, 2, 3]) is True

    assert is_rotated_sorted([3, 1, 4, 2]) is False

    assert is_rotated_sorted([1, 1, 2]) is False


    # Duplicate Array Tests
    duplicate_cases = [
        ([2, 5, 6, 0, 0, 1, 2], 0),
        ([1, 0, 1, 1, 1], 0),
        ([1, 1, 1, 1], 1),
        ([1, 1, 1, 1], 2),
        ([3, 3, 3, 1, 2, 3], 1),
        ([], 1)
    ]

    for values, key in duplicate_cases:

        result = search_rotated_duplicates(
            values, key
        )

        if key in values:

            assert 0 <= result < len(values)

            assert values[result] == key

        else:

            assert result == -1


    # Search Details Tests
    details = search_details(numbers, 0)

    assert details["found"] is True

    assert details["target_index"] == 4

    assert details["rotation_count"] == 4


    # Algorithm Steps Tests
    steps = search_algorithm_steps(numbers, 0)

    assert steps[-1]["action"] == "Target Found"

    assert steps[-1]["mid"] == 4


    # Empty Array Tests
    for function in (
        find_minimum,
        find_maximum
    ):

        try:

            function([])

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        size = rng.randint(1, 100)

        values = sorted(
            rng.sample(range(-1000, 1000), size)
        )

        rotation = rng.randint(0, size - 1)

        rotated = rotate_array(
            values, rotation
        )

        key = rng.choice(values)

        expected = rotated.index(key)

        for method in methods:

            assert method(rotated, key) == expected

            assert method(rotated, 1001) == -1

        assert find_minimum(rotated) == min(values)

        assert find_maximum(rotated) == max(values)

        assert count_rotations(rotated) == rotation

        assert restore_sorted_array(rotated) == values


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Initialize left and right pointers.
# Step 2: Calculate the middle index.
# Step 3: Check whether the target is found.
# Step 4: Identify which half is sorted.
# Step 5: Check whether the target belongs
#         to that sorted half.
# Step 6: Eliminate the unnecessary half.
# Step 7: Repeat until the target is found
#         or the search range becomes empty.


# Complexity Analysis:
# n = number of array elements

# Method 1 - Linear Search:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 2 - Built-in Index:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 3 - Modified Binary Search:
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

# Method 4 - Recursive Binary Search:
# Time Complexity: O(log n)
# Auxiliary Space: O(log n)

# Method 5 - Pivot and Binary Search:
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

# Method 6 - Virtual Binary Search:
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

# Searching with duplicates:
# Worst Time Complexity: O(n)
# Auxiliary Space: O(1)

# Finding rotation pivot:
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

# Recording algorithm steps:
# Time Complexity: O(log n)
# Space Complexity: O(log n)


# Assumptions:
# Main binary search methods require distinct
# integers in a rotated ascending sorted array.
# An unrotated sorted array is also supported.
# Duplicate values use the dedicated method.
# The duplicate method returns any valid index.
# Indexing starts from zero.
# Missing targets return -1.
# Empty arrays return -1 for search operations.
# Original arrays are not modified.
# Rotation counts represent right rotations
# modulo the array length.

# Recommended Interview Approach:
# Iterative Modified Binary Search
