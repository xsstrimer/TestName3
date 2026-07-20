# Python Practice Exercises

A collection of small Python functions solving common practice problems: string checks, number theory, list processing, recursion, and basic algorithms. Each task is a standalone function that can be run independently.

## What's inside

- **Strings**: palindrome check, counting substring occurrences, counting a specific digit in a number
- **Numbers**: divisors, prime numbers up to 100, digit sum, digit product, minimum digit
- **Sequences**: powers of two up to a limit, Fibonacci-style step counting, unique value count, longest run of equal elements
- **Lists**: doubling negative values, checking strict ascending order, splitting into even/odd-indexed sums, index of the maximum value, values above the average
- **Recursion**: recursive sum from 1 to n
- **Random generation**: unique 4-character codes with specific prefix restrictions

## How to use

Each function is self-contained. Import the file and call the function you need:

```python
from workprojects import six, twelve, twentysix

six(1234)          # prints the digit sum
twelve([1, 2, 5])  # checks strict ascending order
```

Some functions read input directly from the console (`first`, `second`, `third`, `fourth`, `five`) and are meant to be run as standalone scripts.
