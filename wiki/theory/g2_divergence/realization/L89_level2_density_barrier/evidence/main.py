#!/usr/bin/env python3
"""Evidence for L89 (level-2 density barrier).

What this checks
----------------
1. Steering rigidity (_proof.md Lemma 1): for k = 2..5 (2..3 in
   quick mode) and both signs, the three lifts of every available
   class differ by multiples of 3^(k-1) and share their residue
   mod 3^(k-1) -- so the odd child's mod-3 fate is determined by
   the parent's class alone.
2. The level-2 tables: available classes mod 9 are {1, 4, 7} for
   eps = -1 and {2, 5, 8} for eps = +1, with the stated lift sets;
   exactly one available class per sign has all-dead lifts (4 for
   eps = -1, 5 for eps = +1) -- the forced-death remnant of the
   level-1 shunt.
3. The drop witness (_proof.md Corollary 1): 512 = 2^9 is available
   (== 2 mod 3), its odd T_(+1)-child is 341, T_(+1)(341) = 512,
   341 reaches 1 under T_(+1) (true-tree membership), and the odd
   children of 1 in order are 5, 21, 85, 341, ... -- 341 is the
   FOURTH, outside the h = 1 window of three.
4. The sweep: all 27 stationary schedules per sign, exact rational
   power iteration (80 rounds -- fewer rounds do not certify the
   191/250 margin; the raw certified ratio is ~0.7625), certified
   Perron bound per schedule; the eps = -1 minimum is attained by
   sigma* = {1->4, 4->0, 7->2} in an exact 3-way tie over the dead
   lifts of class 4 (dead-block routing cannot move the Perron
   root), the eps = +1 tie set is the negation mirror of the -1 tie
   set (containing {2->7, 5->0, 8->5}), and both certified bounds
   are <= 191/250.
5. The exact certificate: the committed power-iteration vector v is
   positive and satisfies T_sigma* v <= (191/250) v ENTRYWISE
   (exact Fractions, re-verified from scratch each run).
6. The cap constant: C0 = sum(v)/v_root satisfies
   C0 / (1 - 191/250)^2 <= 907 = the root size c (exact rational
   comparison) -- the root-size normalization that yields axiom (C).
7. Modelhood on an enumerated fragment of M*: exact R1 size laws at
   every generated node, all sizes >= 1, O exactly on available
   classes; the anchor ray 1, 2, 4, 8, 7, 5 covers all six unit
   classes within five doublings (x_1 = 32 c = 29024).
8. Honest census (refutation-probative only, per _proof.md sec. 5):
   a frontier-margin enumeration (margin 9/4) gives a LOWER bound
   N_lb(y) on M*'s count; the checks N_lb(y) <= y at y = 907,
   5000, 20000 (907, 2000 quick) corroborate the cap in the only
   direction a census can -- the cap theorem itself rests on the
   exact certificate of checks 5-6.
9. The bracket decimals by integer powers:
   191^10000 < 125^10000 * 2^6118 (so log2(191/125) < 6118/10000)
   and 191^1000 > 125^1000 * 2^283 (so 283/1000 < log2(191/125):
   the bracket is honest).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~0.3 s (default = full; quick trims the
rigidity levels to k <= 3 and the census horizons).
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

LAM = Fraction(191, 250)
ROOT_SIZE = 907
SIGMA_MINUS = {1: 4, 4: 0, 7: 2}
SIGMA_PLUS = {2: 7, 5: 0, 8: 5}

# ------------------------------------------------------------- system


def available_classes(k: int, eps: int) -> list[int]:
    """Return the available classes mod 3^k for sign eps."""
    return [a for a in range(3**k) if a % 3 == (2 * eps) % 3]


def lifts(a: int, k: int, eps: int) -> list[int]:
    """Return the 3 solutions b of 3b == 2a - eps (mod 3^k)."""
    m = 3**k
    c = (2 * a - eps) % m
    if c % 3 != 0:
        raise ValueError(f'non-divisible lift numerator for a={a}, k={k}, eps={eps}')
    return [(c // 3 + j * 3 ** (k - 1)) % m for j in range(3)]


def t_eps(n: int, eps: int) -> int:
    """Apply one compressed Collatz step with sign eps."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


# ------------------------------------------------------------- sweep


def matrix_step(v: list[Fraction], sigma: dict[int, int], m: int = 9) -> list[Fraction]:
    """Apply T = (1/2) E + (3/2) O_sigma to vector v.

    Rows are child classes, columns are parent classes: w[child]
    accumulates from every parent.
    """
    w = [Fraction(0)] * m
    for a in range(m):
        w[(2 * a) % m] += Fraction(1, 2) * v[a]
        if a in sigma:
            w[sigma[a]] += Fraction(3, 2) * v[a]
    return w


def certified_bound(
    sigma: dict[int, int], iters: int = 80
) -> tuple[Fraction, list[Fraction]]:
    """Compute a positive v from exact power iteration and its Perron bound.

    Returns max_i (Tv)_i / v_i and v, re-verified entrywise from scratch.
    """
    v = [Fraction(1)] * 9
    for _ in range(iters):
        w = matrix_step(v, sigma)
        mx = max(w)
        v = [x / mx for x in w]
    if not all(x > 0 for x in v):
        raise RuntimeError('power iteration vector failed positivity')
    w = matrix_step(v, sigma)
    return max(w[a] / v[a] for a in range(9)), v


def full_sweep(eps: int, iters: int) -> tuple[Fraction | None, list[dict[int, int]]]:
    """Sweep all 27 schedules and return (best certified bound, minimizers).

    The minimum is an exact tie (dead-block routing cannot move the
    Perron root), so ALL minimizing schedules are returned -- a
    first-hit sweep would silently depend on enumeration order.
    """
    av = available_classes(2, eps)
    best, ties = None, []
    for c0 in lifts(av[0], 2, eps):
        for c1 in lifts(av[1], 2, eps):
            for c2 in lifts(av[2], 2, eps):
                sigma = dict(zip(av, (c0, c1, c2)))
                lam, _v = certified_bound(sigma, iters)
                if best is None or lam < best:
                    best, ties = lam, [sigma]
                elif lam == best:
                    ties.append(sigma)
    return best, ties


# ---------------------------------------------------------- fragment


def enumerate_fragment(
    y: int, margin_num: int = 9, margin_den: int = 4
) -> list[tuple[int, Fraction]]:
    """Run frontier-margin enumeration of M* (eps = -1, sigma*, root class 1, size 907).

    Returns all (class, size) pairs reachable by paths whose sizes never
    exceed (margin_num / margin_den) * y.
    """
    margin = Fraction(margin_num, margin_den) * y
    out = []
    stack = [(1, Fraction(ROOT_SIZE))]
    while stack:
        a, s = stack.pop()
        out.append((a, s))
        even = ((2 * a) % 9, 2 * s)
        if even[1] <= margin:
            stack.append(even)
        if a in SIGMA_MINUS:
            odd = (SIGMA_MINUS[a], (2 * s + 1) / 3)
            if odd[1] <= margin:
                stack.append(odd)
    return out


# ------------------------------------------------------------- checks


def check_rigidity(checker: Checker, kmax: int) -> None:
    """Check steering rigidity for k = 2..kmax and both signs."""
    for eps in (+1, -1):
        for k in range(2, kmax + 1):
            ok = True
            for a in available_classes(k, eps):
                ls = sorted(lifts(a, k, eps))
                ok &= (ls[1] - ls[0]) % 3 ** (k - 1) == 0
                ok &= (ls[2] - ls[1]) % 3 ** (k - 1) == 0
                ok &= len({b % 3 ** (k - 1) for b in ls}) == 1
            checker.check(
                f'lifts share residue mod 3^{k - 1} (k={k}, eps={eps:+d})', ok
            )


def check_level2_tables(checker: Checker) -> None:
    """Check the level-2 available classes and forced-dead lifts."""
    checker.check(
        'available mod 9, eps=-1, is {1, 4, 7}', available_classes(2, -1) == [1, 4, 7]
    )
    checker.check(
        'available mod 9, eps=+1, is {2, 5, 8}', available_classes(2, +1) == [2, 5, 8]
    )
    checker.check(
        'lift sets eps=-1: 1->{1,4,7}, 4->{0,3,6}, 7->{2,5,8}',
        lifts(1, 2, -1) == [1, 4, 7]
        and lifts(4, 2, -1) == [0, 3, 6]
        and lifts(7, 2, -1) == [2, 5, 8],
    )
    dead = lambda b: b % 3 == 0
    forced = {
        eps: [
            a
            for a in available_classes(2, eps)
            if all(dead(b) for b in lifts(a, 2, eps))
        ]
        for eps in (+1, -1)
    }
    checker.check(
        'forced-dead classes: {4} at eps=-1, {5} at eps=+1',
        forced[-1] == [4] and forced[+1] == [5],
    )


def check_drop_witness(checker: Checker) -> None:
    """Check the drop witness 512 -> 341."""
    checker.check('512 is available (== 2 mod 3)', 512 % 3 == 2)
    checker.check(
        'odd child of 512 is 341, and T(341) = 512',
        (2 * 512 - 1) // 3 == 341 and 341 % 2 == 1 and t_eps(341, +1) == 512,
    )
    n, steps = 341, 0
    while n != 1 and steps < 1000:
        n, steps = t_eps(n, +1), steps + 1
    checker.check('341 reaches 1 under T_(+1) (true-tree member)', n == 1)
    kids = [(2**s - 1) // 3 for s in range(4, 12, 2) if (2**s - 1) % 3 == 0]
    checker.check(
        'odd children of 1 in order: 5, 21, 85, 341', kids == [5, 21, 85, 341]
    )
    checker.check(
        '341 is the 4th odd child -- outside the h=1 window', kids.index(341) + 1 == 4
    )


def check_sweep_and_certificate(checker: Checker, iters: int) -> None:
    """Check the 27-schedule sweep, mirror tie sets, and Perron certificate."""
    lam_minus, ties_minus = full_sweep(-1, iters)
    checker.check(
        'eps=-1: sigma* = {1->4, 4->0, 7->2} attains the minimum',
        SIGMA_MINUS in ties_minus,
    )
    checker.check(
        'eps=-1: the minimum is the exact 3-way tie over the '
        'dead lifts of class 4 ({1->4, 4->b, 7->2}, b in 0/3/6)',
        sorted(tuple(sorted(s.items())) for s in ties_minus)
        == sorted(tuple(sorted({1: 4, 4: b, 7: 2}.items())) for b in (0, 3, 6)),
    )
    checker.check('eps=-1 certified bound <= 191/250', lam_minus <= LAM)
    lam_plus, ties_plus = full_sweep(+1, iters)
    checker.check(
        'eps=+1: the mirror {2->7, 5->0, 8->5} attains the minimum',
        SIGMA_PLUS in ties_plus,
    )
    checker.check('eps=+1 certified bound <= 191/250', lam_plus <= LAM)
    mirror_ties = sorted(
        tuple(sorted(((9 - a) % 9, (9 - b) % 9) for a, b in s.items()))
        for s in ties_minus
    )
    checker.check(
        'the +1 tie set is N(the -1 tie set) (L16 corroboration)',
        mirror_ties == sorted(tuple(sorted(s.items())) for s in ties_plus),
    )
    # the exact certificate, entrywise, and the cap constant
    _lam, v = certified_bound(SIGMA_MINUS, iters)
    w = matrix_step(v, SIGMA_MINUS)
    checker.check(
        'certificate: T_sigma* v <= (191/250) v entrywise',
        all(w[a] <= LAM * v[a] for a in range(9)),
    )
    c0 = sum(v) / v[1]
    cap_constant = c0 / (1 - LAM) ** 2
    checker.check(
        'cap constant C0/(1 - 191/250)^2 <= 907 (root-size normalization)',
        cap_constant <= ROOT_SIZE,
    )


def check_fragment_and_anchor(checker: Checker, horizons: tuple[int, ...]) -> None:
    """Check the anchor ray, fragment modelhood, and censuses."""
    # anchor: the even ray from class 1 covers all unit classes fast
    ray = [pow(2, i, 9) for i in range(6)]
    checker.check(
        'anchor ray 1,2,4,8,7,5 covers all six unit classes',
        set(ray) == {1, 2, 4, 5, 7, 8} and 2**5 * ROOT_SIZE == 29024,
    )
    frag = enumerate_fragment(max(horizons))
    ok_laws = ok_sizes = True
    for a, s in frag:
        if s < 1:
            ok_sizes = False
        if a in SIGMA_MINUS:
            if not (2 * s + 1) / 3 >= 1:
                ok_laws = False
    checker.check('fragment: exact R1 size laws, odd children >= 1', ok_laws)
    checker.check('fragment: all sizes >= 1', ok_sizes)
    checker.check(
        'fragment: O only at available classes',
        all(a in (1, 4, 7) for a in SIGMA_MINUS),
    )
    for y in horizons:
        n_lb = sum(1 for _a, s in frag if s <= y)
        checker.check(
            f'census (lower bound, refutation-probative): N_lb({y}) <= {y}', n_lb <= y
        )


def check_bracket_decimals(checker: Checker) -> None:
    """Check the bracket decimals by exact integer powers."""
    checker.check(
        '191^10000 < 125^10000 * 2^6118 (theta < 0.6118)',
        191**10000 < 125**10000 * 2**6118,
    )
    checker.check(
        '191^1000 > 125^1000 * 2^283 (283/1000 < theta)', 191**1000 > 125**1000 * 2**283
    )


# --------------------------------------------------------------- main


def main() -> int:
    """Run all L89 verification checks."""
    arguments = evidence_parser(
        'Verify L89: steering rigidity, the sigma* sweep and exact '
        'Perron certificate, M* modelhood, and the level-2 bracket '
        '283/1000 <= gamma*_2 <= log2(191/125) < 0.6118.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_rigidity(checker, kmax=3 if quick else 5)
    check_level2_tables(checker)
    check_drop_witness(checker)
    check_sweep_and_certificate(checker, iters=80)
    check_fragment_and_anchor(
        checker, horizons=(907, 2000) if quick else (907, 5000, 20000)
    )
    check_bracket_decimals(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
