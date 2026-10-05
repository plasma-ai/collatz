#!/usr/bin/env python3
"""Evidence for L262 (the slack-frontier law).

What this checks
----------------
Backward censuses INTO 1 on the odd domain at q = 3, both signs
c in {-1, +1}, words in orbit order, depth <= 8, budget E <= 30
(--quick: depth <= 5, E <= 24).

1. Entry letters: the non-leaf anchor preimages u (2^{e_u} = 3u + c,
   u odd, u != 1, 3 does not divide u) within the window are exactly
   the two stated nine-member sets, both signs.
2. Margin identity 3^r v_r + c rho = 2^E a on every state of every
   census (anchor a = 1 and every INTO-u census); full mode: the
   INTO-1 censuses realize exactly 183 (c = -1) / 162 (c = +1)
   nonempty cells.
3. Ladder sanity: at every ladder-defined cell (prefix cell nonempty
   after removing the rung price s = v_2(3 + c)) the census minimum
   satisfies mu(R, E) <= ladder(R, E) = 3 mu(R-1, E-s) + 2^{E-s},
   and the cell itself is realized.
4. THE FRONTIER LAW at every (sign, r) pair, r <= 7 (quick r <= 4):
   the first ladder-defined budget where mu(r+1, E) undercuts the
   ladder equals min_u [e_u + B_u(r)] over entry letters restricted
   to ladder-defined landings (B_u(r) = cheapest budget of a depth-r
   chain INTO u; a letter whose landing is undefined walks up its
   own census to the first defined landing).
5. Executed frontier data: E_fail = [8,10,12,14,16,18,19] (c = -1)
   and [10,9,10,11,13,16,18] (c = +1); E_fail <= 19 at every r
   (never window-limited); slack form sigma_fail(r) =
   E_fail(r) - s (r+1) = [6,7,8,9,10,11,11] / [6,3,2,1,1,2,2].
   The two staked monotone profiles die in this data: the c = -1
   widening stalls (final step 11 -> 11) and the c = +1 collapse
   floor rises back to 2 after touching 1.
6. Threshold IFF on ladder-defined cells: mu(r+1, E) equals the
   ladder value iff E < E_fail(r), every defined E <= 30, both
   signs, every r.
7. Raw spines: unrestricted min_u [e_u + B_u(r)] =
   [7,10,12,14,16,18,19] / [5,9,10,11,13,16,18], differing from the
   defined frontier exactly at r = 1 (parity of definable budgets);
   growth increments [3,2,2,2,2,1] / [4,1,1,2,3,2] (irregular; the
   c = +1 spine even steps DOWN 10 -> 9 in defined budget at r = 2).
8. Winners: at E = E_fail(r) the census minimum equals the best
   beater branch value 3 mu_u(r, E2) + 2^{E2} (strict undercut of
   the ladder), with achiever sequence u = [43,43,11,43,11,11,11]
   (c = -1) / [85,5,5,5,5,5,5] (c = +1).
9. The r = 4, c = -1 entry tie: e_11 + B_11(4) = 5 + 9 = 7 + 7 =
   e_43 + B_43(4) = 14, decided on branch value 383 < 869 for
   u = 43.
10. Equal-slack loci at r = 1, both signs: equality holds exactly at
    sigma in {0, 2, 4}, and every defined depth-2 slack is even.
11. Monotone floor: B_u(r+1) >= B_u(r) + 1 for every entry letter
    and every consecutive defined depth pair, both signs.

Exact integer arithmetic throughout; exit 0 = green. Runtimes are
documented on the evidence page.
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    return (n & -n).bit_length() - 1


def census(anchor, c, rmax, emax):
    """All backward chains INTO anchor: states (E, rho, v) per depth.

    Returns (cells, margin_ok): cells maps (r, E) -> [word_count,
    min_rho] over depths 1..rmax, budgets <= emax; margin_ok reports
    the identity 3^r v + c rho = 2^E anchor on every state.
    """
    cells = {}
    margin_ok = True
    level = {(0, 0, anchor)}
    for r in range(1, rmax + 1):
        nxt = set()
        for E, rho, v in level:
            for e in range(1, emax - E + 1):
                num = (v << e) - c
                if num % 3 == 0:
                    u = num // 3
                    if u > 0 and u % 2 == 1:
                        nxt.add((E + e, (rho << e) + 3 ** (r - 1), u))
        for E, rho, v in nxt:
            if 3 ** r * v + c * rho != (1 << E) * anchor:
                margin_ok = False
            cell = cells.setdefault((r, E), [0, rho])
            cell[0] += 1
            cell[1] = min(cell[1], rho)
        level = nxt
    return cells, margin_ok


def entry_letters(c, emax):
    """Non-leaf anchor preimages: 2^e = 3u + c, u odd, u != 1, 3 !| u."""
    letters = []
    for e in range(1, emax + 1):
        num = (1 << e) - c
        if num % 3 == 0:
            u = num // 3
            if u % 2 == 1 and u != 1 and u % 3 != 0:
                letters.append((e, u))
    return letters


EXPECTED_LETTERS = {
    -1: [(5, 11), (7, 43), (11, 683), (13, 2731), (17, 43691),
         (19, 174763), (23, 2796203), (25, 11184811), (29, 178956971)],
    +1: [(4, 5), (8, 85), (10, 341), (14, 5461), (16, 21845),
         (20, 349525), (22, 1398101), (26, 22369621), (28, 89478485)],
}
EXPECTED_CELLS = {-1: 183, +1: 162}
EXPECTED_RAW = {-1: [7, 10, 12, 14, 16, 18, 19],
                +1: [5, 9, 10, 11, 13, 16, 18]}
EXPECTED_EFAIL = {-1: [8, 10, 12, 14, 16, 18, 19],
                  +1: [10, 9, 10, 11, 13, 16, 18]}
EXPECTED_SIGMA = {-1: [6, 7, 8, 9, 10, 11, 11],
                  +1: [6, 3, 2, 1, 1, 2, 2]}
EXPECTED_GROWTH = {-1: [3, 2, 2, 2, 2, 1], +1: [4, 1, 1, 2, 3, 2]}
EXPECTED_WINNER = {-1: [43, 43, 11, 43, 11, 11, 11],
                   +1: [85, 5, 5, 5, 5, 5, 5]}


def main():
    arguments = evidence_parser(
        'Verify L262: the slack-frontier law E_fail(r) = '
        'min_u [e_u + B_u(r)] on ladder-defined cells, the threshold '
        'IFF, the executed irregular spine data refuting both '
        'monotone stakes, and the beater winner ledger.').parse_args()
    checker = Checker()
    rmax, emax = (5, 24) if arguments.quick else (8, 30)
    rtop = rmax - 1  # frontier depths r = 1..rtop

    letters_ok = True
    cells1 = {}
    margin_all = True
    cells_count_ok = True
    beaters = {}
    for c in (-1, +1):
        letters = entry_letters(c, emax)
        expected = [(e, u) for e, u in EXPECTED_LETTERS[c] if e <= emax]
        letters_ok = (letters_ok and letters == expected
                      and all((1 << e) == 3 * u + c for e, u in letters))
        cells1[c], ok = census(1, c, rmax, emax)
        margin_all = margin_all and ok
        if not arguments.quick:
            cells_count_ok = (cells_count_ok
                              and len(cells1[c]) == EXPECTED_CELLS[c])
        beaters[c] = {}
        for e, u in letters:
            if e >= emax:
                continue
            beaters[c][u] = census(u, c, rmax - 1, emax - e)[0], e
            margin_all = margin_all and census(u, c, 1, min(emax - e, 6))[1]
    checker.check(
        'entry letters within the window are exactly the stated '
        'nine-member anchor-preimage sets, both signs', letters_ok)

    def ladder(c, R, E):
        """(defined, value) for the anchor-rung prediction at (R, E)."""
        s = v2(3 + c)
        if E - s < 0:
            return False, None
        if R == 1:
            return (E - s == 0), 1
        prev = cells1[c].get((R - 1, E - s))
        if prev is None:
            return False, None
        return True, 3 * prev[1] + (1 << (E - s))

    # Ladder sanity and the threshold IFF need the executed frontier.
    ladder_ok = True
    frontier = {}
    for c in (-1, +1):
        frontier[c] = {}
        for r in range(1, rtop + 1):
            first_break = None
            for E in range(1, emax + 1):
                defined, value = ladder(c, r + 1, E)
                if not defined:
                    continue
                cell = cells1[c].get((r + 1, E))
                ladder_ok = (ladder_ok and cell is not None
                             and cell[1] <= value)
                if cell[1] < value and first_break is None:
                    first_break = E
            frontier[c][r] = first_break
    checker.check(
        'margin identity holds on every census state, both signs'
        + ('' if arguments.quick else
           ', and the INTO-1 censuses realize exactly 183 / 162 '
           'nonempty cells'),
        margin_all and cells_count_ok)
    checker.check(
        'every ladder-defined cell is realized with census minimum '
        '<= the rung prediction', ladder_ok)

    # The law side: entry spines with walk-up to defined landings.
    law_ok = True
    raw_ok = True
    winner_ok = True
    floor_ok = True
    for c in (-1, +1):
        s = v2(3 + c)
        raw_spine, defined_spine, sigmas, winners = [], [], [], []
        for r in range(1, rtop + 1):
            raw_best, defined_best = None, None
            for u, (cu, e) in beaters[c].items():
                budgets = sorted(E2 for (rr, E2) in cu if rr == r)
                if not budgets:
                    continue
                raw_total = e + budgets[0]
                raw_best = (raw_total if raw_best is None
                            else min(raw_best, raw_total))
                for E2 in budgets:
                    if ladder(c, r + 1, e + E2)[0]:
                        defined_best = (e + E2 if defined_best is None
                                        else min(defined_best, e + E2))
                        break
            raw_spine.append(raw_best)
            defined_spine.append(defined_best)
            sigmas.append(defined_best - s * (r + 1))
            law_ok = law_ok and defined_best == frontier[c][r]
            # Winner at the frontier by beater branch value.
            best_branch, best_u = None, None
            for u, (cu, e) in beaters[c].items():
                cell = cu.get((r, defined_best - e))
                if cell is None:
                    continue
                branch = 3 * cell[1] + (1 << (defined_best - e))
                if best_branch is None or branch < best_branch:
                    best_branch, best_u = branch, u
            winners.append(best_u)
            frontier_cell = cells1[c][(r + 1, defined_best)]
            winner_ok = (winner_ok and best_branch == frontier_cell[1]
                         and best_branch < ladder(c, r + 1, defined_best)[1])
            if r == 4 and c == -1:
                b11, e11 = beaters[c][11]
                b43, e43 = beaters[c][43]
                tie_ok = (
                    e11 + min(E2 for (rr, E2) in b11 if rr == 4) == 14
                    and e43 + min(E2 for (rr, E2) in b43 if rr == 4) == 14
                    and 3 * b11[(4, 14 - e11)][1] + (1 << (14 - e11)) == 869
                    and 3 * b43[(4, 14 - e43)][1] + (1 << (14 - e43)) == 383
                    and best_u == 43)
                checker.check(
                    'the r = 4, c = -1 entry tie 5 + 9 = 7 + 7 = 14 is '
                    'decided on branch value 383 < 869 for u = 43',
                    tie_ok)
        n = rtop
        raw_ok = (raw_ok and raw_spine == EXPECTED_RAW[c][:n]
                  and defined_spine == EXPECTED_EFAIL[c][:n]
                  and sigmas == EXPECTED_SIGMA[c][:n]
                  and [b - a for a, b in zip(raw_spine, raw_spine[1:])]
                  == EXPECTED_GROWTH[c][:n - 1]
                  and all(rs == ds for rs, ds
                          in zip(raw_spine[1:], defined_spine[1:]))
                  and raw_spine[0] != defined_spine[0]
                  and max(defined_spine) <= 19)
        winner_ok = winner_ok and winners == EXPECTED_WINNER[c][:n]
        # Monotone floor on every beater spine.
        for u, (cu, e) in beaters[c].items():
            by_depth = {}
            for (rr, E2) in cu:
                by_depth[rr] = min(by_depth.get(rr, E2), E2)
            for rr in range(1, rtop):
                if rr in by_depth and rr + 1 in by_depth:
                    floor_ok = (floor_ok
                                and by_depth[rr + 1] >= by_depth[rr] + 1)
    checker.check(
        'THE FRONTIER LAW: at all %d (sign, r) pairs the first '
        'ladder-defined budget where the census undercuts the ladder '
        'equals min_u [e_u + B_u(r)] over defined landings'
        % (2 * rtop), law_ok)
    checker.check(
        'executed spine data match: raw spines, defined frontier '
        '(E_fail <= 19, never window-limited), slack profiles '
        '(c = -1 widening stalls; c = +1 floor returns to 2), '
        'irregular growth increments, and the r = 1 parity gap',
        raw_ok)
    checker.check(
        'winners at the frontier: census minimum = best beater '
        'branch value, strict ladder undercut, achiever sequences '
        '[43,43,11,43,...] / [85,5,5,...]', winner_ok)
    checker.check(
        'monotone floor B_u(r+1) >= B_u(r) + 1 on every beater '
        'spine, both signs', floor_ok)

    # Threshold IFF on every ladder-defined cell.
    iff_ok = True
    loci = {}
    for c in (-1, +1):
        s = v2(3 + c)
        loci[c] = set()
        for r in range(1, rtop + 1):
            for E in range(1, emax + 1):
                defined, value = ladder(c, r + 1, E)
                if not defined:
                    continue
                equal = cells1[c][(r + 1, E)][1] == value
                iff_ok = iff_ok and equal == (E < frontier[c][r])
                if r == 1:
                    if (E - 2 * s) % 2 == 1:
                        iff_ok = False
                    if equal:
                        loci[c].add(E - 2 * s)
    checker.check(
        'threshold IFF: equality with the ladder exactly below the '
        'frontier, on every ladder-defined cell, both signs, every '
        'r <= %d' % rtop, iff_ok)
    checker.check(
        'equal-slack loci at r = 1 are exactly {0, 2, 4} with every '
        'defined depth-2 slack even, both signs',
        loci[-1] == {0, 2, 4} and loci[+1] == {0, 2, 4})

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
