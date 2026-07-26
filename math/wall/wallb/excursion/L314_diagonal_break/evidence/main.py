#!/usr/bin/env python3
"""Evidence for L314 (the diagonal break at r = 22).

What this checks
----------------
1.  Round-trip preds/fwd and entry parity classes at both signs.
2.  Continuity gate: the certified frontier reproduced -- the
    (20, 42) census gives window sizes 0/0/2/1/3/3/3/13 at
    l = 13..20 with X_+(13) = 28, X_+(14) = 30.  PROVENANCE: this
    suite's primitives compute the same objects as the L306 suite,
    so this gate is continuity with the frozen certification, not
    independent evidence for the primitives.
3.  B_cert(21..24) = 44, 46, 48, 50, each >= 2l - 1 and monotone;
    global census budget 50 = B_cert(24) (census completeness: a
    window candidate at any l <= 24 needs E <= B_cert(l) <= 50).
4.  The break census (L <= 24, E <= 50): 1,185,295 excursions, all
    lengths realized, per-length counts 1374/468/137/39 at
    l = 21..24, window sizes 16/19/26/39.
5.  THE LAST CELL: W(21) is NONEMPTY (16 members) and every member's
    deep state clears t(21) = 4^21/(2*3^21) by exact integer
    comparison, so X_+(21) >= 42; the census attains 42, hence
    X_+(21) = 42 = 2l and B_1^+(r) = 2r is certified at r = 21
    (composed with the l <= 12 and l = 13..20 cells of L297/L306).
    Exactly ONE member has E = 42: deep 377, the 21-letter walk word
    (4,5,1,1,3,4,2,2,4,1,1,1,3,1,1,1,1,1,2,1,2), anchor-first.
6.  THE BREAK: X_+(22) = 43 < 44, X_+(23) = 44 < 46,
    X_+(24) = 45 < 48 -- the excursion floor X_+(l) >= 2l FAILS at
    every l = 22, 23, 24, and below-floor members exist (counts
    1/2/3, read through the same predicate object as check 5).
7.  Value-floor hypothesis failure: the min in-window deeps at
    l = 21..24 are 377/251/167/111 with EXACT margins deep/t(l) =
    3943553157531/2199023255552 (~1.79), 7876645961859/8796093022208
    (~0.90), 15721910864109/35184372088832 (~0.45),
    31349678549391/140737488355328 (~0.22): the hypothesis
    m(l) >= t(l) of L297's VF1 fails from l = 22 (the implication
    itself is untouched; in-window minima upper-bound m(l), so
    m(l) < t(l) is witnessed).
8.  THE MECHANISM: at each l = 22, 23, 24 the min-deep window member
    is UNIQUE and equals the l = 21 tight member extended by
    letter-1 backward steps -- word = the 21-letter word + (1,)*k,
    E = 42 + k = X_+(l), deep contracting u -> (2u - 1)/3 along
    377 -> 251 -> 167 -> 111 (all intermediate states == 2 mod 3);
    the ray DIES at 111 == 0 mod 3, which has NO predecessors of any
    letter.
9.  SIGN READ: the letter-1 backward step u -> (2u - c)/3 has fixed
    point -c (algebra checked on states); at c = -1 the fixed point
    is the anchor 1 itself (the loop edge: preds(1, -1) contains
    (1, 1)), while at c = +1 it is -1, outside the positive states,
    and (2u - 1)/3 < u for every u >= 1 -- plus-side slope-1 rides
    strictly descend.
10. Direct route (independent of all window machinery): backward BFS
    from 1 including loop edges, budget 48, returns min E = 2r at
    every r <= 21 and 43/44/45 at r = 22/23/24; the SAME code at
    c = -1 returns min E = r for all r <= 24.  The two routes agree
    cell-by-cell through EX0's decomposition.
11. Minus-side floor: X_-(l) >= 2l for ALL 1 <= l <= 24, with
    equality ONLY at l = 24 (X_-(24) = 48); the full value row is
    pinned.  No minus-side break in range: the r = 22 break is
    plus-side only.
12. {5, 7} exclusion (theorem-forced): 5 -> 7 -> 5 is a T_{-1}
    2-cycle disjoint from {1}, so neither state reaches 1 forward
    and neither appears in ANY backward excursion from 1;
    corroboration: 0 of the 12 min-E witnesses at l <= 12 visit
    {5, 7}.
13. CONTROL: a planted in-window violator (l = 21, E = 44, deep = 3)
    is flagged by THE SAME below-floor predicate function object
    used in checks 5-7, and only it.

Runtime: full ~4 s (the (24, 50) censuses at both signs are the
heavy legs); --quick trims to (L <= 22, E <= 46) and BFS r <= 22,
budget 44 (~1 s), keeping the last certified cell l = 21, the first
break cell l = 22, the first mechanism step 377 -> 251, the control,
and the minus floor to l = 22.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

WORD21 = (4, 5, 1, 1, 3, 4, 2, 2, 4, 1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2)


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
    """THE below-floor predicate: members (E, deep, ...) whose deep
    state falls strictly below t(l) = 4^l/(2*3^l), by exact integer
    comparison.  Checks 5-7 and the planted-violator control consume
    this same function object."""
    tn, td = 4**l, 2 * 3**l
    return [m for m in members if m[1] * td < tn]


def census(c, lmax, budget):
    """All excursions (proper entry, states != 1) with length <= lmax
    and letter sum <= budget: total, per-length counts, per-length
    min E, per-length windows (E <= b_cert(l)); window members are
    (E, deep, word), word in WALK order (anchor-first)."""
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
            ncell = (e, cell)
            total += 1
            counts[nl] = counts.get(nl, 0) + 1
            if nl not in minE or ns < minE[nl]:
                minE[nl] = ns
            if ns <= bc[nl]:
                word, cc = [], ncell
                while cc is not None:
                    word.append(cc[0])
                    cc = cc[1]
                windows[nl].append((ns, u, tuple(reversed(word))))
            stack.append((u, nl, ns, ncell))
    return total, counts, minE, windows


def direct_B1(c, rmax, budget):
    """Direct backward BFS INCLUDING loop edges, deduplicated per
    level on (state -> min spent): per-depth min E, complete for any
    undercut E' <= budget at depth <= rmax."""
    best = {0: 0}
    frontier = {1: 0}
    for d in range(1, rmax + 1):
        nxt = {}
        for x, sp in frontier.items():
            for u, e in preds(x, c, budget - sp):
                nsp = sp + e
                if u not in nxt or nsp < nxt[u]:
                    nxt[u] = nsp
        frontier = nxt
        best[d] = min(frontier.values())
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
    ch.check("B1 round-trip preds/fwd + entry parity classes, both signs", ok and par)

    # 2. continuity gate: the certified frontier reproduced
    _, _, mg, wg = census(1, 14 if quick else 20, 30 if quick else 42)
    ch.check(
        "B2 continuity gate: %s with X_+(13) = 28, X_+(14) = 30 "
        "(regression, NOT independence)"
        % ("(14,30) windows 13/14 empty" if quick
           else "(20,42) window sizes 0/0/2/1/3/3/3/13 at l = 13..20"),
        (not wg[13]) and (not wg[14]) and mg[13] == 28 and mg[14] == 30
        and (quick or [len(wg[l]) for l in range(13, 21)] == [0, 0, 2, 1, 3, 3, 3, 13]),
    )

    # 3. the break budgets
    bc = {l: b_cert(l) for l in range(21, 25)}
    ch.check(
        "B3 B_cert(21..24) = 44,46,48,50; each >= 2l-1; monotone; "
        "global budget 50",
        [bc[l] for l in range(21, 25)] == [44, 46, 48, 50]
        and all(bc[l] >= 2 * l - 1 for l in bc)
        and all(bc[l] <= bc[l + 1] for l in range(21, 24)),
    )

    lmax, budget, rmax, bfsbud = (22, 46, 22, 44) if quick else (24, 50, 24, 48)
    total, counts, minE, wins = census(1, lmax, budget)
    lens = range(22, lmax + 1)

    # 4. the census ran and is the pinned object
    ch.check(
        "B4 census (L <= %d, E <= %d) ran, all lengths realized%s"
        % (lmax, budget,
           "" if quick
           else "; 1,185,295 excursions; counts 1374/468/137/39 and "
                "window sizes 16/19/26/39 at l = 21..24"),
        all(counts.get(l, 0) > 0 for l in range(1, lmax + 1))
        and (quick or (
            total == 1185295
            and [counts[l] for l in range(21, 25)] == [1374, 468, 137, 39]
            and [len(wins[l]) for l in range(21, 25)] == [16, 19, 26, 39])),
    )

    # 5. the last cell: l = 21 clears, tight member unique
    tight21 = [m for m in wins[21] if m[0] == 42]
    ch.check(
        "B5 LAST CELL: W(21) nonempty (16 members), ALL deeps >= t(21) "
        "exact, X_+(21) = 42 = 2l attained by ONE member (deep 377, "
        "the 21-letter word) -> B_1^+(r) = 2r certified at r = 21",
        len(wins[21]) == 16
        and not below_floor(wins[21], 21)
        and minE[21] == 42
        and len(tight21) == 1
        and tight21[0][1] == 377
        and tight21[0][2] == WORD21,
    )

    # 6. the break: X_+ < 2l at l = 22..24, below-floor members live
    want_xplus = {22: 43, 23: 44, 24: 45}
    want_bf = {22: 1, 23: 2, 24: 3}
    ch.check(
        "B6 THE BREAK: X_+(l) = %s < 2l at l = %s; below-floor member "
        "counts %s through the same predicate object"
        % ("/".join(str(want_xplus[l]) for l in lens),
           "/".join(str(l) for l in lens),
           "/".join(str(want_bf[l]) for l in lens)),
        all(minE[l] == want_xplus[l] < 2 * l for l in lens)
        and all(len(below_floor(wins[l], l)) == want_bf[l] for l in lens),
    )

    # 7. VF1 hypothesis failure: exact margins
    deeps = {l: min(m[1] for m in wins[l]) for l in range(21, lmax + 1)}
    margins = {l: Fraction(deeps[l] * 2 * 3**l, 4**l) for l in deeps}
    want_deep = {21: 377, 22: 251, 23: 167, 24: 111}
    want_margin = {
        21: Fraction(3943553157531, 2199023255552),
        22: Fraction(7876645961859, 8796093022208),
        23: Fraction(15721910864109, 35184372088832),
        24: Fraction(31349678549391, 140737488355328),
    }
    ch.check(
        "B7 VF1 hypothesis fails from l = 22: min in-window deeps "
        "%s at l = 21..%d, exact margins deep/t(l) %s (pinned "
        "fractions), below 1 from l = 22"
        % ("/".join(str(want_deep[l]) for l in sorted(deeps)), lmax,
           " / ".join(("~1.79", "~0.90", "~0.45", "~0.22")[: len(deeps)])),
        all(deeps[l] == want_deep[l] for l in deeps)
        and all(margins[l] == want_margin[l] for l in deeps)
        and margins[21] > 1
        and all(margins[l] < 1 for l in lens),
    )

    # 8. the mechanism: unique min-deep witnesses = the letter-1 ray
    ray_ok = True
    for l in lens:
        k = l - 21
        w = [m for m in wins[l] if m[1] == deeps[l]]
        ray_ok = (
            ray_ok
            and len(w) == 1
            and w[0][2] == WORD21 + (1,) * k
            and w[0][0] == 42 + k == minE[l]
        )
    x, ray = 377, [377]
    while x % 3 == 2:
        x = (2 * x - 1) // 3
        ray.append(x)
    ch.check(
        "B8 MECHANISM: min-deep witnesses at l = 22..%d UNIQUE = the "
        "l = 21 tight member + (1,)*k, E = 42+k = X_+(l); deep ray "
        "377 -> 251 -> 167 -> 111 via (2u-1)/3; dies at 111 == 0 mod 3 "
        "(no predecessors at all)" % lmax,
        ray_ok
        and ray == [377, 251, 167, 111][: len(ray)]
        and (quick or (ray[-1] == 111 and ray[-1] % 3 == 0
                       and preds(111, 1, 50) == [])),
    )

    # 9. the sign read: letter-1 fixed point x* = -c
    fp = all(
        (2 * x - c) // 3 == x
        for c, x in ((-1, 1),)  # the only integer fixed point on states
    ) and (1, 1) in preds(1, -1, 3)
    descend = all((2 * u - 1) // 3 < u for u in range(1, 10000))
    no_plus_fp = all((2 * u - 1) % 3 != 0 or (2 * u - 1) // 3 != u for u in range(1, 10000))
    ch.check(
        "B9 SIGN READ: letter-1 backward fixed point is -c -- at "
        "c = -1 it is the anchor 1 (loop edge present), at c = +1 no "
        "positive fixed point exists and (2u-1)/3 < u always "
        "(plus-side slope-1 rides strictly descend)",
        fp and descend and no_plus_fp,
    )

    # 10. direct route, both signs
    bp = direct_B1(1, rmax, bfsbud)
    bm = direct_B1(-1, rmax, bfsbud)
    want_bp = {r: 2 * r for r in range(22)} | ({22: 43, 23: 44, 24: 45} if not quick else {22: 43})
    ch.check(
        "B10 direct route (budget %d): B_1^+(r) = 2r for r <= 21, then "
        "%s -- agrees with the census route cell-by-cell" % (
            bfsbud, "43" if quick else "43/44/45"),
        all(bp[r] == want_bp[r] for r in range(rmax + 1)),
    )
    ch.check(
        "B11 sensitivity pair: the SAME code at c = -1 gives "
        "B_1^-(r) = r for all r <= %d" % rmax,
        all(bm[r] == r for r in range(rmax + 1)),
    )

    # 11. minus-side floor: no break in range, equality only at l = 24
    tm, _, minEm, _ = census(-1, lmax, budget)
    want_xm = [3, 7, 10, 12, 14, 16, 18, 19, 20, 23, 24, 25,
               27, 30, 32, 34, 35, 38, 39, 41, 43, 45, 47, 48][:lmax]
    ch.check(
        "B12 minus floor: X_-(l) row pinned, X_-(l) >= 2l for ALL "
        "1 <= l <= %d%s -- the break is plus-side only"
        % (lmax, "" if quick
           else ", equality ONLY at l = 24 (X_-(24) = 48); census 1,025,548"),
        [minEm[l] for l in range(1, lmax + 1)] == want_xm
        and all(minEm[l] >= 2 * l for l in range(1, lmax + 1))
        and (quick or (
            tm == 1025548
            and [l for l in range(1, 25) if minEm[l] == 2 * l] == [24])),
    )

    # 12. {5,7} exclusion: theorem-forced, census-corroborated
    cyc = fwd(5, -1)[0] == 7 and fwd(7, -1)[0] == 5
    witnesses = []
    for l in range(1, 13):
        # states along one min-E witness: rebuild by DFS to first min-E hit
        witnesses.append(_min_witness_states(-1, l, minEm[l]))
    ch.check(
        "B13 {5,7} exclusion: 5 -> 7 -> 5 is a T_{-1} 2-cycle disjoint "
        "from {1} (theorem: its states never reach 1 forward, so they "
        "appear in NO backward excursion from 1); corroboration 0/12 "
        "min-E witnesses at l <= 12 visit {5,7}",
        cyc and all(w and not ({5, 7} & set(w)) for w in witnesses),
    )

    # 13. control: planted violator through the same predicate object
    planted = wins[21] + [(44, 3, ())]
    flagged = below_floor(planted, 21)
    ch.check(
        "B14 CONTROL planted in-window violator (l = 21, E = 44, "
        "deep = 3) flagged by the SAME predicate object, and only it",
        [m[:2] for m in flagged] == [(44, 3)],
    )

    sys.exit(ch.finish())


def _min_witness_states(c, l, target_E):
    """States of one length-l excursion with letter sum target_E
    (deep end first found), for the {5,7} corroboration leg."""
    stack = [(1, 0, 0, None)]
    while stack:
        x, length, spent, cell = stack.pop()
        if length == l:
            if spent == target_E:
                states, cc = [], cell
                while cc is not None:
                    states.append(cc[0])
                    cc = cc[1]
                return states
            continue
        for u, e in preds(x, c, target_E - spent):
            if x == 1 and u == 1:
                continue
            stack.append((u, length + 1, spent + e, (u, cell)))
    return None


if __name__ == "__main__":
    main()
