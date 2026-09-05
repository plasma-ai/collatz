"""Evidence for L582 (finite-word convergent completion).

Exhaustive materialisation over every nonzero parity word of length 1..8
(502 words): compute the affine carry c_u, verify gcd(c_u, 3) = 1, solve
2^E == c_u (mod 3^O) by brute force over the 3-smooth order 2*3^(O-1),
lift E until E >= N+2 and 2^E > c_u, materialise n_E = (2^E - c_u)/3^O,
run the true T-orbit, and assert: the parity word matches u, the endpoint
after N steps is 2^(E-N), and the orbit reaches 1. Then the primitive-root
certificate at large O (O = 3039, the 4.3 construction's own prefix scale):
ord_{3^O}(2) = 2*3^(O-1) via the two proper-divisor power tests.

Exact integer arithmetic throughout; exit 0 = green.
"""

import sys
from itertools import product


def carry(u):
    """c_u = sum over one-positions j of 3^(O - O(j) - 1) * 2^j."""
    O = sum(u)
    c, seen = 0, 0
    for j, bit in enumerate(u):
        if bit:
            c += 3 ** (O - seen - 1) * 2 ** j
            seen += 1
    return c, O


def t_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def check_word(u):
    N, (c, O) = len(u), carry(u)
    assert c % 3 != 0, f"carry not a unit: {u}"
    mod, order = 3 ** O, 2 * 3 ** (O - 1)
    # brute-force discrete log over the full (3-smooth) order
    e, pw = None, 1
    for k in range(order):
        if pw == c % mod:
            e = k
            break
        pw = pw * 2 % mod
    assert e is not None, f"no discrete log: {u}"
    E = e
    while E < N + 2 or 2 ** E <= c:
        E += order
    n = (2 ** E - c) // 3 ** O
    assert n > 0 and (2 ** E - c) % 3 ** O == 0, f"n_E not a positive integer: {u}"
    # run the true T-orbit through the prefix, checking the parity word
    x = n
    for j in range(N):
        assert x % 2 == u[j], f"parity mismatch at {j}: {u}"
        x = t_step(x)
    assert x == 2 ** (E - N), f"endpoint not a power of two: {u}"
    while x > 1:
        x = t_step(x)
    assert x == 1, f"orbit did not reach 1: {u}"


def order_certificate(O):
    """ord_{3^O}(2) = 2*3^(O-1): the order divides phi = 2*3^(O-1), so it
    suffices that both maximal proper divisor powers miss 1."""
    mod = 3 ** O
    assert pow(2, 2 * 3 ** (O - 1), mod) == 1
    assert pow(2, 3 ** (O - 1), mod) != 1
    assert pow(2, 2 * 3 ** (O - 2), mod) != 1


def main():
    count = 0
    for N in range(1, 9):
        for u in product((0, 1), repeat=N):
            if sum(u) == 0:
                continue
            check_word(list(u))
            count += 1
    assert count == 502, f"expected 502 nonzero words, saw {count}"
    print(f"[PASS] {count}/502 nonzero words of length 1..8: convergent "
          "positive-integer completion materialised, parity word and "
          "power-of-two endpoint verified, orbit reaches 1")
    O = 3039
    order_certificate(O)
    print(f"[PASS] primitive-root certificate at O = {O}: "
          "ord_{3^O}(2) = 2*3^(O-1) (both proper-divisor powers miss 1)")
    print("all L582 checks passed")


if __name__ == "__main__":
    sys.exit(main())
