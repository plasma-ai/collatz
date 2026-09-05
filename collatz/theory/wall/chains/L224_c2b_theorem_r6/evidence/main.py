#!/usr/bin/env python3
"""Evidence for L224 (C2'b theorem at r <= 6: the procedure at r = 6).

Domain: q = 3, INTO-1 odd chains, full extraction, ORBIT words
(e_0 applies to v_0), margin identity 2^E - 3^r v_0 = c rho,
delta_3(r) = 3^(r-1), bar_3(r) = 3^r - 2^r. Everything below is
exact integer arithmetic; nothing is pinned that the run does not
recompute.

What this checks
----------------
1. CALIBRATION: the engine rebuilds the r = 3..5 V-tables from
   scratch (prefix cap 24) and reproduces the committed L245
   numbers -- 18/18, 54/54, 162/162 residues witnessed with
   V_max = 329/2011/8807 -- before any r = 6 statement is made.
2. LEMMA R INVARIANCE AT r = 6: realization of (P, e_last) at sign
   c is invariant under e_last -> e_last + 486 on a full grid
   (all 5-letter prefixes with sum <= 8, e_last in 1..486, both
   signs); rho never reads the last letter.
3. V-TABLE EXACT AT r = 6: the table V(6, m) built from scratch at
   prefix cap 20 witnesses every residue (486/486) with V_max(6) =
   35957 < 2^20 (the exactness gate: no prefix beyond the cap can
   improve an entry).
4. CENSUS CROSS-CHECK (r = 6, E <= 30): every realized (6, E, -1)
   class has mu_- >= V(6, E mod 486); equality with realization
   whenever 2^E > V; and every E with 2^E > V is realized.
5. COMPLETE VERY-HIGH CENSUS AT r = 6: the very-high (mu_- >
   2^(E+1)) classes are exactly bar (6,6) (mu_- = 665 = bar_3(6))
   and non-bar (6,8)/(6,10)/(6,11)/(6,12)/(6,13) with mu =
   1931/6995/8887/17045/20239; the gate 2^E <= V(6, m) holds at
   each, and 2^E <= 35957 forces E <= 15, so the list is complete
   for all E (census strip 30 >= 15).
6. CLOSURE OF THE FIVE: the candidate windows [2^(E+1) + 633, mu_-)
   on the odd lattice == -2^E (mod 3^6), spacing 1458, contain
   nothing at (6,8) (alignment: 473 + 1458 k skips [1145, 1931))
   and exactly {4079, 5537} / {5971, 7429} / {9755, 11213, 12671,
   14129, 15587} / {17323, 18781} at (6,10)/(6,11)/(6,12)/(6,13);
   all 11 candidates fail the complete greedy 2-adic peel (not
   word values for any E, any sign) -- the cascade branch is never
   reached. Positive control: the peel run on each census
   witness's rho SUCCEEDS and recovers its prefix partial sums.
7. WITNESS REPLAY: the bar chain (6,6) (all-ones word, v_0 = 1)
   and the five non-bar mu-witnesses carry the stated minimal
   words, forward-replay to 1, and satisfy the margin identity,
   the level-0 congruence rho == -2^E (mod 3^6), and oddness.
8. TAIL-FAMILY IDENTITY (remark support): rho_T of word_T(r, E) =
   (E - r + 1, 1, ..., 1) satisfies rho_T - floor = 2^(E-r+1) K_r
   + C_r with K_r = 3^(r-1) - 3 2^(r-1), C_r = 3 2^(r-1) -
   2 3^(r-1), at r = 3..6, E = r..25; realization at c = -1 holds
   iff E == r (mod 2). K_3 = -3 < 0; K_4/K_5/K_6 = 3/33/147 > 0.
9. TRAILING-ONE LADDER (door-data support, observed not claimed):
   on the executed censuses every inherited very-high non-bar
   minimum satisfies mu_-(r+1, E+1) = 3 mu_-(r, E) + 2^E exactly
   (six pairs, r = 4 -> 5 -> 6), and the very-high non-bar counts
   per r are 2/4/5.
10. ONE-LINE C2'b ON SWEEPABLE INSTANCES: mu_{-c}(r, E + 3^(r-1))
    = mu_c(r, E) on every realized (r, E, c) class with r <= 3 and
    both partners inside the sweep cap (the r <= 5 and r = 6 faces
    rest on L245 and on checks 1-6).

FENCES, LOUD: the census strip E <= 30 serves consistency plus the
E <= 15 very-high bound (the theorems carry no E-cap); the Theorem
W floor at r = 6 is proof-only -- partner classes sit at E + 243,
beyond every census cap, zero sweep instances (same fence status as
r = 5 in L245's leg); nothing at r >= 7 is checked anywhere in this
artifact.

--quick shrinks the Lemma R grid (prefix sum <= 6) and the census
cap (E <= 24) -- every load-bearing numeral (calibration, the r = 6
table at its full prefix cap 20, census, closures, witnesses,
ladder) is still recomputed in full. Runtime: ~0.5 s quick, ~0.6 s
full. Exit 0 iff all checks pass.
"""

import sys

from tools import Checker, evidence_parser

PCAP5 = 24   # calibration prefix cap (r = 3..5, as in L245's leg)
PCAP6 = 20   # the r = 6 prefix cap; exactness gated on V_max < 2^20
CAL_VMAX = {3: 329, 4: 2011, 5: 8807}
VMAX6 = 35957
EXPECTED_MU6 = {(6, 8): 1931, (6, 10): 6995, (6, 11): 8887,
                (6, 12): 17045, (6, 13): 20239}
EXPECTED_WORDS6 = {(6, 8): (3, 1, 1, 1, 1, 1), (6, 10): (5, 1, 1, 1, 1, 1),
                   (6, 11): (2, 5, 1, 1, 1, 1), (6, 12): (1, 7, 1, 1, 1, 1),
                   (6, 13): (2, 1, 7, 1, 1, 1)}
EXPECTED_V0 = {(6, 8): 3, (6, 10): 11, (6, 11): 15, (6, 12): 29,
               (6, 13): 39}
EXPECTED_WINDOWS6 = {(6, 8): [], (6, 10): [4079, 5537],
                     (6, 11): [5971, 7429],
                     (6, 12): [9755, 11213, 12671, 14129, 15587],
                     (6, 13): [17323, 18781]}
LADDER_PAIRS = [((4, 6), (5, 7)), ((4, 8), (5, 9)),
                ((5, 7), (6, 8)), ((5, 9), (6, 10)),
                ((5, 10), (6, 11)), ((5, 11), (6, 12))]


def bar3(r):
    return 3 ** r - 2 ** r


def rho_of_word(word):
    """rho = sum_i 3^(r-1-i) 2^(E_{i-1}) (reads only the prefix sums)."""
    rho, acc, r = 0, 0, len(word)
    for i, e in enumerate(word):
        rho += 3 ** (r - 1 - i) * (1 << acc)
        acc += e
    return rho


def backward_v0(word, c):
    """Backward walk from v_r = 1; the chain's v_0, or None if some
    step is non-integral or leaves the odd positive domain."""
    v = 1
    for e in reversed(word):
        num = (1 << e) * v - c
        if num % 3 != 0:
            return None
        v = num // 3
        if v < 1 or v % 2 == 0:
            return None
    return v


def forward_replays_to_1(v0, word, c):
    v = v0
    for e in word:
        x = 3 * v + c
        if x % (1 << e) != 0:
            return False
        v = x // (1 << e)
    return v == 1


def realized_classes(c, rmax, ecap):
    """All realized (r, E, c) classes with r <= rmax, E <= ecap, as
    {(r, E): sorted list of (rho, v0, word)} -- built by extending
    chains backward from 1."""
    classes = {}

    def extend(v, word, used, depth):
        if depth == rmax:
            return
        for e in range(1, ecap - used + 1):
            num = (1 << e) * v - c
            if num % 3 == 0:
                w = num // 3
                if w >= 1 and w % 2 == 1:
                    nw = (e,) + word
                    r, E = depth + 1, used + e
                    rho = c * ((1 << E) - 3 ** r * w)
                    classes.setdefault((r, E), []).append((rho, w, nw))
                    extend(w, nw, E, depth + 1)

    extend(1, (), 0, 0)
    for k in classes:
        classes[k].sort()
    return classes


def prefixes(r, cap):
    """All (r-1)-letter prefixes with letters >= 1 and sum <= cap."""
    out = []

    def rec(word, s):
        if len(word) == r - 1:
            out.append((word, s))
            return
        for e in range(1, cap - s + 1):
            rec(word + (e,), s + e)

    rec((), 0)
    return out


def build_vtable(r, pcap):
    """V(r, m) for m in Z/(2 3^(r-1)): min rho over prefixes (cap
    pcap) completing at m, with the witnessing (prefix, e_last). Once
    every residue is witnessed, prefixes whose rho cannot improve any
    entry are skipped outright (pure speedup; the survivors are
    checked the same way)."""
    period = 2 * 3 ** (r - 1)
    table = {}
    worst = None
    for prefix, s in prefixes(r, pcap):
        rho = rho_of_word(prefix + (1,))  # rho never reads e_last
        if worst is not None and rho >= worst:
            continue
        for m in range(period):
            if m in table and table[m][0] <= rho:
                continue
            e_last = (m - s) % period or period
            if backward_v0(prefix + (e_last,), -1) is not None:
                table[m] = (rho, prefix, e_last)
                if len(table) == period:
                    worst = max(entry[0] for entry in table.values())
    return table


def greedy_peel(rho, r):
    """Complete greedy 2-adic peel of rho - 3^(r-1): the forced
    prefix partial sums (E_0, ..., E_{r-2}), or None if rho is not a
    word value for any E, any sign. Each E_i is the unique minimal
    2-adic valuation term (odd coefficients, strictly increasing
    exponents), so every step is forced."""
    rem = rho - 3 ** (r - 1)
    if rem <= 0:
        return None
    sums, prev = [], 0
    for i in range(1, r):
        if rem <= 0:
            return None
        exp = (rem & -rem).bit_length() - 1
        if exp < 1 or (i > 1 and exp <= prev):
            return None
        rem -= (1 << exp) * 3 ** (r - 1 - i)
        if rem < 0:
            return None
        sums.append(exp)
        prev = exp
    return tuple(sums) if rem == 0 else None


def main():
    arguments = evidence_parser(
        'Verify L224: the Direction-B procedure at r = 6 -- engine '
        'calibration against the L245 objects, the exact V-table over '
        'Z/486, the complete very-high census, the five closures, '
        'witness replays, and the small-r one-line C2\'b cross-check.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    grid_cap = 6 if quick else 8
    census_cap = 24 if quick else 30

    # ---- 1. calibration: the r = 3..5 tables reproduce L245 ----------
    cal_ok = True
    for r in (3, 4, 5):
        period = 2 * 3 ** (r - 1)
        table = build_vtable(r, PCAP5)
        vmax = max(entry[0] for entry in table.values())
        print(f'  calibration r={r}: {len(table)}/{period} residues '
              f'witnessed, V_max = {vmax}')
        if len(table) != period or vmax != CAL_VMAX[r]:
            cal_ok = False
    checker.check(
        'calibration: the engine reproduces the committed r = 3..5 '
        'V-tables (18/54/162 witnessed, V_max = 329/2011/8807)', cal_ok)

    # ---- 2. Lemma R invariance grid at r = 6 -------------------------
    period6 = 486
    tested = violations = 0
    for prefix, _ in prefixes(6, grid_cap):
        for c in (+1, -1):
            for e in range(1, period6 + 1):
                a = backward_v0(prefix + (e,), c) is not None
                b = backward_v0(prefix + (e + period6,), c) is not None
                tested += 1
                if a != b:
                    violations += 1
    checker.check(
        f'Lemma R invariance at r = 6: {tested} (P, e, c) grid points, '
        f'0 period-486 violations', violations == 0)

    # ---- 3. exact V-table at r = 6 -----------------------------------
    vtable6 = build_vtable(6, PCAP6)
    vmax6 = max(entry[0] for entry in vtable6.values())
    print(f'  V-table r=6: {len(vtable6)}/486 residues witnessed, '
          f'V_max = {vmax6}')
    checker.check(
        'V-table exact at r = 6: 486/486 residues witnessed, V_max(6) '
        '= 35957 < 2^20 = 1048576 (the exactness gate)',
        len(vtable6) == 486 and vmax6 == VMAX6 and vmax6 < (1 << PCAP6))

    # ---- 4. census cross-check at r = 6 ------------------------------
    census = realized_classes(-1, 6, census_cap)
    bad = n_classes = n_equal = 0
    for (r, E), chains in sorted(census.items()):
        if r != 6:
            continue
        mu = chains[0][0]
        value = vtable6[E % 486][0]
        n_classes += 1
        if mu < value:
            bad += 1
        if (1 << E) > value:
            n_equal += 1
            if mu != value:
                bad += 1
    for E in range(6, census_cap + 1):
        if (1 << E) > vtable6[E % 486][0] and (6, E) not in census:
            bad += 1  # realization promised above the threshold
    checker.check(
        f'census cross-check r = 6, E <= {census_cap}: mu >= V on '
        f'{n_classes} realized classes, mu = V on all {n_equal} classes '
        f'with 2^E > V, realization complete above the threshold',
        bad == 0)

    # ---- 5. complete very-high census at r = 6 -----------------------
    vh6 = [(E, chains[0][0]) for (r, E), chains in sorted(census.items())
           if r == 6 and chains[0][0] > (1 << (E + 1))]
    vh_bar = [(E, mu) for E, mu in vh6 if mu == bar3(6)]
    vh_nonbar = {(6, E): mu for E, mu in vh6 if mu != bar3(6)}
    gate_ok = all((1 << E) <= vtable6[E % 486][0] for E, _ in vh6)
    checker.check(
        'complete very-high census at r = 6: bar (6,6) mu = 665, '
        'non-bar (6,8)/(6,10)/(6,11)/(6,12)/(6,13) with mu = '
        '1931/6995/8887/17045/20239; gate 2^E <= V(6, m) at each; '
        '2^E <= 35957 forces E <= 15 <= strip cap',
        vh_bar == [(6, 665)] and vh_nonbar == EXPECTED_MU6 and gate_ok
        and VMAX6 < (1 << 16) and 15 <= census_cap)

    # ---- 6. closure of the five --------------------------------------
    closures_ok = True
    for (r, E), mu_expected in sorted(EXPECTED_MU6.items()):
        mu = census[(r, E)][0][0]
        floor = (1 << (E + 1)) + 3 ** r - 3 * 2 ** (r - 1)
        modulus = 3 ** r
        anchor = (-(1 << E)) % modulus
        if anchor % 2 == 0:
            anchor += modulus  # the odd representative
        step = 2 * modulus
        if anchor < floor:
            anchor += ((floor - 1 - anchor) // step + 1) * step
        window = list(range(anchor, mu, step))
        print(f'  ({r},{E}): mu = {mu}, floor = {floor}, candidates '
              f'on the odd lattice == -2^{E} (mod 3^{r}) in '
              f'[floor, mu): {window if window else "NONE"}')
        if mu != mu_expected or window != EXPECTED_WINDOWS6[(r, E)]:
            closures_ok = False
        for rho_candidate in window:
            if greedy_peel(rho_candidate, r) is not None:
                closures_ok = False  # a word value would need cascade
                print(f'    candidate {rho_candidate} peels: closure '
                      f'NOT established here')
            else:
                print(f'    candidate {rho_candidate}: peel fails -- '
                      f'not a word value for any E, any sign')
    checker.check(
        'closure of the five: the (6,8) window is empty by alignment; '
        'the 11 candidates at (6,10)/(6,11)/(6,12)/(6,13) all fail the '
        'complete peel (cascade branch never reached)', closures_ok)

    control_ok = True
    for (r, E), chains in sorted(census.items()):
        rho, _, word = chains[0]
        peeled = greedy_peel(rho, r)
        expected = tuple(sum(word[:i + 1]) for i in range(r - 1))
        if r >= 2 and peeled != expected:
            control_ok = False
    checker.check(
        'peel positive control: every census witness rho peels back '
        'to its own prefix partial sums', control_ok)

    # ---- 7. witness replay --------------------------------------------
    replay_ok = True
    witnesses = dict(EXPECTED_WORDS6)
    witnesses[(6, 6)] = (1, 1, 1, 1, 1, 1)  # the bar chain, v_0 = 1
    expected_v0 = dict(EXPECTED_V0)
    expected_v0[(6, 6)] = 1
    for (r, E), word_expected in sorted(witnesses.items()):
        rho, v0, word = census[(r, E)][0]
        good = (word == word_expected
                and v0 == expected_v0[(r, E)]
                and forward_replays_to_1(v0, word, -1)
                and (1 << E) - 3 ** r * v0 == -rho
                and rho % 3 ** r == (-(1 << E)) % 3 ** r
                and rho % 2 == 1)
        print(f'  ({r},{E},-1) word {word}, v_0 = {v0}, mu = {rho}: '
              f'{"OK" if good else "FAIL"}')
        if not good:
            replay_ok = False
    checker.check(
        'witness replay: the bar chain and the five non-bar minima '
        'carry the stated words and v_0, replay to 1, margin identity, '
        'level-0 congruence, oddness', replay_ok)

    # ---- 8. tail-family identity (remark support) ----------------------
    tail_ok = True
    for r in (3, 4, 5, 6):
        K = 3 ** (r - 1) - 3 * 2 ** (r - 1)
        C = 3 * 2 ** (r - 1) - 2 * 3 ** (r - 1)
        for E in range(r, 26):
            word = (E - r + 1,) + (1,) * (r - 1)
            rho_t = rho_of_word(word)
            floor = (1 << (E + 1)) + 3 ** r - 3 * 2 ** (r - 1)
            if rho_t - floor != (1 << (E - r + 1)) * K + C:
                tail_ok = False
            realized = backward_v0(word, -1) is not None
            if realized != (E % 2 == r % 2):
                tail_ok = False
    checker.check(
        'tail-family identity: rho_T - floor = 2^(E-r+1) K_r + C_r '
        '(K_r = -3/3/33/147 at r = 3/4/5/6), realization at c = -1 iff '
        'E == r (mod 2), on r = 3..6, E = r..25', tail_ok)

    # ---- 9. trailing-one ladder (door-data support) ---------------------
    ladder_ok = True
    for (r1, E1), (r2, E2) in LADDER_PAIRS:
        mu1 = census[(r1, E1)][0][0]
        mu2 = census[(r2, E2)][0][0]
        if mu2 != 3 * mu1 + (1 << E1):
            ladder_ok = False
    counts = []
    for r in (4, 5, 6):
        counts.append(sum(
            1 for (rr, E), chains in census.items()
            if rr == r and chains[0][0] > (1 << (E + 1))
            and chains[0][0] != bar3(r)))
    if counts != [2, 4, 5]:
        ladder_ok = False
    checker.check(
        'trailing-one ladder (observed, not claimed): the six inherited '
        'very-high non-bar minima satisfy mu_-(r+1, E+1) = 3 mu_-(r, E) '
        '+ 2^E exactly; non-bar counts 2/4/5 at r = 4/5/6', ladder_ok)

    # ---- 10. one-line C2'b on sweepable small-r instances ---------------
    plus = realized_classes(+1, 3, census_cap)
    minus3 = {k: v for k, v in census.items() if k[0] <= 3}
    shift_bad = shift_n = 0
    for (r, E), chains in sorted(plus.items()):
        delta = 3 ** (r - 1)
        partner = minus3.get((r, E + delta))
        if E + delta > census_cap:
            continue
        shift_n += 1
        if partner is None or partner[0][0] != chains[0][0]:
            shift_bad += 1
    for (r, E), chains in sorted(minus3.items()):
        delta = 3 ** (r - 1)
        partner = plus.get((r, E + delta))
        if E + delta > census_cap:
            continue
        shift_n += 1
        if partner is None or partner[0][0] != chains[0][0]:
            shift_bad += 1
    checker.check(
        f'one-line C2\'b at r <= 3: mu_{{-c}}(r, E + 3^(r-1)) = '
        f'mu_c(r, E) on all {shift_n} realized classes with both '
        f'partners inside the cap, both directions', shift_bad == 0
        and shift_n > 0)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
