"""Claim-local exact number theory: factorization, orders, symbols.

Everything is exact integer arithmetic — no floats, no probabilistic
answers. Primality is deterministic Miller-Rabin (13 witnesses, valid
below 3.3 * 10^24, asserted); factorization is trial stripping of tiny
primes plus Pollard rho with a deterministic parameter schedule.
"""

from math import gcd

# deterministic Miller-Rabin bound for the 13-witness base set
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


def pollard_rho(m: int) -> int:
    """One nontrivial factor of an odd composite m (deterministic schedule)."""
    if m % 2 == 0:
        return 2
    for c in range(1, 200):
        x, y, d = 2, 2, 1
        while d == 1:
            x = (x * x + c) % m
            y = (y * y + c) % m
            y = (y * y + c) % m
            d = gcd(abs(x - y), m)
        if d != m:
            return d
    raise RuntimeError(f'pollard_rho failed on {m}')


def factorize(m: int) -> dict[int, int]:
    """Full prime factorization {p: v_p(m)} of m >= 1, exact."""
    assert m >= 1
    out: dict[int, int] = {}
    for q in (2, 3, 5, 7, 11, 13):
        while m % q == 0:
            out[q] = out.get(q, 0) + 1
            m //= q
    stack = [m] if m > 1 else []
    while stack:
        t = stack.pop()
        if t == 1:
            continue
        if is_prime(t):
            out[t] = out.get(t, 0) + 1
            continue
        d = pollard_rho(t)
        stack.append(d)
        stack.append(t // d)
    return out


def mult_order(a: int, p: int, fac_p1: dict[int, int]) -> int:
    """ord_p(a) for prime p not dividing a, given the factorization of p - 1."""
    order = p - 1
    for q, e in fac_p1.items():
        for _ in range(e):
            if pow(a, order // q, p) == 1:
                order //= q
            else:
                break
    return order


def legendre(a: int, p: int) -> int:
    """Legendre symbol (a|p) for an odd prime p not dividing a."""
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1
