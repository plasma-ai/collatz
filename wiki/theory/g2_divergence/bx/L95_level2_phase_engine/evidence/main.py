#!/usr/bin/env python3
"""Evidence for L95 (level-2 phase-average engine).

What this checks
----------------
1. The mod-9 transfer system, recomputed from the package axioms:
   doubling maps units to units and is the 6-cycle [1,2,4,8,7,5];
   O-enabled classes, child labels via Lemma A's (2a - eps)/3, and
   the live sets L(+1) = {2, 8}, L(-1) = {1, 7}; the mod-3 unit
   classes refine to mod-9 units; the ray-pattern cross-check
   (O-enabled positions along the doubling cycle carry
   live-live-dead, both gauges).
2. The certificate: the 12 transfer inequalities (six unit classes,
   both gauges, the eps = -1 vector being the a -> 8a gauge
   pullback), each as an integer comparison
   S * LHS >= R * u(a) with (R, S) = (1249, 1000).
3. Exponent and constant certificates: gamma > 1/4 via
   1249^4 = 2433603120001 > 2 * 10^12; gamma > 8/25 via
   1249^25 > 2^8 * 1000^25; u_min = 1000 and u_max = 1952 in both
   gauges; c0 = 10^6/2438048 with 1249 * 1952 = 2438048; the
   KL-Count conversion constant c' = c0 * (1000/1249)^4 > 1/6 as an
   exact Fraction comparison.
4. The level-2 method ceiling: 1249/1000 feasible for the scalar
   relation rho^6 <= 1 + rho + rho^2 (integer form); 5/4 infeasible
   (15616 < 15625); the rho* brackets 12497/10^4 (feasible side)
   and 1249866/10^6 (infeasible side); the ceiling-gap certificate
   1249866^1000 < 2 * 1249000^1000.
5. Worst-case adversarial dynamics: D rounds of the exact
   population recursion where the adversary always refines an
   O-birth to the u-minimal compatible mod-9 class, from every
   start class in both gauges; verify Phi_D * S^D >= Phi_0 * R^D in
   integers (D = 12 quick, 24 full).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick), ~0.1 s (default = full; the full-mode
cost is the 1000th-power ceiling-gap comparison and D = 24).
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

UNITS = [1, 2, 4, 5, 7, 8]
R, S = 1249, 1000
U_PLUS = {1: 1562, 2: 1952, 4: 1441, 5: 1250, 7: 1000, 8: 1800}
CLASS_OF = {1: [1, 4, 7], 2: [2, 5, 8]}


def transfer_tables(eps: int) -> tuple[list[int], dict[int, int], dict[int, int]]:
    """Return O-enabled classes, child labels (Lemma A), and the live set.

    Recomputed from the package axioms for the given gauge.
    """
    enabled = [a for a in UNITS if a % 3 == (2 * eps) % 3]
    child = {}
    for a in enabled:
        num = 2 * a - eps
        if num % 3 != 0:
            raise ValueError(f'non-divisible child numerator for eps={eps}, a={a}')
        child[a] = (num // 3) % 3
    live = {a: c for a, c in child.items() if c != 0}
    return enabled, child, live


def main() -> int:
    """Run all L95 verification checks."""
    arguments = evidence_parser(
        'Verify L95: the level-2 phase-average engine certificate, '
        'its exponent/constant/ceiling certificates, and worst-case '
        'adversarial dynamics.'
    ).parse_args()
    checker = Checker()

    # ---------------------------------------------- 1. transfer system
    E = {a: (2 * a) % 9 for a in UNITS}
    checker.check('doubling maps units to units', set(E.values()) == set(UNITS))
    cyc, a = [], 1
    for _ in range(6):
        cyc.append(a)
        a = E[a]
    checker.check(
        'doubling is the 6-cycle [1,2,4,8,7,5] returning to 1',
        cyc == [1, 2, 4, 8, 7, 5] and a == 1,
    )

    tables = {eps: transfer_tables(eps) for eps in (+1, -1)}
    checker.check(
        'eps=+1: O-enabled {2,5,8}, children 2->1, 5->0, 8->2',
        tables[+1][0] == [2, 5, 8] and tables[+1][1] == {2: 1, 5: 0, 8: 2},
    )
    checker.check(
        'eps=-1: O-enabled {1,4,7}, children 1->1, 4->0, 7->2',
        tables[-1][0] == [1, 4, 7] and tables[-1][1] == {1: 1, 4: 0, 7: 2},
    )
    checker.check(
        'live sets L(+1) = {2, 8} and L(-1) = {1, 7}',
        set(tables[+1][2]) == {2, 8} and set(tables[-1][2]) == {1, 7},
    )
    checker.check(
        'mod-3 unit classes refine to mod-9 units',
        all(b % 3 == c and b in UNITS for c, bs in CLASS_OF.items() for b in bs),
    )
    for eps in (+1, -1):
        enabled, _, live = tables[eps]
        pattern = ['live' if a in live else 'dead' for a in cyc if a in enabled]
        checker.check(
            f'eps={eps:+d} ray pattern is live-live-dead (rotation)',
            sorted(pattern) == ['dead', 'live', 'live'],
        )

    # ------------------------------------------------- 2. certificate
    U_MINUS = {a: U_PLUS[(8 * a) % 9] for a in UNITS}
    UVEC = {+1: U_PLUS, -1: U_MINUS}
    for eps in (+1, -1):
        U, live = UVEC[eps], tables[eps][2]
        for a in UNITS:
            lhs = U[E[a]]
            if a in live:
                lhs += min(U[b] for b in CLASS_OF[live[a]])
            checker.check(
                f'transfer eps={eps:+d} class {a}: {S}*{lhs} >= {R}*{U[a]}',
                S * lhs >= R * U[a],
            )

    # ------------------------------------ 3. exponent/constant/KL-Count
    checker.check(
        'gamma > 1/4: 1249^4 = 2433603120001 > 2 * 10^12',
        R**4 == 2433603120001 and R**4 > 2 * S**4,
    )
    checker.check('gamma > 8/25: 1249^25 > 2^8 * 1000^25', R**25 > 2**8 * S**25)
    checker.check(
        'u_min = 1000 and u_max = 1952 in both gauges',
        all(
            min(UVEC[e].values()) == 1000 and max(UVEC[e].values()) == 1952
            for e in (+1, -1)
        ),
    )
    checker.check('c0 denominator: 1249 * 1952 = 2438048', R * 1952 == 2438048)
    c0 = Fraction(10**6, 2438048)
    c_prime = c0 * Fraction(1000, 1249) ** 4
    checker.check(
        "KL-Count converted constant c' = c0*(1000/1249)^4 > 1/6",
        c_prime > Fraction(1, 6),
    )
    checker.check(
        "c' < 16^{-gamma} = (1000/1249)^4 (small-x window closes)",
        c_prime < Fraction(1000, 1249) ** 4,
    )

    # ------------------------------------------------------ 4. ceiling
    checker.check(
        '1249/1000 feasible: S^6 + S^5 R + S^4 R^2 > R^6',
        S**6 + S**5 * R + S**4 * R**2 > R**6,
    )
    checker.check(
        '5/4 infeasible: 4^6 + 4^5*5 + 4^4*25 = 15616 < 15625',
        4**6 + 4**5 * 5 + 4**4 * 25 == 15616 and 15616 < 5**6 == 15625,
    )
    RL, SL = 12497, 10**4
    checker.check(
        'rho* > 12497/10^4: RL^6 < RL^2 SL^4 + RL SL^5 + SL^6',
        RL**6 < RL**2 * SL**4 + RL * SL**5 + SL**6,
    )
    RU, SU = 1249866, 10**6
    checker.check(
        'rho* < 1249866/10^6: RU^6 > RU^2 SU^4 + RU SU^5 + SU^6',
        RU**6 > RU**2 * SU**4 + RU * SU**5 + SU**6,
    )
    if not arguments.quick:
        checker.check(
            'ceiling gap < 0.001: 1249866^1000 < 2 * 1249000^1000',
            1249866**1000 < 2 * 1249000**1000,
        )

    # --------------------------------------- 5. adversarial dynamics
    D = 12 if arguments.quick else 24
    for eps in (+1, -1):
        U, live = UVEC[eps], tables[eps][2]
        for a0 in UNITS:
            pop = dict.fromkeys(UNITS, 0)
            pop[a0] = 1
            for _ in range(D):
                new = dict.fromkeys(UNITS, 0)
                for a, n in pop.items():
                    if n == 0:
                        continue
                    new[E[a]] += n
                    if a in live:
                        worst = min(CLASS_OF[live[a]], key=lambda b: U[b])
                        new[worst] += n
                pop = new
            phi0 = U[a0]
            phiD = sum(U[a] * n for a, n in pop.items())
            checker.check(
                f'worst-case dynamics eps={eps:+d} from {a0}: '
                f'Phi_{D} S^{D} >= Phi_0 R^{D}',
                phiD * S**D >= phi0 * R**D,
            )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
