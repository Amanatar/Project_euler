"""
Project Euler Problem 40: Champernowne's Constant

An irrational decimal fraction is created by concatenating the positive integers:
0.123456789101112131415161718192021...

It can be seen that the 12th digit of the fractional part is 1.
If d_n represents the nth digit of the fractional part, find the value of the following expression:
d_1 × d_10 × d_100 × d_1000 × d_10000 × d_100000 × d_1000000
"""

def solve():
    s = ""
    i = 1
    while len(s) < 1000000:
        s += str(i)
        i += 1

    d_1 = int(s[0])
    d_10 = int(s[9])
    d_100 = int(s[99])
    d_1000 = int(s[999])
    d_10000 = int(s[9999])
    d_100000 = int(s[99999])
    d_1000000 = int(s[999999])

    product = d_1 * d_10 * d_100 * d_1000 * d_10000 * d_100000 * d_1000000

    print(f"d_1: {d_1}, d_10: {d_10}, d_100: {d_100}, d_1000: {d_1000}, d_10000: {d_10000}, d_100000: {d_100000}, d_1000000: {d_1000000}")
    print("Product of digits:", product)
    return product

if __name__ == "__main__":
    solve()
