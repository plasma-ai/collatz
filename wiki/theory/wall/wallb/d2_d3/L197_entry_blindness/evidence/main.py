#!/usr/bin/env python3
"""Evidence for L197 (s2 and s2a: bar-FAIL, entry-blindness).

What this checks (exact arithmetic on every claim-bearing path; q = 3,
T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. Enclosure: 2^84 < 3^53 and 3^306 < 2^485, so 84/53 < L3 < 485/306
   (L3 = log2 3) and in particular L3 > 1 (used by the leg A / A'
   slope arguments).
2. s2 as named (k(x) = c nu2(x+1)) is DEGENERATE: every even x has
   nu2(x+1) = 0, so k(x) = 0 and Delta R = R(T^0 x) - R(x) = 0 >
   -delta for every (R, delta > 0, n0). Exhibited on even members
   with 61/121/181 bits, at c = 1 and c = 7.
3. s2a (k(x) = a + c nu2(x+1)) fails at ALL NINE cells (a, c) in
   {2, 3, 6} x {1/2, 1, 2} (c = 1/2 floored). Per cell, the legs are
   machine-asserted against their derived closed forms (word, full D
   vector over U_PRIMARY, exact endpoint data), with affineness
   certified by vanishing second differences along the grids:
   - leg B (JUMP_X1, j = 1, x_0 = 2(2^t - 1), t = 170..179): entry
     nu2(x_0 + 1) = 0, so the window is FIXED = a; word 0 1^(a-1),
     D = (-1, t - (a-1), 1, 1, 1) — only the x+1 read moves
     (recession direction +e_{x+1} at fixed window: B1 <= 0).
     Members to 180 bits.
   - leg C (DESC, x_0 = 7 * 2^t, t = 170..179): window FIXED = a,
     word 0^a, cp = 0 EXACTLY, D = (-a, 0, 0, 0, 0), h0 = h1 = 0:
     Delta R = -a(alpha + B0) exactly, so validity forces
     alpha + B0 > 0 strictly.
   - leg D (JUMP_X, j = 1, x_0 = 2z with 3z = 2^(t+1) wt - 1,
     t = 171..189 odd): window FIXED = a, word 01 0^(a-2), o = 1,
     D = (t - a + 1, 0, 0, 0, 0) (recession direction +e_x at fixed
     window: B0 <= 0; with leg C, alpha > 0). Members to 190 bits.
   - leg A (c = 1/2 cells only; ANCHOR x_0 = 2^t - 1, t = 170..206
     step 4): the anchor's window a + floor(t/2) <= t - 4 stays
     inside the climb; word 1^k0, D = (0, -k0, 0, 0, 0); slope per
     window step is alpha(L3 - 1) - B1, forced <= 0, and with
     B1 <= 0 (leg B) this gives alpha <= 0 — contradiction with
     legs C + D. Members to 206 bits.
   - leg A' (c in {1, 2} cells; chain2, s = 40..58 step 2): start at
     depth exactly s (nu2(x_0 + 1) = s), window k0 = a + cs
     overshoots the s-climb (a + cs > s); the word is
     1^s 0 1^r with r = k0 - s - 1, o = k0 - 1, D = (0, 2 - s, 0,
     0, 0) — realizable at EVERY s because the schedule reads depth,
     not size (the pinned second climb of depth r + 2 rides on free
     high bits). Exact row per unit s: c alpha(L3 - 1) - B1 <= 0,
     so with B1 <= 0, alpha <= 0 — contradiction with legs C + D.
     Member sizes per cell are reported and asserted below 180 bits
     (chain2 grids are SMALLER than the jump grids: 104-166 bits
     depending on (a, c)).
4. The mechanism (entry-blindness) is asserted where it lives: every
   B/C/D family member has start potential nu2(x_0 + 1) = 0, so the
   self-referential window equals a exactly where growth had to pay.

a = 1 is NOT mechanized (window 1 couples the jump-x direction to
e_{3x+1}; prose note on the claim page). Runtime: --quick and full
are identical (< 5 s); the grids are endpoint arithmetic on big ints.
"""

from __future__ import annotations

import itertools
import sys
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored fresh-core slice (trimmed to this claim's checks): map, nu2,
# window data, s2/s2a schedules, the family constructors (jump-x1,
# desc, jump-x, anchor, chain2). Re-derivation of the door-2 shared
# window calculus; the instrument's agreement with the canonical
# evaluator is L195's claim. No fiber machinery (not consumed here).
# ----------------------------------------------------------------------

if not (2**84 < 3**53 and 3**306 < 2**485):
    raise AssertionError('check failed: 2 ** 84 < 3 ** 53 and 3 ** 306 < 2 ** 485')

U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))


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


def s2_window(x: Any, c: Any) -> Any:
    """Naked s2: k(x) = c * nu2(x+1)."""
    return c * nu2(x + 1)


def sched_s2a(x: Any, a: Any, cp_: Any, cq_: Any) -> Any:
    """Repaired s2a: k(x) = a + floor((cp_/cq_) * nu2(x+1))."""
    return a + (cp_ * nu2(x + 1)) // cq_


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
    base = 1 if (t + 1) % 2 == 0 else 2  # 2^(t+1) mod 3 = (-1)^(t+1)
    wt = base + 6 * wt_class
    if wt % 2 == 0:
        wt += 3
    num = (1 << (t + 1)) * wt - 1
    if not (num % 3 == 0):
        raise AssertionError('check failed: num % 3 == 0')
    z = num // 3
    if not (z % 2 == 1):
        raise AssertionError('check failed: z % 2 == 1')
    return (1 << j) * z, wt


def fam_chain2_s2a(s: Any, a: Any, c: Any, extra_bits: Any = 40) -> Any:
    """Chain2 (the c >= 1 alpha-killer): start depth exactly s, window k0 = a + cs; s-climb, one pinned halving, then r = k0 - s - 1 odd steps into a pinned second climb of depth r + 2 (endpoint depth exactly 2).

    x_0 = 2^s u - 1 with u odd chosen mod 2^(D2+2) so that 3^s u == -1 + 2^(D2+1) (pins nu2(x_s) = 1 and the second-entry depth D2 = r + 2 exactly); the free high bits of u carry scale.
    """
    k0 = a + c * s
    r = k0 - s - 1
    if r < 0:
        return None
    D2 = r + 2
    M_ = 1 << (D2 + 2)
    inv = pow(3, -s, M_)
    u0 = ((-1 + (1 << (D2 + 1))) * inv) % M_
    u = u0 + M_ * ((1 << extra_bits) | 1)
    if u % 2 == 0:
        u += M_
    x0 = (1 << s) * u - 1
    if not (nu2(x0 + 1) == s):
        raise AssertionError('check failed: nu2(x0 + 1) == s')
    return x0


def assert_affine(vecs: Any) -> Any:
    """First differences all equal (second differences vanish)."""
    diffs = [tuple(b - a for a, b in zip(u, v)) for u, v in itertools.pairwise(vecs)]
    for d in diffs[1:]:
        if not (d == diffs[0]):
            raise AssertionError((diffs[0], d))
    return list(vecs[0]), list(diffs[0])


M = 4


def main() -> None:
    """Run the evidence verification suite."""
    evidence_parser(
        'Verify L197 (s2/s2a bar-FAIL, entry-blindness): s2 degeneracy '
        'on even members to 181 bits; the s2a kill at all nine (a, c) '
        'cells in {2, 3, 6} x {1/2, 1, 2} — legs B/C/D at fixed window '
        'a, leg A (c < 1) or A-prime chain2 (c >= 1), all responses '
        'asserted against derived closed forms.'
    ).parse_args()
    checker = Checker()

    checker.check(
        'enclosure: 2^84 < 3^53 and 3^306 < 2^485 (L3 > 1)',
        2**84 < 3**53 and 3**306 < 2**485,
    )

    # -- 2. naked s2 degeneracy
    mem = []
    ok = True
    for bits in (60, 120, 180):
        x = (1 << bits) + 6  # even, x + 1 odd, nu2(x+1) = 0
        ok = ok and x % 2 == 0 and nu2(x + 1) == 0
        ok = ok and s2_window(x, 1) == 0 and s2_window(x, 7) == 0
        mem.append(x.bit_length())
    checker.check(
        's2 degenerate: k(x) = c nu2(x+1) = 0 on even members of '
        f'{mem} bits (c = 1 and c = 7), so Delta R = 0 > -delta',
        ok and mem == [61, 121, 181],
    )

    # -- 3. s2a: all NINE cells
    cells = [(a, cp_, cq_) for a in (2, 3, 6) for cp_, cq_ in ((1, 2), (1, 1), (2, 1))]
    checker.check('cell grid is the full 3 x 3 (nine cells)', len(cells) == 9)

    for a, cp_, cq_ in cells:
        tag = f'(a, c) = ({a}, {cp_}/{cq_})'

        # leg B: JUMP_X1 j = 1; entry potential 0, window FIXED = a
        j = 1
        vecs, mem = [], []
        entry_blind = True
        for t in range(170, 180):
            x0 = fam_jump_x1(j, t, 0)
            entry_blind = entry_blind and nu2(x0 + 1) == 0
            k0 = sched_s2a(x0, a, cp_, cq_)
            if not (k0 == a):
                raise AssertionError('check failed: k0 == a')
            wd = window_data(x0, k0)
            if not (wd['word'] == '0' * j + '1' * (a - j)):
                raise AssertionError(
                    "check failed: wd['word'] == '0' * j + '1' * (a - j)"
                )
            if not (wd['D'] == (-j, t - (a - j), 1, 1, 1)):
                raise AssertionError(
                    "check failed: wd['D'] == (-j, t - (a - j), 1, 1, 1)"
                )
            vecs.append((k0, wd['o']) + wd['D'])
            mem.append(x0.bit_length())
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} leg B jump-x1: entry nu2 = 0, window fixed = a, '
            f'word 0 1^{a - 1}, only D_x+1 moves (+e_x+1 recession, '
            f'B1 <= 0), members to {max(mem)} bits',
            entry_blind and d == [0, 0, 0, 1, 0, 0, 0] and max(mem) == 180,
        )

        # leg C: DESC; entry potential 0, window FIXED = a, exact row
        vecs = []
        entry_blind = True
        for t in range(170, 180):
            x0 = fam_desc(t, 3)
            entry_blind = entry_blind and nu2(x0 + 1) == 0
            k0 = sched_s2a(x0, a, cp_, cq_)
            if not (k0 == a):
                raise AssertionError('check failed: k0 == a')
            wd = window_data(x0, k0)
            if not (wd['word'] == '0' * a and wd['cp'] == 0):
                raise AssertionError(
                    "check failed: wd['word'] == '0' * a and wd['cp'] == 0"
                )
            if not (wd['D'] == (-a, 0, 0, 0, 0)):
                raise AssertionError("check failed: wd['D'] == (-a, 0, 0, 0, 0)")
            if not (wd['h0'] == wd['h1'] == 0):
                raise AssertionError("check failed: wd['h0'] == wd['h1'] == 0")
            vecs.append((k0, wd['o']) + wd['D'])
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} leg C desc: window fixed = a, word 0^{a}, cp = 0 '
            'exactly, Delta R = -a(alpha + B0) (alpha + B0 > 0 forced), '
            'fully constant family',
            entry_blind and d == [0] * 7,
        )

        # leg D: JUMP_X j = 1; entry potential 0, window FIXED = a
        vecs, mem = [], []
        entry_blind = True
        for t in range(171, 191, 2):
            x0, _wt = fam_jump_x(1, t, 0)
            entry_blind = entry_blind and nu2(x0 + 1) == 0
            k0 = sched_s2a(x0, a, cp_, cq_)
            if not (k0 == a):
                raise AssertionError('check failed: k0 == a')
            wd = window_data(x0, k0)
            if not (wd['word'] == '01' + '0' * (a - 2) and wd['o'] == 1):
                raise AssertionError(
                    "check failed: wd['word'] == '01' + '0' * (a - 2) and wd['o'] == 1"
                )
            if not (wd['D'] == (t - a + 1, 0, 0, 0, 0)):
                raise AssertionError("check failed: wd['D'] == (t - a + 1, 0, 0, 0, 0)")
            vecs.append((k0, wd['o']) + wd['D'])
            mem.append(x0.bit_length())
        _base, d = assert_affine(vecs)
        checker.check(
            f'{tag} leg D jump-x: entry nu2 = 0, window fixed = a, '
            f'word 01 0^{a - 2}, only D_x moves (+e_x recession, '
            f'B0 <= 0; with leg C, alpha > 0), members to {max(mem)} '
            'bits',
            entry_blind and d == [0, 0, 2, 0, 0, 0, 0] and max(mem) == 190,
        )

        # leg A / A': the alpha <= 0 side
        if cp_ < cq_:  # c < 1: anchor stays in-climb
            vecs, mem = [], []
            in_climb = True
            for t in range(170, 170 + 10 * cq_ * 2, cq_ * 2):
                x0 = fam_anchor(t, 0)
                k0 = sched_s2a(x0, a, cp_, cq_)
                in_climb = in_climb and k0 <= t - M
                wd = window_data(x0, k0)
                if not (wd['word'] == '1' * k0):
                    raise AssertionError("check failed: wd['word'] == '1' * k0")
                if not (wd['D'] == (0, -k0, 0, 0, 0)):
                    raise AssertionError("check failed: wd['D'] == (0, -k0, 0, 0, 0)")
                vecs.append((k0, wd['o'], wd['D'][1]))
                mem.append(x0.bit_length())
            _base, d = assert_affine(vecs)
            checker.check(
                f'{tag} leg A anchor in-climb: window a + ct <= t - 4, '
                'word 1^k0, slope per window step alpha(L3-1) - B1 <= 0 '
                '(with B1 <= 0: alpha <= 0 — contradiction with C + D), '
                f'members to {max(mem)} bits',
                in_climb and d[0] == d[1] == -d[2] and max(mem) == 206,
            )
        else:  # c >= 1: chain2 overshoot family
            vecs, mem = [], []
            deep_entry = True
            c_int = cp_ // cq_
            for s in range(40, 60, 2):
                x0 = fam_chain2_s2a(s, a, c_int)
                if not (x0 is not None):
                    raise AssertionError('check failed: x0 is not None')
                deep_entry = deep_entry and nu2(x0 + 1) == s
                k0 = sched_s2a(x0, a, cp_, cq_)
                if not (k0 == a + c_int * s):
                    raise AssertionError('check failed: k0 == a + c_int * s')
                r = k0 - s - 1
                wd = window_data(x0, k0)
                if not (wd['word'] == '1' * s + '0' + '1' * r):
                    raise AssertionError(
                        "check failed: wd['word'] == '1' * s + '0' + '1' * r"
                    )
                if not (wd['o'] == k0 - 1):
                    raise AssertionError("check failed: wd['o'] == k0 - 1")
                if not (wd['D'] == (0, 2 - s, 0, 0, 0)):
                    raise AssertionError("check failed: wd['D'] == (0, 2 - s, 0, 0, 0)")
                vecs.append((k0, wd['o'], wd['D'][1]))
                mem.append(x0.bit_length())
            _base, d = assert_affine(vecs)
            checker.check(
                f'{tag} leg A-prime chain2: start depth s, window '
                'a + cs > s overshoots the climb, word 1^s 0 1^r, exact '
                'row per unit s: c alpha(L3-1) - B1 <= 0 (with B1 <= 0: '
                'alpha <= 0 — contradiction with C + D), members to '
                f'{max(mem)} bits (smaller than the jump grids)',
                deep_entry
                and d[0] == d[1] == 2 * c_int
                and d[2] == -2
                and max(mem) < 180,
            )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
