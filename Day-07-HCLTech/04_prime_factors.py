
# Company: HCLTech (Interview Practice)
# Day 07 - Question 04
# Question: Find All Prime Factors
# Difficulty: Easy

from math import isqrt, prod
from collections import Counter
import random


# Validate Input
def validate_number(n):

    if n <= 0:
        raise ValueError(
            "Expected a positive integer"
        )


# Helper Function: Check Prime Number
def is_prime(n):

    if n < 2:
        return False

    for i in range(2, isqrt(n) + 1):

        if n % i == 0:
            return False

    return True


# Method 1: Brute Force
def prime_factors_brute_force(n):

    validate_number(n)

    factors = []
    divisor = 2

    while n > 1:

        if n % divisor == 0:

            factors.append(divisor)
            n //= divisor

        else:

            divisor += 1

    return factors


# Method 2: Using For Loop
def prime_factors_for_loop(n):

    validate_number(n)

    factors = []

    for divisor in range(2, n + 1):

        while n % divisor == 0:

            factors.append(divisor)
            n //= divisor

        if n == 1:
            break

    return factors


# Method 3: Square Root Optimization
def prime_factors_sqrt(n):

    validate_number(n)

    factors = []
    divisor = 2

    while divisor * divisor <= n:

        while n % divisor == 0:

            factors.append(divisor)
            n //= divisor

        divisor += 1

    if n > 1:

        factors.append(n)

    return factors


# Method 4: Optimized Odd Divisors
# Recommended Interview Approach
def prime_factors_optimized(n):

    validate_number(n)

    factors = []

    # Remove all factors of 2
    while n % 2 == 0:

        factors.append(2)
        n //= 2

    # Check only odd divisors
    divisor = 3

    while divisor * divisor <= n:

        while n % divisor == 0:

            factors.append(divisor)
            n //= divisor

        divisor += 2

    # Remaining number must be prime
    if n > 1:

        factors.append(n)

    return factors


# Method 5: Using Recursion
def prime_factors_recursive(n):

    validate_number(n)

    factors = []

    def factorize(number):

        if number == 1:
            return

        for divisor in range(
            2, isqrt(number) + 1
        ):

            if number % divisor == 0:

                factors.append(divisor)

                factorize(number // divisor)

                return

        factors.append(number)

    factorize(n)

    return factors


# Method 6: Using a Generator
def generate_prime_factors(n):

    validate_number(n)

    divisor = 2

    while divisor * divisor <= n:

        while n % divisor == 0:

            yield divisor

            n //= divisor

        divisor += 1

    if n > 1:

        yield n


def prime_factors_generator(n):

    return list(generate_prime_factors(n))


# Additional Function:
# Find Unique Prime Factors
def unique_prime_factors(n):

    return sorted(
        set(prime_factors_optimized(n))
    )


# Additional Function:
# Count Prime Factors
def count_prime_factors(n):

    return len(
        prime_factors_optimized(n)
    )


# Additional Function:
# Count Unique Prime Factors
def count_unique_prime_factors(n):

    return len(
        unique_prime_factors(n)
    )


# Additional Function:
# Calculate Prime Factor Frequency
def prime_factor_frequency(n):

    return dict(
        Counter(prime_factors_optimized(n))
    )


# Additional Function:
# Find Largest Prime Factor
def largest_prime_factor(n):

    factors = prime_factors_optimized(n)

    return factors[-1] if factors else None


# Additional Function:
# Find Smallest Prime Factor
def smallest_prime_factor(n):

    factors = prime_factors_optimized(n)

    return factors[0] if factors else None


# Additional Function:
# Reconstruct Original Number
def reconstruct_number(factors):

    return prod(factors)


# Additional Function:
# Prime Factorization Expression
def factorization_expression(n):

    frequency = prime_factor_frequency(n)

    parts = []

    for factor, count in frequency.items():

        if count == 1:

            parts.append(str(factor))

        else:

            parts.append(
                f"{factor}^{count}"
            )

    return " * ".join(parts) if parts else "1"


# Additional Function:
# Calculate Total Number of Divisors
def count_divisors(n):

    frequency = prime_factor_frequency(n)

    total = 1

    for exponent in frequency.values():

        total *= exponent + 1

    return total


# Additional Function:
# Display Prime Factor Details
def prime_factor_details(n):

    factors = prime_factors_optimized(n)

    return {
        "number": n,
        "prime_factors": factors,
        "unique_factors": sorted(set(factors)),
        "factor_count": len(factors),
        "frequency": dict(Counter(factors)),
        "is_prime": is_prime(n),
        "total_divisors": count_divisors(n)
    }


# Additional Function:
# Record Factorization Steps
def prime_factor_steps(n):

    validate_number(n)

    steps = []
    divisor = 2

    while divisor * divisor <= n:

        while n % divisor == 0:

            previous = n

            n //= divisor

            steps.append({
                "number": previous,
                "divisor": divisor,
                "remaining_number": n
            })

        divisor += 1

    if n > 1:

        steps.append({
            "number": n,
            "divisor": n,
            "remaining_number": 1
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    number = 60

    print("Number:", number)

    print("Using Brute Force:",
          prime_factors_brute_force(number))

    print("Using For Loop:",
          prime_factors_for_loop(number))

    print("Using Square Root:",
          prime_factors_sqrt(number))

    print("Using Optimized Approach:",
          prime_factors_optimized(number))

    print("Using Recursion:",
          prime_factors_recursive(number))

    print("Using Generator:",
          prime_factors_generator(number))

    print("Unique Prime Factors:",
          unique_prime_factors(number))

    print("Total Prime Factors:",
          count_prime_factors(number))

    print("Unique Factor Count:",
          count_unique_prime_factors(number))

    print("Prime Factor Frequency:",
          prime_factor_frequency(number))

    print("Largest Prime Factor:",
          largest_prime_factor(number))

    print("Smallest Prime Factor:",
          smallest_prime_factor(number))

    print("Factorization:",
          factorization_expression(number))

    print("Total Divisors:",
          count_divisors(number))

    print("Reconstructed Number:",
          reconstruct_number(
              prime_factors_optimized(number)
          ))

    print("Prime Factor Details:",
          prime_factor_details(number))

    print("\nAlgorithm Steps:")

    for step in prime_factor_steps(number):

        print(step)


    # Test Cases
    test_cases = [
        (1, []),
        (2, [2]),
        (3, [3]),
        (4, [2, 2]),
        (6, [2, 3]),
        (8, [2, 2, 2]),
        (12, [2, 2, 3]),
        (15, [3, 5]),
        (25, [5, 5]),
        (36, [2, 2, 3, 3]),
        (49, [7, 7]),
        (60, [2, 2, 3, 5]),
        (84, [2, 2, 3, 7]),
        (97, [97]),
        (100, [2, 2, 5, 5]),
        (121, [11, 11]),
        (360, [2, 2, 2, 3, 3, 5]),
        (1024, [2] * 10),
        (1001, [7, 11, 13])
    ]


    # Test All Six Methods
    methods = (
        prime_factors_brute_force,
        prime_factors_for_loop,
        prime_factors_sqrt,
        prime_factors_optimized,
        prime_factors_recursive,
        prime_factors_generator
    )

    for method in methods:

        for value, expected in test_cases:

            assert method(value) == expected


    # Prime Number Tests
    assert is_prime(97) is True
    assert is_prime(60) is False
    assert is_prime(1) is False
    assert is_prime(2) is True


    # Unique Factor Tests
    assert unique_prime_factors(60) == [2, 3, 5]

    assert unique_prime_factors(100) == [2, 5]

    assert unique_prime_factors(1) == []


    # Factor Count Tests
    assert count_prime_factors(60) == 4

    assert count_unique_prime_factors(60) == 3


    # Frequency Tests
    assert prime_factor_frequency(60) == {
        2: 2,
        3: 1,
        5: 1
    }

    assert prime_factor_frequency(100) == {
        2: 2,
        5: 2
    }


    # Largest and Smallest Factor Tests
    assert largest_prime_factor(60) == 5

    assert smallest_prime_factor(60) == 2

    assert largest_prime_factor(97) == 97

    assert largest_prime_factor(1) is None

    assert smallest_prime_factor(1) is None


    # Reconstruction Tests
    assert reconstruct_number(
        [2, 2, 3, 5]
    ) == 60

    assert reconstruct_number([]) == 1


    # Factorization Expression Tests
    assert factorization_expression(60) == (
        "2^2 * 3 * 5"
    )

    assert factorization_expression(100) == (
        "2^2 * 5^2"
    )

    assert factorization_expression(1) == "1"


    # Divisor Count Tests
    assert count_divisors(60) == 12

    assert count_divisors(100) == 9

    assert count_divisors(97) == 2

    assert count_divisors(1) == 1


    # Details Tests
    details = prime_factor_details(60)

    assert details["factor_count"] == 4

    assert details["is_prime"] is False

    assert details["total_divisors"] == 12


    # Algorithm Steps Tests
    steps = prime_factor_steps(60)

    assert [
        step["divisor"]
        for step in steps
    ] == [2, 2, 3, 5]

    assert steps[-1]["remaining_number"] == 1


    # Invalid Input Tests
    for method in methods:

        for value in (0, -12):

            try:

                method(value)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        value = rng.randint(1, 10000)

        expected = prime_factors_brute_force(value)

        for method in methods:

            factors = method(value)

            assert factors == expected

            assert prod(factors) == value

            assert all(
                is_prime(factor)
                for factor in factors
            )

            assert factors == sorted(factors)


    print("\nAll test cases passed!")


# Algorithm Explanation:
# Step 1: Validate the positive integer.
# Step 2: Extract all factors of 2.
# Step 3: Start checking odd divisors from 3.
# Step 4: Divide repeatedly when divisible.
# Step 5: Continue up to the square root
#         of the remaining number.
# Step 6: Append the remaining number
#         if it is greater than 1.
# Step 7: Return all prime factors.


# Complexity Analysis:
# n = original input number
# f = number of prime factors with repetition
# Assumes unit-cost integer arithmetic.

# Method 1 - Brute Force:
# Worst Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 2 - For Loop:
# Worst Time Complexity: O(n)
# Auxiliary Space: O(1)

# Method 3 - Square Root:
# Worst Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Method 4 - Optimized Odd Divisors:
# Worst Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Method 5 - Recursion:
# Worst Time Complexity: O(sqrt(n))
# Auxiliary Space: O(log n)

# Method 6 - Generator:
# Worst Time Complexity: O(sqrt(n))
# Auxiliary Space: O(1)

# Output list storage: O(f)
# f is at most floor(log2(n)).
# Auxiliary space excludes the output list.


# Assumptions:
# Inputs are positive integers.
# Repeated prime factors are included.
# Factors are returned in ascending order.
# Input 1 returns an empty list.
# Zero and negative integers raise ValueError.
# Python arbitrary-precision arithmetic may
# introduce additional computational costs.

# Recommended Interview Approach:
# Optimized Trial Division
