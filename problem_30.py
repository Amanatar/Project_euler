"""
Project Euler Problem 30: Digit Fifth Powers

Surprisingly there are only three numbers that can be written as the sum of
fourth powers of their digits:
    1634 = 1^4 + 6^4 + 3^4 + 4^4
    8208 = 8^4 + 2^4 + 0^4 + 8^4
    9474 = 9^4 + 4^4 + 7^4 + 4^4
As 1 = 1^4 is not a sum it is not included.
The sum of these numbers is 1634 + 8208 + 9474 = 19316.

Find the sum of all the numbers that can be written as the sum of fifth powers of their digits.
"""


def solve():
    count = 0
    found_numbers = []
    total_sum = 0

    for i in range(2, 1000000):
        a = str(i)
        digit_sum = 0

        for digit in a:
            digit_sum += int(digit) ** 5

        if digit_sum == i:
            count += 1
            found_numbers.append(i)
            total_sum += i

    print("Numbers found:", found_numbers)
    print("Count:", count)
    print("Total sum:", total_sum)
    return total_sum


if __name__ == "__main__":
    solve()
