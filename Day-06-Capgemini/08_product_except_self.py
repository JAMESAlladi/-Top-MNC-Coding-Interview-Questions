
# Company: Capgemini (Interview Practice)
# Day 06 - Question 08
# Question: Product of Array Except Self
# Difficulty: Medium

from math import prod
from itertools import accumulate
from operator import mul
import random


# Method 1: Using Nested Loops
def product_except_self_brute_force(nums):

    result = []

    for i in range(len(nums)):

        product = 1

        for j in range(len(nums)):

            if i != j:
                product *= nums[j]

        result.append(product)

    return result


# Method 2: Using List Slicing
def product_except_self_slicing(nums):

    return [
        prod(nums[:i] + nums[i + 1:])
        for i in range(len(nums))
    ]


# Method 3: Using Division
# Comparison only: division is not allowed
# in the main interview challenge.
def product_except_self_division(nums):

    zero_count = nums.count(0)

    if zero_count > 1:

        return [0] * len(nums)

    total_product = 1

    for number in nums:

        if number != 0:

            total_product *= number

    if zero_count == 1:

        return [
            total_product if number == 0 else 0
            for number in nums
        ]

    return [
        total_product // number
        for number in nums
    ]


# Method 4: Using Prefix and Suffix Arrays
def product_except_self_prefix_suffix(nums):

    n = len(nums)

    prefix = [1] * n
    suffix = [1] * n

    for i in range(1, n):

        prefix[i] = (
            prefix[i - 1] * nums[i - 1]
        )

    for i in range(n - 2, -1, -1):

        suffix[i] = (
            suffix[i + 1] * nums[i + 1]
        )

    return [
        prefix[i] * suffix[i]
        for i in range(n)
    ]


# Method 5: Optimized Prefix and Suffix
# O(n) time and O(1) extra space
# excluding the returned output array.
def product_except_self_optimized(nums):

    n = len(nums)

    result = [1] * n

    prefix = 1

    for i in range(n):

        result[i] = prefix

        prefix *= nums[i]

    suffix = 1

    for i in range(n - 1, -1, -1):

        result[i] *= suffix

        suffix *= nums[i]

    return result


# Method 6: Using itertools.accumulate
def product_except_self_accumulate(nums):

    prefix = list(
        accumulate(nums, mul, initial=1)
    )

    suffix = list(
        accumulate(
            reversed(nums),
            mul,
            initial=1
        )
    )

    suffix.reverse()

    return [
        prefix[i] * suffix[i + 1]
        for i in range(len(nums))
    ]


# Additional Function:
# Calculate Prefix Products
def calculate_prefix_products(nums):

    result = []
    product = 1

    for number in nums:

        result.append(product)

        product *= number

    return result


# Additional Function:
# Calculate Suffix Products
def calculate_suffix_products(nums):

    result = [1] * len(nums)

    product = 1

    for i in range(len(nums) - 1, -1, -1):

        result[i] = product

        product *= nums[i]

    return result


# Additional Function:
# Find Product Except a Specific Index
def product_except_index(nums, index):

    if not 0 <= index < len(nums):

        raise IndexError("Invalid array index")

    product = 1

    for i, number in enumerate(nums):

        if i != index:

            product *= number

    return product


# Additional Function:
# Display Product Details
def product_details(nums):

    return {
        "original_array": nums[:],
        "prefix_products": (
            calculate_prefix_products(nums)
        ),
        "suffix_products": (
            calculate_suffix_products(nums)
        ),
        "result": (
            product_except_self_optimized(nums)
        ),
        "zero_count": nums.count(0),
        "total_product": prod(nums)
    }


# Additional Function:
# Record Algorithm Steps
def product_algorithm_steps(nums):

    n = len(nums)

    result = [1] * n

    steps = []

    prefix = 1

    for i in range(n):

        result[i] = prefix

        steps.append({
            "phase": "Prefix",
            "index": i,
            "multiplier": prefix,
            "result": result[:]
        })

        prefix *= nums[i]

    suffix = 1

    for i in range(n - 1, -1, -1):

        result[i] *= suffix

        steps.append({
            "phase": "Suffix",
            "index": i,
            "multiplier": suffix,
            "result": result[:]
        })

        suffix *= nums[i]

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    numbers = [1, 2, 3, 4]

    print("Original Array:", numbers)

    print("Using Nested Loops:",
          product_except_self_brute_force(numbers))

    print("Using List Slicing:",
          product_except_self_slicing(numbers))

    print("Using Division:",
          product_except_self_division(numbers))

    print("Using Prefix and Suffix:",
          product_except_self_prefix_suffix(numbers))

    print("Using Optimized Approach:",
          product_except_self_optimized(numbers))

    print("Using Accumulate:",
          product_except_self_accumulate(numbers))

    print("Prefix Products:",
          calculate_prefix_products(numbers))

    print("Suffix Products:",
          calculate_suffix_products(numbers))

    print("Product Except Index 2:",
          product_except_index(numbers, 2))

    print("Array With One Zero:",
          product_except_self_optimized(
              [-1, 1, 0, -3, 3]
          ))

    print("Array With Two Zeros:",
          product_except_self_optimized(
              [0, 2, 0, 4]
          ))

    print("Product Details:",
          product_details(numbers))

    print("\nAlgorithm Steps:")

    for step in product_algorithm_steps(numbers):

        print(step)


    # Test Cases
    test_cases = [
        (
            [1, 2, 3, 4],
            [24, 12, 8, 6]
        ),
        (
            [2, 3, 4, 5],
            [60, 40, 30, 24]
        ),
        (
            [-1, 1, 0, -3, 3],
            [0, 0, 9, 0, 0]
        ),
        (
            [0, 2, 0, 4],
            [0, 0, 0, 0]
        ),
        (
            [2, 2, 2],
            [4, 4, 4]
        ),
        (
            [-1, -2, -3],
            [6, 3, 2]
        ),
        (
            [-1, 2, -3, 4],
            [-24, 12, -8, 6]
        ),
        (
            [0, 2, 3],
            [6, 0, 0]
        ),
        (
            [1, 1, 1],
            [1, 1, 1]
        ),
        (
            [10, 20],
            [20, 10]
        ),
        (
            [0, 0],
            [0, 0]
        ),
        ([5], [1]),
        ([0], [1]),
        ([-5], [1]),
        ([], [])
    ]


    # Test All Six Methods
    methods = (
        product_except_self_brute_force,
        product_except_self_slicing,
        product_except_self_division,
        product_except_self_prefix_suffix,
        product_except_self_optimized,
        product_except_self_accumulate
    )

    for method in methods:

        for arr, expected in test_cases:

            original = arr[:]

            assert method(arr) == expected

            # Verify original array is unchanged
            assert arr == original


    # Prefix Product Tests
    assert calculate_prefix_products(
        [1, 2, 3, 4]
    ) == [1, 1, 2, 6]

    assert calculate_prefix_products([]) == []

    assert calculate_prefix_products(
        [5]
    ) == [1]


    # Suffix Product Tests
    assert calculate_suffix_products(
        [1, 2, 3, 4]
    ) == [24, 12, 4, 1]

    assert calculate_suffix_products([]) == []


    # Product Except Index Tests
    assert product_except_index(
        [1, 2, 3, 4], 0
    ) == 24

    assert product_except_index(
        [1, 2, 3, 4], 2
    ) == 8

    assert product_except_index(
        [5], 0
    ) == 1


    # Invalid Index Tests
    for invalid_index in (-1, 4):

        try:

            product_except_index(
                [1, 2, 3, 4],
                invalid_index
            )

        except IndexError:

            pass

        else:

            raise AssertionError(
                "Invalid index must raise IndexError"
            )


    # Product Details Tests
    details = product_details(
        [1, 2, 3, 4]
    )

    assert details["total_product"] == 24

    assert details["result"] == [
        24, 12, 8, 6
    ]

    assert details["zero_count"] == 0


    # Algorithm Steps Tests
    steps = product_algorithm_steps(
        [1, 2, 3, 4]
    )

    assert len(steps) == 8

    assert steps[-1]["result"] == [
        24, 12, 8, 6
    ]

    assert product_algorithm_steps([]) == []


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        arr = [
            rng.randint(-5, 5)
            for _ in range(rng.randint(0, 20))
        ]

        expected = (
            product_except_self_brute_force(arr)
        )

        for method in methods:

            assert method(arr) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Initialize the result array with ones.
# Step 2: Initialize prefix product as 1.
# Step 3: Traverse from left to right.
# Step 4: Store the product of previous elements.
# Step 5: Initialize suffix product as 1.
# Step 6: Traverse from right to left.
# Step 7: Multiply each result by its suffix.
# Step 8: Return the final result.


# Complexity Analysis:
# n = number of array elements
# Assumes unit-cost arithmetic operations.

# Method 1 - Nested Loops:
# Time Complexity: O(n^2)
# Extra Space: O(1), excluding output

# Method 2 - List Slicing:
# Time Complexity: O(n^2)
# Extra Space: O(n)

# Method 3 - Division:
# Time Complexity: O(n)
# Extra Space: O(1), excluding output

# Method 4 - Prefix and Suffix:
# Time Complexity: O(n)
# Extra Space: O(n)

# Method 5 - Optimized Approach:
# Time Complexity: O(n)
# Extra Space: O(1), excluding output

# Method 6 - Accumulate:
# Time Complexity: O(n)
# Extra Space: O(n)

# Algorithm Step Recording:
# Time Complexity: O(n^2)
# Space Complexity: O(n^2)
# Each step stores a copy of the result array.

# Python supports arbitrary-precision integers.
# Actual arithmetic costs increase for large products.


# Assumptions:
# Inputs are lists of integers.
# Negative numbers and duplicates are supported.
# Arrays containing zeros are supported.
# Empty arrays return empty arrays.
# Single-element arrays return [1].
# The product of an empty collection is 1.
# Original input arrays remain unchanged.
# The recommended approach does not use division.

# Recommended Interview Approach:
# Optimized Prefix and Suffix Products
