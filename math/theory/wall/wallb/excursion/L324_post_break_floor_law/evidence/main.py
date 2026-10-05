#!/usr/bin/env python3
"""Evidence for L324 (the post-break floor law and the walk/excursion
split).

What this checks
----------------
1.  Round-trip preds/fwd and entry parity classes at both signs.
2.  Continuity gate: the (24, 50) census reproduced -- total
    1,185,295, X_+(21..24) = 42/43/44/45, min in-window deeps
    377/251/167/111.  PROVENANCE: this suite's primitives compute
    the same objects as the L314 suite, so this gate is continuity,
    not independent evidence for the primitives.
3.  B_cert(25..28) = 52, 54, 57, 59, each >= 2l - 1 and monotone;
    global census budget 59 = B_cert(28).
4.  The post-break census (L <= 28, E <= 59): 15,787,892 excursions,
    per-length counts 7481/2675/876/258 at l = 25..28, window sizes
    50/57/185/258; X_+(25..28) = 48/50/51/52 < 2l = 50/52/54/56 at
    EVERY cell (no re-certification in range), below-floor member
    counts 3/3/4/7 through the shared predicate object.
5.  Exact margins: min in-window deeps 297/395/263/175 at
    l = 25..28, margins deep/t(l) = 251644717004571/562949953421312
    (~0.45), 1004037002189955/2251799813685248 (~0.45),
    2005532138551581/9007199254740992 (~0.22),
    4003438679618175/36028797018963968 (~0.11) -- VF1's hypothesis
    fails throughout (consumed as an implication; the lemma is not
    contradicted, its certification range is).
6.  Walk floors by STATE-DEDUPED LEVEL DP (a different algorithm
    family from path enumeration; min letter-sum per state per
    depth, budget 56 > every observed value): B_1^+(20..28) =
    40/42/43/44/45/47/49/51/52 and B_1^-(r) = r for all r <= 28
    (the one-liner corroborated: every letter >= 1 and the all-loop
    walk attains r).
7.  THE SPLIT: within 1 <= r <= 24 the exact tables give
    B_1^+(r) = X_+(r) ONLY at r in {18, 20, 21, 22, 23, 24}; from
    r = 25 the objects SPLIT -- (B, X) = (47, 48), (49, 50) at
    r = 25, 26 -- and re-join at 27, 28 ((51, 51), (52, 52)).
    Anchor-coasting arithmetic: 2*1 + X_+(24) = 47 < 48 = X_+(25)
    and 2*2 + X_+(24) = 49 < 50 = X_+(26).
8.  THE DECOMPOSITION LEMMA: the only backward edge into 1 is the
    loop, BOTH signs (y * 2^k = 3 + c has the unique odd solution
    (y, k) = (1, 2) at c = +1 and (1, 1) at c = -1; swept
    1 in preds(x) iff x = 1 for x <= 10^4), so B_1^c(r) =
    min(e_loop(c) r, min_l [e_loop(c)(r - l) + X_c(l)]) with
    e_loop(c) = v_2(3 + c) -- verified as an exact identity at
    every r <= 28, both signs, from the independently computed
    B (DP) and X (census) tables.
9.  THE MECHANISM: the tight (min-E) witnesses at l = 21..28 are
    UNIQUE and every one carries the 19-letter stem
    (4,5,1,1,3,4,2,2,4,1,1,1,3,1,1,1,1,1,2); the l = 25 witness is
    the separate stem branch stem + (3,1,1,1,1,2) with deep 297
    (== 0 mod 3, HARD dead: no predecessors); the l = 26..28
    witnesses ride the TOLL RE-ENTRY off the l = 23 node
    167 -(3)-> 445 -(2)-> 593 -(1)-> 395 (cost +6:
    X_+(26) = X_+(23) + 6 = 50) and the 395-ray
    395 -> 263 -> 175 via (2x - 1)/3, ending SOFT at 175
    (== 1 mod 3: the letter-1 ray dies, the letter-2 continuation
    exists, 175 -(2)-> 233).  Death classification is claimed at
    the NAMED states only: 111, 297 hard; 175 soft.
10. Prefix family: the 9-letter prefix (4,5,1,1,3,4,2,2,4) carries
    EVERY tight witness through l = 28; window carriers
    13/50, 16/57, 39/185, 54/258.
11. Minus side (honest update): census 13,657,201 at (28, 59);
    X_-(21..28) = 43/45/47/48/50/51/54/55 -- X_-(l) >= 2l holds
    through l = 25, FIRST MINUS BREAK at l = 26 (51 < 52), again at
    l = 28 (55 < 56); equality at 24, 25, 27.  The l <= 24
    minus-floor statement of L314 is range-fenced and re-verified
    here at the bigger budget.  Both excursion floors break by
    finite-ray deaths; the surviving sign reads are the anchor loop
    letter and the ray fixed point, not per-length floors.
12. CONTROLS: planted in-window violators at l = 25 (E = 52,
    deep = 3) AND at l = 27 (E = 57, deep = 3) -- the 26..28-range
    control cell the frozen estate had left owed -- each flagged by
    THE SAME predicate object on top of the real below-floor sets;
    a bound re-cut at l = 25 (B = 47 -> 0 members, B = 48 -> 1).
13. [data] Forecast: the soft continuation 175 -(2)-> 233 and the
    ray 233 -> 155 -> 103 (soft end at 103) yield candidate
    CEILINGS X_+(29..32) <= 54/55/56/58 -- ceilings only, NO CLAIM;
    other branches may undercut.

Runtime: full ~36 s (the (28, 59) censuses at both signs dominate);
--quick trims to (L <= 25, E <= 52) and DP r <= 25 (~5 s), keeping
the first post-break cell l = 25, the split cell r = 25, the l = 25
controls, and the minus row through l = 25 (equality at 24 and 25).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

STEM19 = (4, 5, 1, 1, 3, 4, 2, 2, 4, 1, 1, 1, 3, 1, 1, 1, 1, 1, 2)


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
    comparison.  Checks 4-5 and both planted-violator controls
    consume this same function object."""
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


def walk_dp(c, rmax, budget):
    """STATE-DEDUPED LEVEL DP over backward walks from 1 (loop edges
    included): min letter-sum per state per depth.  A different
    algorithm family from path enumeration -- min-per-state-per-depth
    preserves minima because letter sums are prefix-monotone.
    Returns per-depth min over all states."""
    best = {0: 0}
    level = {1: 0}
    for d in range(1, rmax + 1):
        nxt = {}
        for x, sp in level.items():
            for u, e in preds(x, c, budget - sp):
                nsp = sp + e
                if u not in nxt or nsp < nxt[u]:
                    nxt[u] = nsp
        level = nxt
        best[d] = min(level.values())
    return best


def replay(word, c=1):
    """Walk a word backward from 1 (anchor-first): states visited,
    or None if some letter is not a legal backward step."""
    x, states = 1, []
    for e in word:
        u = ((1 << e) * x - c)
        if u % 3 != 0 or v2(3 * (u // 3) + c) != e:
            return None
        x = u // 3
        states.append(x)
    return states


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
    ch.check("Q1 round-trip preds/fwd + entry parity classes, both signs", ok and par)

    # 3. budgets first (cheap, used everywhere)
    bc = {l: b_cert(l) for l in range(25, 29)}
    ch.check(
        "Q2 B_cert(25..28) = 52,54,57,59; each >= 2l-1; monotone; "
        "global budget 59",
        [bc[l] for l in range(25, 29)] == [52, 54, 57, 59]
        and all(bc[l] >= 2 * l - 1 for l in bc)
        and all(bc[l] <= bc[l + 1] for l in range(25, 28)),
    )

    lmax, budget, rmax, dpbud = (25, 52, 25, 50) if quick else (28, 59, 28, 56)
    total, counts, minE, wins = census(1, lmax, budget)
    lens = range(25, lmax + 1)

    # 2. continuity gate rides the same census (l <= 24 cells)
    deeps = {l: min(m[1] for m in wins[l]) for l in range(21, lmax + 1)}
    ch.check(
        "Q3 continuity gate: X_+(21..24) = 42/43/44/45, min deeps "
        "377/251/167/111 (regression against the L314 cells, NOT "
        "independence)",
        [minE[l] for l in range(21, 25)] == [42, 43, 44, 45]
        and [deeps[l] for l in range(21, 25)] == [377, 251, 167, 111],
    )

    # 4. the post-break floor
    want_x = {25: 48, 26: 50, 27: 51, 28: 52}
    want_w = {25: 50, 26: 57, 27: 185, 28: 258}
    want_bf = {25: 3, 26: 3, 27: 4, 28: 7}
    want_cnt = {25: 7481, 26: 2675, 27: 876, 28: 258}
    ch.check(
        "Q4 POST-BREAK FLOOR: census (L <= %d, E <= %d) ran%s; "
        "X_+(%s) = %s < 2l at EVERY cell (no re-certification); "
        "window sizes %s; below-floor counts %s via the shared "
        "predicate object"
        % (lmax, budget,
           "" if quick else " (15,787,892 excursions; counts "
           "7481/2675/876/258 at l = 25..28)",
           "/".join(str(l) for l in lens),
           "/".join(str(want_x[l]) for l in lens),
           "/".join(str(want_w[l]) for l in lens),
           "/".join(str(want_bf[l]) for l in lens)),
        all(counts.get(l, 0) > 0 for l in range(1, lmax + 1))
        and (quick or (total == 15787892
                       and [counts[l] for l in lens] == [want_cnt[l] for l in lens]))
        and all(minE[l] == want_x[l] < 2 * l for l in lens)
        and all(len(wins[l]) == want_w[l] for l in lens)
        and all(len(below_floor(wins[l], l)) == want_bf[l] for l in lens),
    )

    # 5. exact margins
    want_deep = {25: 297, 26: 395, 27: 263, 28: 175}
    want_margin = {
        25: Fraction(251644717004571, 562949953421312),
        26: Fraction(1004037002189955, 2251799813685248),
        27: Fraction(2005532138551581, 9007199254740992),
        28: Fraction(4003438679618175, 36028797018963968),
    }
    ch.check(
        "Q5 min in-window deeps %s at l = 25..%d, exact margins "
        "deep/t(l) %s (pinned fractions), ALL below 1: VF1's "
        "hypothesis fails throughout the range"
        % ("/".join(str(want_deep[l]) for l in lens), lmax,
           " / ".join(("~0.45", "~0.45", "~0.22", "~0.11")[: len(list(lens))])),
        all(deeps[l] == want_deep[l] for l in lens)
        and all(Fraction(deeps[l] * 2 * 3**l, 4**l) == want_margin[l] for l in lens)
        and all(Fraction(deeps[l] * 2 * 3**l, 4**l) < 1 for l in lens),
    )

    # 6. walk floors by state-deduped DP, both signs
    bp = walk_dp(1, rmax, dpbud)
    bm = walk_dp(-1, rmax, dpbud)
    want_bp = {r: 2 * r for r in range(22)} | {22: 43, 23: 44, 24: 45,
                                               25: 47, 26: 49, 27: 51, 28: 52}
    ch.check(
        "Q6 walk floors by STATE-DEDUPED LEVEL DP (budget %d > every "
        "observed value): B_1^+ = 2r to r = 21, then 43/44/45, then "
        "%s; B_1^-(r) = r for all r <= %d (the one-liner corroborated)"
        % (dpbud, "47" if quick else "47/49/51/52", rmax),
        all(bp[r] == want_bp[r] for r in range(rmax + 1))
        and all(bm[r] == r for r in range(rmax + 1)),
    )

    # 7. the split and its equality quantifier
    eq_cells = [r for r in range(1, min(24, rmax) + 1) if bp[r] == minE[r]]
    ch.check(
        "Q7 THE SPLIT: B_1^+(r) = X_+(r) within 1 <= r <= 24 ONLY at "
        "r in {18, 20, 21, 22, 23, 24}%s; anchor-coasting arithmetic "
        "2*1 + X_+(24) = 47 < 48 = X_+(25)%s"
        % ("" if not quick else " (cells <= 24 checked in-range)",
           "" if quick
           else "; split at r = 25, 26 ((47,48), (49,50)), re-join at "
                "27, 28 ((51,51), (52,52))"),
        eq_cells == [18, 20, 21, 22, 23, 24]
        and 2 * 1 + minE[24] == 47 < 48 == minE[25]
        and (quick or (
            2 * 2 + minE[24] == 49 < 50 == minE[26]
            and [(bp[r], minE[r]) for r in range(25, 29)]
            == [(47, 48), (49, 50), (51, 51), (52, 52)])),
    )

    # 8. the decomposition lemma
    loop_ok = fwd(1, 1) == (1, 2) and fwd(1, -1) == (1, 1)
    only_loop = all(
        (1 in [u for u, _ in preds(x, c, 60)]) == (x == 1)
        for c in (1, -1)
        for x in range(1, 10001, 2)
    )
    tm, _, minEm, _ = census(-1, lmax, budget)
    ident = all(
        bp[r] == min([2 * r] + [2 * (r - l) + minE[l] for l in range(1, r + 1)])
        for r in range(1, rmax + 1)
    ) and all(
        bm[r] == min([r] + [(r - l) + minEm[l] for l in range(1, r + 1)])
        for r in range(1, rmax + 1)
    )
    ch.check(
        "Q8 DECOMPOSITION LEMMA: the only backward edge into 1 is the "
        "loop, BOTH signs (loop letters (1,2) at +1, (1,1) at -1; "
        "swept x <= 1e4); the identity B_1^c(r) = min(e_loop r, "
        "min_l [e_loop (r-l) + X_c(l)]) holds EXACTLY at every "
        "r <= %d, both signs, from independent B (DP) and X (census) "
        "tables" % rmax,
        loop_ok and only_loop and ident,
    )

    # 9. the mechanism: unique tights on the stem; toll; deaths
    tights = {}
    mech_ok = True
    for l in range(21, lmax + 1):
        t = [m for m in wins[l] if m[0] == minE[l]]
        tights[l] = t
        mech_ok = mech_ok and len(t) == 1 and t[0][2][:19] == STEM19
    w25 = STEM19 + (3, 1, 1, 1, 1, 2)
    toll = replay(tights[23][0][2] + (3, 2, 1)) if not quick else None
    ray395 = [395]
    while ray395[-1] % 3 == 2:
        ray395.append((2 * ray395[-1] - 1) // 3)
    ch.check(
        "Q9 MECHANISM: tight witnesses at l = 21..%d UNIQUE, all on "
        "the 19-letter stem; l = 25 witness = stem + (3,1,1,1,1,2), "
        "deep 297 == 0 mod 3 HARD (no preds)%s; deaths at the NAMED "
        "states only: 111, 297 hard; 175 soft (letter-2 -> 233)"
        % (lmax,
           "" if quick
           else "; TOLL RE-ENTRY 167 -(3)-> 445 -(2)-> 593 -(1)-> 395 "
                "(X_+(26) = X_+(23) + 6 = 50) and the 395-ray "
                "395 -> 263 -> 175 SOFT at 175"),
        mech_ok
        and tights[25][0][2] == w25
        and tights[25][0][1] == 297
        and 297 % 3 == 0 and preds(297, 1, 60) == []
        and 111 % 3 == 0 and preds(111, 1, 60) == []
        and 175 % 3 == 1 and (2 * 175 - 1) % 3 != 0
        and min(e for _, e in preds(175, 1, 60)) == 2
        and preds(175, 1, 2)[0][0] == 233
        and (quick or (
            toll is not None and toll[-3:] == [445, 593, 395]
            and minE[26] == minE[23] + 6 == 50
            and ray395 == [395, 263, 175]
            and tights[26][0][1] == 395
            and tights[27][0][1] == 263
            and tights[28][0][1] == 175)),
    )

    # 10. prefix family carriers
    if not quick:
        pref = (4, 5, 1, 1, 3, 4, 2, 2, 4)
        carriers = {l: sum(1 for m in wins[l] if m[2][:9] == pref) for l in lens}
        ch.check(
            "Q10 prefix family (4,5,1,1,3,4,2,2,4) carries EVERY tight "
            "witness through l = 28; window carriers 13/50, 16/57, "
            "39/185, 54/258",
            all(tights[l][0][2][:9] == pref for l in lens)
            and [(carriers[l], len(wins[l])) for l in lens]
            == [(13, 50), (16, 57), (39, 185), (54, 258)],
        )

    # 11. minus side: the honest update
    want_xm = {21: 43, 22: 45, 23: 47, 24: 48, 25: 50, 26: 51, 27: 54, 28: 55}
    ch.check(
        "Q11 minus floor at (%d, %d)%s: X_-(21..%d) = %s -- >= 2l "
        "through l = 25%s; the l <= 24 statement of L314 re-verified "
        "at the bigger budget"
        % (lmax, budget, "" if quick else " (census 13,657,201)",
           lmax, "/".join(str(want_xm[l]) for l in range(21, lmax + 1)),
           " (equality at 24, 25)" if quick
           else "; FIRST MINUS BREAK at l = 26 (51 < 52), again at "
                "l = 28 (55 < 56); equality at 24, 25, 27"),
        [minEm[l] for l in range(21, lmax + 1)]
        == [want_xm[l] for l in range(21, lmax + 1)]
        and all(minEm[l] >= 2 * l for l in range(1, min(25, lmax) + 1))
        and (quick or (
            tm == 13657201
            and minEm[26] == 51 < 52 and minEm[28] == 55 < 56
            and [l for l in range(21, 29) if minEm[l] == 2 * l] == [24, 25, 27])),
    )

    # 12. controls: planted violators (25 AND 27) + bound recut
    planted25 = wins[25] + [(52, 3, ())]
    f25 = below_floor(planted25, 25)
    ctrl = sorted(m[:2] for m in f25) == sorted(
        [m[:2] for m in below_floor(wins[25], 25)] + [(52, 3)]
    )
    if not quick:
        planted27 = wins[27] + [(57, 3, ())]
        f27 = below_floor(planted27, 27)
        ctrl = ctrl and sorted(m[:2] for m in f27) == sorted(
            [m[:2] for m in below_floor(wins[27], 27)] + [(57, 3)]
        )
    recut0 = [m for m in wins[25] if m[0] <= 47]
    recut1 = [m for m in wins[25] if m[0] <= 48]
    ch.check(
        "Q12 CONTROLS: planted in-window violators at l = 25%s flagged "
        "by THE SAME predicate object on top of the real below-floor "
        "sets; bound re-cut at l = 25: B = 47 -> 0 members, "
        "B = 48 -> 1"
        % ("" if quick else " AND l = 27 (the range cell the frozen "
           "estate left owed)"),
        ctrl and len(recut0) == 0 and len(recut1) == 1,
    )

    # 13. forecast data block (ceilings only, NO CLAIM)
    if not quick:
        ray233 = [233]
        while ray233[-1] % 3 == 2:
            ray233.append((2 * ray233[-1] - 1) // 3)
        print(
            "  [data] forecast: 175 -(2)-> 233; ray from 233: %s (soft "
            "end at %d == 1 mod 3); candidate CEILINGS X_+(29..32) <= "
            "54/55/56/58 -- ceilings, NOT values; other branches may "
            "undercut" % (ray233, ray233[-1])
        )

    sys.exit(ch.finish())


if __name__ == "__main__":
    main()
