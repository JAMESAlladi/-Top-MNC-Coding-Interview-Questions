
# Company: Deloitte (Interview Practice)
# Day 09 - Question 10
# Question: Coin Change Problem
# Difficulty: Medium

import random

from collections import deque
from functools import lru_cache
from math import gcd


# Helper Function: Input Validation
def validate_input(coins, amount):

    if type(amount) is not int:
        raise TypeError(
            "Amount must be an integer"
        )

    if amount < 0:
        raise ValueError(
            "Amount cannot be negative"
        )

    for coin in coins:

        if type(coin) is not int:
            raise TypeError(
                "Coins must be integers"
            )

        if coin <= 0:
            raise ValueError(
                "Coin values must be positive"
            )


# Method 1: Recursive Approach
# Suitable only for small amounts
def coin_change_recursive(coins, amount):

    validate_input(coins, amount)

    def solve(remaining):

        if remaining == 0:
            return 0

        minimum = float("inf")

        for coin in coins:

            if coin <= remaining:

                result = solve(
                    remaining - coin
                )

                minimum = min(
                    minimum,
                    result + 1
                )

        return minimum

    result = solve(amount)

    return (
        -1 if result == float("inf")
        else result
    )


# Method 2: Memoization
# Top-Down Dynamic Programming
def coin_change_memoization(coins, amount):

    validate_input(coins, amount)

    @lru_cache(maxsize=None)
    def solve(remaining):

        if remaining == 0:
            return 0

        minimum = float("inf")

        for coin in coins:

            if coin <= remaining:

                minimum = min(
                    minimum,
                    solve(remaining - coin) + 1
                )

        return minimum

    result = solve(amount)

    return (
        -1 if result == float("inf")
        else result
    )


# Method 3: Bottom-Up Dynamic Programming
# Recommended Interview Approach
def coin_change_dp(coins, amount):

    validate_input(coins, amount)

    dp = [amount + 1] * (amount + 1)

    dp[0] = 0

    for current in range(1, amount + 1):

        for coin in coins:

            if coin <= current:

                dp[current] = min(
                    dp[current],
                    dp[current - coin] + 1
                )

    return (
        dp[amount]
        if dp[amount] <= amount
        else -1
    )


# Method 4: Coin-First Dynamic Programming
def coin_change_coin_first(coins, amount):

    validate_input(coins, amount)

    dp = [amount + 1] * (amount + 1)

    dp[0] = 0

    for coin in coins:

        for current in range(
            coin, amount + 1
        ):

            dp[current] = min(
                dp[current],
                dp[current - coin] + 1
            )

    return (
        dp[amount]
        if dp[amount] <= amount
        else -1
    )


# Method 5: Breadth-First Search
def coin_change_bfs(coins, amount):

    validate_input(coins, amount)

    queue = deque([(0, 0)])

    visited = {0}

    while queue:

        current, count = queue.popleft()

        if current == amount:
            return count

        for coin in coins:

            next_amount = current + coin

            if (
                next_amount <= amount
                and next_amount not in visited
            ):

                visited.add(next_amount)

                queue.append(
                    (next_amount, count + 1)
                )

    return -1


# Method 6: GCD-Based Optimization
def coin_change_optimized(coins, amount):

    validate_input(coins, amount)

    if amount == 0:
        return 0

    coins = [
        coin
        for coin in set(coins)
        if coin <= amount
    ]

    if not coins:
        return -1

    divisor = 0

    for coin in coins:

        divisor = gcd(divisor, coin)

    if amount % divisor != 0:
        return -1

    reduced_coins = [
        coin // divisor
        for coin in coins
    ]

    reduced_amount = amount // divisor

    return coin_change_dp(
        reduced_coins,
        reduced_amount
    )


# Additional Function:
# Greedy Approach
# Not guaranteed to find the minimum
def coin_change_greedy(coins, amount):

    validate_input(coins, amount)

    count = 0

    for coin in sorted(
        set(coins), reverse=True
    ):

        quantity, amount = divmod(
            amount, coin
        )

        count += quantity

    return count if amount == 0 else -1


# Additional Function:
# Return Actual Minimum Coin Combination
def find_coin_combination(coins, amount):

    validate_input(coins, amount)

    dp = [amount + 1] * (amount + 1)

    parent = [-1] * (amount + 1)

    dp[0] = 0

    for current in range(1, amount + 1):

        for coin in coins:

            if (
                coin <= current
                and dp[current - coin] + 1
                < dp[current]
            ):

                dp[current] = (
                    dp[current - coin] + 1
                )

                parent[current] = coin

    if dp[amount] > amount:
        return None

    combination = []

    while amount > 0:

        coin = parent[amount]

        combination.append(coin)

        amount -= coin

    return combination


# Additional Function:
# Count Unique Coin Change Combinations
# Order does not matter
def count_coin_combinations(coins, amount):

    validate_input(coins, amount)

    dp = [0] * (amount + 1)

    dp[0] = 1

    for coin in sorted(set(coins)):

        for current in range(
            coin, amount + 1
        ):

            dp[current] += dp[current - coin]

    return dp[amount]


# Additional Function:
# Count Ordered Coin Sequences
# Order matters
def count_ordered_combinations(coins, amount):

    validate_input(coins, amount)

    denominations = sorted(set(coins))

    dp = [0] * (amount + 1)

    dp[0] = 1

    for current in range(1, amount + 1):

        for coin in denominations:

            if coin <= current:

                dp[current] += (
                    dp[current - coin]
                )

    return dp[amount]


# Additional Function:
# Generate All Unique Coin Combinations
# Suitable for small amounts
def generate_coin_combinations(coins, amount):

    validate_input(coins, amount)

    denominations = sorted(set(coins))

    result = []

    def backtrack(start, remaining, path):

        if remaining == 0:

            result.append(path.copy())

            return

        for i in range(
            start, len(denominations)
        ):

            coin = denominations[i]

            if coin > remaining:
                break

            path.append(coin)

            backtrack(
                i,
                remaining - coin,
                path
            )

            path.pop()

    backtrack(0, amount, [])

    return result


# Additional Function:
# Check Whether Amount Is Possible
def can_make_amount(coins, amount):

    return coin_change_dp(
        coins, amount
    ) != -1


# Additional Function:
# Return Minimum Coins for Every Amount
def coin_change_dp_array(coins, amount):

    validate_input(coins, amount)

    dp = [amount + 1] * (amount + 1)

    dp[0] = 0

    for current in range(1, amount + 1):

        for coin in coins:

            if coin <= current:

                dp[current] = min(
                    dp[current],
                    dp[current - coin] + 1
                )

    return [
        value if value <= amount else -1
        for value in dp
    ]


# Additional Function:
# Count Coin Frequencies in Optimal Solution
def coin_frequency(coins, amount):

    combination = find_coin_combination(
        coins, amount
    )

    if combination is None:
        return None

    frequencies = {}

    for coin in combination:

        frequencies[coin] = (
            frequencies.get(coin, 0) + 1
        )

    return frequencies


# Additional Function:
# Display Coin Change Details
def coin_change_details(coins, amount):

    combination = find_coin_combination(
        coins, amount
    )

    return {
        "coins": coins.copy(),
        "amount": amount,
        "minimum_coins": coin_change_dp(
            coins, amount
        ),
        "possible": combination is not None,
        "optimal_combination": combination,
        "coin_frequency": coin_frequency(
            coins, amount
        ),
        "unique_combinations":
            count_coin_combinations(
                coins, amount
            ),
        "ordered_combinations":
            count_ordered_combinations(
                coins, amount
            ),
        "greedy_result":
            coin_change_greedy(
                coins, amount
            ),
        "dp_array": coin_change_dp_array(
            coins, amount
        )
    }


# Additional Function:
# Record Dynamic Programming Steps
def coin_change_steps(coins, amount):

    validate_input(coins, amount)

    dp = [amount + 1] * (amount + 1)

    dp[0] = 0

    steps = []

    for current in range(1, amount + 1):

        updates = []

        for coin in coins:

            if coin <= current:

                candidate = (
                    dp[current - coin] + 1
                )

                if candidate < dp[current]:

                    dp[current] = candidate

                    updates.append({
                        "coin": coin,
                        "remaining_amount":
                            current - coin,
                        "minimum_coins":
                            candidate
                    })

        steps.append({
            "amount": current,
            "minimum_coins": (
                dp[current]
                if dp[current] <= amount
                else -1
            ),
            "updates": updates,
            "dp_array": [
                value
                if value <= amount
                else -1
                for value in dp
            ]
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    coins = [1, 2, 5]

    amount = 11

    print("Available Coins:", coins)

    print("Target Amount:", amount)

    print("Recursive Approach:",
          coin_change_recursive(
              coins, amount
          ))

    print("Memoization:",
          coin_change_memoization(
              coins, amount
          ))

    print("Dynamic Programming:",
          coin_change_dp(
              coins, amount
          ))

    print("Coin-First DP:",
          coin_change_coin_first(
              coins, amount
          ))

    print("Breadth-First Search:",
          coin_change_bfs(
              coins, amount
          ))

    print("GCD Optimization:",
          coin_change_optimized(
              coins, amount
          ))

    print("Greedy Approach:",
          coin_change_greedy(
              coins, amount
          ))

    print("Optimal Combination:",
          find_coin_combination(
              coins, amount
          ))

    print("Coin Frequency:",
          coin_frequency(
              coins, amount
          ))

    print("Unique Combinations:",
          count_coin_combinations(
              coins, amount
          ))

    print("Ordered Combinations:",
          count_ordered_combinations(
              coins, amount
          ))

    print("Can Make Amount:",
          can_make_amount(
              coins, amount
          ))

    print("DP Array:",
          coin_change_dp_array(
              coins, amount
          ))

    print("All Combinations for Amount 5:",
          generate_coin_combinations(
              coins, 5
          ))

    print("Coin Change Details:",
          coin_change_details(
              coins, amount
          ))

    print("\nAlgorithm Steps:")

    for step in coin_change_steps(
        coins, amount
    ):

        print(step)


    # Test Cases
    test_cases = [
        ([], 0, 0),
        ([], 10, -1),
        ([1], 0, 0),
        ([1], 7, 7),
        ([2], 3, -1),
        ([2], 8, 4),
        ([1, 2, 5], 11, 3),
        ([1, 3, 4], 6, 2),
        ([2, 5, 10], 20, 2),
        ([1, 5, 10, 25], 30, 2),
        ([3, 7], 5, -1),
        ([5, 10], 3, -1),
        ([5, 10], 15, 2),
        ([2, 4, 6], 7, -1),
        ([2, 4, 6], 8, 2),
        ([5, 1, 2], 11, 3),
        ([1, 1, 2], 4, 2),
        ([7, 10], 14, 2),
        ([3, 5], 11, 3),
        ([10, 20, 50], 70, 2)
    ]


    # Efficient Method Tests
    methods = (
        coin_change_memoization,
        coin_change_dp,
        coin_change_coin_first,
        coin_change_bfs,
        coin_change_optimized
    )

    for method in methods:

        for values, target, expected in test_cases:

            original = values.copy()

            assert method(
                values, target
            ) == expected, (
                method.__name__,
                values,
                target,
                expected
            )

            assert values == original


    # Recursive Tests
    # Keep targets small to avoid exponential work
    for values, target, expected in test_cases:

        if target <= 12:

            assert coin_change_recursive(
                values, target
            ) == expected


    # Optimal Combination Tests
    combination = find_coin_combination(
        coins, amount
    )

    assert sum(combination) == 11

    assert len(combination) == 3

    assert sorted(combination) == [
        1, 5, 5
    ]

    assert find_coin_combination(
        [2], 3
    ) is None

    assert find_coin_combination(
        [1, 2], 0
    ) == []

    assert find_coin_combination(
        [1, 3, 4], 6
    ) == [3, 3]


    # Unique Combination Tests
    assert count_coin_combinations(
        [1, 2, 5], 5
    ) == 4

    assert count_coin_combinations(
        [1, 2, 5], 11
    ) == 11

    assert count_coin_combinations(
        [2], 3
    ) == 0

    assert count_coin_combinations(
        [], 0
    ) == 1

    assert count_coin_combinations(
        [1, 1, 2], 4
    ) == 3


    # Ordered Combination Tests
    assert count_ordered_combinations(
        [1, 2], 4
    ) == 5

    assert count_ordered_combinations(
        [1, 2, 5], 5
    ) == 9

    assert count_ordered_combinations(
        [2], 3
    ) == 0

    assert count_ordered_combinations(
        [], 0
    ) == 1


    # Generate Combination Tests
    assert generate_coin_combinations(
        [1, 2, 5], 5
    ) == [
        [1, 1, 1, 1, 1],
        [1, 1, 1, 2],
        [1, 2, 2],
        [5]
    ]

    assert generate_coin_combinations(
        [2], 3
    ) == []

    assert generate_coin_combinations(
        [], 0
    ) == [[]]


    # Greedy Algorithm Tests
    assert coin_change_greedy(
        [1, 2, 5], 11
    ) == 3

    # Greedy is not always optimal
    assert coin_change_greedy(
        [1, 3, 4], 6
    ) == 3

    assert coin_change_dp(
        [1, 3, 4], 6
    ) == 2

    # Greedy may fail even if a solution exists
    assert coin_change_greedy(
        [3, 4], 6
    ) == -1

    assert coin_change_dp(
        [3, 4], 6
    ) == 2


    # Possibility Tests
    assert can_make_amount(
        [1, 2, 5], 11
    ) is True

    assert can_make_amount(
        [2], 3
    ) is False


    # DP Array Tests
    assert coin_change_dp_array(
        [1, 2, 5], 11
    ) == [
        0, 1, 1, 2, 2, 1,
        2, 2, 3, 3, 2, 3
    ]

    assert coin_change_dp_array(
        [2], 5
    ) == [
        0, -1, 1, -1, 2, -1
    ]


    # Coin Frequency Tests
    assert coin_frequency(
        [1, 2, 5], 11
    ) == {
        1: 1,
        5: 2
    }

    assert coin_frequency(
        [2], 3
    ) is None

    assert coin_frequency(
        [1], 0
    ) == {}


    # Details Tests
    details = coin_change_details(
        coins, amount
    )

    assert details["minimum_coins"] == 3

    assert details["possible"] is True

    assert details["unique_combinations"] == 11


    # Algorithm Steps Tests
    steps = coin_change_steps(
        coins, amount
    )

    assert len(steps) == 11

    assert steps[-1]["minimum_coins"] == 3

    assert steps[-1]["dp_array"] == (
        coin_change_dp_array(
            coins, amount
        )
    )

    assert coin_change_steps(
        coins, 0
    ) == []


    # Invalid Input Tests
    all_methods = methods + (
        coin_change_recursive,
    )

    for method in all_methods:

        invalid_cases = [
            ([0, 1], 5, ValueError),
            ([-1, 2], 5, ValueError),
            ([1, 2], -5, ValueError),
            ([1, 2.5], 5, TypeError),
            ([True, 2], 5, TypeError),
            ([1, 2], 5.5, TypeError)
        ]

        for values, target, error in invalid_cases:

            try:

                method(values, target)

            except error:

                pass

            else:

                raise AssertionError(
                    "Expected validation error"
                )


    # Randomized Verification
    rng = random.Random(42)

    for _ in range(100):

        values = [
            rng.randint(1, 10)
            for _ in range(
                rng.randint(0, 5)
            )
        ]

        target = rng.randint(0, 12)

        expected = coin_change_recursive(
            values, target
        )

        for method in methods:

            assert method(
                values, target
            ) == expected

        combination = find_coin_combination(
            values, target
        )

        if expected == -1:

            assert combination is None

        else:

            assert sum(combination) == target

            assert len(combination) == expected

            assert all(
                coin in values
                for coin in combination
            )

        combinations = generate_coin_combinations(
            values, target
        )

        assert len(combinations) == (
            count_coin_combinations(
                values, target
            )
        )


    # Large Input Tests
    assert coin_change_dp(
        [1, 5, 10, 25], 10000
    ) == 400

    assert coin_change_optimized(
        [100, 200, 500], 1000000
    ) == 2000

    assert coin_change_optimized(
        [4, 6, 8], 100001
    ) == -1

    assert coin_change_bfs(
        [1, 5, 10], 1000
    ) == 100

    print("\nAll test cases passed!")


# Algorithm Explanation:
# Bottom-Up Dynamic Programming
#
# Step 1: Create a DP array of size amount + 1.
#
# Step 2: Initialize all values as amount + 1.
#
# Step 3: Set dp[0] = 0.
#
# Step 4: For each amount, examine every coin.
#
# Step 5: If the coin is not greater than
#         the current amount, update:
#
#         dp[current] = min(
#             dp[current],
#             dp[current - coin] + 1
#         )
#
# Step 6: Return dp[amount] if reachable.
#
# Step 7: Otherwise return -1.


# Complexity Analysis:
#
# A = target amount
# C = number of coin denominations
# M = smallest coin denomination
#
# Recursive Approach:
# Time: Exponential in recursion depth
# Auxiliary Space: O(A / M + 1)
#
# Memoization:
# Time: O(C * A)
# Auxiliary Space: O(A)
#
# Bottom-Up Dynamic Programming:
# Time: O(C * A)
# Auxiliary Space: O(A)
#
# Coin-First Dynamic Programming:
# Time: O(C * A)
# Auxiliary Space: O(A)
#
# Breadth-First Search:
# Expected Time: O(C * A)
# Auxiliary Space: O(A)
#
# GCD Optimization:
# DP Time: O(C * (A / gcd))
# Auxiliary Space: O(C + A / gcd)
# Additional preprocessing is required.
#
# Greedy Approach:
# Time: O(C log C)
# Auxiliary Space: O(C)
# Not guaranteed to produce optimal results.
#
# Coin Combination Counting:
# Time: O(C * A + C log C)
# Auxiliary Space: O(A + C)
# Under unit-cost arithmetic assumptions.
#
# Generating All Combinations:
# Output-dependent, potentially exponential.
#
# Algorithm Tracing:
# Time: O(C * A + A^2)
# Trace Storage: O(C * A + A^2)
#
# Input validation requires O(C) time.
# Empty denominations and zero amounts
# may require separate constant-time handling.


# Assumptions:
# Coins must be positive integers.
# Amount must be a nonnegative integer.
# Every denomination has unlimited supply.
# Duplicate denominations are supported.
# Zero amount requires zero coins.
# Impossible amounts return -1.
# Reconstruction returns None if impossible.
# Original input is not modified.
# Unique combinations ignore coin order.
# Ordered combinations consider coin order.
# Recursive methods have recursion limits.


# Recommended Interview Approach:
# Bottom-Up Dynamic Programming
# Time Complexity: O(C * A)
# Auxiliary Space: O(A)
