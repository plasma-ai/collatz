#!/usr/bin/env python3
"""Evidence for L113 (level-3 density barrier + model projection).

What this checks
----------------
1. Steering rigidity at k = 3 (_proof.md Lemma 1): both signs, the 9
   available classes mod 27 are exactly the residues == 2 eps mod 3,
   each has exactly 3 lifts of the form b0 + {0, 9, 18}, and the
   lifts share their residue mod 9.
2. The sweep (default = full mode): ALL 3^9 = 19683 stationary
   schedules per sign, both signs independently, each with an exact
   integer-scaled Perron certificate; the raw minimum is exactly
   59113/68513 for both signs, attained in an exact 9-way tie per
   sign with the pinned winner among the ties (class 13's three dead
   lifts free, classes 4/22's dead choices in correlated pairs), and
   the tie SETS are mirror-equivariant. Quick mode sweeps a
   deterministic 200-schedule prefix per sign (checking no certified
   bound undercuts the pinned minimum) and re-verifies the pinned
   winners only.
3. The exact winner certificates: recomputed power-iteration vectors
   v are strictly positive and satisfy T v <= (863/1000) v ENTRYWISE
   (exact Fractions, re-verified from scratch each run), both signs.
4. The mirror (L16 corroboration): sigma_+1(a) = -sigma_-1(-a)
   mod 27 maps the pinned eps = -1 winner exactly onto the pinned
   eps = +1 winner (and in full mode both are the swept optima).
5. The eps = -1 cap constants: C0 = sum(v)/v[1] = 9623772/1463,
   root size 350478 >= C0/(1 - 863/1000)^2 with 350477 failing (the
   root is the exact ceiling), and the size floor c/C0 = 53.279...
   >= 1. Anchor: 2 is a primitive root mod 27 (even ray from class 1
   covers all 18 unit classes).
6. The +1 refutation record (_proof.md section 4): deficit doubling
   on the emitted +1 witness -- path O,E,E has deficit 4/3 > 1 and
   O,E^10 has deficit 1024/3; the emitted root 10059 is the exact
   ceiling of C0'/(1 - lam)^2 but is STRICTLY below the corrected
   requirement C0'/(1 - lam)^2 + C0'/(2(1 - lam)) (ceiling 10748),
   so the draft +1 cap has no valid derivation; the +1 size floor
   survives the corrected accounting (>= 1).
7. Pure-odd termination: under both pinned winners, iterating the
   schedule from any available class exits the available set within
   9 steps (rho < 3/2 excludes all-available cycles).
8. Honest censuses (refutation-probative only, _proof.md section 8):
   frontier-margin enumerations (margin 9/4) give lower bounds
   N_lb(y) on the winner unfoldings' counts; checks N_lb(y) <= y at
   several sizes out to 350478 (eps = -1; N_lb = 6 there) and
   8 * 10059 (eps = +1; N_lb = 30 there), all census sizes >= 1,
   and the Lemma P (E)-instance inequalities f2_{2a}(2y) >= f2_a(y)
   on the level-2 aggregates. Both modes run the full census (it is
   cheap); only the sweep differs between modes.
9. The bracket decimals by integer powers:
   (2 * 863)^10000 < 1000^10000 * 2^7875 (so the upper exponent is
   below 7875/10000) and the same inequality FAILS at 7874 (the
   decimal is exact); 3881/10000 < 7875/10000 (bracket order; the
   lower bound itself is L15's k = 3 certificate row); and
   863/1000 > 191/250 (Corollary P1's descent to k = 2 is
   numerically vacuous against L89's own bound).

Exact integer/Fraction arithmetic only; no floats anywhere
load-bearing. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~3 s (default = full exhaustive sweep,
19683 schedules per sign, both signs).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

M = 27
LAM = Fraction(863, 1000)
RAW_MIN = Fraction(59113, 68513)
SIGMA_M1 = {1: 19, 4: 3, 7: 23, 10: 16, 13: 0, 16: 2, 19: 13, 22: 24, 25: 8}
SIGMA_P1 = {2: 19, 5: 3, 8: 14, 11: 25, 14: 0, 17: 11, 20: 4, 23: 24, 26: 8}
ROOT_M1 = 350478  # eps = -1 root size (class 1)
ROOT_P1 = 10059  # eps = +1 emitted root (class 2; corroboration only)

# ------------------------------------------------------------- system


def available_classes(eps: int) -> list[int]:
    """Return the available classes mod 27 for sign eps."""
    return [a for a in range(M) if (a - 2 * eps) % 3 == 0]


def lifts(a: int, eps: int) -> list[int]:
    """Return solutions b of 3b == 2a - eps (mod 27), by direct scan."""
    t = (2 * a - eps) % M
    return [b for b in range(M) if (3 * b) % M == t]


# ------------------------------------------------------------- sweep


def power_upper(sigma: dict[int, int], rounds: int = 24) -> tuple[Fraction, list[int]]:
    """Run integer-scaled power iteration and return an exact Perron certificate.

    v_{n+1} = 2 T v_n in integers: w[2a] += v[a] (even edge, weight
    1/2 scaled by 2) and w[sigma(a)] += 3 v[a] (odd edge, weight 3/2
    scaled by 2); gcd-reduction keeps entries small. Iterates stay
    strictly positive (doubling is a bijection mod 27, so every
    class keeps one even in-edge). The returned bound is exact:
    lam_bar = max_i (T v)_i / v_i as a Fraction over the final v.
    """
    av = set(sigma)
    v = [1] * M
    for _ in range(rounds):
        w = [0] * M
        for a in range(M):
            w[(2 * a) % M] += v[a]
            if a in av:
                w[sigma[a]] += 3 * v[a]
        g = 0
        for x in w:
            g = gcd(g, x)
        v = [x // g for x in w] if g > 1 else w
    if not all(x > 0 for x in v):
        raise RuntimeError('power iteration vector failed positivity')
    w = [0] * M
    for a in range(M):
        w[(2 * a) % M] += v[a]
        if a in av:
            w[sigma[a]] += 3 * v[a]
    return max(Fraction(w[i], 2 * v[i]) for i in range(M)), v


def sweep(
    eps: int, limit: int | None = None
) -> tuple[list[dict[int, int]], Fraction | None, int]:
    """Return certified minimizing schedules, best bound, and count swept.

    The minimum is an exact tie (9 schedules per sign in the full sweep),
    so ALL attaining schedules are returned -- a first-hit sweep would
    silently depend on enumeration order.
    """
    av = available_classes(eps)
    choice_lists = [lifts(a, eps) for a in av]
    best_sigmas, best_lam = [], None
    n = 0
    for combo in product(*choice_lists):
        sigma = dict(zip(av, combo))
        lam_bar, _v = power_upper(sigma)
        if best_lam is None or lam_bar < best_lam:
            best_sigmas, best_lam = [sigma], lam_bar
        elif lam_bar == best_lam:
            best_sigmas.append(sigma)
        n += 1
        if limit and n >= limit:
            break
    return best_sigmas, best_lam, n


# ---------------------------------------------------------- fragment


def bounded_census(
    sigma: dict[int, int],
    eps: int,
    root_size: int,
    root_class: int,
    collect_max: int,
) -> list[tuple[Fraction, int]]:
    """Run frontier-margin enumeration (margin 9/4) up to collect_max.

    Returns nodes of size <= collect_max reachable along paths never
    exceeding the margin -- a LOWER bound on the true counts
    (refutation-probative only, per _proof.md section 8).
    """
    nodes = []
    frontier = [(Fraction(root_size), root_class)]
    lim = Fraction(9, 4) * collect_max
    while frontier:
        nxt = []
        for s, a in frontier:
            if s > lim:
                continue
            if s <= collect_max:
                nodes.append((s, a))
            nxt.append((2 * s, (2 * a) % M))
            if a in sigma:
                nxt.append(((2 * s - eps) / 3, sigma[a]))
        frontier = nxt
    return nodes


# ------------------------------------------------------------- checks


def check_rigidity(checker: Checker) -> None:
    """Check steering rigidity at k = 3 for both signs."""
    for eps in (-1, +1):
        av = available_classes(eps)
        checker.check(
            f'9 available classes mod 27 (eps={eps:+d})',
            len(av) == 9 and all(a % 3 == (2 * eps) % 3 for a in av),
        )
        ok = True
        for a in av:
            ls = sorted(lifts(a, eps))
            ok &= len(ls) == 3
            ok &= ls[1] - ls[0] == 9 and ls[2] - ls[1] == 9
            ok &= len({b % 9 for b in ls}) == 1
        checker.check(
            f'every available class has exactly 3 lifts b0 + {{0, 9, 18}} '
            f'sharing residue mod 9 (eps={eps:+d})',
            ok,
        )


def check_sweep(checker: Checker, quick: bool) -> None:
    """Check the schedule sweep and tie-set mirror equivariance."""
    ties = {}
    for eps, pinned in ((-1, SIGMA_M1), (+1, SIGMA_P1)):
        if quick:
            _sigmas, lam, n = sweep(eps, limit=200)
            checker.check(
                f'quick sweep eps={eps:+d}: 200-schedule prefix, no '
                f'certified bound undercuts the pinned minimum',
                n == 200 and lam >= RAW_MIN,
            )
        else:
            sigmas, lam, n = sweep(eps)
            ties[eps] = sigmas
            checker.check(
                f'full sweep eps={eps:+d}: all 3^9 = 19683 schedules certified',
                n == 3**9,
            )
            checker.check(
                f'full sweep eps={eps:+d}: raw minimum is exactly 59113/68513',
                lam == RAW_MIN,
            )
            checker.check(
                f'full sweep eps={eps:+d}: the pinned winner '
                f'attains the minimum (9-way exact tie)',
                pinned in sigmas and len(sigmas) == 9,
            )
    if not quick:
        # tie-set mirror equivariance: sigma_+(a) = -sigma_-(-a) maps
        # the -1 tie set onto the +1 tie set exactly (end-to-end L16
        # corroboration, stronger than optimum-to-optimum)
        mirrored = sorted(
            tuple(sorted(((-a) % 27, (-b) % 27) for a, b in s.items()))
            for s in ties[-1]
        )
        checker.check(
            'tie sets mirror-equivariant under sigma_+(a) = -sigma_-(-a)',
            mirrored == sorted(tuple(sorted(s.items())) for s in ties[+1]),
        )


def check_winner_certificates(checker: Checker) -> dict[int, list[int]]:
    """Check the exact Perron certificates for the pinned winners."""
    vs = {}
    for eps, sigma in ((-1, SIGMA_M1), (+1, SIGMA_P1)):
        av = set(available_classes(eps))
        checker.check(
            f'pinned winner eps={eps:+d}: domain = available '
            f'classes, every value an admissible lift',
            set(sigma) == av and all(sigma[a] in lifts(a, eps) for a in sigma),
        )
        lam_bar, v = power_upper(sigma)
        checker.check(
            f'pinned winner eps={eps:+d}: raw certificate 59113/68513',
            lam_bar == RAW_MIN,
        )
        w = [Fraction(0)] * M
        for a in range(M):
            w[(2 * a) % M] += Fraction(1, 2) * v[a]
            if a in sigma:
                w[sigma[a]] += Fraction(3, 2) * v[a]
        checker.check(
            f'pinned winner eps={eps:+d}: v > 0 and T v <= (863/1000) v entrywise',
            all(x > 0 for x in v) and all(w[i] <= LAM * v[i] for i in range(M)),
        )
        vs[eps] = v
    checker.check(
        'mirror: sigma_+1(a) = -sigma_-1(-a) mod 27, optimum-to-optimum',
        {(-a) % M: (-b) % M for a, b in SIGMA_M1.items()} == SIGMA_P1,
    )
    return vs


def check_minus_cap(checker: Checker, v: list[int]) -> None:
    """Check the eps = -1 cap constants and anchor ray."""
    c0 = Fraction(sum(v), v[1])
    checker.check(
        'eps=-1: C0 = sum(v)/v_root = 9623772/1463', c0 == Fraction(9623772, 1463)
    )
    cap = c0 / (1 - LAM) ** 2
    checker.check(
        'eps=-1: root size 350478 >= C0/(1 - 863/1000)^2', Fraction(ROOT_M1) >= cap
    )
    checker.check(
        'eps=-1: 350477 fails -- the root is the exact ceiling',
        Fraction(ROOT_M1 - 1) < cap,
    )
    floor = Fraction(ROOT_M1) / c0
    checker.check(
        'eps=-1: size floor c/C0 >= 1 (= 53.279...)', floor >= 1 and 53 < floor < 54
    )
    units = {a for a in range(M) if a % 3 != 0}
    seen, a = set(), 1
    for _ in range(18):
        seen.add(a)
        a = (2 * a) % M
    checker.check(
        'anchor: even ray from class 1 covers all 18 units '
        'mod 27 (2 is a primitive root)',
        seen == units,
    )


def check_plus_refutation(checker: Checker, v: list[int]) -> None:
    """Check the eps = +1 deficit doubling and refutation record."""
    c0 = Fraction(sum(v), v[2])
    cap = c0 / (1 - LAM) ** 2
    corrected = cap + c0 / (2 * (1 - LAM))
    checker.check(
        "eps=+1: emitted root 10059 is the exact ceiling of C0'/(1 - lam)^2",
        Fraction(ROOT_P1) >= cap and Fraction(ROOT_P1 - 1) < cap,
    )
    checker.check(
        'eps=+1: corrected cap constant has ceiling 10748 '
        '> 10059 -- the draft +1 cap has no valid derivation',
        Fraction(ROOT_P1) < corrected
        and Fraction(10748) >= corrected
        and Fraction(10747) < corrected,
    )
    c = Fraction(ROOT_P1)
    s_oee = 4 * (2 * c - 1) / 3
    checker.check(
        'eps=+1 deficit doubling: path O,E,E has deficit c*beta - size = 4/3 > 1',
        c * Fraction(8, 3) - s_oee == Fraction(4, 3),
    )
    s_oe10 = 2**10 * (2 * c - 1) / 3
    checker.check(
        'eps=+1 deficit doubling: path O,E^10 has deficit 1024/3',
        c * Fraction(2**11, 3) - s_oe10 == Fraction(1024, 3),
    )
    floor = (c - c0 / (2 * (1 - LAM))) / c0
    checker.check(
        'eps=+1: size floor survives the corrected accounting '
        '(>= 1; corroboration only, no +1 modelhood claimed)',
        floor >= 1 and 49 < floor < 50,
    )


def check_pure_odd(checker: Checker) -> None:
    """Check that pure-odd chains exit the available set within 9 steps."""
    for eps, sigma in ((-1, SIGMA_M1), (+1, SIGMA_P1)):
        av = set(available_classes(eps))
        worst = 0
        for a0 in av:
            a, steps = a0, 0
            while a in av and steps <= 9:
                a = sigma[a]
                steps += 1
            worst = max(worst, steps)
        checker.check(
            f'eps={eps:+d}: pure-odd chains exit the available '
            f'set within 9 steps (worst observed {worst})',
            worst <= 9,
        )


def check_census(checker: Checker) -> None:
    """Check the refutation-probative frontier-margin censuses."""
    plans = [
        (
            -1,
            SIGMA_M1,
            ROOT_M1,
            1,
            ROOT_M1,
            [1, ROOT_M1 // 8, ROOT_M1 // 4, ROOT_M1 // 2, ROOT_M1],
        ),
        (
            +1,
            SIGMA_P1,
            ROOT_P1,
            2,
            8 * ROOT_P1,
            [1, ROOT_P1, 2 * ROOT_P1, 4 * ROOT_P1, 8 * ROOT_P1],
        ),
    ]
    for eps, sigma, root, cls, cmax, ys in plans:
        nodes = bounded_census(sigma, eps, root, cls, cmax)
        n_at = lambda y, _nodes=nodes: sum(1 for s, _a in _nodes if s <= y)
        checker.check(
            f'eps={eps:+d} census (lower bound, refutation-probative): '
            f'N_lb(y) <= y at {len(ys)} sizes out to {cmax} '
            f'(N_lb({cmax}) = {n_at(cmax)})',
            all(n_at(y) <= y for y in ys),
        )
        checker.check(
            f'eps={eps:+d} census: all sizes >= 1', all(s >= 1 for s, _a in nodes)
        )
        f2 = lambda c9, y, _nodes=nodes: sum(
            1 for s, a in _nodes if a % 9 == c9 and s <= y
        )
        e_ys = [y for y in ys if 2 * y <= cmax]
        checker.check(
            f'eps={eps:+d}: Lemma P (E)-instances f2_{{2a}}(2y) >= '
            f'f2_a(y) on the level-2 aggregates at {len(e_ys)} sizes',
            all(f2((2 * a9) % 9, 2 * y) >= f2(a9, y) for y in e_ys for a9 in range(9)),
        )


def check_decimals(checker: Checker) -> None:
    """Check the bracket decimals by exact integer powers."""
    checker.check(
        '(2*863)^10000 < 1000^10000 * 2^7875 (1 + log2(863/1000) < 7875/10000)',
        (2 * 863) ** 10000 < 1000**10000 * 2**7875,
    )
    checker.check(
        'the same inequality fails at 7874 (decimal exact)',
        not (2 * 863) ** 10000 < 1000**10000 * 2**7874,
    )
    checker.check(
        'bracket order: 3881/10000 < 7875/10000 (lower bound '
        "= L15's k = 3 certificate row)",
        Fraction(3881, 10000) < Fraction(7875, 10000),
    )
    checker.check(
        'Corollary P1 descent numerically vacuous: '
        "863/1000 > 191/250 (L89's k = 2 bound is stronger)",
        Fraction(191, 250) < LAM,
    )


# --------------------------------------------------------------- main


def main() -> int:
    """Run all L113 verification checks."""
    arguments = evidence_parser(
        'Verify L113: level-3 steering rigidity, the exhaustive '
        '19683-schedule sweep with exact Perron certificates, M*_3(-1) '
        'cap constants and the +1 refutation record, and the bracket '
        '3881/10000 <= gamma*_3 <= 1 + log2(863/1000) < '
        '7875/10000.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_rigidity(checker)
    check_sweep(checker, quick)
    vs = check_winner_certificates(checker)
    check_minus_cap(checker, vs[-1])
    check_plus_refutation(checker, vs[+1])
    check_pure_odd(checker)
    check_census(checker)
    check_decimals(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
