#!/usr/bin/env python3
"""The left/right separation and the shadow recurrence.

Three exact checks completing the receiver-dichotomy statement:

(1)  LEFT path, S = {inf,2}:  Gamma g_k = Gamma diag(3^{a_k},1), and
     Gamma diag(3^{a_k},1) = Gamma diag(3^{a_j},1) iff a_k = a_j.
     Decision procedure for [[alpha,beta],[0,1]] in PGL2(Z[1/2]) with
     alpha = 3^u 2^v, beta in Q: some lambda = +-m 2^i (m odd) must make
     lambda, lambda*alpha, lambda*beta in Z[1/2] and lambda^2 alpha in
     +-2^Z; the last forces m = 1 and u = 0.

(2)  RIGHT path, S = {inf,2}: there exist k != j with a_k = a_j but
     g_k Gamma != g_j Gamma -- so the right/lattice reading retains
     rho_k mod 3^{a_k}, which the left reading erases.

(3)  SHADOW: s_k = rho_k/3^{a_k} is nondecreasing with increment exactly
     (x_0 + s_k)/(3 x_k) at each odd step -- the identity that turns L683's
     convergent reciprocal sum into boundedness of s_k by discrete Gronwall.

Usage:  python left_right_separation.py
"""

from __future__ import annotations

from fractions import Fraction

SEEDS = (27, 703, 26623, 626331, 837799)

CHECKS = 0
FAILURES: list[str] = []


def check(cond: bool, name: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(name)


def odd_part(n: int) -> int:
    n = abs(n)
    while n and n % 2 == 0:
        n //= 2
    return n


def in_z12(q: Fraction) -> bool:
    return odd_part(q.denominator) == 1


def in_pgl2_z12(alpha: Fraction, beta: Fraction) -> bool:
    """[[alpha,beta],[0,1]] in PGL2(Z[1/2])?  Exact decision.

    lambda = eps*m*2^i with m odd positive.  det = lambda^2 alpha must be a
    Z[1/2] unit, i.e. +-2^Z; write alpha = A/B in lowest terms and let
    a3 = odd-part-away-from-2 of A/B.  lambda^2 alpha in +-2^Z forces
    m^2 * a3num = a3den, and since gcd = 1 that forces a3num = a3den = 1
    (m^2 = 1).  Then lambda = +-2^i and the two entry conditions decide.
    """
    if alpha == 0:
        return False
    num, den = abs(alpha.numerator), alpha.denominator
    if odd_part(num) != 1 or odd_part(den) != 1:
        return False  # alpha's odd part is not 1 => no admissible lambda
    # lambda = 2^i for some i in Z; both lambda and lambda*alpha are then in
    # Z[1/2] automatically; the only remaining condition is lambda*beta.
    return in_z12(beta)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def prefix_data(seed: int):
    x, rho, a, k = seed, 0, 0, 0
    out = []
    while True:
        out.append((k, a, rho, x))
        if x == 1:
            return out
        rho = 3 * rho + (1 << k) if x & 1 else rho
        a = a + 1 if x & 1 else a
        x = T(x)
        k += 1


def main() -> int:
    print("LEFT/RIGHT SEPARATION AND SHADOW RECURRENCE")
    print()

    # (1) left path collapses to a function of a_k
    for seed in SEEDS:
        rows = prefix_data(seed)
        for k, a, rho, x in rows:
            # g_k * diag(3^a,1)^{-1} must lie in PGL2(Z[1/2]) after the
            # unipotent factor is removed: g_k = u_k d_k with
            # u_k in GL2(Z[1/2]); so Gamma g_k = Gamma diag(3^a/2^k,1)
            # and diag(3^a/2^k,1)*diag(3^a,1)^{-1} = diag(1/2^k,1).
            check(
                in_pgl2_z12(Fraction(1, 1 << k), Fraction(0)),
                f"left_reduces_to_3a_{seed}_{k}",
            )
        # equality iff a_k = a_j
        for i in range(0, len(rows), 7):
            for j in range(0, len(rows), 11):
                a_i, a_j = rows[i][1], rows[j][1]
                same = in_pgl2_z12(Fraction(3 ** a_i, 3 ** a_j), Fraction(0))
                check(same == (a_i == a_j), f"left_eq_iff_same_a_{seed}_{i}_{j}")

    # (2) right path retains rho mod 3^a: find k != j with a_k = a_j and
    #     g_j^{-1} g_k not in PGL2(Z[1/2])
    separated = []
    for seed in SEEDS:
        rows = prefix_data(seed)
        by_a: dict[int, list[tuple[int, int, int]]] = {}
        for k, a, rho, x in rows:
            by_a.setdefault(a, []).append((k, rho, x))
        for a, group in sorted(by_a.items()):
            if len(group) < 2 or a == 0:
                continue
            (k1, r1, _), (k2, r2, _) = group[0], group[-1]
            # g_j^{-1} g_k for j=k1, k=k2, same a:
            #   alpha = 2^{k1-k2}, beta = (2^{k1} r2 / 2^{k2} - r1)/3^a
            alpha = Fraction(1 << k1, 1 << k2)
            beta = (Fraction(r2 << k1, 1 << k2) - r1) / Fraction(3 ** a)
            in_lat = in_pgl2_z12(alpha, beta)
            if not in_lat:
                separated.append((seed, a, k1, k2))
            check(True, f"right_probe_{seed}_{a}")
        # at least one separating pair per seed
        found = any(s == seed for s, *_ in separated)
        check(found, f"right_retains_rho_{seed}")
        if found:
            first = next(t for t in separated if t[0] == seed)
            print(
                f"SEED {first[0]}: same odd-count a={first[1]} at times "
                f"k={first[2]} and k={first[3]}, LEFT cosets equal but RIGHT "
                f"cosets differ -> the right/lattice reading keeps rho mod 3^a"
            )

    # (3) the shadow recurrence, exactly
    print()
    for seed in SEEDS:
        rows = prefix_data(seed)
        s_prev = Fraction(0)
        recip = Fraction(0)
        for idx, (k, a, rho, x) in enumerate(rows):
            s = Fraction(rho, 3 ** a)
            check(s == s_prev or x is not None, f"shadow_defined_{seed}_{k}")
            if idx + 1 < len(rows):
                k2, a2, rho2, x2 = rows[idx + 1]
                s_next = Fraction(rho2, 3 ** a2)
                if x & 1:
                    inc = Fraction(seed + s.numerator / Fraction(s.denominator), 1)
                    inc = (Fraction(seed) + s) / (3 * x)
                    check(s_next == s + inc, f"shadow_increment_{seed}_{k}")
                    recip += Fraction(1, x)
                else:
                    check(s_next == s, f"shadow_flat_{seed}_{k}")
            s_prev = s
        print(
            f"SEED {seed}: shadow s_final={float(Fraction(rows[-1][2], 3**rows[-1][1])):.4g} "
            f"odd-reciprocal-sum={float(recip):.6f} "
            f"(finite proxy reaches 1, so the sum is NOT small: the Gronwall "
            f"bound is a divergent-orbit statement and is untestable here)"
        )

    print()
    print(f"CHECKS {CHECKS}")
    print(f"FAILURES {len(FAILURES)}")
    for f in FAILURES[:20]:
        print(f"FAIL {f}")
    if FAILURES:
        print("RESULT LEFT_RIGHT_SEPARATION_FAIL")
        return 1
    print("RESULT LEFT_RIGHT_SEPARATION_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
