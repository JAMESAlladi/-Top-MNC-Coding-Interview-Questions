
# Company: Tech Mahindra (Interview Practice)
# Day 08 - Question 04
# Question: Find Sum of Prime Numbers
# Difficulty: Easy

import random
from math import isqrt


# Helper Function:
# Check Prime Number Using Brute Force
def is_prime_brute_force(n):

    if n < 2:
        return False

    for i in range(2, n):

        if n % i == 0:

            return False

    return True


# Helper Function:
# Optimized Prime Number Detection
def is_prime(n):

    if n < 2:
        return False

    if n == 2:
        return True

    if n % 2 == 0:
        return False

    for i in range(3, isqrt(n) + 1, 2):

        if n % i == 0:

            return False

    return True


# Method 1: Brute Force
def sum_primes_brute_force(n):

    total = 0

    for number in range(2, n + 1):

        if is_prime_brute_force(number):

            total += number

    return total


# Method 2: Square Root Optimization
def sum_primes_optimized(n):

    total = 0

    for number in range(2, n + 1):

        if is_prime(number):

            total += number

    return total


# Method 3: Using List Comprehension
def sum_primes_comprehension(n):

    primes = [
        number
        for number in range(2, n + 1)
        if is_prime(number)
    ]

    return sum(primes)


# Method 4: Using Generator Expression
def sum_primes_generator(n):

    return sum(
        number
        for number in range(2, n + 1)
        if is_prime(number)
    )


# Helper Function:
# Sieve of Eratosthenes
def generate_prime_sieve(n):

    if n < 2:
        return []

    sieve = [True] * (n + 1)

    sieve[0] = False
    sieve[1] = False

    for p in range(2, isqrt(n) + 1):

        if sieve[p]:

            for multiple in range(
                p * p, n + 1, p
            ):

                sieve[multiple] = False

    return [
        number
        for number in range(2, n + 1)
        if sieve[number]
    ]


# Method 5: Sieve of Eratosthenes
# Recommended Interview Approach
def sum_primes_sieve(n):

    if n < 2:
        return 0

    sieve = [True] * (n + 1)

    sieve[0] = sieve[1] = False

    for p in range(2, isqrt(n) + 1):

        if sieve[p]:

            for multiple in range(
                p * p, n + 1, p
            ):

                sieve[multiple] = False

    return sum(
        number
        for number in range(2, n + 1)
        if sieve[number]
    )


# Method 6: Odd Number Optimization
def sum_primes_odd_numbers(n):

    if n < 2:
        return 0

    total = 2

    for number in range(3, n + 1, 2):

        if is_prime(number):

            total += number

    return total


# Method 7: Memory-Efficient Bytearray Sieve
def sum_primes_bytearray(n):

    if n < 2:
        return 0

    sieve = bytearray([1]) * (n + 1)

    sieve[0] = sieve[1] = 0

    for p in range(2, isqrt(n) + 1):

        if sieve[p]:

            for multiple in range(
                p * p, n + 1, p
            ):

                sieve[multiple] = 0

    return sum(
        number
        for number in range(2, n + 1)
        if sieve[number]
    )


# Additional Function:
# Find Prime Numbers in a Range
def find_primes_in_range(start, end):

    return [
        number
        for number in range(max(2, start), end + 1)
        if is_prime(number)
    ]


# Additional Function:
# Sum Prime Numbers in a Range
def sum_primes_in_range(start, end):

    return sum(
        number
        for number in range(max(2, start), end + 1)
        if is_prime(number)
    )


# Additional Function:
# Count Prime Numbers
def count_primes(n):

    return len(generate_prime_sieve(n))


# Additional Function:
# Find First K Prime Numbers
def first_k_primes(k):

    if k < 0:

        raise ValueError(
            "k must be nonnegative"
        )

    primes = []

    candidate = 2

    while len(primes) < k:

        if is_prime(candidate):

            primes.append(candidate)

        candidate += 1

    return primes


# Additional Function:
# Sum First K Prime Numbers
def sum_first_k_primes(k):

    return sum(first_k_primes(k))


# Additional Function:
# Find Next Prime Number
def next_prime(n):

    candidate = max(2, n + 1)

    while not is_prime(candidate):

        candidate += 1

    return candidate


# Additional Function:
# Find Previous Prime Number
def previous_prime(n):

    candidate = n - 1

    while candidate >= 2:

        if is_prime(candidate):

            return candidate

        candidate -= 1

    return None


# Additional Function:
# Find Twin Prime Pairs
def find_twin_primes(n):

    primes = generate_prime_sieve(n)

    prime_set = set(primes)

    return [
        (p, p + 2)
        for p in primes
        if p + 2 in prime_set
    ]


# Additional Function:
# Display Prime Number Details
def prime_number_details(n):

    primes = generate_prime_sieve(n)

    total = sum(primes)

    return {
        "limit": n,
        "prime_numbers": primes,
        "prime_count": len(primes),
        "prime_sum": total,
        "smallest_prime": (
            primes[0] if primes else None
        ),
        "largest_prime": (
            primes[-1] if primes else None
        ),
        "average": (
            total / len(primes)
            if primes else None
        )
    }


# Additional Function:
# Record Prime Sum Algorithm Steps
def prime_sum_steps(n):

    total = 0

    steps = []

    for number in range(2, n + 1):

        if is_prime(number):

            total += number

            steps.append({
                "prime": number,
                "running_sum": total
            })

    return steps


# Additional Function:
# Record Sieve Algorithm Steps
def sieve_algorithm_steps(n):

    if n < 2:
        return []

    sieve = [True] * (n + 1)

    sieve[0] = sieve[1] = False

    steps = []

    for p in range(2, isqrt(n) + 1):

        if sieve[p]:

            removed = []

            for multiple in range(
                p * p, n + 1, p
            ):

                if sieve[multiple]:

                    removed.append(multiple)

                sieve[multiple] = False

            steps.append({
                "prime": p,
                "removed_multiples": removed
            })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 30

    print("Upper Limit:", number)

    print("Using Brute Force:",
          sum_primes_brute_force(number))

    print("Using Optimized Method:",
          sum_primes_optimized(number))

    print("Using List Comprehension:",
          sum_primes_comprehension(number))

    print("Using Generator:",
          sum_primes_generator(number))

    print("Using Sieve:",
          sum_primes_sieve(number))

    print("Using Odd Number Optimization:",
          sum_primes_odd_numbers(number))

    print("Using Bytearray Sieve:",
          sum_primes_bytearray(number))

    print("Prime Numbers:",
          generate_prime_sieve(number))

    print("Total Prime Numbers:",
          count_primes(number))

    print("Primes Between 10 and 30:",
          find_primes_in_range(10, 30))

    print("Sum Between 10 and 30:",
          sum_primes_in_range(10, 30))

    print("First 10 Prime Numbers:",
          first_k_primes(10))

    print("Sum of First 10 Primes:",
          sum_first_k_primes(10))

    print("Next Prime:",
          next_prime(number))

    print("Previous Prime:",
          previous_prime(number))

    print("Twin Prime Pairs:",
          find_twin_primes(number))

    print("Prime Number Details:",
          prime_number_details(number))

    print("\nPrime Sum Steps:")

    for step in prime_sum_steps(number):

        print(step)

    print("\nSieve Algorithm Steps:")

    for step in sieve_algorithm_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (-10, 0),
        (0, 0),
        (1, 0),
        (2, 2),
        (3, 5),
        (4, 5),
        (5, 10),
        (7, 17),
        (10, 17),
        (11, 28),
        (13, 41),
        (20, 77),
        (25, 100),
        (30, 129),
        (50, 328),
        (100, 1060),
        (200, 4227),
        (500, 21536),
        (1000, 76127)
    ]


    # Test All Seven Methods
    methods = (
        sum_primes_brute_force,
        sum_primes_optimized,
        sum_primes_comprehension,
        sum_primes_generator,
        sum_primes_sieve,
        sum_primes_odd_numbers,
        sum_primes_bytearray
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected, (
                method.__name__,
                value,
                expected
            )


    # Prime Detection Tests
    assert is_prime(2) is True

    assert is_prime(3) is True

    assert is_prime(97) is True

    assert is_prime(101) is True

    assert is_prime(1) is False

    assert is_prime(0) is False

    assert is_prime(-7) is False

    assert is_prime(100) is False

    assert is_prime(49) is False


    # Sieve Tests
    assert generate_prime_sieve(10) == [
        2, 3, 5, 7
    ]

    assert generate_prime_sieve(1) == []

    assert generate_prime_sieve(2) == [2]

    assert generate_prime_sieve(30) == [
        2, 3, 5, 7, 11,
        13, 17, 19, 23, 29
    ]


    # Range Tests
    assert find_primes_in_range(10, 30) == [
        11, 13, 17, 19, 23, 29
    ]

    assert sum_primes_in_range(10, 30) == 112

    assert sum_primes_in_range(2, 10) == 17

    assert sum_primes_in_range(-10, 5) == 10

    assert sum_primes_in_range(20, 10) == 0


    # Prime Count Tests
    assert count_primes(10) == 4

    assert count_primes(100) == 25

    assert count_primes(1000) == 168

    assert count_primes(1) == 0


    # First K Prime Tests
    assert first_k_primes(5) == [
        2, 3, 5, 7, 11
    ]

    assert first_k_primes(0) == []

    assert sum_first_k_primes(5) == 28

    assert sum_first_k_primes(10) == 129


    # Next Prime Tests
    assert next_prime(30) == 31

    assert next_prime(97) == 101

    assert next_prime(0) == 2


    # Previous Prime Tests
    assert previous_prime(30) == 29

    assert previous_prime(11) == 7

    assert previous_prime(2) is None


    # Twin Prime Tests
    assert find_twin_primes(30) == [
        (3, 5),
        (5, 7),
        (11, 13),
        (17, 19)
    ]

    assert find_twin_primes(3) == []


    # Details Tests
    details = prime_number_details(30)

    assert details["prime_count"] == 10

    assert details["prime_sum"] == 129

    assert details["smallest_prime"] == 2

    assert details["largest_prime"] == 29

    assert details["average"] == 12.9

    assert prime_number_details(1)["average"] is None


    # Algorithm Steps Tests
    steps = prime_sum_steps(30)

    assert len(steps) == 10

    assert steps[-1]["running_sum"] == 129

    assert prime_sum_steps(1) == []

    sieve_steps = sieve_algorithm_steps(10)

    assert sieve_steps[0]["prime"] == 2

    assert sieve_steps[0]["removed_multiples"] == [
        4, 6, 8, 10
    ]


    # Invalid Input Test
    try:

        first_k_primes(-1)

    except ValueError:

        pass

    else:

        raise AssertionError(
            "Expected ValueError"
        )


    # Large Input Tests
    assert sum_primes_sieve(10000) == 5736396

    assert sum_primes_bytearray(10000) == 5736396

    assert count_primes(10000) == 1229


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(0, 500)

        expected = sum_primes_brute_force(value)

        for method in methods:

            assert method(value) == expected

        assert sum(
            generate_prime_sieve(value)
        ) == expected


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Sieve of Eratosthenes
#
# Step 1: Create a boolean array of size n + 1.
# Step 2: Mark 0 and 1 as non-prime.
# Step 3: Start with the first prime number, 2.
# Step 4: Mark multiples of each prime as False.
# Step 5: Start marking multiples from p * p.
# Step 6: Repeat until p exceeds sqrt(n).
# Step 7: Add all remaining prime numbers.
# Step 8: Return the total sum.


# Complexity Analysis:
# Simplified unit-cost arithmetic model

# Method 1 - Brute Force:
# Time Complexity: O(n^2) upper bound
# Auxiliary Space: O(1)

# Method 2 - Square Root Optimization:
# Time Complexity: O(n * sqrt(n)) upper bound
# Auxiliary Space: O(1)

# Method 3 - List Comprehension:
# Time Complexity: O(n * sqrt(n)) upper bound
# Auxiliary Space: O(pi(n))

# Method 4 - Generator:
# Time Complexity: O(n * sqrt(n)) upper bound
# Auxiliary Space: O(1)

# Method 5 - Sieve of Eratosthenes:
# Time Complexity: O(n log log n)
# Auxiliary Space: O(n)

# Method 6 - Odd Number Optimization:
# Time Complexity: O(n * sqrt(n)) upper bound
# Auxiliary Space: O(1)

# Method 7 - Bytearray Sieve:
# Time Complexity: O(n log log n)
# Auxiliary Space: O(n)
# Lower storage overhead than a Python list.

# pi(n) represents the number of primes <= n.


# Assumptions:
# Input is an integer.
# Range boundaries are inclusive.
# Numbers smaller than 2 return a sum of zero.
# Zero and one are not prime numbers.
# Negative numbers are not prime numbers.
# Next and previous primes are strictly greater
# and strictly smaller, respectively.
# The sieve requires memory proportional to n.

# Recommended Interview Approach:
# Sieve of Eratosthenes
