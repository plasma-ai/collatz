#!/usr/bin/env python3
"""Evidence for L182 (engine gauge transport).

What this checks
----------------
1. GAUGE ON TABLES (i), exhaustively, both signs: nu(a) = -a mod 3^k
   is an involution of the units; nu(2a) = 2 nu(a); a is eps-live
   iff nu(a) is (-eps)-live; the determined class negates
   (c' == -c mod 3^(k-1)); nu maps the lift trio of a onto the lift
   trio of nu(a) as a set; and in canonical lift indexing nu carries
   the t-lift to the (2 - t)-lift (t = 1 the unique fixed index).
   Levels k = 2..5 (--quick) or k = 2..7 (full).
2. SYSTEM IDENTIFICATION: relabeling the full sign-(+1) constraint
   system by nu (vertices, E-edges, live flags, trio sets) yields
   exactly the sign-(-1) system, per level.
3. FUNCTIONAL TRANSPORT (ii): for deterministic positive rational
   test vectors u, the exact identity
   F_{-eps}(u o nu)(a) = F_eps(u)(nu(a)) holds at every unit, and
   the Collatz-Wielandt functionals min_a F(u)(a)/u(a) agree
   bit-identically as Fractions across the gauge, k = 2..5.
4. CERTIFIED PAIR TRANSPORT: a floor certificate u for E_3(+1) at a
   rate r at least the pinned 1307498761/10^9 (L144's level-3 lower
   pin), pushed through the gauge, is verified exactly as a floor
   certificate for E_3(-1) at the same r.

Exact integer/Fraction arithmetic in every check; floats only in
the search producing the level-3 certificate direction.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, k <= 5), ~0.2 s (default = full, k <= 7).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------------- tables


def units(k):
    """Unit residues mod 3^k, sorted."""
    return [a for a in range(1, 3**k) if a % 3 != 0]


def derive_tables(k, eps):
    """Level-k tables at sign eps (as on L144): (e_map, live, lifts)."""
    m = 3**k
    e_map, live, lifts = {}, {}, {}
    for a in units(k):
        e_map[a] = 2 * a % m
        live[a] = False
        if (2 * a - eps) % 3 == 0:
            c = (2 * a - eps) // 3 % (m // 3)
            if c % 3 != 0:
                live[a] = True
                lifts[a] = [c + t * (m // 3) for t in range(3)]
    return e_map, live, lifts


def f_min(u, e_map, live, lifts):
    """F(u)(a) = u(2a) + [a live] min u(trio)."""
    return {
        a: u[e_map[a]] + (min(u[b] for b in lifts[a]) if live[a] else 0)
        for a in e_map
    }


def nu(a, k):
    return -a % 3**k


# --------------------------------------------------------------- main


def main():
    arguments = evidence_parser(
        "Verify L182: the negation gauge carries the level-k "
        "one-step tables at sign eps onto the tables at -eps, and "
        "feasibility transports exactly, so rho*(k, +1) = "
        "rho*(k, -1)."
    ).parse_args()
    checker = Checker()
    levels = (2, 3, 4, 5) if arguments.quick else (2, 3, 4, 5, 6, 7)

    # 1. gauge on tables, exhaustive, both directions
    for k in levels:
        mm = 3 ** (k - 1)
        tables = {eps: derive_tables(k, eps) for eps in (+1, -1)}
        ok_inv = all(nu(nu(a, k), k) == a and nu(a, k) % 3 != 0
                     for a in units(k))
        checker.check(f"(i) k={k}: nu is an involution of the units",
                      ok_inv)
        ok_e = ok_live = ok_class = ok_trio = ok_index = True
        for eps in (+1, -1):
            e_map, live, lifts = tables[eps]
            e2, live2, lifts2 = tables[-eps]
            for a in units(k):
                na = nu(a, k)
                ok_e &= nu(e_map[a], k) == e2[na]
                ok_live &= live[a] == live2[na]
                if live[a]:
                    c = (2 * a - eps) // 3 % mm
                    c2 = (2 * na + eps) // 3 % mm
                    ok_class &= c2 == -c % mm
                    ok_trio &= sorted(
                        nu(b, k) for b in lifts[a]
                    ) == sorted(lifts2[na])
                    # canonical index action t -> 2 - t
                    for t in range(3):
                        x = c % mm + t * mm
                        ok_index &= nu(x, k) == (-c) % mm + (2 - t) * mm
        checker.check(f"(i) k={k}: E-equivariance nu(2a) = 2 nu(a)",
                      ok_e)
        checker.check(f"(i) k={k}: eps-live iff nu(a) is (-eps)-live",
                      ok_live)
        checker.check(f"(i) k={k}: determined class negates (c' == -c)",
                      ok_class)
        checker.check(f"(i) k={k}: lift trios map onto lift trios",
                      ok_trio)
        checker.check(f"(i) k={k}: canonical lift index action "
                      "t -> 2 - t", ok_index)

        # 2. whole-system identification under nu
        e_map, live, lifts = tables[+1]
        e2, live2, lifts2 = tables[-1]
        ident = all(
            e2[nu(a, k)] == nu(e_map[a], k)
            and live2[nu(a, k)] == live[a]
            and (not live[a]
                 or sorted(lifts2[nu(a, k)])
                 == sorted(nu(b, k) for b in lifts[a]))
            for a in units(k)
        )
        checker.check(f"(ii) k={k}: nu-relabeled (+1)-system IS the "
                      "(-1)-system", ident)

    # 3. exact functional transport at deterministic rational vectors
    prime = 10007
    for k in (2, 3, 4, 5):
        tables = {eps: derive_tables(k, eps) for eps in (+1, -1)}
        for j in (1, 2, 3):
            u = {
                a: 1 + Fraction((a * a * j + 3 * j) % prime, prime)
                for a in units(k)
            }
            un = {a: u[nu(a, k)] for a in units(k)}
            for eps in (+1, -1):
                fu = f_min(u, *tables[eps])
                fun = f_min(un, *tables[-eps])
                checker.check(
                    f"(ii) k={k} vector {j} eps={eps:+d}: "
                    "F_{-eps}(u o nu)(a) = F_eps(u)(nu(a)) at every "
                    "unit, and CW functionals bit-identical",
                    all(fun[a] == fu[nu(a, k)] for a in units(k))
                    and min(fun[a] / un[a] for a in units(k))
                    == min(fu[a] / u[a] for a in units(k)),
                )

    # 4. certified pair transported across the gauge at level 3
    e_map, live, lifts = derive_tables(3, +1)
    u_f = {a: 1.0 for a in e_map}
    for _ in range(6000):
        w = {
            a: u_f[e_map[a]]
            + (min(u_f[b] for b in lifts[a]) if live[a] else 0.0)
            for a in e_map
        }
        mx = max(w.values())
        u_f = {a: w[a] / mx for a in e_map}
    denom = 10**12
    u = {a: Fraction(max(1, round(u_f[a] * denom)), denom) for a in e_map}
    fu = f_min(u, e_map, live, lifts)
    r = min(fu[a] / u[a] for a in e_map)
    checker.check(
        "(ii) level 3: floor certificate rate r >= pinned "
        "1307498761/10^9",
        r >= Fraction(1307498761, 10**9)
        and all(fu[a] >= r * u[a] for a in e_map),
    )
    tables_m = derive_tables(3, -1)
    un = {a: u[nu(a, 3)] for a in e_map}
    fun = f_min(un, *tables_m)
    checker.check(
        "(ii) level 3: u o nu is a floor certificate for E_3(-1) at "
        "the SAME rate r (exact)",
        all(fun[a] >= r * un[a] for a in e_map),
    )

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
