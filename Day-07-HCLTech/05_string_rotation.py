
# Company: HCLTech (Interview Practice)
# Day 07 - Question 05
# Question: Check String Rotation
# Difficulty: Easy

from collections import deque
import random


# Method 1: String Concatenation
# Recommended Interview Approach
def is_rotation_concat(s1, s2):

    if len(s1) != len(s2):
        return False

    return s2 in (s1 + s1)


# Method 2: Using Brute Force
def is_rotation_brute_force(s1, s2):

    if len(s1) != len(s2):
        return False

    if not s1:
        return True

    for i in range(len(s1)):

        rotated = s1[i:] + s1[:i]

        if rotated == s2:
            return True

    return False


# Method 3: Using While Loop
def is_rotation_loop(s1, s2):

    if len(s1) != len(s2):
        return False

    if not s1:
        return True

    current = s1
    count = 0

    while count < len(s1):

        if current == s2:
            return True

        current = current[1:] + current[0]

        count += 1

    return False


# Method 4: Using Deque
def is_rotation_deque(s1, s2):

    if len(s1) != len(s2):
        return False

    if not s1:
        return True

    queue = deque(s1)

    for _ in range(len(s1)):

        if "".join(queue) == s2:
            return True

        queue.rotate(-1)

    return False


# Method 5: Using Find Function
def is_rotation_find(s1, s2):

    if len(s1) != len(s2):
        return False

    return (s1 + s1).find(s2) != -1


# Method 6: Using Generator Expression
def is_rotation_generator(s1, s2):

    if len(s1) != len(s2):
        return False

    if not s1:
        return True

    return any(
        s1[i:] + s1[:i] == s2
        for i in range(len(s1))
    )


# Helper Function:
# Build KMP Prefix Table
def build_lps(pattern):

    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:

            length += 1
            lps[i] = length
            i += 1

        elif length > 0:

            length = lps[length - 1]

        else:

            lps[i] = 0
            i += 1

    return lps


# Method 7: KMP Pattern Matching
# Guaranteed Linear-Time Approach
def is_rotation_kmp(s1, s2):

    if len(s1) != len(s2):
        return False

    if not s1:
        return True

    text = s1 + s1

    lps = build_lps(s2)

    i = 0
    j = 0

    while i < len(text):

        if text[i] == s2[j]:

            i += 1
            j += 1

            if j == len(s2):
                return True

        elif j > 0:

            j = lps[j - 1]

        else:

            i += 1

    return False


# Additional Function:
# Left Rotate a String
def left_rotate(s, k):

    if not s:
        return ""

    k %= len(s)

    return s[k:] + s[:k]


# Additional Function:
# Right Rotate a String
def right_rotate(s, k):

    if not s:
        return ""

    k %= len(s)

    return s[-k:] + s[:-k]


# Additional Function:
# Generate All String Rotations
def generate_rotations(s):

    if not s:
        return [""]

    return [
        left_rotate(s, i)
        for i in range(len(s))
    ]


# Additional Function:
# Generate Unique Rotations
def unique_rotations(s):

    return list(
        dict.fromkeys(generate_rotations(s))
    )


# Additional Function:
# Find Minimum Left Rotation Count
def rotation_count(s1, s2):

    if len(s1) != len(s2):
        return -1

    return (s1 + s1).find(s2)


# Additional Function:
# Case-Insensitive Rotation Check
def is_rotation_ignore_case(s1, s2):

    return is_rotation_concat(
        s1.casefold(),
        s2.casefold()
    )


# Additional Function:
# Ignore Whitespace
def is_rotation_ignore_spaces(s1, s2):

    first = "".join(s1.split())
    second = "".join(s2.split())

    return is_rotation_concat(first, second)


# Additional Function:
# Check Rotation by Exactly K Positions
def is_k_rotation(s1, s2, k):

    return left_rotate(s1, k) == s2


# Additional Function:
# Find Lexicographically Smallest Rotation
def smallest_rotation(s):

    return min(generate_rotations(s))


# Additional Function:
# Display Rotation Details
def rotation_details(s1, s2):

    count = rotation_count(s1, s2)

    return {
        "original_string": s1,
        "target_string": s2,
        "string_length": len(s1),
        "doubled_string": s1 + s1,
        "is_rotation": count != -1,
        "left_rotation_count": count
    }


# Additional Function:
# Record Rotation Algorithm Steps
def rotation_steps(s1, s2):

    if len(s1) != len(s2):
        return []

    steps = []

    for i in range(max(1, len(s1))):

        rotated = left_rotate(s1, i)

        steps.append({
            "rotation_count": i,
            "rotated_string": rotated,
            "is_match": rotated == s2
        })

        if rotated == s2:
            break

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    s1 = "ABCD"
    s2 = "CDAB"

    print("Original String:", s1)
    print("Target String:", s2)

    print("Using Concatenation:",
          is_rotation_concat(s1, s2))

    print("Using Brute Force:",
          is_rotation_brute_force(s1, s2))

    print("Using While Loop:",
          is_rotation_loop(s1, s2))

    print("Using Deque:",
          is_rotation_deque(s1, s2))

    print("Using Find Function:",
          is_rotation_find(s1, s2))

    print("Using Generator:",
          is_rotation_generator(s1, s2))

    print("Using KMP:",
          is_rotation_kmp(s1, s2))

    print("Doubled String:", s1 + s1)

    print("Left Rotation by 2:",
          left_rotate(s1, 2))

    print("Right Rotation by 1:",
          right_rotate(s1, 1))

    print("All Rotations:",
          generate_rotations(s1))

    print("Unique Rotations:",
          unique_rotations("ABAB"))

    print("Minimum Left Rotation Count:",
          rotation_count(s1, s2))

    print("Case-Insensitive Rotation:",
          is_rotation_ignore_case(
              "Python", "THONPY"
          ))

    print("Smallest Rotation:",
          smallest_rotation("BCDA"))

    print("Rotation Details:",
          rotation_details(s1, s2))

    print("\nAlgorithm Steps:")

    for step in rotation_steps(s1, s2):

        print(step)


    # Test Cases
    test_cases = [
        ("ABCD", "CDAB", True),
        ("ABCD", "DABC", True),
        ("ABCD", "BCDA", True),
        ("ABCD", "ABCD", True),
        ("ABCD", "ACBD", False),
        ("hello", "lohel", True),
        ("python", "thonpy", True),
        ("abc", "abcd", False),
        ("abc", "acb", False),
        ("aaaa", "aaaa", True),
        ("abab", "baba", True),
        ("abc", "ABC", False),
        ("", "", True),
        ("", "a", False),
        ("a", "", False),
        ("a", "a", True),
        ("a", "b", False),
        ("12345", "45123", True),
        ("a b", " ba", True),
        ("a😊b", "😊ba", True)
    ]


    # Test All Seven Methods
    methods = (
        is_rotation_concat,
        is_rotation_brute_force,
        is_rotation_loop,
        is_rotation_deque,
        is_rotation_find,
        is_rotation_generator,
        is_rotation_kmp
    )

    for method in methods:

        for first, second, expected in test_cases:

            assert method(first, second) == expected


    # Left Rotation Tests
    assert left_rotate("ABCD", 1) == "BCDA"

    assert left_rotate("ABCD", 2) == "CDAB"

    assert left_rotate("ABCD", 4) == "ABCD"

    assert left_rotate("ABCD", 5) == "BCDA"

    assert left_rotate("ABCD", -1) == "DABC"

    assert left_rotate("", 3) == ""


    # Right Rotation Tests
    assert right_rotate("ABCD", 1) == "DABC"

    assert right_rotate("ABCD", 2) == "CDAB"

    assert right_rotate("ABCD", 0) == "ABCD"

    assert right_rotate("ABCD", 5) == "DABC"

    assert right_rotate("", 2) == ""


    # Generate Rotation Tests
    assert generate_rotations("ABCD") == [
        "ABCD", "BCDA", "CDAB", "DABC"
    ]

    assert generate_rotations("") == [""]


    # Unique Rotation Tests
    assert unique_rotations("ABAB") == [
        "ABAB", "BABA"
    ]

    assert unique_rotations("AAAA") == [
        "AAAA"
    ]


    # Rotation Count Tests
    assert rotation_count("ABCD", "CDAB") == 2

    assert rotation_count("ABCD", "DABC") == 3

    assert rotation_count("ABCD", "ABCD") == 0

    assert rotation_count("ABCD", "ACBD") == -1

    assert rotation_count("", "") == 0


    # Case-Insensitive Tests
    assert is_rotation_ignore_case(
        "Python", "THONPY"
    ) is True


    # Whitespace Tests
    assert is_rotation_ignore_spaces(
        "hello world", "world hello"
    ) is True


    # Exact Rotation Tests
    assert is_k_rotation(
        "ABCD", "CDAB", 2
    ) is True

    assert is_k_rotation(
        "ABCD", "CDAB", 1
    ) is False


    # Smallest Rotation Tests
    assert smallest_rotation("BCDA") == "ABCD"

    assert smallest_rotation("BABA") == "ABAB"

    assert smallest_rotation("") == ""


    # KMP Prefix Table Tests
    assert build_lps("ABABAC") == [
        0, 0, 1, 2, 3, 0
    ]


    # Details Tests
    details = rotation_details("ABCD", "CDAB")

    assert details["is_rotation"] is True

    assert details["left_rotation_count"] == 2


    # Algorithm Steps Tests
    steps = rotation_steps("ABCD", "CDAB")

    assert len(steps) == 3

    assert steps[-1]["is_match"] is True


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        length = rng.randint(0, 30)

        first = "".join(
            rng.choice("abcd")
            for _ in range(length)
        )

        k = rng.randint(0, 50)

        rotated = left_rotate(first, k)

        candidate = "".join(
            rng.choice("abcd")
            for _ in range(length)
        )

        expected = is_rotation_brute_force(
            first, candidate
        )

        for method in methods:

            assert method(first, rotated) is True

            assert method(
                first, candidate
            ) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Compare the lengths of both strings.
# Step 2: Return False if lengths differ.
# Step 3: Concatenate the original string
#         with itself.
# Step 4: Search for the target string
#         inside the doubled string.
# Step 5: Return True if a match exists.


# Complexity Analysis:
# n = length of the original string

# Method 1 - Concatenation:
# Time: O(n) concatenation plus substring search
# Auxiliary Space: O(n)

# Method 2 - Brute Force:
# Worst Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 3 - While Loop:
# Worst Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 4 - Deque:
# Worst Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 5 - Find Function:
# Time: O(n) concatenation plus substring search
# Auxiliary Space: O(n)

# Method 6 - Generator:
# Worst Time Complexity: O(n^2)
# Auxiliary Space: O(n)

# Method 7 - KMP:
# Worst Time Complexity: O(n)
# Auxiliary Space: O(n)

# Built-in substring search performance depends
# on the Python implementation.

# Generating all rotations requires O(n^2)
# time and output storage.


# Assumptions:
# Inputs are strings.
# String comparisons are case-sensitive.
# Both empty strings are valid rotations.
# Whitespace and Unicode characters are supported.
# Negative rotation counts reverse direction.
# Original strings are not modified.

# Recommended Interview Approach:
# String Concatenation
# Use KMP when guaranteed linear time is required.
