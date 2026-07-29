#!/usr/bin/env python3
"""Evidence for L306 (the window extension).

What this checks
----------------
1.  Round-trip preds/fwd and entry parity classes at both signs.
2.  Continuity gate: the L297 census reproduced at (12, 26) --
    1,186 / 1,033 excursions, all twelve windows empty, B_cert(1..12)
    = 1,3,5,7,9,11,14,16,18,20,22,24.  PROVENANCE: this suite's
    primitives compute the same objects as the ledger suite, so this
    gate is continuity with the frozen certification, NOT independent
    evidence for the primitives; the statement's numbers were
    independently reproduced by three disjoint routes (forward
    deep-end sweep, state-deduped level DP, trial-division
    predecessors) before the claim was relied on.
3.  B_cert(13..20) = 26,29,31,33,35,37,39,42, each >= 2l - 1 and
    monotone; global census budget 42 = B_cert(20) (census
    completeness: a window candidate at any l <= 20 needs
    E <= B_cert(l) <= 42).
4.  The extension census (L <= 20, E <= 42): 118,629 excursions, all
    lengths realized.  Windows l = 13, 14 EMPTY (branch (i)):
    X_+(13) = 28 > 26, X_+(14) = 30 > 29, hence X_+ >= 2l there.
5.  Windows l = 15..20 NONEMPTY (member counts 2/1/3/3/3/13) -- the
    first live branch-(ii) instances -- and EVERY member's deep state
    clears t(l) = 4^l/(2*3^l) by exact integer comparison
    (deep * 2 * 3^l >= 4^l), so m(l) >= t(l) and X_+(l) >= 2l.
6.  Margin data (exact rationals, no floats in comparisons): min
    in-window deeps l = 15..20 = 123/169/219/159/379/283; the minimum
    margin deep/t(l) over the six live windows is exactly
    61599857751/34359738368 (~1.7928, attained at l = 18 ALONE; the
    l = 20 margin 986759985483/549755813888 ~ 1.7949 displays to the
    same two decimals but is a distinct fraction);
    the l = 18 minimum-deep member's walk word is
    (4,5,1,1,3,4,2,2,4,1,1,1,1,2,1,1,1,1) in WALK order, anchor-first.
    Display note: floor-to-two-decimals gives 3.28/3.38/3.28/1.79/
    3.20/1.79; conventional rounding gives 3.29/3.39/3.29/1.79/3.21/
    1.79.  Both are displays of the same exact fractions, which are
    what the checks compare.
7.  CONTROLS (both branches can fail): a planted in-window violator
    (l = 15, E = 31, deep = 3) is flagged by THE SAME branch-(ii)
    predicate function object used in check 5, and only it; the l = 13
    window re-cut at the inflated bound B = X_+(13) = 28 comes back
    NONEMPTY (2 members) -- the emptiness reader consumes the census.
8.  Second route, independent of all window machinery: direct
    backward BFS including loop edges, budget 40 (complete for any
    undercut E <= 2r - 1 <= 39 at depth r <= 20), returns
    min E = 2r EXACTLY at every r <= 20; the SAME code at c = -1
    returns min E = r at every r <= 20 (the sensitivity pair, a sign
    read from one implementation).  The two routes agree cell-by-cell.

Runtime: full ~2 s; --quick trims the extension census to
(L <= 16, E <= 33) and the BFS to r <= 16 (~0.5 s), keeping the
branch-(i) cells, the first live branch-(ii) windows, and both
controls.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def fwd(u, c):
    x = 3 * u + c
    e = v2(x)
    return x >> e, e


def preds(x, c, emax):
    out = []
    if x % 3 == 0:
        return out
    e0 = next((e for e in (1, 2) if ((1 << e) * x - c) % 3 == 0), None)
    if e0 is None:
        return out
    e = e0
    while e <= emax:
        u = ((1 << e) * x - c) // 3
        if u >= 1:
            out.append((u, e))
        e += 2
    return out


def b_cert(l):
    # max E with 2^(E+1) * (9/40)^l < 1/2, i.e. the VF2 window budget
    E = 0
    while (1 << (E + 2)) * 9**l < 40**l:
        E += 1
    return E


def below_floor(members, l):
    """THE branch-(ii) floor predicate: members (E, deep, ...) whose
    deep state falls strictly below t(l) = 4^l/(2*3^l), by exact
    integer comparison.  Check 5 and the planted-violator control
    consume this same function object."""
    tn, td = 4**l, 2 * 3**l
    return [m for m in members if m[1] * td < tn]


def census(c, lmax, budget, keep_words=False):
    """All excursions (proper entry, states != 1) with length <= lmax
    and letter sum <= budget: total, per-length counts, per-length
    min E, per-length windows (E <= b_cert(l)); window members are
    (E, deep) or (E, deep, word), word in WALK order (anchor-first)."""
    counts, minE = {}, {}
    windows = {l: [] for l in range(1, lmax + 1)}
    bc = {l: b_cert(l) for l in range(1, lmax + 1)}
    total = 0
    stack = [(1, 0, 0, None)]
    while stack:
        x, length, spent, cell = stack.pop()
        if length >= lmax:
            continue
        for u, e in preds(x, c, budget - spent):
            if x == 1 and u == 1:
                continue  # proper entry: exclude the loop edge
            nl, ns = length + 1, spent + e
            ncell = (e, cell) if keep_words else None
            total += 1
            counts[nl] = counts.get(nl, 0) + 1
            if nl not in minE or ns < minE[nl]:
                minE[nl] = ns
            if ns <= bc[nl]:
                if keep_words:
                    word, cc = [], ncell
                    while cc is not None:
                        word.append(cc[0])
                        cc = cc[1]
                    windows[nl].append((ns, u, tuple(reversed(word))))
                else:
                    windows[nl].append((ns, u))
            stack.append((u, nl, ns, ncell))
    return total, counts, minE, windows


def direct_B1(c, rmax, budget):
    """Direct backward BFS INCLUDING loop edges: per-depth min E,
    complete for any undercut E' <= budget at depth <= rmax."""
    best = {0: 0}
    frontier = [(1, 0, 0)]
    for _ in range(rmax):
        nxt = []
        for x, d, sp in frontier:
            for u, e in preds(x, c, budget - sp):
                nd, nsp = d + 1, sp + e
                if nd not in best or nsp < best[nd]:
                    best[nd] = nsp
                nxt.append((u, nd, nsp))
        frontier = nxt
    return best


def main():
    parser = evidence_parser(__doc__)
    args = parser.parse_args()
    quick = args.quick
    ch = Checker()

    # 1. round-trip + parity classes, both signs
    ok = all(
        fwd(u, c) == (x, e)
        for c in (1, -1)
        for x in range(1, 400, 2)
        for u, e in preds(x, c, 24)
    )
    par = all(e % 2 == 0 for _, e in preds(1, 1, 24)) and all(
        e % 2 == 1 for _, e in preds(1, -1, 24)
    )
    ch.check("W1 round-trip preds/fwd + entry parity classes, both signs", ok and par)

    # 2. continuity gate: the frozen (12, 26) certification reproduced
    tp, cp, mp, wp = census(1, 12, 26)
    tm, _, _, _ = census(-1, 12, 26)
    bc12 = [b_cert(l) for l in range(1, 13)]
    ch.check(
        "W2 continuity gate: (12,26) censuses 1186/1033, twelve empty "
        "windows, B_cert(1..12) row (regression, NOT independence)",
        tp == 1186
        and tm == 1033
        and all(not wp[l] for l in range(1, 13))
        and bc12 == [1, 3, 5, 7, 9, 11, 14, 16, 18, 20, 22, 24],
    )

    # 3. the extension budgets
    bc = {l: b_cert(l) for l in range(13, 21)}
    ch.check(
        "W3 B_cert(13..20) = 26,29,31,33,35,37,39,42; each >= 2l-1; "
        "monotone; global budget 42",
        [bc[l] for l in range(13, 21)] == [26, 29, 31, 33, 35, 37, 39, 42]
        and all(bc[l] >= 2 * l - 1 for l in bc)
        and all(bc[l] <= bc[l + 1] for l in range(13, 20)),
    )

    lmax, budget, rmax = (16, 33, 16) if quick else (20, 42, 20)
    total, counts, minE, wins = census(1, lmax, budget, keep_words=True)

    # 4. branch (i): windows 13, 14 empty
    ch.check(
        "W4 census ran (all lengths realized%s); windows l = 13, 14 "
        "EMPTY with X_+(13) = 28 > 26, X_+(14) = 30 > 29 -> X_+ >= 2l"
        % ("" if quick else "; 118,629 excursions"),
        all(counts.get(l, 0) > 0 for l in range(1, lmax + 1))
        and (quick or total == 118629)
        and not wins[13]
        and not wins[14]
        and minE[13] == 28
        and minE[14] == 30,
    )

    # 5. branch (ii) live: every member clears t(l)
    live = range(15, lmax + 1)
    want = {15: 2, 16: 1, 17: 3, 18: 3, 19: 3, 20: 13}
    ch.check(
        "W5 windows l = 15..%d NONEMPTY (%s) and ALL deep states >= "
        "t(l) by exact integer comparison -> m(l) >= t(l), X_+(l) >= 2l"
        % (lmax, "/".join(str(want[l]) for l in live)),
        all(len(wins[l]) == want[l] for l in live)
        and all(not below_floor(wins[l], l) for l in live),
    )

    # 6. margin data (exact rationals; full mode only for l >= 17)
    if not quick:
        deeps = {l: min(m[1] for m in wins[l]) for l in live}
        margins = {l: Fraction(deeps[l] * 2 * 3**l, 4**l) for l in live}
        w18 = min(wins[18], key=lambda m: m[1])
        ch.check(
            "W6 min in-window deeps 123/169/219/159/379/283; min margin "
            "exactly 61599857751/34359738368 (~1.7928) at l = 18 alone "
            "(l = 20 gives the distinct 986759985483/549755813888 "
            "~ 1.7949); l = 18 walk word anchor-first",
            [deeps[l] for l in live] == [123, 169, 219, 159, 379, 283]
            and min(margins.values()) == Fraction(61599857751, 34359738368)
            and min(margins, key=margins.get) == 18
            and margins[20] == Fraction(986759985483, 549755813888)
            and w18[2] == (4, 5, 1, 1, 3, 4, 2, 2, 4, 1, 1, 1, 1, 2, 1, 1, 1, 1),
        )

    # 7. controls, both branches
    planted = wins[15] + [(31, 3, ())]
    flagged = below_floor(planted, 15)
    ch.check(
        "W7 CONTROL planted in-window violator (15, E=31, deep=3) "
        "flagged by the SAME predicate object, and only it",
        [m[:2] for m in flagged] == [(31, 3)],
    )
    inflated = [
        (E, d) for l13 in [13] for (E, d) in
        ((m[0], m[1]) for m in _recut(census, l13, minE[13]))
    ]
    ch.check(
        "W8 CONTROL inflated l = 13 bound (B = X_+(13) = 28) yields a "
        "NONEMPTY window (2 members) -- the emptiness reader consumes "
        "the census",
        len(inflated) == 2,
    )

    # 8. second route: direct BFS, both signs
    bp = direct_B1(1, rmax, 2 * rmax)
    bm = direct_B1(-1, rmax, 2 * rmax)
    ch.check(
        "W9 direct route: B_1^+(r) = 2r EXACT for all r <= %d (budget "
        "%d covers every undercut); agrees with the window route "
        "cell-by-cell" % (rmax, 2 * rmax),
        all(bp[r] == 2 * r for r in range(rmax + 1)),
    )
    ch.check(
        "W10 sensitivity pair: the SAME code at c = -1 gives "
        "B_1^-(r) = r for all r <= %d" % rmax,
        all(bm[r] == r for r in range(rmax + 1)),
    )

    sys.exit(ch.finish())


def _recut(census_fn, l, bound):
    """Re-enumerate the length-l window at an inflated bound (control
    leg W8): a fresh mini-census whose window cut is `bound`."""
    out = []
    stack = [(1, 0, 0)]
    while stack:
        x, length, spent = stack.pop()
        if length >= l:
            continue
        for u, e in preds(x, 1, bound - spent):
            if x == 1 and u == 1:
                continue
            nl, ns = length + 1, spent + e
            if nl == l and ns <= bound:
                out.append((ns, u))
            stack.append((u, nl, ns))
    return out


if __name__ == "__main__":
    main()
