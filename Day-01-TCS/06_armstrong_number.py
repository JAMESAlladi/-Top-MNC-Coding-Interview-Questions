# Company: TCS (Interview Practice)
# Question 06: Armstrong Number
# Difficulty: Easy

# Problem Statement:
# Write a Python program to check whether
# a given integer is an Armstrong number.

# Example:
# Input: 153
# Output: True


# Method 1: Using String Conversion
def is_armstrong(number):
    if number < 0:
        return False

    digits = str(number)
    power = len(digits)

    total = sum(int(digit) ** power for digit in digits)

    return total == number


# Method 2: Using a While Loop
def armstrong_using_loop(number):
    if number < 0:
        return False

    original = number
    power = len(str(number))
    total = 0

    while number > 0:
        digit = number % 10
        total += digit ** power
        number //= 10

    return total == original


# Sample Inputs and Outputs
print("153 is Armstrong:", is_armstrong(153))
print("370 is Armstrong:", is_armstrong(370))
print("123 is Armstrong:", is_armstrong(123))
print("9474 is Armstrong:", armstrong_using_loop(9474))


# Test Cases
for check in (is_armstrong, armstrong_using_loop):
    assert check(153) == True
    assert check(370) == True
    assert check(371) == True
    assert check(407) == True
    assert check(9474) == True
    assert check(123) == False
    assert check(100) == False
    assert check(0) == True
    assert check(5) == True
    assert check(-153) == False

print("All test cases passed!")


# Explanation:
# Step 1: Count the number of digits.
# Step 2: Extract each digit.
# Step 3: Raise each digit to the calculated power.
# Step 4: Add all the calculated values.
# Step 5: Compare the total with the original number.

# Time Complexity: O(d)
# Space Complexity: O(d)

# d represents the number of digits.
# Complexity assumes constant-cost arithmetic.
# Both methods use string conversion to count digits.
