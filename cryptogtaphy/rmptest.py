import random

def is_probably_prime(n, k=5):
    """
    Miller-Rabin primality test.
    Returns True if n is probably prime, False if definitely composite.
    k = number of testing rounds (higher = more accurate)
    """
    # ---- Step 0: Input validation ----
    if not isinstance(n, int):
        raise TypeError(f"n must be integer, got {type(n).__name__}")
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:  # even numbers > 2 are not prime
        return False

    # ---- Step 1: write n-1 as 2^r * d ----
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    # ---- Step 2: perform k rounds ----
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)   # a^d % n
        if x == 1 or x == n - 1:
            continue

        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False  # definitely composite
    return True  # probably prime
