# Remove prime values from a list using square-root trial division.

from math import isqrt


def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    for divisor in range(3, isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False
    return True


numbers = list(range(1, 21))
non_primes = [number for number in numbers if not is_prime(number)]

print("Original List:", numbers)
print("After Removing Primes:", non_primes)
