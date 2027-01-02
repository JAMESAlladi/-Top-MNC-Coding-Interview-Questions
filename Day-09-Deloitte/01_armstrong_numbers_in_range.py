
# Company: Deloitte (Interview Practice)
# Day 09 - Question 01
# Question: Check Armstrong Numbers in a Range
# Difficulty: Easy

import random


# Method 1: String Approach
def is_armstrong_string(n):

    if n < 0:
        return False

    digits = str(n)

    power = len(digits)

    total = sum(
        int(digit) ** power
        for digit in digits
    )

    return total == n


# Method 2: While Loop Approach
def is_armstrong_loop(n):

    if n < 0:
        return False

    original = n

    power = len(str(n))

    total = 0

    while n > 0:

        digit = n % 10

        total += digit ** power

        n //= 10

    return total == original


# Method 3: List Comprehension
def is_armstrong_comprehension(n):

    if n < 0:
        return False

    digits = [int(digit) for digit in str(n)]

    power = len(digits)

    return sum([
        digit ** power
        for digit in digits
    ]) == n


# Method 4: Recursive Approach
def is_armstrong_recursive(n):

    if n < 0:
        return False

    power = len(str(n))

    def calculate(number):

        if number == 0:
            return 0

        return (
            (number % 10) ** power
            + calculate(number // 10)
        )

    return calculate(n) == n


# Method 5: Arithmetic Approach
# Without converting the number to a string
def is_armstrong_arithmetic(n):

    if n < 0:
        return False

    if n == 0:
        return True

    temp = n

    power = 0

    while temp > 0:

        power += 1

        temp //= 10

    temp = n

    total = 0

    while temp > 0:

        digit = temp % 10

        total += digit ** power

        temp //= 10

    return total == n


# Method 6: Optimized Early Termination
def is_armstrong_optimized(n):

    if n < 0:
        return False

    power = len(str(n))

    temp = n

    total = 0

    while temp > 0:

        digit = temp % 10

        total += digit ** power

        if total > n:
            return False

        temp //= 10

    return total == n


# Helper Function:
# Validate Range
def validate_range(start, end):

    if start > end:

        raise ValueError(
            "Start must not exceed end"
        )


# Method 7: Find Armstrong Numbers Using Loop
def find_armstrong_numbers(start, end):

    validate_range(start, end)

    result = []

    for number in range(max(0, start), end + 1):

        if is_armstrong_arithmetic(number):

            result.append(number)

    return result


# Method 8: Find Armstrong Numbers
# Using List Comprehension
def find_armstrong_comprehension(start, end):

    validate_range(start, end)

    return [
        number
        for number in range(max(0, start), end + 1)
        if is_armstrong_string(number)
    ]


# Method 9: Generator Approach
def generate_armstrong_numbers(start, end):

    validate_range(start, end)

    for number in range(max(0, start), end + 1):

        if is_armstrong_optimized(number):

            yield number


# Method 10: Precomputed Digit Powers
# Recommended for scanning a range
def find_armstrong_optimized(start, end):

    validate_range(start, end)

    result = []

    current_power = None

    digit_powers = []

    for number in range(max(0, start), end + 1):

        power = len(str(number))

        if power != current_power:

            digit_powers = [
                digit ** power
                for digit in range(10)
            ]

            current_power = power

        temp = number

        total = 0

        while temp > 0:

            total += digit_powers[temp % 10]

            if total > number:
                break

            temp //= 10

        if total == number and temp == 0:

            result.append(number)

    return result


# Additional Function:
# Count Armstrong Numbers
def count_armstrong_numbers(start, end):

    return sum(
        1
        for _ in generate_armstrong_numbers(
            start, end
        )
    )


# Additional Function:
# Sum Armstrong Numbers
def sum_armstrong_numbers(start, end):

    return sum(
        generate_armstrong_numbers(start, end)
    )


# Additional Function:
# Find Largest Armstrong Number in Range
def largest_armstrong_number(start, end):

    return max(
        generate_armstrong_numbers(start, end),
        default=None
    )


# Additional Function:
# Find Smallest Armstrong Number in Range
def smallest_armstrong_number(start, end):

    return next(
        generate_armstrong_numbers(start, end),
        None
    )


# Additional Function:
# Find Armstrong Numbers With Exactly d Digits
def armstrong_numbers_by_digits(d):

    if d <= 0:

        raise ValueError(
            "Digit count must be positive"
        )

    start = 0 if d == 1 else 10 ** (d - 1)

    end = 10 ** d - 1

    return find_armstrong_optimized(start, end)


# Additional Function:
# Display Armstrong Number Details
def armstrong_details(n):

    if n < 0:

        raise ValueError(
            "Expected a nonnegative integer"
        )

    digits = [int(digit) for digit in str(n)]

    power = len(digits)

    powered_digits = [
        digit ** power
        for digit in digits
    ]

    total = sum(powered_digits)

    return {
        "number": n,
        "digits": digits,
        "digit_count": power,
        "powered_digits": powered_digits,
        "sum_of_powers": total,
        "is_armstrong": total == n
    }


# Additional Function:
# Record Algorithm Steps
def armstrong_steps(n):

    if n < 0:

        raise ValueError(
            "Expected a nonnegative integer"
        )

    digits = [int(digit) for digit in str(n)]

    power = len(digits)

    total = 0

    steps = []

    for digit in digits:

        value = digit ** power

        total += value

        steps.append({
            "digit": digit,
            "power": power,
            "powered_value": value,
            "running_sum": total
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    start = 1

    end = 1000

    print("Range:", start, "to", end)

    print("Loop Approach:",
          find_armstrong_numbers(start, end))

    print("List Comprehension:",
          find_armstrong_comprehension(start, end))

    print("Generator Approach:",
          list(generate_armstrong_numbers(start, end)))

    print("Optimized Approach:",
          find_armstrong_optimized(start, end))

    print("Total Armstrong Numbers:",
          count_armstrong_numbers(start, end))

    print("Sum of Armstrong Numbers:",
          sum_armstrong_numbers(start, end))

    print("Largest Armstrong Number:",
          largest_armstrong_number(start, end))

    print("Smallest Armstrong Number:",
          smallest_armstrong_number(start, end))

    print("Three-Digit Armstrong Numbers:",
          armstrong_numbers_by_digits(3))

    print("Four-Digit Armstrong Numbers:",
          armstrong_numbers_by_digits(4))

    print("Armstrong Details:",
          armstrong_details(153))

    print("\nAlgorithm Steps:")

    for step in armstrong_steps(153):

        print(step)


    # Individual Number Test Cases
    test_cases = [
        (-153, False),
        (-1, False),
        (0, True),
        (1, True),
        (5, True),
        (9, True),
        (10, False),
        (100, False),
        (123, False),
        (153, True),
        (154, False),
        (370, True),
        (371, True),
        (407, True),
        (947, False),
        (1634, True),
        (8208, True),
        (9474, True),
        (54748, True),
        (92727, True),
        (93084, True),
        (548834, True)
    ]


    # Test All Six Individual Methods
    methods = (
        is_armstrong_string,
        is_armstrong_loop,
        is_armstrong_comprehension,
        is_armstrong_recursive,
        is_armstrong_arithmetic,
        is_armstrong_optimized
    )

    for method in methods:

        for number, expected in test_cases:

            assert method(number) == expected, (
                method.__name__,
                number,
                expected
            )


    # Range Test Cases
    range_cases = [
        (0, 0, [0]),
        (0, 9, list(range(10))),
        (1, 9, list(range(1, 10))),
        (10, 100, []),
        (100, 999, [153, 370, 371, 407]),
        (
            1, 1000,
            [
                1, 2, 3, 4, 5, 6, 7, 8, 9,
                153, 370, 371, 407
            ]
        ),
        (
            1000, 9999,
            [1634, 8208, 9474]
        ),
        (
            10000, 99999,
            [54748, 92727, 93084]
        ),
        (-10, -1, []),
        (-5, 5, [0, 1, 2, 3, 4, 5]),
        (153, 153, [153]),
        (154, 154, [])
    ]


    # Test All Range Methods
    range_methods = (
        find_armstrong_numbers,
        find_armstrong_comprehension,
        generate_armstrong_numbers,
        find_armstrong_optimized
    )

    for method in range_methods:

        for start, end, expected in range_cases:

            assert list(
                method(start, end)
            ) == expected, (
                method.__name__,
                start,
                end,
                expected
            )


    # Count Tests
    assert count_armstrong_numbers(1, 1000) == 13

    assert count_armstrong_numbers(0, 9) == 10

    assert count_armstrong_numbers(10, 100) == 0


    # Sum Tests
    assert sum_armstrong_numbers(1, 1000) == 1346

    assert sum_armstrong_numbers(0, 9) == 45

    assert sum_armstrong_numbers(10, 100) == 0


    # Largest and Smallest Tests
    assert largest_armstrong_number(1, 1000) == 407

    assert smallest_armstrong_number(100, 999) == 153

    assert largest_armstrong_number(10, 100) is None

    assert smallest_armstrong_number(10, 100) is None


    # Digit Count Tests
    assert armstrong_numbers_by_digits(1) == list(range(10))

    assert armstrong_numbers_by_digits(2) == []

    assert armstrong_numbers_by_digits(3) == [
        153, 370, 371, 407
    ]

    assert armstrong_numbers_by_digits(4) == [
        1634, 8208, 9474
    ]


    # Details Tests
    details = armstrong_details(153)

    assert details["digit_count"] == 3

    assert details["powered_digits"] == [1, 125, 27]

    assert details["sum_of_powers"] == 153

    assert details["is_armstrong"] is True

    assert armstrong_details(123)["is_armstrong"] is False


    # Algorithm Steps Tests
    steps = armstrong_steps(153)

    assert len(steps) == 3

    assert steps[0]["running_sum"] == 1

    assert steps[1]["running_sum"] == 126

    assert steps[2]["running_sum"] == 153

    assert armstrong_steps(0)[0]["running_sum"] == 0


    # Invalid Range Tests
    for method in range_methods:

        try:

            list(method(100, 1))

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Invalid Digit Count Test
    try:

        armstrong_numbers_by_digits(0)

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Expected ValueError"
        )


    # Randomized Individual Tests
    rng = random.Random(42)

    for _ in range(100):

        number = rng.randint(-1000, 100000)

        expected = is_armstrong_string(number)

        for method in methods:

            assert method(number) == expected


    # Randomized Range Tests
    for _ in range(100):

        start = rng.randint(-100, 10000)

        end = start + rng.randint(0, 200)

        expected = find_armstrong_numbers(start, end)

        for method in range_methods:

            assert list(
                method(start, end)
            ) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
#
# Step 1: Read the start and end values.
# Step 2: Traverse each number in the range.
# Step 3: Calculate the number of digits.
# Step 4: Raise every digit to that power.
# Step 5: Add the powered digits.
# Step 6: Compare the sum with the number.
# Step 7: Store matching Armstrong numbers.
# Step 8: Return the result.


# Complexity Analysis:
#
# d = maximum number of decimal digits
# R = number of nonnegative candidates in range
# k = number of Armstrong numbers found
#
# Assuming unit-cost arithmetic:
#
# Individual Arithmetic Approach:
# Time Complexity: O(d)
# Auxiliary Space: O(1)
#
# Individual String Approach:
# Time Complexity: O(d)
# Auxiliary Space: O(d)
#
# Recursive Approach:
# Time Complexity: O(d)
# Auxiliary Space: O(d)
#
# Range Search:
# Time Complexity: O(R * d)
# Extra Space: O(k), including output,
# using the arithmetic checking method.
#
# Generator Approach:
# Time Complexity: O(R * d)
# Auxiliary Space: O(d)
# Does not store all results.
#
# Precomputed Digit Powers:
# Time Complexity: O(R * d)
# Extra Space: O(d + k), including output.
# Reduces repeated exponentiation operations.
#
# Python arbitrary-precision integer arithmetic
# can introduce additional computational costs.


# Assumptions:
# Inputs are integers.
# Negative integers are not Armstrong numbers.
# Zero is an Armstrong number.
# Both range boundaries are inclusive.
# Reversed ranges raise ValueError.
# Large ranges may require significant runtime.
