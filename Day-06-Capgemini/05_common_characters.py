# Company: Capgemini (Interview Practice)
# Day 06 - Question 05
# Question: Find Common Characters
# Difficulty: Easy

from collections import Counter


# Method 1: Using Set Intersection
def common_characters_set(s, t):

    return sorted(set(s) & set(t))


# Method 2: Using Intersection Function
def common_characters_intersection(s, t):

    return sorted(
        set(s).intersection(t)
    )


# Method 3: Using Nested Loops
def common_characters_brute_force(s, t):

    result = set()

    for char_s in s:

        for char_t in t:

            if char_s == char_t:
                result.add(char_s)
                break

    return sorted(result)


# Method 4: Using Dictionary
def common_characters_dictionary(s, t):

    frequency = {}

    for char in s:

        frequency[char] = (
            frequency.get(char, 0) + 1
        )

    result = set()

    for char in t:

        if char in frequency:
            result.add(char)

    return sorted(result)


# Method 5: Using Counter
def common_characters_counter(s, t):

    first = Counter(s)
    second = Counter(t)

    common = first & second

    return sorted(common.keys())


# Method 6: Using Set Comprehension
def common_characters_comprehension(s, t):

    second = set(t)

    return sorted({
        char for char in s
        if char in second
    })


# Method 7: Using Sorting and Two Pointers
def common_characters_two_pointers(s, t):

    first = sorted(s)
    second = sorted(t)

    i = 0
    j = 0
    result = []

    while i < len(first) and j < len(second):

        if first[i] == second[j]:

            if not result or result[-1] != first[i]:
                result.append(first[i])

            i += 1
            j += 1

        elif first[i] < second[j]:

            i += 1

        else:

            j += 1

    return result


# Additional Function:
# Find Common Characters Including Duplicates
def common_with_duplicates(s, t):

    common = Counter(s) & Counter(t)

    return sorted(common.elements())


# Additional Function:
# Find Common Characters Across Multiple Strings
def common_multiple_strings(words):

    if not words:
        return []

    common = set(words[0])

    for word in words[1:]:

        common.intersection_update(word)

        if not common:
            break

    return sorted(common)


# Additional Function:
# Find Common Character Frequencies
def common_character_frequency(s, t):

    common = Counter(s) & Counter(t)

    return dict(sorted(common.items()))


# Additional Function:
# Case-Insensitive Common Characters
def common_ignore_case(s, t):

    return common_characters_set(
        s.casefold(),
        t.casefold()
    )


# Additional Function:
# Ignore Whitespace
def common_ignore_whitespace(s, t):

    first = {
        char for char in s
        if not char.isspace()
    }

    second = {
        char for char in t
        if not char.isspace()
    }

    return sorted(first & second)


# Additional Function:
# Count Common Unique Characters
def count_common_characters(s, t):

    return len(set(s) & set(t))


# Additional Function:
# Find Uncommon Characters
def uncommon_characters(s, t):

    return sorted(set(s) ^ set(t))


# Additional Function:
# Find All Unique Characters
def all_unique_characters(s, t):

    return sorted(set(s) | set(t))


# Additional Function:
# Check Whether Common Characters Exist
def has_common_characters(s, t):

    return not set(s).isdisjoint(t)


# Additional Function:
# Display Common Character Details
def common_character_details(s, t):

    common = common_characters_set(s, t)

    return {
        "first_string": s,
        "second_string": t,
        "common_characters": common,
        "common_count": len(common),
        "common_frequency": (
            common_character_frequency(s, t)
        ),
        "uncommon_characters": (
            uncommon_characters(s, t)
        )
    }


# Additional Function:
# Record Algorithm Steps
def common_character_steps(s, t):

    second = set(t)
    found = set()
    steps = []

    for char in s:

        if char in second:
            found.add(char)

        steps.append({
            "character": char,
            "is_common": char in second,
            "common_so_far": sorted(found)
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    s = "hello"
    t = "world"

    print("First String:", s)
    print("Second String:", t)

    print("Using Set:",
          common_characters_set(s, t))

    print("Using Intersection:",
          common_characters_intersection(s, t))

    print("Using Nested Loops:",
          common_characters_brute_force(s, t))

    print("Using Dictionary:",
          common_characters_dictionary(s, t))

    print("Using Counter:",
          common_characters_counter(s, t))

    print("Using Set Comprehension:",
          common_characters_comprehension(s, t))

    print("Using Two Pointers:",
          common_characters_two_pointers(s, t))

    print("Common Character Count:",
          count_common_characters(s, t))

    print("Common Character Frequency:",
          common_character_frequency(s, t))

    print("Common Characters With Duplicates:",
          common_with_duplicates("banana", "ananas"))

    print("Common Across Multiple Strings:",
          common_multiple_strings([
              "bella", "label", "roller"
          ]))

    print("Ignoring Case:",
          common_ignore_case("Python", "PYTHON"))

    print("Uncommon Characters:",
          uncommon_characters(s, t))

    print("All Unique Characters:",
          all_unique_characters(s, t))

    print("Has Common Characters:",
          has_common_characters(s, t))

    print("Character Details:",
          common_character_details(s, t))

    print("\nAlgorithm Steps:")

    for step in common_character_steps(s, t):
        print(step)


    # Test Cases
    for find_common in (
        common_characters_set,
        common_characters_intersection,
        common_characters_brute_force,
        common_characters_dictionary,
        common_characters_counter,
        common_characters_comprehension,
        common_characters_two_pointers
    ):

        assert find_common(
            "hello", "world"
        ) == ["l", "o"]

        assert find_common(
            "python", "java programming"
        ) == ["n", "o", "p"]

        assert find_common(
            "apple", "pineapple"
        ) == ["a", "e", "l", "p"]

        assert find_common(
            "banana", "mango"
        ) == ["a", "n"]

        assert find_common(
            "abc", "xyz"
        ) == []

        assert find_common(
            "abc", "abc"
        ) == ["a", "b", "c"]

        assert find_common(
            "aaa", "aaa"
        ) == ["a"]

        assert find_common("", "") == []
        assert find_common("abc", "") == []
        assert find_common("", "abc") == []

        assert find_common(
            "ABC", "abc"
        ) == []

        assert find_common(
            "123", "234"
        ) == ["2", "3"]

        assert find_common(
            "a!b", "c!d"
        ) == ["!"]

        assert find_common(
            "café", "été"
        ) == ["é"]

        assert find_common(
            "a b", "c d"
        ) == [" "]


    # Duplicate Character Tests
    assert common_with_duplicates(
        "banana", "ananas"
    ) == ["a", "a", "a", "n", "n"]

    assert common_with_duplicates(
        "aabb", "abbb"
    ) == ["a", "b", "b"]

    assert common_with_duplicates("", "abc") == []


    # Multiple String Tests
    assert common_multiple_strings([
        "bella", "label", "roller"
    ]) == ["e", "l"]

    assert common_multiple_strings([
        "abc", "bcd", "cde"
    ]) == ["c"]

    assert common_multiple_strings([]) == []

    assert common_multiple_strings([
        "abc", ""
    ]) == []


    # Frequency Tests
    assert common_character_frequency(
        "banana", "ananas"
    ) == {
        "a": 3,
        "n": 2
    }


    # Case-Insensitive Tests
    assert common_ignore_case(
        "ABC", "abc"
    ) == ["a", "b", "c"]


    # Whitespace Tests
    assert common_ignore_whitespace(
        "a b", "a c"
    ) == ["a"]


    # Count Tests
    assert count_common_characters(
        "hello", "world"
    ) == 2

    assert count_common_characters(
        "abc", "xyz"
    ) == 0


    # Uncommon Character Tests
    assert uncommon_characters(
        "abc", "bcd"
    ) == ["a", "d"]


    # Union Tests
    assert all_unique_characters(
        "abc", "bcd"
    ) == ["a", "b", "c", "d"]


    # Boolean Tests
    assert has_common_characters(
        "hello", "world"
    ) is True

    assert has_common_characters(
        "abc", "xyz"
    ) is False


    # Algorithm Steps Tests
    steps = common_character_steps(
        "hello", "world"
    )

    assert len(steps) == 5

    assert steps[-1]["common_so_far"] == [
        "l", "o"
    ]

    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Accept two strings.
# Step 2: Convert strings into sets.
# Step 3: Find their intersection.
# Step 4: Remove duplicate characters.
# Step 5: Sort the common characters.
# Step 6: Return the resulting list.


# Complexity Analysis:
# n = length of first string
# m = length of second string
# k = number of unique common characters
# u = total distinct characters across inputs

# Method 1 - Set Intersection:
# Average Time: O(n + m + k log k)
# Auxiliary Space: O(u)

# Method 2 - Intersection Function:
# Average Time: O(n + m + k log k)
# Auxiliary Space: O(u)

# Method 3 - Nested Loops:
# Time: O(n * m + n + k log k)
# Auxiliary Space: O(k)

# Method 4 - Dictionary:
# Average Time: O(n + m + k log k)
# Auxiliary Space: O(u)

# Method 5 - Counter:
# Average Time: O(n + m + k log k)
# Auxiliary Space: O(u)

# Method 6 - Set Comprehension:
# Average Time: O(n + m + k log k)
# Auxiliary Space: O(u)

# Method 7 - Two Pointers:
# Time: O(n log n + m log m + n + m)
# Auxiliary Space: O(n + m)

# Assumptions:
# Inputs are strings.
# Default comparison is case-sensitive.
# Whitespace and punctuation are included.
# Unicode characters are supported.
# Main methods return unique characters.
# Results are sorted in Python's Unicode order.

# Recommended Interview Approach:
# Set Intersection
