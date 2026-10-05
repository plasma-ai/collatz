"""Claim-local word calculus for L375 (necklace coprimality and the
loophole cells).

Words are tuples of positive integers -- the 2-adic step exponents of
the exact (3x+1)/2^e dynamics.  Everything is exact integer
arithmetic; no floats anywhere.  The letter convention here (words of
valuations) is claim-local and distinct from the parity-word
convention of ``tools.core.words``; the shared package supplies only
the harness.
"""

from math import gcd


def wsum(w):
    """E(w): the total 2-adic exponent of the word."""
    return sum(w)


def rho(w):
    """The Bohm-Sontacchi numerator, front recursion:
    rho(()) = 0, rho((e,) + t) = 3^len(t) + 2^e * rho(t).
    Equals SUM_{i<k} 3^(k-1-i) 2^(E_i) with E_i the letter prefix
    sums."""
    r = 0
    for i, e in enumerate(reversed(w)):
        # reversed: at step i the tail has length i
        r = 3 ** i + 2 ** e * r
    return r


def D(w):
    """The cycle denominator D(w) = 2^E(w) - 3^len(w)."""
    return 2 ** wsum(w) - 3 ** len(w)


def X(u, v):
    """The Wronskian X(u, v) = rho(u) D(v) - rho(v) D(u)."""
    return rho(u) * D(v) - rho(v) * D(u)


def mech(p, q):
    """The lower Christoffel (mechanical) word of slope p/q:
    letters e_i = floor((i+1)p/q) - floor(ip/q), i = 0..q-1."""
    return tuple((i + 1) * p // q - i * p // q for i in range(q))


def reduced_slopes(qmax):
    """All reduced slopes (p, q) with 0 < q <= p <= 2q and q <= qmax,
    the domain of the Christoffel coprimality law."""
    return [(p, q) for q in range(1, qmax + 1)
            for p in range(q, 2 * q + 1) if gcd(p, q) == 1]


def farey_parents(p, q):
    """The Farey parent pair (p1, q1), (p2, q2) of a reduced slope
    strictly inside (1, 2): p2*q1 - p1*q2 = 1, p = p1 + p2,
    q = q1 + q2.  q2 is the unique inverse of -p mod q in 1..q-1."""
    q2 = pow(-p, -1, q)
    p2 = (1 + p * q2) // q
    return (p - p2, q - q2), (p2, q2)


def tree_pairs(depth):
    """All Stern-Brocot word pairs up to the given tree depth:
    root ((1,), (2,)), left (u, v) -> (u, u + v), right
    (u, v) -> (u + v, v)."""
    level = [((1,), (2,))]
    pairs = list(level)
    for _ in range(depth):
        level = [pair for u, v in level
                 for pair in ((u, u + v), (u + v, v))]
        pairs.extend(level)
    return pairs


def chain(w, x):
    """Run the exact chain x -> (3x+1)/2^e along w.  Returns the end
    value, or None if some step fails exact division."""
    for e in w:
        num = 3 * x + 1
        if num % 2 ** e:
            return None
        x = num // 2 ** e
    return x
