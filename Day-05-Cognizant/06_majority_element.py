# Company: Cognizant (Interview Practice)
# Day 05 - Question 06
# Question: Find Majority Element
# Difficulty: Medium

# Problem Statement:
# Find the element that appears more than
# n // 2 times in an array.

from collections import Counter


# Method 1: Brute Force
def majority_element_brute_force(arr):
    n = len(arr)

    for element in arr:
        count = 0

        for current in arr:
            if element == current:
                count += 1

        if count > n // 2:
            return element

    return None


# Method 2: Using Dictionary
def majority_element_dictionary(arr):
    frequency = {}
    threshold = len(arr) // 2

    for element in arr:
        frequency[element] = (
            frequency.get(element, 0) + 1
        )

        if frequency[element] > threshold:
            return element

    return None


# Method 3: Using Counter
def majority_element_counter(arr):
    frequency = Counter(arr)

    for element, count in frequency.items():
        if count > len(arr) // 2:
            return element

    return None


# Method 4: Using Sorting
def majority_element_sorting(arr):
    if not arr:
        return None

    sorted_arr = sorted(arr)

    candidate = sorted_arr[len(arr) // 2]

    if arr.count(candidate) > len(arr) // 2:
        return candidate

    return None


# Method 5: Using Set and Count
def majority_element_set(arr):
    for element in set(arr):

        if arr.count(element) > len(arr) // 2:
            return element

    return None


# Method 6: Boyer-Moore Voting Algorithm
def majority_element_boyer_moore(arr):
    if not arr:
        return None

    candidate = None
    count = 0

    # Phase 1: Find a potential candidate
    for element in arr:

        if count == 0:
            candidate = element

        if element == candidate:
            count += 1
        else:
            count -= 1

    # Phase 2: Verify the candidate
    if arr.count(candidate) > len(arr) // 2:
        return candidate

    return None


# Additional Function:
# Find Majority Elements Appearing More Than n/3 Times
def majority_elements_one_third(arr):
    frequency = Counter(arr)

    return [
        element
        for element, count in frequency.items()
        if count > len(arr) // 3
    ]


# Additional Function:
# Find the Most Frequent Element
def most_frequent_element(arr):
    if not arr:
        return None

    return Counter(arr).most_common(1)[0]


# Additional Function:
# Check Whether a Majority Element Exists
def has_majority_element(arr):
    return majority_element_boyer_moore(arr) is not None


# Additional Function:
# Display Majority Element Details
def majority_element_details(arr):
    candidate = majority_element_boyer_moore(arr)

    frequency = (
        arr.count(candidate)
        if candidate is not None
        else 0
    )

    return {
        "array": arr,
        "array_length": len(arr),
        "majority_element": candidate,
        "frequency": frequency,
        "required_frequency": len(arr) // 2 + 1,
        "percentage": round(
            frequency / len(arr) * 100, 2
        ) if arr else 0.0
    }


# Sample Inputs and Outputs
arr = [2, 2, 1, 1, 1, 2, 2]

print("Original Array:", arr)

print("Using Brute Force:",
      majority_element_brute_force(arr))

print("Using Dictionary:",
      majority_element_dictionary(arr))

print("Using Counter:",
      majority_element_counter(arr))

print("Using Sorting:",
      majority_element_sorting(arr))

print("Using Set:",
      majority_element_set(arr))

print("Using Boyer-Moore Algorithm:",
      majority_element_boyer_moore(arr))

print("Majority Elements More Than n/3:",
      majority_elements_one_third(arr))

print("Most Frequent Element:",
      most_frequent_element(arr))

print("Has Majority Element:",
      has_majority_element(arr))

print("Majority Element Details:",
      majority_element_details(arr))

print("Array Without Majority:",
      majority_element_boyer_moore([1, 2, 3, 4]))


# Test Cases
for find_majority in (
    majority_element_brute_force,
    majority_element_dictionary,
    majority_element_counter,
    majority_element_sorting,
    majority_element_set,
    majority_element_boyer_moore
):
    assert find_majority([3, 2, 3]) == 3

    assert find_majority(
        [2, 2, 1, 1, 1, 2, 2]
    ) == 2

    assert find_majority([1]) == 1
    assert find_majority([5, 5, 5]) == 5
    assert find_majority([1, 1, 2]) == 1
    assert find_majority([0, 0, 1]) == 0

    assert find_majority(
        [-1, -1, -1, 2, 3]
    ) == -1

    assert find_majority(
        [100, 100, 200]
    ) == 100

    assert find_majority([]) is None
    assert find_majority([1, 2]) is None

    assert find_majority(
        [1, 2, 3, 4]
    ) is None

    assert find_majority(
        [1, 1, 2, 2]
    ) is None

    assert find_majority(
        [1, 2, 3, 3]
    ) is None

    # Verify that the original array is unchanged
    original = [3, 1, 3, 2, 3]
    copy = original[:]

    assert find_majority(original) == 3
    assert original == copy


# One-Third Majority Tests
assert majority_elements_one_third(
    [1, 1, 1, 2, 2, 2, 3]
) == [1, 2]

assert majority_elements_one_third(
    [1, 2, 3]
) == []

assert majority_elements_one_third([]) == []


# Most Frequent Element Tests
assert most_frequent_element(
    [1, 2, 2, 3]
) == (2, 2)

assert most_frequent_element([]) is None


# Majority Existence Tests
assert has_majority_element([1, 1, 2]) is True
assert has_majority_element([1, 2, 3]) is False
assert has_majority_element([]) is False


# Majority Details Test
assert majority_element_details([3, 3, 1]) == {
    "array": [3, 3, 1],
    "array_length": 3,
    "majority_element": 3,
    "frequency": 2,
    "required_frequency": 2,
    "percentage": 66.67
}

print("All test cases passed!")


# Boyer-Moore Algorithm Explanation:
# Step 1: Initialize candidate to None.
# Step 2: Initialize count to zero.
# Step 3: Traverse the array.
# Step 4: If count is zero, select a new candidate.
# Step 5: Increment count for matching elements.
# Step 6: Decrement count for different elements.
# Step 7: Verify the final candidate's frequency.
# Step 8: Return the candidate or None.


# Complexity Analysis:
# n = number of elements
# k = number of distinct elements

# Method 1 - Brute Force:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 2 - Dictionary:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 3 - Counter:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 4 - Sorting:
# Time Complexity: O(n log n)
# Auxiliary Space: O(n)

# Method 5 - Set and Count:
# Time Complexity: O(n*k)
# Auxiliary Space: O(k)

# Method 6 - Boyer-Moore:
# Time Complexity: O(n)
# Auxiliary Space: O(1)

# Assumptions:
# Input is a list of integers.
# Majority means strictly more than n // 2.
# Empty arrays return None.
# Negative integers and zero are supported.
# A majority element is not guaranteed to exist.
# The original array is not modified.

# Recommended Interview Approach:
# Boyer-Moore Voting Algorithm
