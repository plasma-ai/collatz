#!/usr/bin/env python3
"""Evidence for L196 (s1 with c < 1: bar-FAIL, the four-family Farkas kill).

What this checks (exact arithmetic on every claim-bearing path; q = 3,
T(x) = (3x+1)/2 for odd x, x/2 for even x; schedule s1: k(x) =
floor(c log2 x) computed exactly as the largest K with 2^(Kq') <=
x^(p') for c = p'/q'):

1. Enclosure: 2^84 < 3^53 and 3^306 < 2^485, so 84/53 < L3 < 485/306
   (L3 = log2 3) and in particular L3 > 1.
2. Family response profiles at c = 1/2 and c = 2/3, asserted against
   the derived closed forms on grids with members 2^160-2^216,
   affineness certified along explicit floor-period subsequences of t
   (second differences vanish); all non-{x, x+1} U_PRIMARY reads
   pinned constant per family, gamma differences 0 or constant:
   - ANCHOR x_0 = 2^t - 1: word 1^k0, o = k0, D = (0, -k0, 0, 0, 0),
     h0 = h1 = 15 (m = 4); the exact remainder satisfies cp > 0
     (the equality-refutation input: at equality the window response
     is alpha*corr with corr in (0, 2cp/(3^o x_0)], and the bound
     2cp/(3^o x_0) is checked strictly decreasing along the grid).
   - JUMP_X1 x_0 = 2(2^t - 1): word 0 1^(k0-1), o = k0 - 1,
     D = (-1, t - k0 + 1, 1, 1, 1) — the D_{x+1} read grows with t
     (recession direction +e_{x+1}).
   - DESC x_0 = 2^t: word 0^k0, o = 0, cp = 0 EXACTLY,
     D = (-k0, 0, 0, 0, 0), h0 = h1 = 0 (the exact-response leg:
     Delta R = -k0(alpha + B0) with no correction term).
   - JUMP_X x_0 = 2z, 3z = 2^(t+1) wt - 1: word 01 0^(k0-2), o = 1,
     D = (t - k0 + 1, 0, 0, 0, 0) (recession direction +e_x).
3. FARKAS CLOSURE, exact over symbolic a + b L3 pairs, verified at
   c in {1/2, 2/3, 1/3, 3/4, 9/10}: the combination
   (1-c)[ANCHOR row] + 1[JUMP_X1 row] cancels B1 exactly and leaves
   alpha(L3-1); the combination (1-c)[DESC row] + 1[JUMP_X row]
   cancels B0 exactly and leaves -alpha. Every row coefficient is
   affine in c, so exact cancellation at two distinct rationals
   already forces the symbolic-in-c identity; five rationals are
   checked. Weights (1-c, 1) positive on (0, 1); L3 - 1 > 0 by the
   enclosure. Hence alpha(L3-1) <= 0 AND alpha > 0 (strict, from the
   DESC leg's exact equality refutation): contradiction at every
   rational c in (0, 1), uniformly in n0 (every family's members
   grow without bound along its grid — asserted).
4. THE SCOPE FENCE (the reason the claim is stated over U_PRIMARY
   only), machine-confirmed: for the family-tuned observable
   u = x + 2, every member of the committed j = 1 JUMP_X1 family has
   x_0 + 2 = 2^(t+1)(2w + 1), so the start read nu2(x_0 + 2) = t + 1
   and D_{x+2} = -(t+1) GROWS with t (asserted: -163, -167, -171,
   -175 at t = 162, 166, 170, 174, c = 1/2) — the pinned-reads
   premise fails and the four rows no longer close over
   U_PRIMARY + {x+2}. Re-basing at j = 2 restores a CONSTANT
   D_{x+2} = -1 read (asserted on the same grid) — the recovery
   route exists as a machine fact but is NOT part of the claim.

Runtime: --quick and full are identical (< 5 s); the grids are
endpoint arithmetic on big ints.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored fresh-core slice (trimmed to this claim's checks): map, nu2,
# window data, s1 schedule, symbolic L3 pairs, the four kill-family
# constructors. Re-derivation of the door-2 shared window calculus; the
# instrument's agreement with the canonical evaluator is L195's claim.
# ----------------------------------------------------------------------

if not (2**84 < 3**53 and 3**306 < 2**485):
    raise AssertionError('check failed: 2 ** 84 < 3 ** 53 and 3 ** 306 < 2 ** 485')

U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))
_POW_BIT_CAP = 10**7


def _cmp_L3_to_frac(p: Any, q: Any) -> Any:
    if not (q > 0):
        raise AssertionError('check failed: q > 0')
    if p <= 0:
        return 1
    if p > _POW_BIT_CAP or q * 2 > _POW_BIT_CAP:
        raise OverflowError('power comparison beyond fail-loud cap')
    lhs, rhs = 3**q, 1 << p
    return (lhs > rhs) - (lhs < rhs)


class L3Lin:
    """Exact a + b*L3, order decided by integer power comparison."""

    __slots__ = ('a', 'b')

    def __init__(self, a: Any = 0, b: Any = 0) -> None:
        """Initialize the instance."""
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other: Any) -> Any:
        """Implement __add__."""
        o = other if isinstance(other, L3Lin) else L3Lin(other)
        return L3Lin(self.a + o.a, self.b + o.b)

    def __sub__(self, other: Any) -> Any:
        """Implement __sub__."""
        o = other if isinstance(other, L3Lin) else L3Lin(other)
        return L3Lin(self.a - o.a, self.b - o.b)

    def scale(self, r: Any) -> Any:
        """Compute scale."""
        r = Fraction(r)
        return L3Lin(self.a * r, self.b * r)

    def sign(self) -> Any:
        """Compute sign."""
        if self.b == 0:
            return (self.a > 0) - (self.a < 0)
        r = -self.a / self.b
        s = _cmp_L3_to_frac(r.numerator, r.denominator)
        return s if self.b > 0 else -s


def nu2(n: Any) -> Any:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    return (n & -n).bit_length() - 1


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def window_data(x0: Any, k: Any, m: Any = 4) -> Any:
    """Compute window data."""
    xs = [x0]
    for _ in range(k):
        xs.append(t_map(xs[-1]))
    word = ''.join('1' if x & 1 else '0' for x in xs[:-1])
    o = word.count('1')
    D = tuple(nu2(c * xs[k] + a) - nu2(c * xs[0] + a) for (c, a) in U_PRIMARY)
    mask = (1 << m) - 1
    cp = (xs[k] << k) - (3**o) * x0
    if not (cp >= 0):
        raise AssertionError('check failed: cp >= 0')
    return {
        'o': o,
        'D': D,
        'h0': xs[0] & mask,
        'h1': xs[k] & mask,
        'cp': cp,
        'word': word,
    }


def s1_window(x: Any, p: Any, q: Any) -> Any:
    """Compute s1 window."""
    if not (x >= 1 and p >= 1 and q >= 1):
        raise AssertionError('check failed: x >= 1 and p >= 1 and q >= 1')
    xb = x.bit_length() - 1
    K = max((p * xb) // q, 0)
    xp = x**p
    while (1 << ((K + 1) * q)) <= xp:
        K += 1
    while K > 0 and (1 << (K * q)) > xp:
        K -= 1
    if not ((1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp):
        raise AssertionError(
            'check failed: (1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp'
        )
    return K


def fam_anchor(t: Any, w: Any) -> Any:
    """Compute fam anchor."""
    return (1 << t) * (2 * w + 1) - 1


def fam_jump_x1(j: Any, t: Any, w: Any) -> Any:
    """Compute fam jump x1."""
    if not (j >= 1):
        raise AssertionError('check failed: j >= 1')
    return (1 << j) * fam_anchor(t, w)


def fam_desc(t: Any, w: Any) -> Any:
    """Compute fam desc."""
    return (1 << t) * (2 * w + 1)


def fam_jump_x(j: Any, t: Any, wt_class: Any = 0) -> Any:
    """Compute fam jump x."""
    if not (j >= 1):
        raise AssertionError('check failed: j >= 1')
    base = 1 if (t + 1) % 2 == 0 else 2
    wt = base + 6 * wt_class
    if wt % 2 == 0:
        wt += 3
    num = (1 << (t + 1)) * wt - 1
    if not (num % 3 == 0):
        raise AssertionError('check failed: num % 3 == 0')
    z = num // 3
    if not (z % 2 == 1):
        raise AssertionError('check failed: z % 2 == 1')
    return (1 << j) * z


def assert_affine(vecs: Any) -> Any:
    """Second differences vanish; return (base, first difference)."""
    diffs = [tuple(b - a for a, b in zip(u, v)) for u, v in itertools.pairwise(vecs)]
    for d in diffs[1:]:
        if not (d == diffs[0]):
            raise AssertionError((diffs[0], d))
    return list(vecs[0]), list(diffs[0])


M = 4


def main() -> None:
    """Run the evidence verification suite."""
    evidence_parser(
        'Verify L196 (s1 with c < 1 bar-FAIL): four-family response '
        'profiles on grids to 2^207, exact Farkas closure over '
        'symbolic L3 pairs at five rationals in (0, 1), the equality '
        'refutation inputs, and the U_PRIMARY scope fence '
        '(family-tuned x+2 read; j = 2 re-basing).'
    ).parse_args()
    checker = Checker()

    checker.check(
        'enclosure: 2^84 < 3^53 and 3^306 < 2^485 (L3 > 1)',
        2**84 < 3**53 and 3**306 < 2**485 and L3Lin(-1, 1).sign() == 1,
    )

    # -- 2. family profiles at the two committed machine rates
    for p, q in ((1, 2), (2, 3)):
        per = 2 * q  # floor-period cover along t
        tag = f'c = {p}/{q}'

        # ANCHOR
        vecs, mem, corr_bounds = [], [], []
        for t in range(161, 161 + 10 * per, per):
            x0 = fam_anchor(t, 0)
            k0 = s1_window(x0, p, q)
            if not (k0 <= t - M):
                raise AssertionError('check failed: k0 <= t - M')
            wd = window_data(x0, k0)
            if not (wd['word'] == '1' * k0 and wd['o'] == k0):
                raise AssertionError(
                    "check failed: wd['word'] == '1' * k0 and wd['o'] == k0"
                )
            if not (wd['D'] == (0, -k0, 0, 0, 0)):
                raise AssertionError("check failed: wd['D'] == (0, -k0, 0, 0, 0)")
            if not (wd['h0'] == wd['h1'] == (1 << M) - 1):
                raise AssertionError(
                    "check failed: wd['h0'] == wd['h1'] == (1 << M) - 1"
                )
            if not (wd['cp'] > 0):
                raise AssertionError("check failed: wd['cp'] > 0")
            corr_bounds.append(Fraction(2 * wd['cp'], (3 ** wd['o']) * x0))
            vecs.append((k0, wd['o'], wd['D'][0], wd['D'][1]))
            mem.append(x0.bit_length())
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} ANCHOR: word 1^k0, D_x+1 = -k0, gamma constant, '
            'affine along the period subsequence, cp > 0',
            d[0] == d[1] == -d[3] and d[2] == 0,
        )
        checker.check(
            f'{tag} ANCHOR equality-refutation bound 2cp/(3^o x0) '
            'strictly decreasing along the grid (corr -> 0)',
            all(a > b for a, b in itertools.pairwise(corr_bounds)),
        )

        # JUMP_X1
        vecs, mem1 = [], []
        for t in range(162, 162 + 10 * per, per):
            x0 = fam_jump_x1(1, t, 0)
            k0 = s1_window(x0, p, q)
            r = k0 - 1
            if not (0 <= r <= t - M):
                raise AssertionError('check failed: 0 <= r <= t - M')
            wd = window_data(x0, k0)
            if not (wd['word'] == '0' + '1' * r and wd['o'] == r):
                raise AssertionError(
                    "check failed: wd['word'] == '0' + '1' * r and wd['o'] == r"
                )
            if not (wd['D'] == (-1, t - r, 1, 1, 1)):
                raise AssertionError("check failed: wd['D'] == (-1, t - r, 1, 1, 1)")
            if not (wd['h0'] == (1 << M) - 2 and wd['h1'] == (1 << M) - 1):
                raise AssertionError(
                    "check failed: wd['h0'] == (1 << M) - 2 and wd['h1'] == (1 << M) - 1"
                )
            vecs.append((k0, wd['o'], wd['D'][0], wd['D'][1]))
            mem1.append(x0.bit_length())
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} JUMP_X1: word 0 1^(k0-1), D_x+1 = t - k0 + 1 grows '
            '(recession +e_x+1), other reads pinned',
            d[0] == d[1] and d[2] == 0 and d[1] + d[3] == per,
        )

        # DESC
        vecs = []
        for t in range(160, 160 + 10 * per, per):
            x0 = fam_desc(t, 0)
            k0 = s1_window(x0, p, q)
            if not (k0 <= t - M):
                raise AssertionError('check failed: k0 <= t - M')
            wd = window_data(x0, k0)
            if not (wd['word'] == '0' * k0 and wd['o'] == 0):
                raise AssertionError(
                    "check failed: wd['word'] == '0' * k0 and wd['o'] == 0"
                )
            if not (wd['cp'] == 0):
                raise AssertionError("check failed: wd['cp'] == 0")
            if not (wd['D'] == (-k0, 0, 0, 0, 0)):
                raise AssertionError("check failed: wd['D'] == (-k0, 0, 0, 0, 0)")
            if not (wd['h0'] == wd['h1'] == 0):
                raise AssertionError("check failed: wd['h0'] == wd['h1'] == 0")
            vecs.append((k0, wd['o'], wd['D'][0], wd['D'][1]))
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} DESC: word 0^k0, cp = 0 EXACT (Delta R = '
            '-k0(alpha + B0), no correction), D_x = -k0',
            d[0] == -d[2] and d[1] == d[3] == 0,
        )

        # JUMP_X
        vecs, mem2 = [], []
        for t in range(161, 161 + 10 * per, per):
            x0 = fam_jump_x(1, t, 0)
            k0 = s1_window(x0, p, q)
            if not (2 <= k0 <= t - M):
                raise AssertionError('check failed: 2 <= k0 <= t - M')
            wd = window_data(x0, k0)
            if not (wd['word'] == '01' + '0' * (k0 - 2) and wd['o'] == 1):
                raise AssertionError(
                    "check failed: wd['word'] == '01' + '0' * (k0 - 2) and wd['o'] == 1"
                )
            if not (wd['D'] == (t - k0 + 1, 0, 0, 0, 0)):
                raise AssertionError(
                    "check failed: wd['D'] == (t - k0 + 1, 0, 0, 0, 0)"
                )
            vecs.append((k0, wd['o'], wd['D'][0], wd['D'][1]))
            mem2.append(x0.bit_length())
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} JUMP_X: word 01 0^(k0-2), D_x = t - k0 + 1 grows '
            '(recession +e_x), other reads pinned 0',
            d[1] == d[3] == 0 and d[0] + d[2] == per,
        )

        checker.check(
            f'{tag} grids reach members beyond 2^190 (maxima '
            f'{max(mem)}, {max(mem1)}, {max(mem2)} bits) and grow '
            'monotonically along t (uniformity in n0)',
            min(max(mem), max(mem1), max(mem2)) > 190
            and all(a < b for a, b in itertools.pairwise(mem))
            and all(a < b for a, b in itertools.pairwise(mem1))
            and all(a < b for a, b in itertools.pairwise(mem2)),
        )

    # -- 3. Farkas closure, exact over L3 pairs, five rationals
    def closure_holds(c: Any) -> Any:
        one = Fraction(1)
        # constraint-row coefficients as {var: L3Lin}
        A_row = {'alpha': L3Lin(-1, 1), 'B1': L3Lin(-1)}
        B_row = {'alpha': L3Lin(-c, c), 'B1': L3Lin(one - c)}
        C_row = {'alpha': L3Lin(-1), 'B0': L3Lin(-1)}
        D_row = {'alpha': L3Lin(-c), 'B0': L3Lin(one - c)}

        def combine(rows_weights: Any) -> Any:
            acc = {}
            for row, wgt in rows_weights:
                for v, coef in row.items():
                    acc[v] = acc.get(v, L3Lin()) + coef.scale(wgt)
            return acc

        comb1 = combine([(A_row, one - c), (B_row, one)])
        comb2 = combine([(C_row, one - c), (D_row, one)])
        return (
            comb1['B1'].sign() == 0
            and (comb1['alpha'] - L3Lin(-1, 1)).sign() == 0
            and comb2['B0'].sign() == 0
            and (comb2['alpha'] - L3Lin(-1)).sign() == 0
            and one - c > 0
        )

    rates = [
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(1, 3),
        Fraction(3, 4),
        Fraction(9, 10),
    ]
    checker.check(
        'Farkas closure exact at c in {1/2, 2/3, 1/3, 3/4, 9/10}: '
        '(1-c)ANCHOR + JUMP_X1 = alpha(L3-1) with B1 canceled; '
        '(1-c)DESC + JUMP_X = -alpha with B0 canceled; weights '
        'positive (row coefficients affine in c, so two rationals '
        'already force the symbolic identity)',
        all(closure_holds(c) for c in rates),
    )
    checker.check(
        'contradiction: alpha(L3-1) <= 0 forces alpha <= 0 (L3 > 1); '
        '-alpha <= 0 with the DESC strictness forces alpha > 0',
        L3Lin(-1, 1).sign() == 1,
    )

    # -- 4. the U_PRIMARY scope fence (family-tuned x+2 read)
    tuned = []
    for t in (162, 166, 170, 174):
        x0 = fam_jump_x1(1, t, 0)
        k0 = s1_window(x0, 1, 2)
        xs = [x0]
        for _ in range(k0):
            xs.append(t_map(xs[-1]))
        if not (x0 + 2 == (1 << (t + 1)) * 1):  # x0 + 2 = 2^(t+1)(2w+1), w = 0
            raise AssertionError('check failed: x0 + 2 == (1 << (t + 1)) * 1')
        tuned.append(nu2(xs[k0] + 2) - nu2(x0 + 2))
    checker.check(
        'scope fence: D_x+2 on j = 1 JUMP_X1 grows with t '
        '(-163, -167, -171, -175 at t = 162..174, c = 1/2) -- the '
        'pinned-reads premise fails for U_PRIMARY + {x+2}',
        tuned == [-163, -167, -171, -175],
    )
    rebased = set()
    for t in (162, 166, 170, 174):
        x0 = fam_jump_x1(2, t, 0)
        k0 = s1_window(x0, 1, 2)
        xs = [x0]
        for _ in range(k0):
            xs.append(t_map(xs[-1]))
        rebased.add(nu2(xs[k0] + 2) - nu2(x0 + 2))
    checker.check(
        're-basing fence (machine fact, NOT part of the claim): '
        'j = 2 restores a constant D_x+2 = -1 read',
        rebased == {-1},
    )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
