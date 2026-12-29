# Company: Capgemini (Interview Practice)
# Day 06 - Question 04
# Question: Check Isomorphic Strings
# Difficulty: Easy

# Problem Statement:
# Determine whether two strings have
# a consistent one-to-one character mapping.


# Method 1: Using Two Dictionaries
def is_isomorphic_dictionary(s, t):

    if len(s) != len(t):
        return False

    map_s = {}
    map_t = {}

    for char_s, char_t in zip(s, t):

        if char_s in map_s:
            if map_s[char_s] != char_t:
                return False

        if char_t in map_t:
            if map_t[char_t] != char_s:
                return False

        map_s[char_s] = char_t
        map_t[char_t] = char_s

    return True


# Method 2: Using Dictionary and Set
def is_isomorphic_set(s, t):

    if len(s) != len(t):
        return False

    mapping = {}
    used_characters = set()

    for char_s, char_t in zip(s, t):

        if char_s in mapping:

            if mapping[char_s] != char_t:
                return False

        else:

            if char_t in used_characters:
                return False

            mapping[char_s] = char_t
            used_characters.add(char_t)

    return True


# Method 3: Using Character Pair Sets
def is_isomorphic_pairs(s, t):

    if len(s) != len(t):
        return False

    return (
        len(set(zip(s, t)))
        == len(set(s))
        == len(set(t))
    )


# Method 4: Using Character Patterns
def generate_pattern(text):

    mapping = {}
    pattern = []

    for char in text:

        if char not in mapping:
            mapping[char] = len(mapping)

        pattern.append(mapping[char])

    return pattern


def is_isomorphic_pattern(s, t):

    if len(s) != len(t):
        return False

    return generate_pattern(s) == generate_pattern(t)


# Method 5: Using First Occurrence Index
def is_isomorphic_index(s, t):

    if len(s) != len(t):
        return False

    for i in range(len(s)):

        if s.index(s[i]) != t.index(t[i]):
            return False

    return True


# Method 6: Using Last Seen Positions
def is_isomorphic_last_seen(s, t):

    if len(s) != len(t):
        return False

    last_s = {}
    last_t = {}

    for i, (char_s, char_t) in enumerate(zip(s, t)):

        if last_s.get(char_s, -1) != last_t.get(char_t, -1):
            return False

        last_s[char_s] = i
        last_t[char_t] = i

    return True


# Additional Function:
# Get Character Mapping
def get_character_mapping(s, t):

    if not is_isomorphic_dictionary(s, t):
        return None

    return dict(zip(s, t))


# Additional Function:
# Case-Insensitive Isomorphic Strings
def is_isomorphic_ignore_case(s, t):

    return is_isomorphic_dictionary(
        s.casefold(),
        t.casefold()
    )


# Additional Function:
# Group Isomorphic Strings
def group_isomorphic_strings(words):

    groups = {}

    for word in words:

        key = tuple(generate_pattern(word))

        groups.setdefault(key, []).append(word)

    return list(groups.values())


# Additional Function:
# Display Isomorphic String Details
def isomorphic_details(s, t):

    result = is_isomorphic_dictionary(s, t)

    return {
        "first_string": s,
        "second_string": t,
        "first_pattern": generate_pattern(s),
        "second_pattern": generate_pattern(t),
        "is_isomorphic": result,
        "character_mapping": (
            dict(zip(s, t)) if result else None
        )
    }


# Additional Function:
# Record Character Mapping Steps
def isomorphic_steps(s, t):

    if len(s) != len(t):
        return [{
            "valid": False,
            "reason": "String lengths are different"
        }]

    forward = {}
    reverse = {}
    steps = []

    for i, (a, b) in enumerate(zip(s, t)):

        valid = (
            (a not in forward or forward[a] == b)
            and
            (b not in reverse or reverse[b] == a)
        )

        if valid:
            forward[a] = b
            reverse[b] = a

        steps.append({
            "index": i,
            "first_character": a,
            "second_character": b,
            "mapping": forward.copy(),
            "valid": valid
        })

        if not valid:
            break

    return steps


# Sample Inputs and Outputs
s = "paper"
t = "title"

print("First String:", s)
print("Second String:", t)

print("Using Two Dictionaries:",
      is_isomorphic_dictionary(s, t))

print("Using Dictionary and Set:",
      is_isomorphic_set(s, t))

print("Using Character Pairs:",
      is_isomorphic_pairs(s, t))

print("Using Character Patterns:",
      is_isomorphic_pattern(s, t))

print("Using First Occurrence:",
      is_isomorphic_index(s, t))

print("Using Last Seen Positions:",
      is_isomorphic_last_seen(s, t))

print("First String Pattern:",
      generate_pattern(s))

print("Second String Pattern:",
      generate_pattern(t))

print("Character Mapping:",
      get_character_mapping(s, t))

print("Are foo and bar Isomorphic:",
      is_isomorphic_dictionary("foo", "bar"))

print("Ignoring Case:",
      is_isomorphic_ignore_case("Aa", "bb"))

print("Grouped Isomorphic Strings:",
      group_isomorphic_strings([
          "egg", "add", "foo",
          "bar", "xyz", "paper", "title"
      ]))

print("Isomorphic Details:",
      isomorphic_details(s, t))

print("\nCharacter Mapping Steps:")

for step in isomorphic_steps(s, t):
    print(step)


# Test Cases
for check_isomorphic in (
    is_isomorphic_dictionary,
    is_isomorphic_set,
    is_isomorphic_pairs,
    is_isomorphic_pattern,
    is_isomorphic_index,
    is_isomorphic_last_seen
):

    # Valid Isomorphic Strings
    assert check_isomorphic("egg", "add") is True
    assert check_isomorphic("paper", "title") is True
    assert check_isomorphic("abc", "xyz") is True
    assert check_isomorphic("aaa", "bbb") is True
    assert check_isomorphic("abab", "xyxy") is True
    assert check_isomorphic("abc", "abc") is True
    assert check_isomorphic("a", "z") is True

    # Invalid Isomorphic Strings
    assert check_isomorphic("foo", "bar") is False
    assert check_isomorphic("ab", "aa") is False
    assert check_isomorphic("aa", "ab") is False
    assert check_isomorphic("badc", "baba") is False
    assert check_isomorphic("abc", "ab") is False
    assert check_isomorphic("abc", "abcd") is False

    # Empty Strings
    assert check_isomorphic("", "") is True
    assert check_isomorphic("", "a") is False
    assert check_isomorphic("a", "") is False

    # Numbers and Special Characters
    assert check_isomorphic("121", "aba") is True
    assert check_isomorphic("a!a", "b@b") is True
    assert check_isomorphic("a a", "b b") is True

    # Unicode Characters
    assert check_isomorphic("ééa", "xxy") is True

    # Case Sensitivity
    assert check_isomorphic("Aa", "bb") is False


# Character Pattern Tests
assert generate_pattern("paper") == [
    0, 1, 0, 2, 3
]

assert generate_pattern("title") == [
    0, 1, 0, 2, 3
]

assert generate_pattern("egg") == [0, 1, 1]
assert generate_pattern("abc") == [0, 1, 2]
assert generate_pattern("") == []


# Character Mapping Tests
assert get_character_mapping("egg", "add") == {
    "e": "a",
    "g": "d"
}

assert get_character_mapping("foo", "bar") is None
assert get_character_mapping("", "") == {}


# Case Insensitive Tests
assert is_isomorphic_ignore_case(
    "Aa", "bb"
) is True

assert is_isomorphic_ignore_case(
    "ABC", "xyz"
) is True


# Grouping Tests
assert group_isomorphic_strings([
    "egg", "add", "foo", "bar", "xyz"
]) == [
    ["egg", "add", "foo"],
    ["bar", "xyz"]
]

assert group_isomorphic_strings([]) == []


# Details Test
assert isomorphic_details("egg", "add") == {
    "first_string": "egg",
    "second_string": "add",
    "first_pattern": [0, 1, 1],
    "second_pattern": [0, 1, 1],
    "is_isomorphic": True,
    "character_mapping": {
        "e": "a",
        "g": "d"
    }
}


# Algorithm Steps Tests
steps = isomorphic_steps("egg", "add")

assert len(steps) == 3
assert all(step["valid"] for step in steps)

assert isomorphic_steps(
    "foo", "bar"
)[-1]["valid"] is False

assert isomorphic_steps(
    "ab", "abc"
)[0]["valid"] is False


print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Check whether string lengths match.
# Step 2: Create two dictionaries.
# Step 3: Traverse both strings simultaneously.
# Step 4: Verify existing forward mappings.
# Step 5: Verify existing reverse mappings.
# Step 6: Reject conflicting mappings.
# Step 7: Store valid character mappings.
# Step 8: Return True if all mappings are valid.


# Complexity Analysis:
# n = length of each string
# k = number of distinct characters

# Method 1 - Two Dictionaries:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 2 - Dictionary and Set:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Method 3 - Character Pair Sets:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n) worst case

# Method 4 - Character Patterns:
# Average Time Complexity: O(n)
# Auxiliary Space: O(n)

# Method 5 - First Occurrence:
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

# Method 6 - Last Seen Positions:
# Average Time Complexity: O(n)
# Auxiliary Space: O(k)

# Algorithm Step Recording:
# Time and Space Complexity: O(n*k)
# due to copying the mapping at each step.

# Hash map complexity assumes average-case hashing.

# Assumptions:
# Inputs are strings.
# Default comparison is case-sensitive.
# Empty strings are isomorphic to each other.
# Different string lengths return False.
# Unicode characters are supported.
# Character order must be preserved.
# Character mapping must be one-to-one.

# Recommended Interview Approach:
# Two Dictionaries or Dictionary and Set
