#!/usr/bin/env python3
"""Exact checker for the census-ceiling block (E0) on the route page.

Standalone, regenerate-on-demand; not run by main.py.  Exact integer
arithmetic only.  At the two closed cells (19,12) and (27,17) it
verifies, by direct enumeration over the deepest-shell domain:

  - the mod-8 identity (2|D) = (-1)^K and the diagonal tie
    A*v2 = K*v3 in F_2^m (m = number of odd prime blocks of D);
  - the twin-emptiness corollary: no odd y <= H with gcd(y, D) = 1
    has sig(y) in vm1 + <v2>  (equivalently sig(-y) in <v2>), where
    sig is the local Legendre signature and H = (D-1) >> ceil(log2 P),
    P = ord_D(2);
  - at (19,12) the factoring-free Jacobi shadow admits exactly 2 twin
    candidates ((2|D) = +1 there, so the condition is (-y|D) = 1)
    while the full signature layer admits 0 -- the signature ceiling
    is strictly stronger than its Jacobi shadow at that cell.

Exit 0 only if every recorded figure reproduces exactly.
"""

import sys


def factor_odd_squarefree(n):
    """Distinct odd prime factors; fails loudly on a square block (the
    per-block signature convention below assumes square-free D)."""
    fs, p = [], 3
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                raise ValueError(f"square block {p}^2: convention not covered")
            fs.append(p)
        p += 2
    if n > 1:
        fs.append(n)
    return fs


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def sig_bits(a, primes):
    return tuple(0 if legendre(a, p) == 1 else 1 for p in primes)


def xor(u, v):
    return tuple(x ^ y for x, y in zip(u, v))


def ord_mod(a, n):
    o, x = 1, a % n
    while x != 1:
        x = x * a % n
        o += 1
    return o


def jacobi(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def check_cell(A, K, expect_jacobi=None):
    D = abs(2 ** A - 3 ** K)
    primes = factor_odd_squarefree(D)
    m = len(primes)
    P = ord_mod(2, D)
    v = (P - 1).bit_length()  # ceil(log2 P) for P >= 2
    H = (D - 1) >> v
    v2, v3, vm1 = sig_bits(2, primes), sig_bits(3, primes), sig_bits(D - 1, primes)
    ok = True

    # (2|D) = (-1)^K via Jacobi, and the diagonal tie A*v2 = K*v3 in F_2^m
    ok &= jacobi(2, D) == (-1) ** K
    ok &= tuple((A % 2) * b % 2 for b in v2) == tuple((K % 2) * b % 2 for b in v3)

    # twin emptiness: sig(y) in vm1 + <v2> has no solution y odd <= H, gcd = 1
    span = {(0,) * m, v2}
    twin_targets = {xor(vm1, s) for s in span}
    elig2 = sum(
        1
        for y in range(1, H + 1, 2)
        if all(y % p for p in primes) and sig_bits(y, primes) in twin_targets
    )
    ok &= elig2 == 0

    line = (f"({A},{K}): D={D}={'*'.join(map(str, primes))} m={m} P={P} "
            f"H={H} elig2(twin)={elig2}")

    if expect_jacobi is not None:
        jm1 = jacobi(D - 1, D)
        two_d = jacobi(2, D)
        eligJ = sum(
            1
            for y in range(1, H + 1, 2)
            if all(y % p for p in primes) and jacobi(D - y, D) in (1, two_d)
        )
        ok &= (jm1, eligJ) == expect_jacobi
        line += f" jm1={jm1:+d} eligJ={eligJ}"

    print(line, "PASS" if ok else "FAIL")
    return ok


def main():
    ok = check_cell(19, 12, expect_jacobi=(1, 2))
    ok &= check_cell(27, 17)
    print(f"census_ceiling_check: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
