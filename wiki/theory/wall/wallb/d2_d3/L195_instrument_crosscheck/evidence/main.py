#!/usr/bin/env python3
"""Evidence for L195 (door-2 instrument: fresh evaluator cross-checked).

What this checks (exact integer arithmetic on every claim-bearing
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. Enclosure: 2^84 < 3^53 and 3^306 < 2^485 hold as integer
   comparisons, certifying 84/53 < log2(3) < 485/306 (written L3);
   the symbolic a + b L3 arithmetic decides the signs of
   L3 - 84/53 (> 0), L3 - 485/306 (< 0), 2 - L3 (> 0), and 0 (= 0)
   by exact integer power comparison with a fail-loud size cap.
2. Schedule exactness: s1(x) = floor((p/q) log2 x) computed as the
   largest K with 2^(Kq) <= x^p agrees with brute-force search at
   (p, q) in {(1,2), (1,1), (2,1), (2,3)} on 1 <= x < 200 and at
   x in {2^50 - 3, 2^50, 2^50 + 3}.
3. Endpoint identity: on every compared random window,
   2^k x_k = 3^o x_0 + cp with cp >= 0 exactly (o = odd-step count,
   cp the exact remainder) -- an internal consistency check the
   canonical evaluator does not provide.
4. THE CROSS-CHECK (the claim's core): the fresh evaluator's window
   increment data agrees MATCH-EXACT on the fields (o, D per
   U_PRIMARY, h0, h1 mod 2^m) with the canonical evaluator -- L167's,
   imported AT RUN TIME from its evidence home
   (wiki/theory/g0_cycles/L167_marf_no_decrease_certificate/evidence/util/,
   a read-only cross-estate import, never copied: the custody design
   is part of the claim, since agreement between two independent
   implementations is the claim's content) -- on
   (a) 371 seeded-random windows (400 attempts minus orbits hitting
       1, where the x-1 read would hit nu2(0); skipped windows are
       excluded, never asserted), members to 2^201, window lengths
       to 64, m in {0, 2, 4}; and
   (b) 192 kill-family comparisons (3 t-values x 4 w-values x 4
       families x 4 lengths) over 156 distinct windows -- the jump-x
       member is built at one wt per t, independent of w, so its 12
       windows recur at each w-value -- reaching window lengths to 182
       and members to 2^230.
   The counts 371 and 192 and the reach maxima are asserted exactly.
5. Structural distinctness spot-check: the fresh evaluator derives o
   from the parity word and carries the exact remainder cp; the
   canonical evaluator counts odd steps directly and carries no
   remainder -- the identity 2^k x_k = 3^o x_0 + cp is checked here
   against the canonical o as well, so the two routes to o coincide.

The schedules s2/s2a (k = c nu2(x+1), k = a + c nu2(x+1)) are
evaluated and sanity-checked at spot members (degenerate k = 0 on
even x for s2; fixed window a on nu2(x+1) = 0 members for s2a).

Runtime: --quick and full are identical (< 5 s); the full battery is
cheap because every window is endpoint arithmetic on big ints.
"""

from __future__ import annotations

import os
import random
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored fresh core (trimmed to the slice this claim consumes): the
# exact evaluator whose agreement with the canonical one IS the claim.
# Re-derivation of the door-2 shared window calculus: map, nu2, window
# increment data with exact remainder, schedules, symbolic L3
# arithmetic, kill-family constructors.
# ----------------------------------------------------------------------

# enclosure witnesses, re-proved at import (enforced under python -O)
if not (2**84 < 3**53 and 3**306 < 2**485):
    raise RuntimeError('log2(3) enclosure witnesses failed')

# primary observable set: u(x) = c*x + a as (c, a) pairs
U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))

_POW_BIT_CAP = 10**7  # fail-loud cap on power-comparison operand bits


def _cmp_L3_to_frac(p: int, q: int) -> int:
    """Return sign(L3 - p/q) for q > 0 by exact power comparison.

    L3 > p/q <=> 3^q > 2^p.
    """
    if q <= 0:
        raise ValueError(f'denominator must be positive, got {q}')
    if p <= 0:
        return 1
    if p > _POW_BIT_CAP or q * 2 > _POW_BIT_CAP:
        raise OverflowError('power comparison beyond fail-loud cap')
    lhs, rhs = 3**q, 1 << p
    return (lhs > rhs) - (lhs < rhs)


class L3Lin:
    """Exact value a + b*L3 with a, b rational; total order decidable."""

    __slots__ = ('a', 'b')

    def __init__(self: L3Lin, a: int | Fraction = 0, b: int | Fraction = 0) -> None:
        """Initialize a + b * L3."""
        self.a = Fraction(a)
        self.b = Fraction(b)

    def sign(self: L3Lin) -> int:
        """Return the exact sign (-1, 0, or +1) of a + b * L3."""
        if self.b == 0:
            return (self.a > 0) - (self.a < 0)
        r = -self.a / self.b
        s = _cmp_L3_to_frac(r.numerator, r.denominator)
        return s if self.b > 0 else -s


def nu2(n: int) -> int:
    """Return the 2-adic valuation of nonzero integer n."""
    if n == 0:
        raise ValueError('nu2(0) undefined -- family must pin u(x) away from 0')
    return (n & -n).bit_length() - 1


def t_map(x: int) -> int:
    """Apply one compressed Collatz step."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def orbit(x0: int, k: int) -> list[int]:
    """Return the length-(k + 1) T-orbit starting from x0."""
    xs = [x0]
    for _ in range(k):
        xs.append(t_map(xs[-1]))
    return xs


def window_data(
    x0: int,
    k: int,
    U: tuple[tuple[int, int], ...] = U_PRIMARY,
    m: int = 4,
) -> dict[str, Any]:
    """Return exact window increment data and remainder cp of 2^k x_k = 3^o x_0 + cp.

    Returns dict with keys: o, D (tuple per u in U), h0, h1, cp, x_end, word.
    """
    xs = orbit(x0, k)
    word = ''.join('1' if x & 1 else '0' for x in xs[:-1])
    o = word.count('1')
    D = tuple(nu2(c * xs[k] + a) - nu2(c * xs[0] + a) for (c, a) in U)
    mask = (1 << m) - 1
    cp = (xs[k] << k) - (3**o) * x0
    if cp < 0:
        raise RuntimeError(f'negative window remainder cp={cp} for x0={x0}, k={k}')
    return {
        'o': o,
        'D': D,
        'h0': xs[0] & mask,
        'h1': xs[k] & mask,
        'cp': cp,
        'x_end': xs[k],
        'word': word,
    }


def s1_window(x: int, p: int, q: int) -> int:
    """Return k(x) = floor((p/q) log2 x), exact: largest K with 2^(Kq) <= x^p."""
    if not (x >= 1 and p >= 1 and q >= 1):
        raise ValueError(f's1_window requires positive arguments, got {(x, p, q)}')
    xb = x.bit_length() - 1
    K = max((p * xb) // q, 0)
    xp = x**p
    while (1 << ((K + 1) * q)) <= xp:
        K += 1
    while K > 0 and (1 << (K * q)) > xp:
        K -= 1
    if not ((1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp):
        raise RuntimeError(f's1_window bracket failed for {(x, p, q)}')
    return K


def s2_window(x: int, c: int) -> int:
    """Return c * nu2(x + 1)."""
    return c * nu2(x + 1)


def s2a_window(x: int, a: int, c: int) -> int:
    """Return a + c * nu2(x + 1)."""
    return a + c * nu2(x + 1)


def fam_anchor(t: int, w: int) -> int:
    """Return anchor family member 2^t (2w + 1) - 1."""
    return (1 << t) * (2 * w + 1) - 1


def fam_jump_x1(j: int, t: int, w: int) -> int:
    """Return jump-x1 family member 2^j * fam_anchor(t, w)."""
    if j < 1:
        raise ValueError(f'j must be >= 1, got {j}')
    return (1 << j) * fam_anchor(t, w)


def fam_desc(t: int, w: int) -> int:
    """Return descent family member 2^t (2w + 1)."""
    return (1 << t) * (2 * w + 1)


def fam_jump_x(j: int, t: int, wt_class: int = 0) -> tuple[int, int]:
    """Return jump-x family member (2^j * z, wt)."""
    if j < 1:
        raise ValueError(f'j must be >= 1, got {j}')
    base = 1 if (t + 1) % 2 == 0 else 2
    wt = base + 6 * wt_class
    if wt % 2 == 0:
        wt += 3
    num = (1 << (t + 1)) * wt - 1
    if num % 3 != 0:
        raise RuntimeError(f'jump_x numerator not divisible by 3: {num}')
    z = num // 3
    if z % 2 != 1:
        raise RuntimeError(f'jump_x z not odd: {z}')
    return (1 << j) * z, wt


# ----------------------------------------------------------------------
# Canonical evaluator: L167's, imported at run time from its evidence
# home. NEVER copied -- the never-copied custody is load-bearing: the
# claim is agreement between two independently written evaluators.
# ----------------------------------------------------------------------

_HERE = os.path.dirname(os.path.abspath(__file__))
_L167_UTIL = os.path.normpath(
    os.path.join(
        _HERE,
        '..',
        '..',
        '..',
        '..',
        '..',
        'g0_cycles',
        'L167_marf_no_decrease_certificate',
        'evidence',
        'util',
    )
)
if not os.path.isfile(os.path.join(_L167_UTIL, 'marf.py')):
    raise FileNotFoundError('canonical evaluator home not found: ' + _L167_UTIL)
sys.path.insert(0, _L167_UTIL)
import marf  # noqa: E402  (canonical side, cross-estate runtime import)


def canonical_vector(x0: int, k: int, m: int) -> dict[str, Any]:
    """Return the canonical evaluator's (o, D, h0, h1) in this suite's field order.

    marf keys D by (c, a) form; h is an (h0, h1) pair.
    """
    vec = marf.increment_vector(x0, k, marf.t_honest, m, marf.U_PRIMARY)
    return {
        'o': vec['o'],
        'D': tuple(vec['d'][form] for form in marf.U_PRIMARY),
        'h0': vec['h'][0],
        'h1': vec['h'][1],
    }


# ----------------------------------------------------------------------
# The battery
# ----------------------------------------------------------------------


def main() -> None:
    """Run all L195 cross-check verification legs."""
    evidence_parser(
        'Verify L195 (door-2 instrument): fresh exact evaluator '
        'match-exact vs the canonical (L167) evaluator on 371 '
        'seeded-random windows + 192 kill-family comparisons (156 '
        'distinct windows), endpoint identity '
        'per random window, enclosure and schedule exactness.'
    ).parse_args()
    checker = Checker()

    # 1. enclosure + symbolic sign decisions
    checker.check(
        'enclosure witnesses 2^84 < 3^53 and 3^306 < 2^485',
        2**84 < 3**53 and 3**306 < 2**485,
    )
    checker.check(
        'L3Lin signs: L3 - 84/53 > 0, L3 - 485/306 < 0, 2 - L3 > 0, 0 = 0',
        L3Lin(Fraction(-84, 53), 1).sign() == 1
        and L3Lin(Fraction(-485, 306), 1).sign() == -1
        and L3Lin(2, -1).sign() == 1
        and L3Lin(0, 0).sign() == 0,
    )

    # 2. schedule exactness vs brute force
    ok = True
    for p, q in ((1, 2), (1, 1), (2, 1), (2, 3)):
        for x in [*range(1, 200), 2**50 - 3, 2**50, 2**50 + 3]:
            K = s1_window(x, p, q)
            Kb = 0
            while (1 << ((Kb + 1) * q)) <= x**p:
                Kb += 1
            ok = ok and Kb == K
    checker.check('s1 schedule exact vs brute force (4 rates)', ok)
    checker.check(
        's2 degenerate on even x (nu2(x+1) = 0 => k = 0)',
        s2_window((1 << 120) + 6, 1) == 0 and s2_window((1 << 120) + 6, 7) == 0,
    )
    checker.check(
        's2a fixed window a on nu2(x+1) = 0 members',
        s2a_window((1 << 120) + 6, 3, 1) == 3
        and s2a_window(fam_jump_x1(1, 100, 0), 6, 2) == 6,
    )

    # 3+4a. random-leg cross-check (seeded; skip condition excludes,
    # never asserts) + endpoint identity per compared window
    rng = random.Random(20260713)
    checked = 0
    max_bits = 0
    max_len = 0
    all_match = True
    all_ident = True
    for _ in range(400):
        bits = rng.choice([8, 16, 30, 60, 120, 200])
        x0 = rng.getrandbits(bits) | (1 << bits) | 1
        if rng.random() < 0.5:
            x0 += 1
        k = rng.randrange(1, 65)
        m = rng.choice([0, 2, 4])
        if 1 in orbit(x0, k):
            continue
        mine = window_data(x0, k, U_PRIMARY, m)
        theirs = canonical_vector(x0, k, m)
        all_match = all_match and (
            mine['o'] == theirs['o']
            and mine['D'] == theirs['D']
            and mine['h0'] == theirs['h0']
            and mine['h1'] == theirs['h1']
        )
        all_ident = all_ident and (
            (mine['x_end'] << k) == 3 ** theirs['o'] * x0 + mine['cp']
            and mine['cp'] >= 0
        )
        checked += 1
        max_bits = max(max_bits, x0.bit_length())
        max_len = max(max_len, k)
    checker.check(
        'random leg: every compared window MATCH-EXACT on (o, D, h0, h1)', all_match
    )
    checker.check(
        'random leg: endpoint identity 2^k x_k = 3^o x_0 + cp '
        'per window (against the canonical o)',
        all_ident,
    )
    checker.check(
        'random leg count: 371 compared (400 attempts minus orbits hitting 1)',
        checked == 371,
    )
    checker.check(
        'random leg reach: members to 2^201, lengths to 64',
        max_bits == 201 and max_len == 64,
    )

    # 4b. family-leg cross-check (the windows the bar verdicts use)
    fams = 0
    fam_max_bits = 0
    fam_max_len = 0
    all_match = True
    for t in (40, 90, 185):
        for w in (0, 1, 5, (1 << 40) + 3):
            for x0 in (
                fam_anchor(t, w),
                fam_jump_x1(3, t, w),
                fam_desc(t, w),
                fam_jump_x(2, t, 1)[0],
            ):
                for k in (1, 7, t // 2, t - 3):
                    if k < 1:
                        continue
                    mine = window_data(x0, k, U_PRIMARY, 4)
                    theirs = canonical_vector(x0, k, 4)
                    all_match = all_match and (
                        mine['o'] == theirs['o']
                        and mine['D'] == theirs['D']
                        and mine['h0'] == theirs['h0']
                        and mine['h1'] == theirs['h1']
                    )
                    fams += 1
                    fam_max_bits = max(fam_max_bits, x0.bit_length())
                    fam_max_len = max(fam_max_len, k)
    checker.check(
        'family leg: every comparison MATCH-EXACT on (o, D, h0, h1)', all_match
    )
    checker.check(
        'family leg count: 192 comparisons = 3 t-values x '
        '4 w-values x 4 families x 4 lengths (156 distinct '
        'windows)',
        fams == 192,
    )
    checker.check(
        'family leg reach: lengths to 182, members to 2^230',
        fam_max_len == 182 and fam_max_bits == 230,
    )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
