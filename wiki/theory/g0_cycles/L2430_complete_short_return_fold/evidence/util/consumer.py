"""Exact finite necessary conditions and the unresolved short-class remainder."""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt

from util.checks import require


@lru_cache(None)
def label_count(w: tuple[int, ...]) -> int:
    """Count every full decoration of one binary factor."""
    x, y, z = (1, 1, 1)
    for down in reversed(w):
        if down:
            x, y, z = (3 * (x + z), 3 * z, 0)
        else:
            x, y, z = (x + y, x, x)
    return x + (1 if w[0] else 3) * y


def sharp_spacing(n: int, c: int) -> tuple[F, int]:
    """Find the strongest directly tested context-spacing lower bound."""
    last = F(0)
    last_l = 0
    for ell in range(1, 100):
        factors = {
            tuple((r + (j + 1) * c) // n - (r + j * c) // n for j in range(ell))
            for r in {-j * c % n for j in range(ell + 1)}
        }
        count = sum(label_count(w) for w in factors)
        if count >= n:
            break
        last = F(27, 4) * 3 ** (2 * ell + min(map(sum, factors)))
        last_l = ell
    return (last, last_l)


def log_bounds(b: int, terms: int = 180) -> tuple[F, F]:
    """Enclose log((b+1)/(b-1)) by its positive atanh series."""
    s = sum((F(2, (2 * j + 1) * b ** (2 * j + 1)) for j in range(terms)), F(0))
    err = F(2 * b, (2 * terms + 1) * (b * b - 1) * b ** (2 * terms))
    return (s, s + err)


def farey_interval(lo: F, hi: F, cap: int) -> Iterator[tuple[int, int]]:
    """Enumerate all reduced fractions in an interval through a denominator cap.

    Use jumped Stern--Brocot traversal for an interval strictly inside (0,1).
    """
    stack = [(0, 1, 1, 1)]
    while stack:
        a, b, c, d = stack.pop()
        while b + d <= cap:
            p, q = (a + c, b + d)
            if p * lo.denominator < lo.numerator * q:
                num = lo.numerator * b - lo.denominator * a
                den = lo.denominator * c - lo.numerator * d
                if den <= 0:
                    break
                k = (num - 1) // den
                k = min(k, (cap - b) // d)
                require(k >= 1, 'k >= 1')
                a, b = (a + k * c, b + k * d)
            elif p * hi.denominator > hi.numerator * q:
                num = hi.denominator * c - hi.numerator * d
                den = hi.numerator * b - hi.denominator * a
                if den <= 0:
                    break
                k = (num - 1) // den
                k = min(k, (cap - d) // b)
                require(k >= 1, 'k >= 1')
                c, d = (c + k * a, d + k * b)
            else:
                yield (p, q)
                stack.append((p, q, c, d))
                c, d = (p, q)


def threshold(ell: int) -> int:
    """Round the full context bound upward exactly."""
    return isqrt((17 * (ell + 1)) ** 2 * 15**ell // 2**ell) + 1


def spacing(ell: int) -> F:
    """Return the uniform minimum bound forced by a repeated context."""
    return F(27, 4) * 3 ** (2 * ell + 9 * ell // 22)


def finite_bridge() -> None:
    """Recompute the entire declared finite range and its unresolved remainder."""
    log2lo, log2hi = log_bounds(3)
    log3lo, log3hi = log_bounds(2)
    alo, ahi = (2 * log3lo - 3 * log2hi, 2 * log3hi - 3 * log2lo)
    blo, bhi = (2 * log2lo - log3hi, 2 * log2hi - log3lo)
    beta_lo, beta_hi = (alo / bhi, ahi / blo)
    candidates = set()
    for lo, hi in [
        (F(1, 3), F(2, 5)),
        (F(17, 43), F(21, 50)),
        (beta_lo, beta_hi + F(1, 100)),
    ]:
        got = set(farey_interval(lo, hi, 120))
        want = {
            (a, b)
            for b in range(1, 121)
            for a in range(1, b)
            if gcd(a, b) == 1 and lo <= F(a, b) <= hi
        }
        require(got == want, 'got == want')
    for n in range(1, threshold(1)):
        for c in range(1, n):
            if 9 * n < 22 * c and 2 * c < n and (gcd(c, n) == 1):
                candidates.add((c, n))
    for ell in range(1, 24):
        low, high = (threshold(ell), threshold(ell + 1) - 1)
        hi = beta_hi + F(5, 6) / (blo * spacing(ell))
        found = {
            (c, n)
            for c, n in farey_interval(beta_lo, hi, high)
            if low <= n and 9 * n < 22 * c and (2 * c < n)
        }
        candidates.update(found)
    survivors = []
    for c, n in candidates:
        lam_lo, lam_hi = (c * blo - n * ahi, c * bhi - n * alo)
        if lam_hi <= 0:
            continue
        require(lam_lo > 0, 'lam_lo > 0')
        K = 2 * n + c
        cap = F(K, 3) / lam_lo
        lengths = [ell for ell in range(1, 40) if threshold(ell) <= n]
        low = max([F(27 * (n - 1), 4), F(33)] + [spacing(ell) for ell in lengths])
        if cap >= low:
            survivors.append(
                (cap.numerator // cap.denominator, n, c, max(lengths, default=0))
            )
    print('candidate count', len(candidates), 'survivors', len(survivors))
    sharp_survivors = []
    for cap, n, c, _ell in survivors:
        low, ll = sharp_spacing(n, c)
        if cap >= low:
            sharp_survivors.append((cap, n, c, ll))
    print('sharp survivors', len(sharp_survivors))
    require(len(candidates) == 10379, 'complete finite candidate count')
    require(len(survivors) == 5025, 'coarse finite survivor count')
    require(len(sharp_survivors) == 90, 'sharp finite survivor count')
    require(
        max(sharp_survivors) == (984572810980, 79080, 32377, 8),
        'largest surviving minimum cap and its exact row',
    )
    print('largest unresolved row', max(sharp_survivors))
