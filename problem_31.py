"""
Project Euler Problem 31: Coin Sums

In the United Kingdom the currency is made up of pound (£) and pence (p).
There are eight coins in general circulation:
1p, 2p, 5p, 10p, 20p, 50p, £1 (100p), and £2 (200p).

How many different ways can £2 be made using any number of coins?
"""


def solve():
    coin = [1, 2, 5, 10, 20, 50, 100, 200]
    target = 200

    ways = [0] * (target + 1)
    ways[0] = 1

    for c in coin:
        for i in range(c, target + 1):
            ways[i] += ways[i - c]

    print("Total ways to make 200p:", ways[target])
    return ways[target]


if __name__ == "__main__":
    solve()
