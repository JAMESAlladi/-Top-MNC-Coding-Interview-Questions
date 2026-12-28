# Company: Accenture (Interview Practice)
# Day 04 - Question 02
# Question: Check Leap Year
# Difficulty: Easy

# Problem Statement:
# Determine whether a given year is a leap year
# using Gregorian calendar rules.

import calendar


# Method 1: Using Conditional Statements
def is_leap_year(year):
    if year % 400 == 0:
        return True

    elif year % 100 == 0:
        return False

    elif year % 4 == 0:
        return True

    else:
        return False


# Method 2: Using Boolean Operators
def is_leap_year_boolean(year):
    return (
        year % 400 == 0
        or (year % 4 == 0 and year % 100 != 0)
    )


# Method 3: Using Nested Conditions
def is_leap_year_nested(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True

            return False

        return True

    return False


# Method 4: Using Python Calendar Module
def is_leap_year_calendar(year):
    return calendar.isleap(year)


# Method 5: Using Lambda Function
is_leap_year_lambda = lambda year: (
    year % 4 == 0
    and (year % 100 != 0 or year % 400 == 0)
)


# Additional Function:
# Find All Leap Years Within a Range
def find_leap_years(start_year, end_year):
    return [
        year
        for year in range(start_year, end_year + 1)
        if is_leap_year_boolean(year)
    ]


# Additional Function:
# Calculate Number of Days in a Year
def days_in_year(year):
    return 366 if is_leap_year(year) else 365


# Sample Inputs and Outputs
year = 2024

print("Given Year:", year)

print("Using Conditional Statements:",
      is_leap_year(year))

print("Using Boolean Operators:",
      is_leap_year_boolean(year))

print("Using Nested Conditions:",
      is_leap_year_nested(year))

print("Using Calendar Module:",
      is_leap_year_calendar(year))

print("Using Lambda Function:",
      is_leap_year_lambda(year))

print("Leap Years Between 2000 and 2025:",
      find_leap_years(2000, 2025))

print("Number of Days:", days_in_year(year))


# Test Cases
for check_leap_year in (
    is_leap_year,
    is_leap_year_boolean,
    is_leap_year_nested,
    is_leap_year_calendar,
    is_leap_year_lambda
):
    assert check_leap_year(2024) is True
    assert check_leap_year(2023) is False
    assert check_leap_year(2000) is True
    assert check_leap_year(1900) is False
    assert check_leap_year(2100) is False
    assert check_leap_year(2400) is True
    assert check_leap_year(2028) is True
    assert check_leap_year(2027) is False
    assert check_leap_year(1600) is True
    assert check_leap_year(1800) is False
    assert check_leap_year(1) is False
    assert check_leap_year(4) is True


# Range Test Cases
assert find_leap_years(2020, 2030) == [
    2020, 2024, 2028
]

assert find_leap_years(2021, 2023) == []
assert find_leap_years(2024, 2024) == [2024]
assert find_leap_years(2025, 2020) == []


# Days in Year Test Cases
assert days_in_year(2024) == 366
assert days_in_year(2023) == 365
assert days_in_year(1900) == 365
assert days_in_year(2000) == 366

print("All test cases passed!")


# Algorithm Explanation:
# Step 1: Accept a year as input.
# Step 2: Check divisibility by 400.
# Step 3: Check divisibility by 100.
# Step 4: Check divisibility by 4.
# Step 5: Return True or False.


# Complexity Analysis:

# Method 1 - Conditional Statements:
# Time Complexity: O(1)
# Space Complexity: O(1)

# Method 2 - Boolean Operators:
# Time Complexity: O(1)
# Space Complexity: O(1)

# Method 3 - Nested Conditions:
# Time Complexity: O(1)
# Space Complexity: O(1)

# Method 4 - Calendar Module:
# Time Complexity: O(1)
# Space Complexity: O(1)

# Method 5 - Lambda Function:
# Time Complexity: O(1)
# Space Complexity: O(1)

# Range Function:
# Time Complexity: O(n)
# Output Space Complexity: O(k)
# n = number of years examined
# k = number of leap years returned

# Assumptions:
# Input is a positive integer year.
# Gregorian calendar rules are used.
# Complexity assumes fixed-size integer arithmetic.

# Recommended Interview Approach:
# Boolean Operators or Conditional Statements
