"""Claim-local exact factorization: deterministic Miller-Rabin plus
Pollard rho with a deterministic parameter schedule. Integers only."""

from math import gcd

# Deterministic Miller-Rabin with the 13-prime base set is a primality
# PROOF below this bound (Sorenson-Webster).
MR_LIMIT = 3_317_044_064_679_887_385_961_981
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_prime(m: int) -> bool:
    """Deterministic Miller-Rabin, valid for all m < MR_LIMIT."""
    assert m < MR_LIMIT, 'outside deterministic Miller-Rabin range'
    if m < 2:
        return False
    for q in MR_BASES:
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def _rho_factor(m: int) -> int:
    """One nontrivial factor of an odd composite m (deterministic
    schedule over the polynomial constant c)."""
    for c in range(1, 1000):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % m
            y = (y * y + c) % m
            y = (y * y + c) % m
            d = gcd(abs(x - y), m)
        if d != m:
            return d
    raise ArithmeticError(f'rho schedule exhausted on {m}')


def factorize(m: int) -> dict[int, int]:
    """Complete factorization of |m| as {prime: exponent}; m != 0."""
    assert m != 0, 'zero has no factorization'
    m = abs(m)
    factors: dict[int, int] = {}
    stack = [m] if m > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if v % 2 == 0:
            factors[2] = factors.get(2, 0) + 1
            stack.append(v // 2)
            continue
        if is_prime(v):
            factors[v] = factors.get(v, 0) + 1
            continue
        d = _rho_factor(v)
        stack.extend((d, v // d))
    return factors
