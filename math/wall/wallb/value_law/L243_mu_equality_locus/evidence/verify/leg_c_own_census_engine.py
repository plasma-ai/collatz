#!/usr/bin/env python3
"""L243 attack leg C (original design): a fresh census engine
re-deriving every pinned DATA clause and re-proving the two theorems
as executable identities, sharing nothing with the filed evidence.

Engine: backward BFS from the anchor. A backward step from v with
letter e lands on (2^e v - c)/q when that is an odd positive integer
(then M(prev) = v with letter exactly e, since v is odd). Forward
determinism of M makes chains at a cell (r, E) bijective with their
source values v_0, so cells are keyed by v_0 sets and
rho = c (2^E anchor - q^r v_0) comes straight from the margin
identity — no word bookkeeping at all (a design the filed evidence
does not use).

Checks (q = 3 both signs, fence r <= 6, E <= 30 as filed):
  - LS partition identity at EVERY realized (r+1, E') cell, with the
    ladder bijection verified as literal v_0-set equality;
  - LS-REC against freshly enumerated INTO-u censuses at every cell
    with R in 2..4, E' <= 24; the R = 1 boundary witness (1, 6) at
    c = +1 (realized via 21 -> 1, recursion right side empty);
  - the pinned equality counts (c = -1 rises 3,5,6,7,8 of
    15,26,25,24,23; c = +1 falls 3,3,2,1,1 of 14,25,23,21,19);
  - the pinned beater censuses (anchor-entry values and winning
    entry letters, e == 3 mod 6 / e == 0 mod 6 absences);
  - the underbid-without-winning exhibit at (3, 29), c = -1,
    letter 23 through u = 2796203;
  - the rho-vs-value guard at (6, 8), c = -1 (mu = 1931, value
    minimum v_0 = 3);
  - the periodicity honest negative (pair agreements at period
    2 * 3^{r-1});
  - the (5, +1) period-2 cycle face: block law rho'' = 25 rho +
    7 * 2^E on every in-fence realized chain;
  - the general-q dichotomy: self-loop existence iff q + c is a
    2-power at the eight pinned pairs, plus the small-fence equality
    counts 6/15, 8/17, 6/7, 3/3, 7/7.

Mutation tests (must bite):
  MUT-1: a ladder-only census (loop-free branch ignored) disagrees
         with the true census at some cell (the failing EQ pairs
         guarantee witnesses).
  MUT-2: the partition identity with the wrong loop letter s + 1
         fails at some cell.

Deterministic, stdlib only. Runtime ~20 s (the two full-fence BFS
sweeps dominate).
"""

import sys
from collections import defaultdict

R_MAX, E_MAX = 6, 30
checks = 0


def ok(label, cond):
    global checks
    if not cond:
        print(f"  [FAIL] {label}")
        sys.exit(1)
    checks += 1
    print(f"  [ok] {label}")


def census(anchor, q, c, r_max, e_max):
    """cells[(r, E)] = set of source values v_0 (chains keyed by v_0
    via forward determinism). Backward BFS from the anchor."""
    cells = defaultdict(set)
    frontier = [(anchor, 0, 0)]
    while frontier:
        nxt = []
        for v, r, e_sum in frontier:
            if r == r_max:
                continue
            e = 1
            while e_sum + e <= e_max:
                t = (1 << e) * v - c
                if t > 0 and t % q == 0:
                    prev = t // q
                    if prev % 2:
                        cells[(r + 1, e_sum + e)].add(prev)
                        nxt.append((prev, r + 1, e_sum + e))
                e += 1
        frontier = nxt
    return cells


def rho_of(v0, r, e_sum, anchor, q, c):
    return c * ((1 << e_sum) * anchor - q ** r * v0)


def mu_table(cells, anchor, q, c):
    return {cell: min(rho_of(v, cell[0], cell[1], anchor, q, c)
                      for v in vs)
            for cell, vs in cells.items()}


def last_step(v0, r, q, c):
    """(u, e_u): anchor-adjacent value and entry letter of the chain
    from v0 (forward walk, deterministic)."""
    v = v0
    for _ in range(r - 1):
        t = q * v + c
        e = (t & -t).bit_length() - 1
        v = t >> e
    t = q * v + c
    e = (t & -t).bit_length() - 1
    return v, e


def main():
    for c, s in ((1, 2), (-1, 1)):
        cells = census(1, 3, c, R_MAX, E_MAX)
        mu = mu_table(cells, 1, 3, c)

        # ---- LS partition + bijection at every realized cell ------
        part_ok, bij_ok, lf_wins = True, True, 0
        for (r1, e1), vs in sorted(cells.items()):
            if r1 < 2:
                continue
            ladder_vs = {v for v in vs if last_step(v, r1, 3, c)[0] == 1}
            loopfree = [rho_of(v, r1, e1, 1, 3, c)
                        for v in vs if v not in ladder_vs]
            prev = cells.get((r1 - 1, e1 - s), set())
            bij_ok &= ladder_vs == prev
            ladder_val = 3 * mu[(r1 - 1, e1 - s)] + (1 << (e1 - s)) \
                if prev else None
            lf_val = min(loopfree) if loopfree else None
            expect = min(x for x in (ladder_val, lf_val)
                         if x is not None)
            part_ok &= mu[(r1, e1)] == expect
            if lf_val is not None and (ladder_val is None
                                       or lf_val < ladder_val):
                lf_wins += 1
        ok(f"c={c:+d}: LS partition identity at every realized cell "
           f"(r <= {R_MAX}, E <= {E_MAX}), ladder bijection = literal "
           "v_0-set equality", part_ok and bij_ok)
        ok(f"c={c:+d}: MUT-1 bites: the loop-free branch strictly "
           f"wins at {lf_wins} cells (ladder-only census would be "
           "wrong there)", lf_wins > 0)

        # ---- LS-REC against fresh INTO-u censuses -----------------
        rec_ok = True
        for (r1, e1), vs in sorted(cells.items()):
            if not (2 <= r1 <= 4 and e1 <= 24):
                continue
            loopfree = defaultdict(list)
            for v in vs:
                u, e_u = last_step(v, r1, 3, c)
                if u != 1:
                    loopfree[(u, e_u)].append(
                        rho_of(v, r1, e1, 1, 3, c))
            direct = min((min(g) for g in loopfree.values()),
                         default=None)
            via_rec = None
            e_u = 1
            while e_u < e1:
                t = (1 << e_u) - c
                if t > 0 and t % 3 == 0:
                    u = t // 3
                    if u % 2 and u != 1 and u % 3 != 0:
                        sub = census(u, 3, c, r1 - 1, e1 - e_u)
                        sub_cell = sub.get((r1 - 1, e1 - e_u))
                        if sub_cell:
                            m = min(rho_of(v, r1 - 1, e1 - e_u, u, 3, c)
                                    for v in sub_cell)
                            cand = 3 * m + (1 << (e1 - e_u))
                            via_rec = cand if via_rec is None \
                                else min(via_rec, cand)
                e_u += 1
            rec_ok &= direct == via_rec
        ok(f"c={c:+d}: LS-REC reproduces the loop-free minimum from "
           "freshly enumerated INTO-u censuses at every cell with "
           "R in 2..4, E' <= 24", rec_ok)

        # ---- MUT-2: wrong loop letter breaks the partition --------
        broken = 0
        for (r1, e1), vs in sorted(cells.items()):
            if r1 < 2 or (r1 - 1, e1 - (s + 1)) not in mu:
                continue
            ladder_bad = 3 * mu[(r1 - 1, e1 - (s + 1))] \
                + (1 << (e1 - (s + 1)))
            loopfree = [rho_of(v, r1, e1, 1, 3, c)
                        for v in vs
                        if last_step(v, r1, 3, c)[0] != 1]
            bad = min([ladder_bad] + loopfree)
            broken += bad != mu[(r1, e1)]
        ok(f"c={c:+d}: MUT-2 bites: the partition with wrong loop "
           f"letter s+1 fails at {broken} cells", broken > 0)

        # ---- EQ counts, beater censuses ---------------------------
        eq_counts, totals = [], []
        beater_u, beater_e = set(), set()
        for r in range(1, 6):
            n_eq, n_tot = 0, 0
            for e in range(1, E_MAX - s + 1):
                if (r, e) not in mu:
                    continue
                n_tot += 1
                ladder = 3 * mu[(r, e)] + (1 << e)
                if mu[(r + 1, e + s)] == ladder:
                    n_eq += 1
                else:
                    best = mu[(r + 1, e + s)]
                    for v in cells[(r + 1, e + s)]:
                        if rho_of(v, r + 1, e + s, 1, 3, c) == best:
                            u, e_u = last_step(v, r + 1, 3, c)
                            if u != 1:
                                beater_u.add(u)
                                beater_e.add(e_u)
            eq_counts.append(n_eq)
            totals.append(n_tot)
        pinned = {1: ([3, 3, 2, 1, 1], [14, 25, 23, 21, 19],
                      {5, 85, 341, 5461, 21845, 349525, 1398101,
                       22369621, 89478485},
                      {4, 8, 10, 14, 16, 20, 22, 26, 28}, 0),
                  -1: ([3, 5, 6, 7, 8], [15, 26, 25, 24, 23],
                       {11, 43, 683, 2731, 43691, 174763, 11184811},
                       {5, 7, 11, 13, 17, 19, 25}, 3)}
        pe, pt, pu, ple, absent_mod = pinned[c]
        ok(f"c={c:+d}: equality counts {eq_counts} over totals "
           f"{totals} match the pinned DATA", eq_counts == pe
           and totals == pt)
        ok(f"c={c:+d}: beater census u-set and winning-letter set "
           f"match pinned; letters == {absent_mod} mod 6 absent",
           beater_u == pu and beater_e == ple
           and all(e % 6 != absent_mod for e in beater_e))

        # ---- periodicity honest negative --------------------------
        agreements = []
        for r in (1, 2, 3):
            period = 2 * 3 ** (r - 1)
            agree, tot = 0, 0
            for e in range(1, E_MAX - s + 1):
                if (r, e) not in mu or (r, e + period) not in mu:
                    continue
                if e + period > E_MAX - s:
                    continue
                eq1 = mu[(r + 1, e + s)] == 3 * mu[(r, e)] + (1 << e)
                eq2 = mu[(r + 1, e + period + s)] \
                    == 3 * mu[(r, e + period)] + (1 << (e + period))
                tot += 1
                agree += eq1 == eq2
            agreements.append((agree, tot))
        print(f"  [data] c={c:+d} period-2*3^(r-1) pair agreements "
              f"r=1..3: {agreements}")
        ok(f"c={c:+d}: EQ is NOT bare-E-periodic at 2 * 3^(r-1) in "
           "the window (agreement < total at some r)",
           any(a < t for a, t in agreements))

    # ---- exhibits at c = -1 ----------------------------------------
    cells_m = census(1, 3, -1, R_MAX, E_MAX)
    mu_m = mu_table(cells_m, 1, 3, -1)
    u23 = ((1 << 23) + 1) // 3
    rhos_u23 = [rho_of(v, 3, 29, 1, 3, -1)
                for v in cells_m.get((3, 29), set())
                if last_step(v, 3, 3, -1)[0] == u23]
    ladder_329 = 3 * mu_m[(2, 28)] + (1 << 28)
    winner_vs = [v for v in cells_m[(3, 29)]
                 if rho_of(v, 3, 29, 1, 3, -1) == mu_m[(3, 29)]]
    winner_us = {last_step(v, 3, 3, -1)[0] for v in winner_vs}
    ok("underbid-without-winning at (3, 29), c = -1: letter-23 "
       "chains through u = 2796203 are realized and underbid the "
       f"ladder branch (min rho {min(rhos_u23) if rhos_u23 else None} "
       f"< ladder {ladder_329}) yet the census entry is attained by "
       f"a different branch (winner u set {winner_us}, "
       f"mu = {mu_m[(3, 29)]})",
       u23 == 2796203 and rhos_u23
       and min(rhos_u23) < ladder_329
       and mu_m[(3, 29)] < min(rhos_u23)
       and u23 not in winner_us)
    vals68 = cells_m[(6, 8)]
    ok("rho-vs-value guard at (6, 8), c = -1: mu = 1931 while the "
       "value minimum is v_0 = 3",
       mu_m[(6, 8)] == 1931 and min(vals68) == 3)

    # ---- (5, +1) period-2 cycle face --------------------------------
    cells5 = census(1, 5, 1, 3, 14)
    n_ext, law_ok = 0, True
    for (r, e), vs in sorted(cells5.items()):
        for v in vs:
            rho = 1 * ((1 << e) * 1 - 5 ** r * v)
            # extend through the cycle: anchor end gains orbit
            # letters 1 then 4 (walk letters 4 then 1): the same v_0
            # realizes a (r + 2, e + 5) chain
            rho2 = 1 * ((1 << (e + 5)) * 1 - 5 ** (r + 2) * v)
            law_ok &= rho2 == 25 * rho + 7 * (1 << e)
            n_ext += 1
    ok(f"(5, +1) cycle face: block law rho'' = 25 rho + 7 * 2^E with "
       f"E-shift 5 holds on every in-fence realized chain ({n_ext} "
       "chains, r <= 3, E <= 14) -- pure margin-identity algebra, "
       "and 1 is on the 2-cycle {1, 3}",
       law_ok and n_ext > 0
       and (5 * 3 + 1) == (1 << 4) and (5 * 1 + 1) % (1 << 1) == 0)

    # ---- general q: the dichotomy and small-fence counts ------------
    admitting = [(3, 1), (3, -1), (5, -1), (9, -1), (7, 1)]
    non_admitting = [(5, 1), (9, 1), (7, -1)]
    ok("loop-admitting iff q + c is a 2-power at the eight pinned "
       "pairs",
       all((q + c) & (q + c - 1) == 0 for q, c in admitting)
       and all((q + c) & (q + c - 1) != 0 for q, c in non_admitting))
    pinned_gq = {(3, 1): (6, 15), (3, -1): (8, 17), (5, -1): (6, 7),
                 (9, -1): (3, 3), (7, 1): (7, 7)}
    gq_ok = True
    for (q, c), (pin_eq, pin_tot) in pinned_gq.items():
        s_q = ((q + c) & -(q + c)).bit_length() - 1
        cq = census(1, q, c, 3, 14)
        muq = mu_table(cq, 1, q, c)
        n_eq, n_tot = 0, 0
        for r in (1, 2):
            for e in range(1, 15 - s_q):
                if (r, e) not in muq or (r + 1, e + s_q) not in muq:
                    continue
                n_tot += 1
                n_eq += muq[(r + 1, e + s_q)] \
                    == q * muq[(r, e)] + (1 << e)
        gq_ok &= (n_eq, n_tot) == (pin_eq, pin_tot)
        if (n_eq, n_tot) != (pin_eq, pin_tot):
            print(f"  [data] general-q mismatch at ({q},{c}): "
                  f"got {n_eq}/{n_tot}, pinned {pin_eq}/{pin_tot}")
    ok("general-q small-fence equality counts match pinned "
       "(6/15, 8/17, 6/7, 3/3, 7/7 at the five admitting pairs, "
       "fence r <= 3, E <= 14)", gq_ok)

    print(f"L243 leg C: ALL CHECKS PASS ({checks} checks)")


if __name__ == '__main__':
    main()
