#!/usr/bin/env python3
"""Exact probe for the receiver-dichotomy theorems.

Certifies, in exact arithmetic, the four-convention degeneracy statement
of receiver_dichotomy.md beside this evidence directory:

  A  (unipotent erasure)      Gamma_S g_k = Gamma_S diag(3^{a_k}/2^k, 1)
                              for every S containing {inf,2}:  the +1's own
                              coordinate rho_k/2^k is an S-integer, so the
                              left S-arithmetic quotient absorbs it.
  B  (four conventions)       3 in S  -> both readings constant;
                              3 not in S, left  -> path = f(a_k) only,
                                                   m^L = 3^{-a_k/2};
                              3 not in S, right -> path keeps rho_k mod
                                                   3^{a_k}; lattice is
                                                   {x = x_k y mod 3^{a_k}}.
  C  (integrality escapes)    the lead's own integrality vector
                              (x_k, 1) = g_k (n, 1)^T is a lattice vector of
                              S-height x_k in covolume 3^{a_k}, so
                              m^R(g_k) <= x_k * 3^{-a_k/2}.

All comparisons are exact integers or Fraction; floats appear only in report
strings.  Squared quantities are reported to keep the arithmetic rational.
Every leg prints named checks and CHECKS/FAILURES; four mutation controls
must fail loudly.

Usage:  python receiver_dichotomy_probe.py
"""

from __future__ import annotations

import math
from fractions import Fraction

HIGH = (27, 703, 26623, 626331, 837799)
CONTROLS = (3, 7, 25, 97, 871, 6171)

CHECKS = 0
FAILURES: list[str] = []


def check(cond: bool, name: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(name)


# --------------------------------------------------------------------------
# exact local absolute values and S-heights
# --------------------------------------------------------------------------
def vp(n: int, p: int) -> int:
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def abs_p(q: Fraction, p: int) -> Fraction:
    if q == 0:
        return Fraction(0)
    v = vp(q.numerator, p) - vp(q.denominator, p)
    return Fraction(1, p**v) if v >= 0 else Fraction(p ** (-v))


def h_s(vec: tuple[Fraction, Fraction], places: tuple[int, ...]) -> Fraction:
    """S-height prod_{v in S} max(|r|_v, |s|_v); place 0 means archimedean."""
    r, s = vec
    out = Fraction(1)
    for p in places:
        out *= max(abs(r), abs(s)) if p == 0 else max(abs_p(r, p), abs_p(s, p))
    return out


def in_ring(q: Fraction, primes: tuple[int, ...]) -> bool:
    d = q.denominator
    for p in primes:
        while d % p == 0:
            d //= p
    return d == 1


def is_gl2(a: Fraction, b: Fraction, primes: tuple[int, ...]) -> bool:
    """[[a,b],[0,1]] in GL2(R_S) for R_S = Z[1/p : p in primes]."""
    return (
        a != 0
        and in_ring(a, primes)
        and in_ring(b, primes)
        and in_ring(1 / a, primes)
        and in_ring(-b / a, primes)
    )


# --------------------------------------------------------------------------
# exact shortest sup-norm vector of Lambda = {(x,y) in Z^2 : x = c y mod M}
# --------------------------------------------------------------------------
def gauss_reduce(b1: tuple[int, int], b2: tuple[int, int]):
    """Lagrange-Gauss reduction, exact integer arithmetic."""

    def dot(u, v):
        return u[0] * v[0] + u[1] * v[1]

    while True:
        if dot(b1, b1) > dot(b2, b2):
            b1, b2 = b2, b1
        n1 = dot(b1, b1)
        if n1 == 0:
            return b1, b2
        # nearest integer to <b1,b2>/n1, computed exactly
        num = dot(b1, b2)
        mu = (2 * num + n1) // (2 * n1) if num >= 0 else -((-2 * num + n1) // (2 * n1))
        cand = (b2[0] - mu * b1[0], b2[1] - mu * b1[1])
        if dot(cand, cand) >= dot(b2, b2):
            return b1, b2
        b2 = cand


def lambda1_sup(c: int, M: int) -> int:
    """Exact min of max(|x|,|y|) over nonzero (x,y) with x = c y (mod M)."""
    if M == 1:
        return 1
    b1, b2 = gauss_reduce((c % M, 1), (M, 0))
    best = min(max(abs(b1[0]), abs(b1[1])), max(abs(b2[0]), abs(b2[1])))
    # completeness bound: ||u b1 + v b2||^2 >= v^2 * det^2 / ||b1||^2 and
    # >= u^2 * det^2 / ||b2||^2; a sup-norm-<=best vector has ||.||^2 <= 2 best^2
    A = b1[0] ** 2 + b1[1] ** 2
    C = b2[0] ** 2 + b2[1] ** 2
    det2 = M * M
    lim_v = math.isqrt((2 * best * best * A) // det2) + 1
    lim_u = math.isqrt((2 * best * best * C) // det2) + 1
    for u in range(-lim_u, lim_u + 1):
        for v in range(-lim_v, lim_v + 1):
            if u == 0 and v == 0:
                continue
            x = u * b1[0] + v * b2[0]
            y = u * b1[1] + v * b2[1]
            if x == 0 and y == 0:
                continue
            best = min(best, max(abs(x), abs(y)))
    return best


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def main() -> int:
    print("RECEIVER DICHOTOMY EXACT PROBE")
    print("places: S3 = {inf,2,3} (R=Z[1/6]);  S2 = {inf,2} (R=Z[1/2])")
    print()

    S3, P3 = (0, 2, 3), (2, 3)
    S2, P2 = (0, 2), (2,)

    worst_mR2: dict[int, Fraction] = {}
    for seed in HIGH + CONTROLS:
        x, rho, a, k = seed, 0, 0, 0
        rows = []
        while True:
            # ---- exact affine presentation ------------------------------
            check((1 << k) * x == 3**a * seed + rho, f"affine_{seed}_{k}")
            g_a, g_b = Fraction(3**a, 1 << k), Fraction(rho, 1 << k)

            # ---- A: unipotent erasure (u_k in GL2(Z[1/2]) and g = u*d) ---
            u_b = Fraction(rho, 1 << k)
            check(is_gl2(Fraction(1), u_b, P2), f"unipotent_in_GL2_Z12_{seed}_{k}")
            check(is_gl2(Fraction(1), u_b, P3), f"unipotent_in_GL2_Z16_{seed}_{k}")
            # [[1,u_b],[0,1]] * [[g_a,0],[0,1]] == [[g_a, u_b],[0,1]] == g_k
            check(g_b == u_b, f"factorisation_{seed}_{k}")

            # ---- B(i,ii): 3 in S  =>  g in the lattice, path constant ----
            check(is_gl2(g_a, g_b, P3), f"collapse_S3_{seed}_{k}")
            # ---- B(iii): 3 not in S => g NOT in the lattice when a>0 -----
            check(
                is_gl2(g_a, g_b, P2) == (a == 0),
                f"noncollapse_S2_{seed}_{k}",
            )

            # ---- m^L for S2 at diag(3^a,1): exact minimum is 1 -----------
            best_l = None
            for v1 in range(-4, 5):
                for v2 in range(-4, 5):
                    if v1 == 0 and v2 == 0:
                        continue
                    if v1 % 2 == 0 and v2 % 2 == 0:
                        continue
                    hh = h_s((Fraction(3**a * v1), Fraction(v2)), S2)
                    best_l = hh if best_l is None else min(best_l, hh)
            check(best_l == 1, f"mL_numerator_is_1_{seed}_{k}")
            det_h_s2 = h_s((Fraction(3**a, 1 << k), Fraction(0)), S2) if False else None
            # H_S2(det g) = |3^a/2^k|_inf * |3^a/2^k|_2 = 3^a
            hdet = abs(Fraction(3**a, 1 << k)) * abs_p(Fraction(3**a, 1 << k), 2)
            check(hdet == 3**a, f"covolume_S2_is_3a_{seed}_{k}")
            # H_S3(det g) = 1  (3 is an S3-unit)
            hdet3 = (
                abs(Fraction(3**a, 1 << k))
                * abs_p(Fraction(3**a, 1 << k), 2)
                * abs_p(Fraction(3**a, 1 << k), 3)
            )
            check(hdet3 == 1, f"covolume_S3_is_1_{seed}_{k}")
            mL2 = Fraction(1, 3**a)  # (1/3^{a/2})^2

            # ---- C: the integrality vector, and m^R ----------------------
            # (x_k, 1) = g_k (n, 1)^T
            img_r = g_a * seed + g_b * 1
            check(img_r == x, f"integrality_vector_is_gk_n1_{seed}_{k}")
            check(
                h_s((Fraction(x), Fraction(1)), S2) == x,
                f"integrality_height_is_xk_{seed}_{k}",
            )
            # lattice description: 2-primitive integer points of g_k Z[1/2]^2
            check(
                (1 << k) * x - rho * 1 == 3**a * seed,
                f"lattice_membership_{seed}_{k}",
            )
            check((rho * pow(pow(2, k, 3**a) if a else 1, -1, 3**a) - x)
                  % 3**a == 0 if a else True,
                  f"c_equals_xk_mod_3a_{seed}_{k}")
            lam = lambda1_sup(x % 3**a if a else 0, 3**a)
            mR2 = Fraction(lam * lam, 3**a)
            bound2 = Fraction(x * x, 3**a)
            check(mR2 <= bound2, f"mR_le_integrality_bound_{seed}_{k}")
            check(mR2 <= 1, f"mR_le_1_{seed}_{k}")
            worst_mR2[seed] = min(worst_mR2.get(seed, Fraction(1)), mR2)
            rows.append((k, a, x, lam, mL2, mR2))

            if x == 1:
                break
            rho = 3 * rho + (1 << k) if x & 1 else rho
            a = a + 1 if x & 1 else a
            x = T(x)
            k += 1

        last = rows[-1]
        mid = rows[len(rows) // 2]
        print(
            f"SEED {seed}: steps={last[0]} a_final={last[1]} "
            f"min_mR^2={float(worst_mR2[seed]):.6e} "
            f"mid(k={mid[0]},a={mid[1]}): lambda1={mid[3]} "
            f"mL^2=3^-{mid[1]} mR^2={float(mid[5]):.6e}"
        )

    # ------------------------------------------------------------------
    # the decay law:  m^R <= x_k * 3^{-a_k/2}  with the shadow bounded
    # ------------------------------------------------------------------
    print()
    print("# decay of the two cusp functions along seed 837799 (every 20 steps)")
    x, rho, a, k = 837799, 0, 0, 0
    while True:
        if k % 20 == 0 and a > 0:
            shadow = Fraction(rho, 3**a)
            lam = lambda1_sup(x % 3**a, 3**a)
            mR2 = Fraction(lam * lam, 3**a)
            mL2 = Fraction(1, 3**a)
            print(
                f"  k={k:3d} a={a:3d} x_k~2^{math.log2(x):.1f} "
                f"shadow={float(shadow):.4f} "
                f"mL={float(mL2)**0.5:.3e} mR={float(mR2)**0.5:.3e} "
                f"bound=x_k*3^-a/2={float(Fraction(x*x,3**a))**0.5:.3e}"
            )
            # the universal exponential bound, exact:
            # m^R <= (n + shadow) * 3^{a/2} / 2^k  and  a <= k
            check(
                Fraction(lam * lam, 3**a)
                <= Fraction((837799 + int(shadow) + 1) ** 2 * 3**a, 4**k),
                f"exponential_bound_{k}",
            )
        if x == 1:
            break
        rho = 3 * rho + (1 << k) if x & 1 else rho
        a = a + 1 if x & 1 else a
        x = T(x)
        k += 1

    # ------------------------------------------------------------------
    # mutation controls — each must fail
    # ------------------------------------------------------------------
    print()
    muts = {}
    # 1. +1 -> -1 in the rho recurrence breaks the affine identity
    x, rho, a, k, broke = 27, 0, 0, 0, False
    while x != 1:
        if (1 << k) * x != 3**a * 27 + rho:
            broke = True
            break
        rho = 3 * rho - (1 << k) if x & 1 else rho
        a = a + 1 if x & 1 else a
        x = T(x)
        k += 1
    muts["PLUS_ONE_TO_MINUS_ONE"] = broke
    # 2. dropping 3 from the ring must break the S3 collapse
    muts["DROP_3_BREAKS_COLLAPSE"] = not is_gl2(
        Fraction(3, 2), Fraction(1, 2), P2
    )
    # 3. claiming m^R >= 1/2 must fail on a deep prefix
    x, rho, a, k = 837799, 0, 0, 0
    for _ in range(120):
        rho = 3 * rho + (1 << k) if x & 1 else rho
        a = a + 1 if x & 1 else a
        x = T(x)
        k += 1
    lam = lambda1_sup(x % 3**a, 3**a)
    muts["MR_GE_HALF_FALSE"] = Fraction(lam * lam, 3**a) < Fraction(1, 4)
    # 4. the erasure must fail if the unipotent entry were not a 2-integer
    muts["NON_2_INTEGER_UNIPOTENT_REJECTED"] = not is_gl2(
        Fraction(1), Fraction(1, 5), P2
    )
    for name, fired in muts.items():
        print(f"MUTATION {name} {'CAUGHT' if fired else 'MISSED'}")
        check(fired, f"mutation_{name}")

    print()
    print(f"CHECKS {CHECKS}")
    print(f"FAILURES {len(FAILURES)}")
    for f in FAILURES[:20]:
        print(f"FAIL {f}")
    if FAILURES:
        print("RESULT RECEIVER_DICHOTOMY_FAIL")
        return 1
    print("RESULT KILL_RECORDED_RECEIVER_ALL_FOUR_CONVENTIONS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
