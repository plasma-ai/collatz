#!/usr/bin/env python3
"""Evidence for L87 (windowed full-window subtree W_h).

What this checks
----------------
1. Construction sanity on the pruned enumerations of OddW_1 and
   OddW_2 to x = 10^5 (10^4 quick): every member is odd and
   positive; kept children are integral ((2^(eps+2t) u - 1)/3 with
   eps = 2 for u == 1 mod 3, eps = 1 for u == 2 mod 3); every kept
   child v satisfies 3v + 1 = 2^(eps+2t) u (so v is an odd
   C-preimage along a halving ray of u); sterile members are
   exactly those divisible by 3.
2. Ancestry: every member of OddW_1 cap [1, 10^4] reaches 1 under
   the charter map C (n -> n/2 even, 3n + 1 odd) -- FullW_h sits
   inside Anc(1) (the +1-specific root-membership input, checked
   directly).
3. Expansion: every kept child of every enumerated unit node
   exceeds 2u (minimal branch (8u - 1)/3 > 2u), so the prune-at-x
   enumeration is complete.
4. Full windows (h = 2): the 9 kept children of every enumerated
   unit node realize every class mod 9 exactly once (and mod 3
   exactly three times each).
5. Stationary type structure (h = 1, 2): exactly 3^(h-1) kept
   children each of sterile / eps' = 2 / eps' = 1 type; classes
   mod 3 advance by +1 with t; the sterile offset t_0(u) is the
   same for all nodes sharing u mod 9 (an explicit 6-entry table on
   the unit residues mod 9).
6. The rotation and the mod-9 bijection: sigma(x) = 4x + 1,
   sigma^3(x) = 64x + 21 == x + 3 (mod 9); over every unit u <= 400,
   the three mod-9 lifts u, u + 3, u + 6 of a fixed class mod 3
   carry three DISTINCT sterile offsets (a bijection onto
   {0, 1, 2}).
7. Marginal closure at level 2 (h = 2): within each fertile type
   group of every enumerated unit node, the children's own sterile
   offsets take each value in {0, 1, 2} exactly 3^(h-2) = 1 time.
8. The pairing witness: u = 1 and u = 13 (both == 1 mod 3, equal
   mod 3, different mod 9) have level-1 window maps (2, 0, 1) vs
   (0, 1, 2) -- the level-1 map needs u mod 9.
9. The exact counting recursion (h = 1, 2): the closed-form count
   1 + sum over unit nodes u <= x of #{t in [1, 3^h] :
   2^(eps+2t) u <= 3x + 1} equals the enumerated |OddW_h cap [1, x]|
   at every checked x; the ray identity N_h(x) = sum over members
   m <= x of (floor(log2(x/m)) + 1) equals the direct size of
   { 2^k m <= x } (rays disjoint, no element counted twice).
10. Sign mirror (3x - 1, root 5): children (2^(eps+2t) u + 1)/3
    with the swapped eps (1 for u == 1 mod 3, 2 for u == 2 mod 3),
    rotation sigma_-(x) = 4x - 1 with sigma_-^3 == x - 3 (mod 9);
    classes advance by +2 mod 3 (witness u = 5: kept children mod 3
    read 0, 2, 1); the eps'-TYPE offset pattern holds verbatim
    (sterile at t_0, eps' = 2 at t_0 + 1, eps' = 1 at t_0 + 2);
    expansion and the counting recursion transfer for x >= 5, and
    at x = 4 the formula's root term overcounts (formula 1, truth
    0) -- the recursion transfers only from the root up.
11. The certified exponent bracket for h = 1 (exact rationals,
    pure-integer power inequalities, no floats):
    UPPER at theta = 2/5: entry bounds r(k) >= (24/(7 2^k))^(2/5)
    certified by r_num^5 * 49 * 4^k >= 576 * r_den^5, and the
    per-window weighted domination sum w_eps' r(k) <= w_eps
    verified for ALL SIX realizable types (eps, s) at w = (1, 3/4),
    with minimal row slack delta = 13938251/400000000 (attained at
    (eps, s) = (2, 3)) and root constant C_up = (3/delta) w_2 =
    900000000/13938251 (~64.6).
    LOWER at theta = 3/20: the max-k comparison rows reduce to the
    integer inequalities 27 >= 2 (row eps = 1, k = 7) and 27 >= 16
    (row eps = 2, k = 8), i.e. M_lo(3/20) w >= w at w = (1, 1); the
    base-range calibration (2^8/3)^(3/20) <= 2 reduces to
    2^4 <= 27, fixing c_lo = 1/4.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick and full; quick trims the enumeration
horizon from 10^5 to 10^4).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser


def eps_of(u: Any, sign: Any) -> Any:
    """Window exponent eps(u): +1 side 2/1, -1 side 1/2 by class."""
    if sign == +1:
        return 2 if u % 3 == 1 else 1
    return 1 if u % 3 == 1 else 2


def kept_children(u: Any, h: Any, sign: Any) -> Any:
    """Kept-window children t = 1..3^h (integral by construction)."""
    e = eps_of(u, sign)
    out = []
    for t in range(1, 3**h + 1):
        numerator = (1 << (e + 2 * t)) * u - sign
        if not (numerator % 3 == 0):
            raise AssertionError('check failed: numerator % 3 == 0')
        out.append(numerator // 3)
    return out


def enumerate_oddw(h: Any, x: Any, sign: Any, root: Any) -> Any:
    """OddW_h cap [1, x] by the pruned recursion (complete by (b))."""
    members = set()
    stack = [root] if root <= x else []
    while stack:
        u = stack.pop()
        if u in members:
            continue
        members.add(u)
        if u % 3 == 0:
            continue  # sterile: no odd children recurse
        for v in kept_children(u, h, sign):
            if v <= x:
                stack.append(v)
    return members


def reaches_one(n: Any, cap: Any = 100000) -> Any:
    """Compute reaches one."""
    for _ in range(cap):
        if n == 1:
            return True
        n = n // 2 if n % 2 == 0 else 3 * n + 1
    return False


def recursion_count(h: Any, x: Any, sign: Any, members: Any) -> Any:
    """The literal closed-form count of Lemma (c): 1 + window sums.

    The leading 1 is the root term; the identity holds for
    x >= root (on the +1 side the root is 1, so for every x >= 1).
    """
    total = 1
    for u in members:
        if u % 3 == 0 or u > x:
            continue
        e = eps_of(u, sign)
        total += sum(
            1 for t in range(1, 3**h + 1) if (1 << (e + 2 * t)) * u <= 3 * x + sign
        )
    return total


def sterile_offset(u: Any, h: Any, sign: Any) -> Any:
    """0-indexed residue class of the sterile positions mod 3."""
    children = kept_children(u, h, sign)
    offsets = {t % 3 for t, v in enumerate(children, start=1) if v % 3 == 0}
    if not (len(offsets) == 1):
        raise AssertionError('check failed: len(offsets) == 1')
    return offsets.pop()


# ------------------------------------------------------ struct checks


def check_construction(checker: Checker, xmax: Any) -> Any:
    """Check construction."""
    for h in (1, 2):
        members = enumerate_oddw(h, xmax, +1, 1)
        units = [u for u in members if u % 3]
        ok_odd = all(m % 2 == 1 and m >= 1 for m in members)
        ok_preimage = all(
            3 * v + 1 == (1 << (eps_of(u, +1) + 2 * t)) * u
            for u in units
            for t, v in enumerate(kept_children(u, h, +1), start=1)
        )
        ok_expand = all(v > 2 * u for u in units for v in kept_children(u, h, +1))
        checker.check(
            f'h = {h}: members odd, children are odd C-preimages on halving rays',
            ok_odd and ok_preimage,
        )
        checker.check(
            f'h = {h}: every kept child > 2u (expansion, complete enumeration)',
            ok_expand,
        )
        if h == 2:
            ok_window = all(
                sorted(v % 9 for v in kept_children(u, 2, +1)) == list(range(9))
                for u in units
            )
            checker.check(
                'h = 2: kept window realizes every class mod 9 exactly once', ok_window
            )
        counts_ok = True
        offset_table = {}
        for u in units:
            children = kept_children(u, h, +1)
            sterile = [v for v in children if v % 3 == 0]
            type2 = [v for v in children if v % 3 == 1]
            type1 = [v for v in children if v % 3 == 2]
            counts_ok &= len(sterile) == len(type2) == len(type1) == 3 ** (h - 1)
            counts_ok &= all(
                (children[t] - children[t - 1]) % 3 == 1
                for t in range(1, len(children))
            )
            offset_table.setdefault(u % 9, set()).add(sterile_offset(u, h, +1))
        checker.check(
            f'h = {h}: exact type counts 3^(h-1) each, class advance +1 mod 3',
            counts_ok,
        )
        checker.check(
            f'h = {h}: sterile offset determined by u mod 9',
            all(len(v) == 1 for v in offset_table.values()),
        )
    return enumerate_oddw(1, xmax, +1, 1)


def check_rotation_and_bijection(checker: Checker) -> None:
    """Check rotation and bijection."""
    checker.check(
        'sigma^3(x) = 64x + 21 == x + 3 (mod 9)',
        all((64 * x + 21 - (x + 3)) % 9 == 0 for x in range(9)),
    )
    ok = True
    for u in range(1, 401):
        if u % 3 == 0 or u % 2 == 0:
            continue
        lifts = [u, u + 3, u + 6]
        offsets = {sterile_offset(v, 1, +1) for v in lifts}
        ok &= offsets == {0, 1, 2}
    checker.check(
        'mod-9 lifts of a unit class biject onto the '
        'sterile offsets (all odd units <= 400)',
        ok,
    )


def check_marginal_closure(checker: Checker, xmax: Any) -> None:
    """Check marginal closure."""
    members = enumerate_oddw(2, xmax, +1, 1)
    ok = True
    for u in sorted(m for m in members if m % 3):
        children = kept_children(u, 2, +1)
        for target_class in (1, 2):
            group = [v for v in children if v % 3 == target_class]
            offsets = sorted(sterile_offset(v, 2, +1) for v in group)
            ok &= offsets == [0, 1, 2]
    checker.check(
        "h = 2 marginal closure: each fertile group's own "
        'sterile offsets hit {0,1,2} exactly once',
        ok,
    )


def check_pairing_witness(checker: Checker) -> None:
    """Check pairing witness."""
    maps = {u: tuple(v % 3 for v in kept_children(u, 1, +1)) for u in (1, 13)}
    checker.check(
        'pairing witness: level-1 window maps of 1 vs 13 are (2,0,1) vs (0,1,2)',
        maps[1] == (2, 0, 1)
        and maps[13] == (0, 1, 2)
        and 1 % 3 == 13 % 3
        and 1 % 9 != 13 % 9,
    )


def check_ancestry(checker: Checker, xmax: Any) -> None:
    """Check ancestry."""
    members = enumerate_oddw(1, xmax, +1, 1)
    checker.check(
        f'every OddW_1 member <= {xmax} reaches 1 under C',
        all(reaches_one(m) for m in members),
    )


def check_recursion(checker: Checker, xmax: Any, horizons: Any) -> None:
    """Check recursion."""
    for h in (1, 2):
        big = enumerate_oddw(h, xmax, +1, 1)
        ok_formula = ok_rays = True
        for x in horizons:
            members = {m for m in big if m <= x}
            ok_formula &= recursion_count(h, x, +1, members) == len(members)
            rays = {
                (m << k)
                for m in members
                for k in range(x.bit_length())
                if (m << k) <= x
            }
            formula = sum((x // m).bit_length() for m in members)
            ok_rays &= len(rays) == formula
        checker.check(
            f'h = {h}: recursion count == enumeration at x in {sorted(horizons)}',
            ok_formula,
        )
        checker.check(f'h = {h}: ray identity N_h(x) exact (disjoint rays)', ok_rays)


def check_mirror(checker: Checker, xmax: Any) -> None:
    """Check mirror."""
    checker.check(
        'sigma_-^3(x) = 64x - 21 == x - 3 (mod 9)',
        all((64 * x - 21 - (x - 3)) % 9 == 0 for x in range(9)),
    )
    members = enumerate_oddw(1, xmax, -1, 5)
    units = [u for u in members if u % 3]
    checker.check(
        'mirror: every kept child > 2u',
        all(v > 2 * u for u in units for v in kept_children(u, 1, -1)),
    )
    ok_advance = all(
        (kept_children(u, 1, -1)[t] - kept_children(u, 1, -1)[t - 1]) % 3 == 2
        for u in units
        for t in (1, 2)
    )
    checker.check('mirror: classes advance by +2 mod 3', ok_advance)
    checker.check(
        'mirror witness u = 5: children mod 3 read (0,2,1)',
        tuple(v % 3 for v in kept_children(5, 1, -1)) == (0, 2, 1),
    )
    ok_types = True
    for u in units:
        children = kept_children(u, 1, -1)
        t0 = sterile_offset(u, 1, -1)
        by_pos = {t % 3: v for t, v in enumerate(children, start=1)}
        ok_types &= by_pos[t0] % 3 == 0
        ok_types &= eps_of(by_pos[(t0 + 1) % 3], -1) == 2
        ok_types &= eps_of(by_pos[(t0 + 2) % 3], -1) == 1
    checker.check(
        "mirror: eps'-type offsets verbatim (sterile t_0, "
        "eps'=2 at t_0+1, eps'=1 at t_0+2)",
        ok_types,
    )
    ok_formula = all(
        recursion_count(1, x, -1, {m for m in members if m <= x})
        == len({m for m in members if m <= x})
        for x in (5, 100, xmax)
    )
    checker.check('mirror: recursion == enumeration for x >= root 5', ok_formula)
    checker.check(
        'mirror: formula overcounts at x = 4 (root term)',
        recursion_count(1, 4, -1, set()) == 1
        and len({m for m in members if m <= 4}) == 0,
    )


# ------------------------------------------------------- the bracket


def entry_bound(k: Any, digits: Any = 10**8) -> Any:
    """Least r = n/digits with r^5 >= (24/(7 2^k))^2, certified by n^5 * 49 * 4^k >= 576 * digits^5 (pure integers)."""
    target = 576 * digits**5
    n = 1
    step = digits
    while step:
        while (n + step) ** 5 * 49 * 4**k < target:
            n += step
        step //= 2
    n += 1
    if not (n**5 * 49 * 4**k >= target):
        raise AssertionError('check failed: n ** 5 * 49 * 4 ** k >= target')
    if not ((n - 1) ** 5 * 49 * 4**k < target):
        raise AssertionError('check failed: (n - 1) ** 5 * 49 * 4 ** k < target')
    return Fraction(n, digits)


TYPES = {
    (1, 1): ((5, 2), (7, 1)),
    (1, 2): ((7, 2), (3, 1)),
    (1, 3): ((3, 2), (5, 1)),
    (2, 1): ((6, 2), (8, 1)),
    (2, 2): ((8, 2), (4, 1)),
    (2, 3): ((4, 2), (6, 1)),
}


def check_bracket(checker: Checker, xmax: Any) -> None:
    """Check bracket."""
    weights = {1: Fraction(1), 2: Fraction(3, 4)}
    slack = {}
    for (eps, s), branches in TYPES.items():
        lhs = sum(weights[e2] * entry_bound(k) for k, e2 in branches)
        slack[(eps, s)] = weights[eps] - lhs
    checker.check(
        'upper: all six window inequalities hold at '
        'theta = 2/5 with w = (1, 3/4), strict slack',
        all(v > 0 for v in slack.values()),
    )
    delta = min(slack.values())
    checker.check(
        'upper: minimal slack delta = 13938251/400000000 at (eps, s) = (2, 3)',
        delta == Fraction(13938251, 400000000) and min(slack, key=slack.get) == (2, 3),
    )
    checker.check(
        'upper: C_up = (3/delta) w_2 = 900000000/13938251',
        3 / delta * weights[2] == Fraction(900000000, 13938251),
    )
    checker.check(
        'types: enumerated nodes realize only the six '
        '(eps, s) types with the stated fertile branches',
        check_type_table(xmax),
    )
    checker.check(
        'lower row eps = 1: 2 (3/2^7)^(3/20) >= 1 (integer form 27 >= 2)',
        27 >= 2 and 2**20 * 27 >= 2**21,
    )
    checker.check(
        'lower row eps = 2: 2 (3/2^8)^(3/20) >= 1 (integer form 27 >= 16)',
        27 >= 16 and 2**20 * 27 >= 2**24,
    )
    checker.check(
        'lower base range: (2^8/3)^(3/20) <= 2 (integer form 2^4 <= 27)', 2**4 <= 27
    )


def check_type_table(xmax: Any) -> Any:
    """The six-type table: fertile (k, eps') branches per (eps, s)."""
    members = enumerate_oddw(1, xmax, +1, 1)
    ok = True
    for u in (m for m in members if m % 3):
        eps = eps_of(u, +1)
        s = 1 + next(t for t, v in enumerate(kept_children(u, 1, +1)) if v % 3 == 0)
        expected = TYPES[(eps, s)]
        actual = tuple(
            (eps + 2 * t, eps_of(v, +1))
            for t, v in enumerate(kept_children(u, 1, +1), start=1)
            if v % 3
        )
        ok &= set(actual) == set(expected)
    return ok


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L87: the windowed full-window subtree W_h -- exact '
        'stationary structure, expansion/completeness, the counting '
        'recursion, the pairing obstruction witness, the sign '
        'mirror, and the certified bracket theta(W_1) in '
        '[3/20, 2/5].'
    ).parse_args()
    quick = arguments.quick
    xmax = 10**4 if quick else 10**5
    checker = Checker()
    check_construction(checker, xmax)
    check_rotation_and_bijection(checker)
    check_marginal_closure(checker, xmax)
    check_pairing_witness(checker)
    check_ancestry(checker, min(xmax, 10**4))
    check_recursion(checker, xmax, horizons=(100, 10**3, xmax))
    check_mirror(checker, xmax)
    check_bracket(checker, xmax)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
