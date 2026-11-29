"""
Project Euler Problem 35: Circular Primes

The number, 197, is called a circular prime because all rotations of the digits:
197, 971, and 719, are themselves prime.

There are thirteen such primes below 100:
2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79, and 97.

How many circular primes are there below one million?
"""


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def rotations(num: int) -> list[int]:
    s = str(num)
    return [int(s[k:] + s[:k]) for k in range(len(s))]


def solve():
    total_prime = []
    circula_numb = 0

    for i in range(1, 1000000):
        if is_prime(i):
            rotations_list = rotations(i)
            # Check if ALL rotations of the number are prime
            if all(is_prime(r) for r in rotations_list):
                total_prime.append(i)
                circula_numb += 1

    print("Circular primes below 1,000,000:", total_prime)
    print("Count:", len(total_prime))
    print("Total circular primes below 1,000,000:", circula_numb)
    return circula_numb


if __name__ == "__main__":
    solve()
