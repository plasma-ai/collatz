#!/usr/bin/env python3
"""Evidence for L333 (the consumption battery).

What this checks
----------------
1.  Harness plumbing: round-trip preds/fwd both signs; the two
    detectors (flip, invariance) are single function objects
    consumed by every live leg AND by the planted controls.
2.  U0 cleaning shifts: y = x + c/(q-2) makes the halved odd branch
    of M_{q,c} exactly y -> (q/2) y (q in {3,5}, both signs, odd
    sweep x < 400, exact rationals); the value table b(q,c) has the
    FOUR distinct values +1, -1, +1/3, -1/3; backward form at q = 3:
    additive term t = -c/3, b = -3t = c.
3.  U1 uniqueness by grid-solve of residuals computed FROM THE MAPS
    (no restated identities): odd-branch residual (c - b(q-2))/2 has
    the unique root b = c/(q-2) on the grid; even-branch residual
    b/2 has the unique root b = 0; no common root at any c != 0.
4.  P1 (anchor letter e_loop = v_2(3+c), the L324 read): loop
    identity fails under the swapped letter (3+1 != 2^1,
    3-1 != 2^2); fresh backward BFS (budget 3r+4) gives
    B_1^+(r) = 2r and B_1^-(r) = r at every r <= 8; the swapped
    BFS diagonal comparison EXECUTES (p1_law runs the diagonals
    before the identity guard -- the adversarial adjudication found
    the guard-first order left it dead code; the swapped slope
    fails at every r <= 8 both signs, verdict robust); the
    guardrail's break-at-22 computed in place: B_1^+(r) = 2r at
    r <= 21, B_1^+(22) = 43 < 44; flip harness CONSUMING at both
    signs.
5.  P2 (W1 entry germ d = v_2(v_0+c), L316's read): clauses
    (a)/(b)/(c) hold on the any-root sweep (r = 6, odd v_0 <= 2001,
    both signs, letters and rho recomputed from scratch) and fail
    under d' = v_2(v_0-c); pole witnesses pinned exactly (c = +1,
    v_0 = 1: predicted 665 vs actual 3367; c = -1, v_0 = 1:
    rho = 665 vs demanded floor 1087); CONSUMING at both signs.
6.  P3 (ray fixed point x* = -c, the L314 read): exact fixed-point
    identity at -c, failure at +c, both signs; 12-step anchor
    self-ride at c = -1, no letter-1 anchor preimage at c = +1; ray
    377 -> 251 -> 167 -> 111 re-verified with the no-preimage
    certificate at 111 (letters e < 30); CONSUMING at both signs.
7.  P4 (W2/W3 orientation, L317's read; MAP-swap semantics): the
    three displays hold on EVERY M_+ INTO-1 chain (r <= 5,
    E <= 2r+6), fail verbatim-transported to M_- (first witness
    r = 2, v_0 = 1, word (1,1): 18 > 8), and fail under the minus
    map's own shift (witness r = 2, v_0 = 11: 90 > 68) -- +1-only;
    sharpness re-attained at (r,E) = (2,4), rho = 7; twin diagonal
    1^r violates both W2 displays at r = 2..5.  A shift-only swap
    on the plus map passes vacuously and is asserted here as
    NON-APPLICABILITY of the read-dial harness, not as evidence.
8.  N1 (parity-word cylinder, shortcut map, L118's structure):
    depth-k word map bijective on residues mod 2^k for k <= 12,
    conclusion object identical both signs; residue robustness
    word(x) = word(x + 2^k) spot sweep; BLIND.
9.  N2 (rung-lattice floor D(k) = min_n |2^n - 3^k|, L125's object,
    k <= 16): c-free by type; tables identical -- the stated
    null-by-construction cell; BLIND.
10. C0 planted control-of-controls, cross-fed through the SAME
    harness function objects: the e_loop read into the invariance
    harness is flagged NON-invariant (values (2, 1)); the cylinder
    conclusion into the flip harness is NOT flagged (no flip).

House rules carried from this row's verification history: numerics
in check names are transcribed verbatim from the computed objects
(display slips historically came from paraphrase-time embellishment,
never from the recorded facts), and the even-branch uniqueness leg
is a grid-solve that can fail -- the frozen estate's decorative
even-branch assert was a tautology (both sides identically x/2 + b)
and did no verdict work; here the even residual is computed from the
actual map and solved.

Runtimes (committed bytes): full ~2 s, --quick ~2 s (quick trims the
P2 sweep to v_0 <= 501 and N1 to k <= 10; every verdict and every
witness leg is kept; the break-at-22 ladder runs in both modes).  Exit 0 = green.  Exact integers and Fractions
throughout; no floats.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------------ #
# map primitives (fresh implementations from the claim statements)   #
# ------------------------------------------------------------------ #


def v2(n: Any) -> Any:
    """2-adic valuation; None encodes +infinity at n == 0 (the W1 pole convention)."""
    if n == 0:
        return None
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def ge(a: Any, b: Any) -> Any:
    """A >= b with None = +infinity."""
    if a is None:
        return True
    if b is None:
        return False
    return a >= b


def fwd(v: Any, c: Any) -> Any:
    """Full-extraction odd step v -> ((3v+c)/2^e, e)."""
    t = 3 * v + c
    e = v2(t)
    return t >> e, e


def letters(v0: Any, r: Any, c: Any) -> Any:
    """ORBIT-order letters (e_1..e_r) of the chain from odd v0."""
    w, v = [], v0
    for _ in range(r):
        v, e = fwd(v, c)
        w.append(e)
    return w


def rho(word: Any) -> Any:
    """Rho = sum_{j<r} 3^(r-1-j) 2^(E_j), E_0 = 0 (never reads e_r)."""
    r, total, E = len(word), 0, 0
    for j in range(r):
        total += 3 ** (r - 1 - j) * 2**E
        E += word[j]
    return total


def bar3(r: Any) -> Any:
    """Compute bar3."""
    return 3**r - 2**r


def preds(u: Any, c: Any, emax: Any) -> Any:
    """Odd v with 3v + c = u 2^e, 1 <= e <= emax (loop edges kept)."""
    out = []
    for e in range(1, emax + 1):
        t = u * 2**e - c
        if t % 3 == 0 and (t // 3) % 2 == 1 and t // 3 >= 1:
            out.append((t // 3, e))
    return out


def b1(r: Any, c: Any, budget: Any) -> Any:
    """Min letter sum over depth-r backward walks INTO 1, E <= budget."""
    frontier = {1: 0}
    for _ in range(r):
        nxt = {}
        for u, E in frontier.items():
            for v, e in preds(u, c, budget - E):
                if v not in nxt or E + e < nxt[v]:
                    nxt[v] = E + e
        frontier = nxt
    return min(frontier.values())


def into1(r: Any, c: Any, ebudget: Any) -> Any:
    """All depth-r backward INTO-1 chains, E <= ebudget, as (v0, orbit-order word, E, rho)."""
    out = []

    def rec(u: Any, depth: Any, left: Any, wrev: Any) -> None:
        if depth == r:
            w = list(reversed(wrev))
            out.append((u, w, sum(w), rho(w)))
            return
        for v, e in preds(u, c, left):
            rec(v, depth + 1, left - e, [*wrev, e])

    rec(1, 0, ebudget, [])
    return out


def shortcut(x: Any, c: Any) -> Any:
    """Compute shortcut."""
    return (3 * x + c) // 2 if x % 2 == 1 else x // 2


# ------------------------------------------------------------------ #
# the two detectors -- single function objects, consumed by the live #
# legs AND the planted controls                                      #
# ------------------------------------------------------------------ #


def flip_harness(law: Any, c: Any) -> Any:
    """CONSUMING at map sign c iff law(c, c) holds and law(c, -c) fails; returns (flips, swap witness)."""
    ok_true, _ = law(c, c)
    ok_swap, wit = law(c, -c)
    return (ok_true and not ok_swap), wit


def invariance_harness(conclusion: Any) -> Any:
    """BLIND iff conclusion(+1) == conclusion(-1)."""
    a, b = conclusion(1), conclusion(-1)
    return a == b, (a, b) if a != b else None


# ------------------------------------------------------------------ #
# instance laws                                                      #
# ------------------------------------------------------------------ #


def p1_law(c_map: Any, c_read: Any) -> Any:
    """Compute p1 law."""
    # the BFS diagonal comparison runs FIRST, at both reads: the
    # swapped read must fail it on its own, never by short-circuit
    # at the identity guard (the original guard-first order left the
    # swapped-slope comparison dead code; verdict unchanged once
    # executed -- the swapped slope fails at every r <= 8)
    s = v2(3 + c_read)
    for r in range(1, 9):
        b = b1(r, c_map, 3 * r + 4)
        if b != s * r:
            return False, f'B_1^({c_map:+d})({r}) = {b} != {s}*{r}'
    if 3 + c_map != 2**s:
        return False, f'loop identity 3+({c_map:+d}) != 2^{s}'
    return True, None


def p2_law(c_map: Any, c_read: Any, v0max: Any) -> Any:
    """Compute p2 law."""
    r, bar = 6, bar3(6)
    for v0 in range(1, v0max + 1, 2):
        rh = rho(letters(v0, r, c_map))
        d = v2(v0 + c_read)
        if ge(d, r):
            if rh != bar:
                return False, (f'(a): v0={v0} c={c_map:+d} d>=r but rho={rh} != {bar}')
        elif d >= 1:
            floor = bar + 2**d * bar3(r - d)
            if rh < floor:
                return False, (
                    f'(b) floor: v0={v0} c={c_map:+d} d={d} rho={rh} < {floor}'
                )
            if v2(rh - bar) != d:
                return False, (
                    f'(b) slack: v0={v0} c={c_map:+d} d={d} v2(rho-bar)={v2(rh - bar)}'
                )
        if rh == bar and not ge(d, r):
            return False, f'(c): v0={v0} c={c_map:+d} rho=bar, d={d}<6'
    return True, None


def p3_law(c_map: Any, c_read: Any) -> Any:
    """Compute p3 law."""
    xs = -c_read
    if Fraction(2 * xs - c_map, 3) != Fraction(xs):
        return False, f'(2({xs})-({c_map:+d}))/3 != {xs}'
    predicted = xs == 1
    v, actual = 1, True
    for _ in range(12):
        t = 2 * v - c_map
        if t % 3 != 0 or t // 3 < 1 or (t // 3) % 2 == 0:
            actual = False
            break
        v = t // 3
    if predicted != actual:
        return False, (
            f'anchor ride: read predicts {predicted}, map c={c_map:+d} gives {actual}'
        )
    return True, None


def p4_displays(c_map: Any, shift: Any) -> Any:
    """W2 cap with germ shift, W2 nonemptiness, W3 band floors, on every INTO-1 chain of M_{c_map} with r <= 5, E <= 2r + 6."""
    for r in range(2, 6):
        chains = into1(r, c_map, 2 * r + 6)
        if not chains:
            return False, f'empty window at r={r}'
        for v0, w, E, _rh in chains:
            if 3**r * (v0 + shift) > 2**E + 2**r:
                return False, (
                    f'W2 cap: r={r} v0={v0} word='
                    f'{tuple(w)} E={E}: '
                    f'{3**r * (v0 + shift)} > '
                    f'{2**E + 2**r}'
                )
        for E in sorted({E for _, _, E, _ in chains}):
            if 2 * 3**r - 2**r > 2**E:
                return False, f'W2 nonemptiness: (r={r}, E={E})'
        for B in (1, 2):
            if r < B + 1:
                continue
            floor = bar3(r) + 2**B * bar3(r - B)
            for v0, _w, E, rh in chains:
                if 2**B * 3**r >= 2**E and rh < floor:
                    return False, (f'W3 floor: r={r} B={B} v0={v0} rho={rh} < {floor}')
    return True, None


# ------------------------------------------------------------------ #


def main() -> None:
    """Run the evidence verification suite."""
    parser = evidence_parser(__doc__)
    args = parser.parse_args()
    quick = args.quick
    ch = Checker()

    v0max = 501 if quick else 2001
    n1_kmax = 10 if quick else 12

    # 1. plumbing
    ok = all(
        fwd(u, c) == (x, e)
        for c in (1, -1)
        for x in range(1, 400, 2)
        for u, e in preds(x, c, 20)
    )
    ch.check('Q1 round-trip preds/fwd both signs (x < 400, e <= 20)', ok)

    # 2. U0 cleaning shifts
    ok = all(
        Fraction(q * x + c, 2) + b == Fraction(q, 2) * (Fraction(x) + b)
        for q in (3, 5)
        for c in (1, -1)
        for b in [Fraction(c, q - 2)]
        for x in range(1, 400, 2)
    )
    vals = sorted({Fraction(c, q - 2) for q in (3, 5) for c in (1, -1)})
    ch.check(
        'Q2 U0: y = x + c/(q-2) cleans the odd branch exactly '
        '(q in {3,5}, both signs, odd x < 400); value table '
        '{-1, -1/3, +1/3, +1} -- four maps, four values',
        ok and vals == [Fraction(-1), Fraction(-1, 3), Fraction(1, 3), Fraction(1)],
    )
    ch.check(
        'Q3 U0 backward form q=3: additive term t = -c/3, '
        'cleaning shift b = -3t = c, both signs',
        all(Fraction(-3) * Fraction(-c, 3) == c for c in (1, -1)),
    )

    # 3. U1 uniqueness by grid-solve of residuals FROM THE MAPS
    grid = [Fraction(n, d) for n in range(-6, 7) for d in (1, 2, 3, 4)]

    def odd_residual(q: Any, c: Any, b: Any) -> Any:
        # residual additive term of the shifted halved odd branch,
        # computed from the map at two points (affine => two points
        # determine it; equality of the two residuals is checked).
        r1 = (Fraction(q * 1 + c, 2) + b) - Fraction(q, 2) * (1 + b)
        r3 = (Fraction(q * 3 + c, 2) + b) - Fraction(q, 2) * (3 + b)
        if not (r1 == r3):
            raise AssertionError('check failed: r1 == r3')
        return r1

    def even_residual(b: Any) -> Any:
        r2 = (Fraction(2, 2) + b) - Fraction(1, 2) * (2 + b)
        r4 = (Fraction(4, 2) + b) - Fraction(1, 2) * (4 + b)
        if not (r2 == r4):
            raise AssertionError('check failed: r2 == r4')
        return r2

    ok = True
    for q in (3, 5):
        for c in (1, -1):
            roots_odd = sorted({b for b in grid if odd_residual(q, c, b) == 0})
            ok = ok and roots_odd == [Fraction(c, q - 2)]
    roots_even = sorted({b for b in grid if even_residual(b) == 0})
    ok = ok and roots_even == [Fraction(0)]
    ch.check(
        'Q4 U1: odd-branch grid-solve gives the UNIQUE root '
        'b = c/(q-2) per (q, c); even-branch residual b/2 has the '
        'unique root 0; no common root at any c != 0',
        ok and all(Fraction(c, q - 2) != 0 for q in (3, 5) for c in (1, -1)),
    )

    # 4. P1
    ch.check(
        'Q5 P1 swapped loop identity fails: 3+1 = 4 != 2^1 and 3-1 = 2 != 2^2',
        2 ** v2(3 - 1) != 3 + 1 and 2 ** v2(3 + 1) != 3 - 1,
    )
    ch.check(
        'Q6 P1 fresh BFS diagonals: B_1^+(r) = 2r and B_1^-(r) = r '
        'at every r <= 8 (budget 3r+4)',
        all(b1(r, 1, 3 * r + 4) == 2 * r for r in range(1, 9))
        and all(b1(r, -1, 3 * r + 4) == r for r in range(1, 9)),
    )
    ch.check(
        "Q6b P1 guardrail's break-at-22 computed in place (formerly "
        "imported from L324's tables unchecked): B_1^+(r) = 2r at "
        'every r <= 21 and B_1^+(22) = 43 < 44 -- first diagonal '
        'break EXACTLY at r = 22 (budget 2r+2 suffices: the all-loop '
        'walk caps the min at 2r); B_1^-(r) = r confirmed at r <= 12',
        all(b1(r, 1, 2 * r + 2) == 2 * r for r in range(1, 22))
        and b1(22, 1, 46) == 43
        and all(b1(r, -1, 2 * r + 2) == r for r in range(1, 13)),
    )
    for c in (1, -1):
        flips, wit = flip_harness(p1_law, c)
        ch.check(f'Q7 P1 e_loop CONSUMING at c = {c:+d} (swap witness: {wit})', flips)

    # 5. P2
    ch.check(
        'Q8 P2 pole witnesses exact: c=+1 v0=1 word (2,)*6, '
        'rho = 3367 vs swapped-(a) prediction bar_3(6) = 665; '
        'c=-1 v0=1 word (1,)*6, rho = 665 = bar_3(6) vs swapped-(b) '
        'floor 665 + 2*bar_3(5) = 1087',
        letters(1, 6, 1) == [2] * 6
        and rho([2] * 6) == 3367
        and bar3(6) == 665
        and letters(1, 6, -1) == [1] * 6
        and rho([1] * 6) == 665
        and 665 + 2 * bar3(5) == 1087,
    )
    for c in (1, -1):
        flips, wit = flip_harness(lambda cm, cr: p2_law(cm, cr, v0max), c)
        ch.check(
            f'Q9 P2 W1 germ CONSUMING at c = {c:+d} on the any-root '
            f'sweep r = 6, odd v_0 <= {v0max} (swap witness: {wit})',
            flips,
        )

    # 6. P3
    ray = [377, 251, 167, 111]
    ch.check(
        'Q10 P3 ray 377 -> 251 -> 167 -> 111 by (2x-1)/3; '
        '111 == 0 mod 3 has no preimage at any letter e < 30',
        all(
            (2 * a - 1) % 3 == 0 and (2 * a - 1) // 3 == b
            for a, b in itertools.pairwise(ray)
        )
        and 111 % 3 == 0
        and all((111 * 2**e - 1) % 3 != 0 for e in range(1, 30)),
    )
    for c in (1, -1):
        flips, wit = flip_harness(p3_law, c)
        ch.check(
            f'Q11 P3 ray fixed point CONSUMING at c = {c:+d} (swap witness: {wit})',
            flips,
        )

    # 7. P4 (map-swap semantics)
    ok_plus, _wit_p = p4_displays(1, 1)
    ch.check(
        'Q12 P4 W2/W3 displays hold on EVERY M_+ INTO-1 chain (r <= 5, E <= 2r+6)',
        ok_plus,
    )
    ok_t, wit_t = p4_displays(-1, 1)
    ch.check(
        f'Q13 P4 verbatim transport to M_- FAILS (witness: {wit_t})',
        not ok_t and wit_t is not None and 'r=2 v0=1' in wit_t and '18 > 8' in wit_t,
    )
    ok_m, wit_m = p4_displays(-1, -1)
    ch.check(
        f'Q14 P4 minus own-shift ALSO fails -- +1-only (witness: {wit_m})',
        not ok_m and wit_m is not None and 'v0=11' in wit_m,
    )
    chains2 = into1(2, 1, 10)
    ch.check(
        'Q15 P4 sharpness at B = 1 re-attained: (r,E) = (2,4) root '
        'chain v0 = 1, rho = 7 = bar_3(2) + 2*bar_3(1)',
        any(v0 == 1 and (E, rh) == (4, 7) for v0, w, E, rh in chains2)
        and bar3(2) + 2 * bar3(1) == 7,
    )
    ch.check(
        'Q16 P4 twin diagonal 1^r (v0 = 1 on M_-): rho = bar_3(r) '
        'exactly and both W2 displays violated at every r = 2..5',
        all(
            letters(1, r, -1) == [1] * r
            and rho([1] * r) == bar3(r)
            and 3**r * (1 + 1) > 2**r + 2**r
            and 2**r < 2 * 3**r - 2**r
            for r in (2, 3, 4, 5)
        ),
    )
    # shift-only swap on the plus map: vacuous pass = the recorded
    # reason the read-dial harness does NOT apply to P4 (asserted as
    # non-applicability, not as evidence).
    ok_v, _ = p4_displays(1, -1)
    ch.check(
        'Q17 P4 anti-strawman: the shift-only swap on M_+ passes '
        'vacuously (weaker cap) -- read-dial harness non-applicable, '
        'MAP-swap is the honest swap',
        ok_v,
    )

    # 8. N1
    def n1_conclusion(c: Any, kmax: Any = n1_kmax) -> Any:
        out = []
        for k in range(1, kmax + 1):
            words = set()
            for x in range(2**k):
                w, y = 0, x
                for _ in range(k):
                    w = (w << 1) | (y & 1)
                    y = shortcut(y, c)
                words.add(w)
            out.append((k, len(words), len(words) == 2**k))
        return tuple(out)

    inv, delta = invariance_harness(n1_conclusion)
    ch.check(
        f'Q18 N1 parity-word cylinder BLIND: depth-k word map '
        f'bijective at every k <= {n1_kmax}, conclusion object '
        f'identical both signs',
        inv and all(bij for _, _, bij in n1_conclusion(1)),
    )
    ok = True
    for c in (1, -1):
        for x in (0, 1, 5, 100, 255):
            w1 = w2 = 0
            y1, y2 = x, x + 2**8
            for _ in range(8):
                w1 = (w1 << 1) | (y1 & 1)
                w2 = (w2 << 1) | (y2 & 1)
                y1, y2 = shortcut(y1, c), shortcut(y2, c)
            ok = ok and w1 == w2
    ch.check(
        'Q19 N1 residue robustness: word(x) = word(x + 2^8) spot sweep, both signs',
        ok,
    )

    # 9. N2
    def n2_conclusion(c: Any) -> Any:
        # c accepted and IGNORED -- the null-by-construction cell.
        return tuple(
            (k, min(abs(2**n - 3**k) for n in range(1, 2 * k + 4)))
            for k in range(1, 17)
        )

    inv, delta = invariance_harness(n2_conclusion)
    ch.check(
        'Q20 N2 rung-lattice floor D(k), k <= 16, BLIND by type '
        '(c-free input signature; the stated null cell)',
        inv,
    )

    # 10. C0 planted control-of-controls through the SAME harnesses
    inv, delta = invariance_harness(lambda c: v2(3 + c))
    ch.check(
        f'Q21 C0a planted consuming read into the invariance '
        f'harness flagged NON-invariant: values {delta}',
        not inv and delta == (2, 1),
    )

    def blind_law(c_map: Any, c_read: Any) -> Any:
        return (
            n1_conclusion(c_read, 6) == n1_conclusion(c_map, 6),
            'cylinder conclusion differs',
        )

    flips, _ = flip_harness(blind_law, 1)
    ch.check(
        'Q22 C0b planted blind instance into the flip harness NOT '
        'flagged (no flip under swap)',
        not flips,
    )

    sys.exit(ch.finish())


if __name__ == '__main__':
    main()
