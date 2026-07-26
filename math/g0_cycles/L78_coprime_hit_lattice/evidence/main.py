#!/usr/bin/env python3
"""Machine evidence for L78 (coprime hit lattice).

What this checks
----------------
For every prime p not dividing 6 below a bound P, and every coprime
pair (n, k) with 1 <= n, k < NK such that p | 2^n - 3^k (a "coprime
hit"):

  (ii)  For several Bezout complements (s, t) with n*t + k*s = 1, the
        element 2^s 3^t mod p generates H = <2, 3> and its order
        equals |H| = lcm(ord_p 2, ord_p 3) = [Z^2 : L_p].
  (iii) m = ord_p(2^n) = ord_p(3^k) = ord_p(2)/gcd(n, ord_p 2)
        = ord_p(3)/gcd(k, ord_p 3), and m | gcd(ord_p 2, ord_p 3).
  (v-d) The lam1-dichotomy at the hit vector: ||(n,-k)||^2 >= lam1^2,
        and when equal, lam2^2 * ||(n,-k)||^2 >= |H|^2.

Independently, for EVERY prime p not dividing 6 below P (no hit
needed; clauses (iv)/(v) are unconditional):

  (lat) A Hermite-form basis {(o2, 0), (c, d)} of the exponent
        lattice L_p is built from scratch; both vectors are verified
        members and o2 * d = lcm(o2, o3) = |H| (covolume = index =
        |H|, an exact instance of the L73 dictionary).
  (v)   Integer Lagrange-Gauss reduction (provably attains both
        successive minima in dimension 2) yields exact lam1^2,
        lam2^2; check |H|^2 <= lam1^2 * lam2^2 and the certified
        sufficient form lam1^2 * lam2^2 * 355^2 <= 16 * |H|^2 * 113^2
        of lam1*lam2 <= (4/pi)|H| (using pi < 355/113); sup-norm:
        a nonzero (a, b) in L_p with max(|a|,|b|) <= floor(sqrt(|H|))
        exists (exhaustive box search).
  (iv)  Every nonzero member (a, b) of the search box yields the
        claimed relation shape: a positive integer N divisible by p
        with N < 6^max(|a|,|b|), mixed-sign shape when a*b <= 0,
        same-sign shape when a*b > 0.

Mutation legs (checker liveness):
  A. Some hit has ord_p(2) < |H|  (so <2> alone is a proper subgroup:
     the Bezout collapse is not vacuous).
  B. Some box relation has N >= 2^max(|a|,|b|)  (the 6^max bound
     cannot be tightened to 2^max).
  C. Some hit has lcm(ord 2, ord 3) != gcd(ord 2, ord 3)  (the lcm in
     (ii) cannot be weakened to the gcd).
  D. Some hit with |H| even: the non-complement (2s, 2t) (determinant
     2) fails to generate H  (the determinant-1 hypothesis is
     load-bearing).

Exit 0 = all checks green.  Deterministic; stdlib only.

Runtime: --quick (p < 300, n, k < 40) ~0.05 s; full (default;
p < 800, n, k < 60) ~0.1 s.
"""

import argparse
import math
import sys

CHECKS = {"hit": 0, "lattice": 0, "shape": 0}
MUTATIONS = {"A": 0, "B": 0, "C": 0, "D": 0}


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def primes_below(limit):
    sieve = bytearray([1]) * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(limit) if sieve[i]]


def factorize(m):
    fs = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            fs[d] = fs.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        fs[m] = fs.get(m, 0) + 1
    return fs


def order_mod(x, p, pm1_factors):
    e = p - 1
    for q in pm1_factors:
        while e % q == 0 and pow(x, e // q, p) == 1:
            e //= q
    return e


def xgcd(a, b):
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b:
        q, a, b = a // b, b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0


def lagrange_gauss(u, v):
    """Exact reduction in dim 2; returns (u, v) with |u| <= |v|
    attaining both successive minima."""

    def n2(w):
        return w[0] * w[0] + w[1] * w[1]

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    while True:
        if n2(v) < n2(u):
            u, v = v, u
        nu = n2(u)
        d = dot(u, v)
        # nearest integer to d/nu (nu > 0)
        m = (2 * d + nu) // (2 * nu)
        if m == 0:
            return u, v
        v = (v[0] - m * u[0], v[1] - m * u[1])


def run(P, NK):
    for p in primes_below(P):
        if p in (2, 3):
            continue
        pm1_factors = list(factorize(p - 1))
        o2 = order_mod(2, p, pm1_factors)
        o3 = order_mod(3, p, pm1_factors)
        H = o2 * o3 // math.gcd(o2, o3)  # lcm

        # (lat) Hermite-form basis of L_p from scratch.
        d = next(
            b for b in range(1, o3 + 1) if pow(pow(3, b, p), o2, p) == 1
        )
        inv3d = pow(pow(3, d, p), -1, p)
        c = next(cc for cc in range(o2) if pow(2, cc, p) == inv3d)
        if (pow(2, o2, p) != 1) or (pow(2, c, p) * pow(3, d, p)) % p != 1:
            fail(f"p={p}: basis vector not in L_p")
        if o2 * d != H:
            fail(f"p={p}: covolume o2*d={o2 * d} != |H|={H}")

        # (v) exact successive minima by reduction.
        u, v = lagrange_gauss((o2, 0), (c, d))
        N1 = u[0] * u[0] + u[1] * u[1]
        N2 = v[0] * v[0] + v[1] * v[1]
        if H * H > N1 * N2:
            fail(f"p={p}: Hadamard lower bound |H|^2 <= lam1^2*lam2^2")
        if N1 * N2 * 355 * 355 > 16 * H * H * 113 * 113:
            fail(f"p={p}: Minkowski second-theorem bound (certified pi)")

        # (v) sup-norm witness + (iv) shapes over the search box.
        r = math.isqrt(H)
        sup_witness = False
        for a in range(-r, r + 1):
            for b in range(-r, r + 1):
                if (a, b) == (0, 0):
                    continue
                if (pow(2, a % o2, p) * pow(3, b % o3, p)) % p != 1:
                    continue
                sup_witness = True
                s = max(abs(a), abs(b))
                if a * b > 0:
                    N = 2 ** abs(a) * 3 ** abs(b) - 1
                else:
                    N = abs(2 ** abs(a) - 3 ** abs(b))
                if N <= 0 or N % p != 0 or N >= 6**s:
                    fail(f"p={p}: relation shape at (a,b)=({a},{b})")
                if N >= 2**s:
                    MUTATIONS["B"] += 1
                CHECKS["shape"] += 1
        if not sup_witness:
            fail(f"p={p}: no sup-norm vector within floor(sqrt(|H|))={r}")
        CHECKS["lattice"] += 1

        # Coprime hits: (ii), (iii), (v-d), mutations A/C/D.
        rem2 = [pow(2, n, p) for n in range(NK)]
        rem3 = [pow(3, k, p) for k in range(NK)]
        for n in range(1, NK):
            for k in range(1, NK):
                if math.gcd(n, k) != 1 or rem2[n] != rem3[k]:
                    continue
                _, x, y = xgcd(n, k)  # n*x + k*y = 1 (gcd is 1)
                t0, s0 = x, y
                for shift in (-1, 0, 1):
                    s, t = s0 + shift * n, t0 - shift * k
                    if n * t + k * s != 1:
                        fail(f"p={p},(n,k)=({n},{k}): bad complement")
                    gel = (pow(2, s % o2, p) * pow(3, t % o3, p)) % p
                    if order_mod(gel, p, pm1_factors) != H:
                        fail(
                            f"p={p},(n,k)=({n},{k}): generator order "
                            f"!= |H| at complement shift {shift}"
                        )
                m = order_mod(rem2[n], p, pm1_factors)
                if m != order_mod(rem3[k], p, pm1_factors):
                    fail(f"p={p},(n,k)=({n},{k}): unequal hit orders")
                if m != o2 // math.gcd(n, o2) or m != o3 // math.gcd(k, o3):
                    fail(f"p={p},(n,k)=({n},{k}): power-order formula")
                if math.gcd(o2, o3) % m != 0:
                    fail(f"p={p},(n,k)=({n},{k}): m does not divide gcd")
                norm2 = n * n + k * k
                if norm2 < N1:
                    fail(f"p={p},(n,k)=({n},{k}): hit shorter than lam1")
                if norm2 == N1 and N2 * norm2 < H * H:
                    fail(f"p={p},(n,k)=({n},{k}): lam2 dichotomy bound")
                if o2 < H:
                    MUTATIONS["A"] += 1
                if H != math.gcd(o2, o3):
                    MUTATIONS["C"] += 1
                if H % 2 == 0:
                    s2, t2 = 2 * s0, 2 * t0  # determinant-2 non-complement
                    gel2 = (pow(2, s2 % o2, p) * pow(3, t2 % o3, p)) % p
                    if order_mod(gel2, p, pm1_factors) < H:
                        MUTATIONS["D"] += 1
                CHECKS["hit"] += 1

    for leg, count in MUTATIONS.items():
        if count == 0:
            fail(f"mutation leg {leg} never fired: checker has no teeth")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--quick", action="store_true", help="p < 300, n,k < 40 (~0.05 s)"
    )
    args = ap.parse_args()
    P, NK = (300, 40) if args.quick else (800, 60)
    run(P, NK)
    print(
        f"L78 evidence GREEN (p < {P}, n,k < {NK}): "
        f"{CHECKS['hit']} coprime hits (generator/order/hit-order/"
        f"dichotomy), {CHECKS['lattice']} lattices (covolume, exact "
        f"minima vs certified bounds, sup-norm witness), "
        f"{CHECKS['shape']} relation shapes; mutation legs "
        + ", ".join(f"{k}={v}" for k, v in MUTATIONS.items())
        + "."
    )


if __name__ == "__main__":
    main()
