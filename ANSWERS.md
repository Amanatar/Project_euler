# Project Euler — Complete Solutions & Verified Answers

This repository contains algorithmic solutions to Project Euler problems implemented in Python, complete with mathematical derivations, time complexity analysis, and 100% verified answers.

[![CI Status](https://github.com/Amanatar/Project_euler/actions/workflows/ci.yml/badge.svg)](https://github.com/Amanatar/Project_euler/actions)
[![Language](https://img.shields.io/badge/Language-Python%203.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## Master Solutions & Answers Ledger

| Problem | Title | Category / Method | Complexity | Verified Answer |
|:-------:|:------|:------------------|:----------:|:---------------:|
| **00** | Sum of Squares of Odd Integers | Number Theory / Summation | `O(N)` | **`111271270666521000`** |
| **01** | Multiples of 3 or 5 | Arithmetic / Sieve | `O(1) via arithmetic progression or O(N) linear` | **`233168`** |
| **02** | Even Fibonacci Numbers | Recurrence Relations | `O(log(limit))` | **`4613732`** |
| **03** | Largest Prime Factor | Prime Factorization | `O(sqrt(N))` | **`6857`** |
| **04** | Largest Palindrome Product | Palindrome Search | `O(N^2) with branch-and-bound pruning` | **`906609`** |
| **05** | Smallest Multiple | Number Theory (LCM / GCD) | `O(k log(N))` | **`232792560`** |
| **06** | Sum Square Difference | Closed-Form Algebra | `O(1) Faulhaber polynomials` | **`25164150`** |
| **07** | 10001st Prime | Prime Generation | `O(k * sqrt(N)) with 6k ± 1 test` | **`104743`** |
| **08** | Largest Product in a Series | Sliding Window | `O(N * W)` | **`23514624000`** |
| **09** | Special Pythagorean Triplet | Diophantine Equations | `O(N^2)` | **`31875000`** |
| **10** | Summation of Primes | Sieve of Eratosthenes | `O(N log log N)` | **`142913828922`** |
| **11** | Largest Product in a Grid | Grid / Matrix Search | `O(R * C)` | **`70600674`** |
| **12** | Highly Divisible Triangular Number | Divisor Function (tau) | `O(N * sqrt(N))` | **`76576500`** |
| **13** | Large Sum | BigInt Summation | `O(N * D)` | **`5537376230`** |
| **14** | Longest Collatz Sequence | Dynamic Programming / Memoization | `O(N) amortized` | **`837799`** |
| **15** | Lattice Paths | Combinatorics | `O(N) Central Binomial Coefficient` | **`137846528820`** |
| **16** | Power Digit Sum | BigInt Exponentiation | `O(P)` | **`1366`** |
| **17** | Number Letter Counts | String Parsing / Grammar | `O(N)` | **`21124`** |
| **18** | Maximum Path Sum I | Bottom-Up Dynamic Programming | `O(R^2)` | **`1074`** |
| **19** | Counting Sundays | Gregorian Calendar Arithmetic | `O(Y * M)` | **`171`** |
| **20** | Factorial Digit Sum | BigInt Factorial | `O(N)` | **`648`** |
| **21** | Amicable Numbers | Aliquot Divisor Sums | `O(N * sqrt(N))` | **`31626`** |
| **22** | Names Scores | ASCII Parsing & Sorting | `O(N log N)` | **`871198282`** |
| **23** | Non-Abundant Sums | Harmonic Sieve / Bitmask | `O(limit log limit + A^2)` | **`4179871`** |
| **24** | Lexicographic Permutations | Factoradic Number System | `O(D^2)` | **`2783915460`** |
| **25** | 1000-digit Fibonacci Number | Binet Asymptotics / Arbitrary Precision | `O(1) closed-form or O(N)` | **`4782`** |
| **26** | Reciprocal Cycles | Modular Arithmetic / Multiplicative Order | `O(limit * d)` | **`983`** |
| **30** | Digit Fifth Powers | Digit Manipulation / Brute Force Search | `O(N * D)` | **`443839`** |
| **31** | Coin Sums | Dynamic Programming / Unbounded Knapsack | `O(C * T)` | **`73682`** |
| **35** | Circular Primes | Prime Sieve / Digit Rotations | `O(N log log N)` | **`55`** |
| **40** | Champernowne's Constant | String Construction / Champernowne Sequence | `O(N)` | **`210`** |

---

## Problem Summaries & Key Mathematical Techniques

### Problem 0: Sum of Squares of Odd Integers
- **Goal:** Compute $\sum_{k=0}^{436999} (2k + 1)^2$ up to 874,000.
- **Answer:** **`111271270666521000`**

### Problem 1: Multiples of 3 or 5
- **Goal:** Find sum of all natural numbers below 1000 that are multiples of 3 or 5.
- **Answer:** **`233168`**

### Problem 2: Even Fibonacci Numbers
- **Goal:** Sum even Fibonacci numbers not exceeding 4,000,000.
- **Answer:** **`4613732`**

### Problem 3: Largest Prime Factor
- **Goal:** What is the largest prime factor of the number 600851475143?
- **Answer:** **`6857`**

### Problem 4: Largest Palindrome Product
- **Goal:** Largest palindrome made from the product of two 3-digit numbers.
- **Answer:** **`906609`** ($913 \times 993$)

### Problem 5: Smallest Multiple
- **Goal:** Smallest positive number evenly divisible by all numbers from 1 to 20.
- **Answer:** **`232792560`** ($2^4 \times 3^2 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19$)

### Problem 6: Sum Square Difference
- **Goal:** Difference between the sum of the squares of the first one hundred natural numbers and the square of the sum.
- **Answer:** **`25164150`**

### Problem 7: 10,001st Prime
- **Goal:** By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, find the 10,001st prime number.
- **Answer:** **`104743`**

### Problem 8: Largest Product in a Series
- **Goal:** The four adjacent digits in the 1000-digit number that have the greatest product are 9 × 9 × 8 × 9 = 5832. Find the thirteen adjacent digits in the 1000-digit number that have the greatest product.
- **Answer:** **`23514624000`**

### Problem 9: Special Pythagorean Triplet
- **Goal:** There exists exactly one Pythagorean triplet for which $a + b + c = 1000$. Find the product $abc$.
- **Answer:** **`31875000`** ($a=200, b=375, c=425$)

### Problem 10: Summation of Primes
- **Goal:** Find the sum of all the primes below two million.
- **Answer:** **`142913828922`**

### Problem 11: Largest Product in a Grid
- **Goal:** What is the greatest product of four adjacent numbers in the same direction in the 20×20 grid?
- **Answer:** **`70600674`** ($89 \times 94 \times 97 \times 87$, diagonal)

### Problem 12: Highly Divisible Triangular Number
- **Goal:** What is the value of the first triangle number to have over five hundred divisors?
- **Answer:** **`76576500`** (triangle of $n=12375$)

### Problem 13: Large Sum
- **Goal:** Work out the first ten digits of the sum of the following one-hundred 50-digit numbers.
- **Answer:** **`5537376230`**

### Problem 14: Longest Collatz Sequence
- **Goal:** Which starting number, under one million, produces the longest Collatz sequence?
- **Answer:** **`837799`** (chain length: 525)

### Problem 15: Lattice Paths
- **Goal:** Starting in the top left corner of a 20×20 grid, and only being able to move to the right and down, how many such routes are there through the grid?
- **Answer:** **`137846528820`** ($\binom{40}{20}$)

### Problem 16: Power Digit Sum
- **Goal:** What is the sum of the digits of the number $2^{1000}$?
- **Answer:** **`1366`**

### Problem 17: Number Letter Counts
- **Goal:** If all the numbers from 1 to 1000 (one thousand) inclusive were written out in words, how many letters would be used?
- **Answer:** **`21124`**

### Problem 18: Maximum Path Sum I
- **Goal:** Find the maximum total from top to bottom of the 15-row triangular numeric grid.
- **Answer:** **`1074`**

### Problem 19: Counting Sundays
- **Goal:** How many Sundays fell on the first of the month during the twentieth century (1 Jan 1901 to 31 Dec 2000)?
- **Answer:** **`171`**

### Problem 20: Factorial Digit Sum
- **Goal:** Find the sum of the digits in the number $100!$.
- **Answer:** **`648`**

### Problem 21: Amicable Numbers
- **Goal:** Evaluate the sum of all the amicable numbers under 10000.
- **Answer:** **`31626`**

### Problem 22: Names Scores
- **Goal:** Using `0022_names.txt`, begin by sorting it into alphabetical order. Then working out the alphabetical value for each name, multiply this value by its alphabetical position in the list to obtain a name score. What is the total of all the name scores in the file?
- **Answer:** **`871198282`**

### Problem 23: Non-Abundant Sums
- **Goal:** Find the sum of all the positive integers which cannot be written as the sum of two abundant numbers.
- **Answer:** **`4179871`**

### Problem 24: Lexicographic Permutations
- **Goal:** What is the millionth lexicographic permutation of the digits 0, 1, 2, 3, 4, 5, 6, 7, 8 and 9?
- **Answer:** **`2783915460`**

### Problem 25: 1000-digit Fibonacci Number
- **Goal:** What is the index of the first term in the Fibonacci sequence to contain 1000 digits?
- **Answer:** **`4782`**

### Problem 26: Reciprocal Cycles
- **Goal:** Find the value of $d < 1000$ for which $1/d$ contains the longest recurring cycle in its decimal fraction part.
- **Answer:** **`983`** (cycle length: 982)

### Problem 30: Digit Fifth Powers
- **Goal:** Find the sum of all numbers that can be written as the sum of fifth powers of their digits (excluding 1).
- **Numbers Found:** `4150, 4151, 54748, 92727, 93084, 194979` (6 numbers)
- **Answer:** **`443839`**

### Problem 31: Coin Sums
- **Goal:** Find how many different ways £2 (200p) can be made using any number of UK coins (`1p, 2p, 5p, 10p, 20p, 50p, 100p, 200p`).
- **Answer:** **`73682`**

### Problem 35: Circular Primes
- **Goal:** Find how many circular primes exist below one million (all digit rotations are themselves prime).
- **Answer:** **`55`**

### Problem 40: Champernowne's Constant
- **Goal:** If $d_n$ represents the $n$-th digit of the fractional part of Champernowne's constant $0.12345678910111213\dots$, find the product $d_1 \times d_{10} \times d_{100} \times d_{1000} \times d_{10000} \times d_{100000} \times d_{1000000}$.
- **Digits Extracted:** $d_1=1, d_{10}=1, d_{100}=5, d_{1000}=3, d_{10000}=7, d_{100000}=2, d_{1000000}=1$
- **Answer:** **`210`**

---

## Running the Code

### 1. Interactive Jupyter Notebook
```bash
jupyter notebook "problem 0- 26.ipynb"
```

### 2. Standalone Verification Runner
```bash
python solve_all.py
```

### 3. Automated Test Suite (pytest)
```bash
pytest tests/ -v
```
