# Company: Cognizant (Interview Practice)
# Day 05 - Question 10
# Question: Group Anagrams
# Difficulty: Medium

# Problem Statement:
# Group strings that contain the same characters
# with the same frequencies.

from collections import defaultdict, Counter


# Method 1: Using Dictionary and Sorting
def group_anagrams_dictionary(words):

    groups = {}

    for word in words:

        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())


# Method 2: Using Defaultdict
def group_anagrams_defaultdict(words):

    groups = defaultdict(list)

    for word in words:

        key = "".join(sorted(word))

        groups[key].append(word)

    return list(groups.values())


# Method 3: Using Character Frequency
# Supports lowercase English letters only.
def group_anagrams_frequency(words):

    groups = defaultdict(list)

    for word in words:

        frequency = [0] * 26

        for char in word:

            if not "a" <= char <= "z":
                raise ValueError(
                    "Only lowercase English letters are supported"
                )

            index = ord(char) - ord("a")

            frequency[index] += 1

        key = tuple(frequency)

        groups[key].append(word)

    return list(groups.values())


# Method 4: Using Counter and Frozenset
# Supports arbitrary Unicode characters.
def group_anagrams_counter(words):

    groups = defaultdict(list)

    for word in words:

        key = frozenset(
            Counter(word).items()
        )

        groups[key].append(word)

    return list(groups.values())


# Method 5: Brute Force
def group_anagrams_brute_force(words):

    groups = []
    visited = [False] * len(words)

    for i in range(len(words)):

        if visited[i]:
            continue

        group = [words[i]]
        visited[i] = True

        frequency = Counter(words[i])

        for j in range(i + 1, len(words)):

            if not visited[j]:

                if Counter(words[j]) == frequency:

                    group.append(words[j])
                    visited[j] = True

        groups.append(group)

    return groups


# Method 6: Using Dictionary Setdefault
def group_anagrams_setdefault(words):

    groups = {}

    for word in words:

        key = "".join(sorted(word))

        groups.setdefault(key, []).append(word)

    return list(groups.values())


# Additional Function:
# Check Whether Two Words Are Anagrams
def are_anagrams(word1, word2):

    return Counter(word1) == Counter(word2)


# Additional Function:
# Group Anagrams Without Case Sensitivity
def group_anagrams_ignore_case(words):

    groups = defaultdict(list)

    for word in words:

        key = "".join(sorted(word.casefold()))

        groups[key].append(word)

    return list(groups.values())


# Additional Function:
# Group Anagrams While Ignoring Whitespace
def group_anagrams_ignore_spaces(words):

    groups = defaultdict(list)

    for word in words:

        cleaned = "".join(
            char for char in word
            if not char.isspace()
        )

        key = "".join(sorted(cleaned))

        groups[key].append(word)

    return list(groups.values())


# Additional Function:
# Find the Largest Anagram Group
def largest_anagram_group(words):

    groups = group_anagrams_defaultdict(words)

    return max(
        groups,
        key=len,
        default=[]
    )


# Additional Function:
# Count Anagram Groups
def count_anagram_groups(words):

    return len(
        group_anagrams_defaultdict(words)
    )


# Additional Function:
# Find Groups Containing Multiple Words
def find_multiple_anagram_groups(words):

    return [
        group
        for group in group_anagrams_defaultdict(words)
        if len(group) > 1
    ]


# Additional Function:
# Display Anagram Group Details
def anagram_details(words):

    groups = group_anagrams_defaultdict(words)

    return {
        "original_words": words,
        "total_words": len(words),
        "total_groups": len(groups),
        "anagram_groups": groups,
        "largest_group": max(
            groups,
            key=len,
            default=[]
        ),
        "multiple_word_groups": sum(
            len(group) > 1
            for group in groups
        )
    }


# Additional Function:
# Record Algorithm Steps
def group_anagrams_steps(words):

    groups = {}
    steps = []

    for word in words:

        key = "".join(sorted(word))

        groups.setdefault(key, []).append(word)

        steps.append({
            "word": word,
            "sorted_key": key,
            "current_groups": {
                k: v[:]
                for k, v in groups.items()
            }
        })

    return steps


# Sample Inputs and Outputs
words = ["eat", "tea", "tan", "ate", "nat", "bat"]

print("Original Words:", words)

print("Using Dictionary:",
      group_anagrams_dictionary(words))

print("Using Defaultdict:",
      group_anagrams_defaultdict(words))

print("Using Character Frequency:",
      group_anagrams_frequency(words))

print("Using Counter:",
      group_anagrams_counter(words))

print("Using Brute Force:",
      group_anagrams_brute_force(words))

print("Using Setdefault:",
      group_anagrams_setdefault(words))

print("Are Listen and Silent Anagrams:",
      are_anagrams("listen", "silent"))

print("Ignoring Case:",
      group_anagrams_ignore_case(
          ["Eat", "TEA", "ate"]
      ))

print("Ignoring Spaces:",
      group_anagrams_ignore_spaces(
          ["dirty room", "dormitory"]
      ))

print("Largest Anagram Group:",
      largest_anagram_group(words))

print("Total Anagram Groups:",
      count_anagram_groups(words))

print("Multiple Word Groups:",
      find_multiple_anagram_groups(words))

print("Anagram Details:",
      anagram_details(words))


# Display Algorithm Steps
print("\nAlgorithm Steps:")

for step in group_anagrams_steps(words):
    print(step)


# Test Cases
for group_anagrams in (
    group_anagrams_dictionary,
    group_anagrams_defaultdict,
    group_anagrams_frequency,
    group_anagrams_counter,
    group_anagrams_brute_force,
    group_anagrams_setdefault
):

    assert group_anagrams(
        ["eat", "tea", "tan", "ate", "nat", "bat"]
    ) == [
        ["eat", "tea", "ate"],
        ["tan", "nat"],
        ["bat"]
    ]

    assert group_anagrams(
        ["listen", "silent", "enlist", "hello"]
    ) == [
        ["listen", "silent", "enlist"],
        ["hello"]
    ]

    assert group_anagrams(
        ["abc", "bca", "cab"]
    ) == [
        ["abc", "bca", "cab"]
    ]

    assert group_anagrams(
        ["a", "b", "c"]
    ) == [
        ["a"], ["b"], ["c"]
    ]

    assert group_anagrams(
        ["ab", "ba", "abc", "cab"]
    ) == [
        ["ab", "ba"],
        ["abc", "cab"]
    ]

    assert group_anagrams(
        ["aaa", "aa", "aaa"]
    ) == [
        ["aaa", "aaa"],
        ["aa"]
    ]

    assert group_anagrams([""]) == [[""]]

    assert group_anagrams(
        ["", "", "a"]
    ) == [
        ["", ""],
        ["a"]
    ]

    assert group_anagrams(["a"]) == [["a"]]

    assert group_anagrams([]) == []

    # Verify original array remains unchanged
    original = ["eat", "tea", "bat"]
    original_copy = original[:]

    assert group_anagrams(original) == [
        ["eat", "tea"],
        ["bat"]
    ]

    assert original == original_copy


# Unicode and Case-Sensitive Tests
for group_anagrams in (
    group_anagrams_dictionary,
    group_anagrams_defaultdict,
    group_anagrams_counter,
    group_anagrams_brute_force,
    group_anagrams_setdefault
):

    assert group_anagrams(
        ["éa", "aé"]
    ) == [["éa", "aé"]]

    assert group_anagrams(
        ["Eat", "eat"]
    ) == [["Eat"], ["eat"]]

    assert group_anagrams(
        ["123", "321", "456"]
    ) == [
        ["123", "321"],
        ["456"]
    ]


# Character Frequency Validation Test
try:
    group_anagrams_frequency(["ABC"])
except ValueError:
    pass
else:
    raise AssertionError(
        "Unsupported characters should raise ValueError"
    )


# Anagram Verification Tests
assert are_anagrams("listen", "silent") is True
assert are_anagrams("hello", "world") is False
assert are_anagrams("aab", "abb") is False
assert are_anagrams("", "") is True


# Case Insensitive Tests
assert group_anagrams_ignore_case(
    ["Eat", "TEA", "ate"]
) == [["Eat", "TEA", "ate"]]


# Whitespace Tests
assert group_anagrams_ignore_spaces(
    ["dirty room", "dormitory"]
) == [["dirty room", "dormitory"]]


# Largest Group Tests
assert largest_anagram_group(
    ["eat", "tea", "ate", "bat"]
) == ["eat", "tea", "ate"]

assert largest_anagram_group([]) == []


# Group Count Tests
assert count_anagram_groups(
    ["eat", "tea", "bat"]
) == 2

assert count_anagram_groups([]) == 0


# Multiple Group Tests
assert find_multiple_anagram_groups(
    ["eat", "tea", "bat"]
) == [["eat", "tea"]]


# Anagram Details Test
assert anagram_details(["eat", "tea", "bat"]) == {
    "original_words": ["eat", "tea", "bat"],
    "total_words": 3,
    "total_groups": 2,
    "anagram_groups": [
        ["eat", "tea"],
        ["bat"]
    ],
    "largest_group": ["eat", "tea"],
    "multiple_word_groups": 1
}


# Algorithm Steps Tests
steps = group_anagrams_steps(
    ["eat", "tea", "bat"]
)

assert len(steps) == 3
assert steps[0]["sorted_key"] == "aet"

assert steps[-1]["current_groups"] == {
    "aet": ["eat", "tea"],
    "abt": ["bat"]
}

print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Accept an array of strings.
# Step 2: Create an empty hash map.
# Step 3: Sort the characters in each word.
# Step 4: Use the sorted word as a key.
# Step 5: Append the original word to its group.
# Step 6: Repeat for every word.
# Step 7: Return all groups.


# Complexity Analysis:
# n = number of words
# k = maximum length of a word
# g = number of anagram groups

# Method 1 - Dictionary and Sorting:
# Average Time: O(n * k * log(k + 1))
# Space: O(n + g*k)

# Method 2 - Defaultdict:
# Average Time: O(n * k * log(k + 1))
# Space: O(n + g*k)

# Method 3 - Character Frequency:
# Average Time: O(n * (k + 26))
# Space: O(n + g*26)

# Method 4 - Counter and Frozenset:
# Average Time: O(n * (k + 1))
# Space: O(n + g*k)

# Method 5 - Brute Force:
# Average Worst-Case Time: O(n^2 * (k + 1))
# Space: O(n + k)

# Method 6 - Setdefault:
# Average Time: O(n * k * log(k + 1))
# Space: O(n + g*k)

# Space estimates include the output groups.
# Sorting methods also require O(k)
# temporary space for each sorted word.
# For empty words, per-word processing
# still requires constant time.

# Algorithm Step Recording:
# May require O(n^2) stored word references
# because each step records a group snapshot.

# Assumptions:
# Input is a list of strings.
# Default comparison is case-sensitive.
# Duplicate words are preserved.
# Empty strings are supported.
# Group order follows first appearance.
# Word order inside groups is preserved.
# The original input is not modified.
# Character frequency method supports
# lowercase English letters only.

# Recommended Interview Approach:
# Defaultdict with Sorting
# Character Frequency for lowercase a-z
