"""Evidence for L582 (finite-word convergent completion).

Exhaustive materialization over every nonzero parity word of length 1..8
(502 words): compute the affine carry c_u, verify gcd(c_u, 3) = 1, solve
2^E == c_u (mod 3^O) by brute force over the 3-smooth order 2*3^(O-1),
lift E until E >= N+2 and 2^E > c_u, materialize n_E = (2^E - c_u)/3^O,
run the true T-orbit, and assert: the parity word matches u, the endpoint
after N steps is 2^(E-N), and the orbit reaches 1. Then the primitive-root
certificate at large O (O = 3039, the 4.3 construction's own prefix scale):
ord_{3^O}(2) = 2*3^(O-1) via the two proper-divisor power tests.

Exact integer arithmetic throughout; exit 0 = green.
"""

from __future__ import annotations

import sys
from itertools import product
from typing import Any


def carry(u: Any) -> Any:
    """c_u = sum over one-positions j of 3^(O - O(j) - 1) * 2^j."""
    odd_cnt = sum(u)
    c, seen = 0, 0
    for j, bit in enumerate(u):
        if bit:
            c += 3 ** (odd_cnt - seen - 1) * 2**j
            seen += 1
    return c, odd_cnt


def t_step(x: Any) -> Any:
    """Compute t step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def check_word(u: Any) -> None:
    """Check word."""
    N, (c, odd_cnt) = len(u), carry(u)
    if not (c % 3 != 0):
        raise AssertionError(f'carry not a unit: {u}')
    mod, order = 3**odd_cnt, 2 * 3 ** (odd_cnt - 1)
    # brute-force discrete log over the full (3-smooth) order
    e, pw = None, 1
    for k in range(order):
        if pw == c % mod:
            e = k
            break
        pw = pw * 2 % mod
    if not (e is not None):
        raise AssertionError(f'no discrete log: {u}')
    E = e
    while E < N + 2 or c >= 2**E:
        E += order
    n = (2**E - c) // 3**odd_cnt
    if not (n > 0 and (2**E - c) % 3**odd_cnt == 0):
        raise AssertionError(f'n_E not a positive integer: {u}')
    # run the true T-orbit through the prefix, checking the parity word
    x = n
    for j in range(N):
        if not (x % 2 == u[j]):
            raise AssertionError(f'parity mismatch at {j}: {u}')
        x = t_step(x)
    if not (x == 2 ** (E - N)):
        raise AssertionError(f'endpoint not a power of two: {u}')
    while x > 1:
        x = t_step(x)
    if not (x == 1):
        raise AssertionError(f'orbit did not reach 1: {u}')


def order_certificate(odd_cnt: int) -> None:
    """Ord_{3^O}(2) = 2*3^(O-1): the order divides phi = 2*3^(O-1), so it suffices that both maximal proper divisor powers miss 1."""
    mod = 3**odd_cnt
    if not (pow(2, 2 * 3 ** (odd_cnt - 1), mod) == 1):
        raise AssertionError('check failed: pow(2, 2 * 3 ** (O - 1), mod) == 1')
    if not (pow(2, 3 ** (odd_cnt - 1), mod) != 1):
        raise AssertionError('check failed: pow(2, 3 ** (O - 1), mod) != 1')
    if not (pow(2, 2 * 3 ** (odd_cnt - 2), mod) != 1):
        raise AssertionError('check failed: pow(2, 2 * 3 ** (O - 2), mod) != 1')


def main() -> None:
    """Run the evidence verification suite."""
    count = 0
    for N in range(1, 9):
        for u in product((0, 1), repeat=N):
            if sum(u) == 0:
                continue
            check_word(list(u))
            count += 1
    if not (count == 502):
        raise AssertionError(f'expected 502 nonzero words, saw {count}')
    print(
        f'[PASS] {count}/502 nonzero words of length 1..8: convergent '
        'positive-integer completion materialized, parity word and '
        'power-of-two endpoint verified, orbit reaches 1'
    )
    odd_cnt = 3039
    order_certificate(odd_cnt)
    print(
        f'[PASS] primitive-root certificate at O = {odd_cnt}: '
        'ord_{3^O}(2) = 2*3^(O-1) (both proper-divisor powers miss 1)'
    )
    print('all L582 checks passed')


if __name__ == '__main__':
    sys.exit(main())
