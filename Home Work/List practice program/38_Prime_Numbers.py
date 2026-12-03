# Generate all prime numbers up to a configurable limit.

try:
    limit = int(input("Generate primes up to: "))
except ValueError:
    print("Please enter a valid integer.")
    raise SystemExit(1)

if limit < 2:
    print("There are no prime numbers below 2.")
else:
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    for candidate in range(2, int(limit ** 0.5) + 1):
        if is_prime[candidate]:
            for multiple in range(candidate * candidate, limit + 1, candidate):
                is_prime[multiple] = False

    primes = [number for number, prime in enumerate(is_prime) if prime]
    print("Prime Numbers:", primes)
