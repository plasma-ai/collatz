#!/usr/bin/env python3
"""Evidence for L245 (Direction-B closure at r <= 5).

Domain: q = 3, INTO-1 odd chains, full extraction, ORBIT words
(e_0 applies to v_0), margin identity 2^E - 3^r v_0 = c rho,
delta_3(r) = 3^(r-1), bar_3(r) = 3^r - 2^r. Everything below is
exact integer arithmetic; nothing is pinned that the run does not
recompute.

What this checks
----------------
1. LEMMA R INVARIANCE: realization of (P, e_last) at sign c is
   invariant under e_last -> e_last + 2 3^(r-1) on a full grid
   (r in {3, 4, 5}, all prefixes with sum <= 8, e_last in
   1..2 3^(r-1), both signs); rho never reads the last letter.
2. V-TABLES EXACT: the tables V(r, m) built from scratch at prefix
   cap 24 witness every residue (18/18, 54/54, 162/162) with
   V_max = 329/2011/8807 at r = 3/4/5, all < 2^24 (the exactness
   gate: no prefix beyond the cap can improve an entry).
3. CENSUS CROSS-CHECK (r in 3..5, E <= 48): every realized
   (r, E, -1) class has mu_- >= V(r, E mod 2 3^(r-1)); equality
   whenever 2^E > V; and every (r, E) with 2^E > V is realized.
4. SHARPENED BLOCKED FLOOR: every blocked +1 chain in the sweep
   (r <= 4, caps E <= 40/40/45 at r = 2/3/4) satisfies
   rho* >= 2^(E+1) + 3^r - 3 2^(r-1). FENCE: at r = 5 the partner
   classes sit at E + 81, beyond every census cap -- zero sweep
   instances; the r = 5 floor is proof-only.
5. COMPLETE VERY-HIGH CENSUS: the very-high (mu_- > 2^(E+1))
   classes at r <= 5 are exactly bar (3,3), (4,4), (5,5) (with
   mu_- = bar_3(r)) and non-bar (4,6)/(4,8)/(5,7)/(5,9)/(5,10)/
   (5,11) with mu = 179/635/601/2161/2621/4999; the Theorem B gate
   (very-high => 2^E <= V(r, m)) holds at each, so the strip is
   complete for all E.
6. CLOSURE OF THE SIX: the candidate windows [floor, mu_-) on the
   odd lattice == -2^E (mod 3^r) contain nothing at (4,6)/(4,8)/
   (5,7)/(5,10) and exactly 1675 at (5,9), 4513 at (5,11); both
   survivors fail the complete greedy 2-adic peel (not word values
   for any E, any sign). Positive control: the peel run on each
   census witness's rho SUCCEEDS and recovers its prefix partial
   sums exactly (the peeler can succeed; failure is a finding).
7. WITNESS REPLAY: the six non-bar mu-witnesses carry the stated
   minimal words (3,1,1,1)/(5,1,1,1)/(3,1,1,1,1)/(5,1,1,1,1)/
   (2,5,1,1,1)/(1,7,1,1,1), forward-replay to 1, and satisfy the
   margin identity, the level-0 congruence rho == -2^E (mod 3^r),
   and oddness.

FENCES, LOUD: the census sweep cap E <= 48 serves consistency plus
the E <= 13 strip (the theorems carry no E-cap); Theorem B is
instantiated at r in {3, 4, 5} only; nothing at r >= 6 is checked
anywhere in this artifact.

--quick shrinks the Lemma R prefix grid (sum <= 6), the census cap
(E <= 30), and the floor-sweep caps (E <= 24) -- every load-bearing
numeral (tables, census, closures, witnesses) is still recomputed
in full. Runtime: ~0.2 s in both modes (the full-mode extras -- the
29736-point grid and the E <= 48 census -- are cheap in exact
integer arithmetic). Exit 0 iff all checks pass.
"""

import sys

from tools import Checker, evidence_parser

PCAP = 24
EXPECTED_VMAX = {3: 329, 4: 2011, 5: 8807}
EXPECTED_MU = {(4, 6): 179, (4, 8): 635, (5, 7): 601,
               (5, 9): 2161, (5, 10): 2621, (5, 11): 4999}
EXPECTED_WORDS = {(4, 6): (3, 1, 1, 1), (4, 8): (5, 1, 1, 1),
                  (5, 7): (3, 1, 1, 1, 1), (5, 9): (5, 1, 1, 1, 1),
                  (5, 10): (2, 5, 1, 1, 1), (5, 11): (1, 7, 1, 1, 1)}
EXPECTED_WINDOWS = {(4, 6): [], (4, 8): [], (5, 7): [], (5, 10): [],
                    (5, 9): [1675], (5, 11): [4513]}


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
    step is non-integral (oddness/positivity are re-checked, though
    they are automatic -- see _proof.md's Lemma R)."""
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


def build_vtable(r):
    """V(r, m) for m in Z/(2 3^(r-1)): min rho over prefixes (cap
    PCAP) completing at m, with the witnessing (prefix, e_last)."""
    period = 2 * 3 ** (r - 1)
    table = {}
    for prefix, s in prefixes(r, PCAP):
        rho = rho_of_word(prefix + (1,))  # rho never reads e_last
        for m in range(period):
            if m in table and table[m][0] <= rho:
                continue
            e_last = (m - s) % period or period
            if backward_v0(prefix + (e_last,), -1) is not None:
                table[m] = (rho, prefix, e_last)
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
        'Verify L245: Direction-B closure at r <= 5 -- Lemma R grid, '
        'exact V-tables, census, blocked floor, very-high census, the '
        'six closures, witness replays.').parse_args()
    quick = arguments.quick
    checker = Checker()

    grid_cap = 6 if quick else 8
    census_cap = 30 if quick else 48
    sweep_caps = {2: 24, 3: 24, 4: 24} if quick else {2: 40, 3: 40, 4: 45}

    # ---- 1. Lemma R invariance grid ---------------------------------
    tested = violations = 0
    for r in (3, 4, 5):
        period = 2 * 3 ** (r - 1)
        for prefix, _ in prefixes(r, grid_cap):
            for c in (+1, -1):
                for e in range(1, period + 1):
                    a = backward_v0(prefix + (e,), c) is not None
                    b = backward_v0(prefix + (e + period,), c) is not None
                    tested += 1
                    if a != b:
                        violations += 1
    checker.check(
        f'Lemma R invariance: {tested} (P, e, c) grid points, '
        f'0 period-violations', violations == 0)

    # ---- 2. exact V-tables ------------------------------------------
    vtables = {}
    tables_ok = True
    for r in (3, 4, 5):
        period = 2 * 3 ** (r - 1)
        table = build_vtable(r)
        vtables[r] = table
        vmax = max(entry[0] for entry in table.values())
        print(f'  V-table r={r}: {len(table)}/{period} residues '
              f'witnessed, V_max = {vmax}')
        if len(table) != period or vmax != EXPECTED_VMAX[r]:
            tables_ok = False
        if vmax >= (1 << PCAP):
            tables_ok = False  # the exactness gate would fail
    checker.check(
        'V-tables exact: all residues witnessed (18/18, 54/54, '
        '162/162), V_max = 329/2011/8807, all < 2^24', tables_ok)

    # ---- 3. census cross-check --------------------------------------
    census = realized_classes(-1, 5, census_cap)
    bad = 0
    n_classes = n_equal = 0
    for (r, E), chains in sorted(census.items()):
        if r < 3:
            continue
        mu = chains[0][0]
        value = vtables[r][E % (2 * 3 ** (r - 1))][0]
        n_classes += 1
        if mu < value:
            bad += 1
        if (1 << E) > value:
            n_equal += 1
            if mu != value:
                bad += 1
    for r in (3, 4, 5):
        period = 2 * 3 ** (r - 1)
        for E in range(r, census_cap + 1):
            if (1 << E) > vtables[r][E % period][0] and (r, E) not in census:
                bad += 1  # realization promised above the threshold
    checker.check(
        f'census cross-check r in 3..5, E <= {census_cap}: mu >= V on '
        f'{n_classes} realized classes, mu = V on all {n_equal} classes '
        f'with 2^E > V, realization complete above the threshold',
        bad == 0)

    # ---- 4. sharpened blocked floor sweep (r <= 4) -------------------
    plus = realized_classes(+1, 4, max(sweep_caps.values()))
    n_blocked = floor_bad = 0
    for (r, Ep), chains in sorted(plus.items()):
        if r < 2 or Ep > sweep_caps.get(r, 0):
            continue
        delta = 3 ** (r - 1)
        E = Ep - delta
        if E < r:
            continue
        floor = (1 << (E + 1)) + 3 ** r - 3 * 2 ** (r - 1)
        for rho, _, word in chains:
            if word[-1] <= delta:  # blocked chain
                n_blocked += 1
                if rho < floor:
                    floor_bad += 1
    checker.check(
        f'sharpened blocked floor rho* >= 2^(E+1) + 3^r - 3 2^(r-1): '
        f'{n_blocked} blocked +1 chains (r <= 4), 0 violations '
        f'(r = 5 partner classes exceed every cap: proof-only fence)',
        floor_bad == 0 and n_blocked > 0)

    # ---- 5. complete very-high census -------------------------------
    very_high = [(r, E, chains[0][0])
                 for (r, E), chains in sorted(census.items())
                 if chains[0][0] > (1 << (E + 1))]
    vh_bar = [(r, E) for r, E, mu in very_high if mu == bar3(r)]
    vh_nonbar = {(r, E): mu for r, E, mu in very_high if mu != bar3(r)}
    gate_ok = all((1 << E) <= vtables[r][E % (2 * 3 ** (r - 1))][0]
                  for r, E, _ in very_high if r >= 3)
    checker.check(
        'complete very-high census: bar (3,3)/(4,4)/(5,5), non-bar '
        '(4,6)/(4,8)/(5,7)/(5,9)/(5,10)/(5,11) with mu = '
        '179/635/601/2161/2621/4999; Theorem B gate 2^E <= V at each',
        vh_bar == [(3, 3), (4, 4), (5, 5)]
        and vh_nonbar == EXPECTED_MU and gate_ok)

    # ---- 6. closure of the six ---------------------------------------
    closures_ok = True
    for (r, E), mu_expected in sorted(EXPECTED_MU.items()):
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
        if mu != mu_expected or window != EXPECTED_WINDOWS[(r, E)]:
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
        'closure of the six: four windows empty; survivors 1675 and '
        '4513 fail the complete peel', closures_ok)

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

    # ---- 7. witness replay -------------------------------------------
    replay_ok = True
    for (r, E), word_expected in sorted(EXPECTED_WORDS.items()):
        rho, v0, word = census[(r, E)][0]
        good = (word == word_expected
                and forward_replays_to_1(v0, word, -1)
                and (1 << E) - 3 ** r * v0 == -rho
                and rho % 3 ** r == (-(1 << E)) % 3 ** r
                and rho % 2 == 1)
        print(f'  ({r},{E},-1) word {word}, v_0 = {v0}, mu = {rho}: '
              f'{"OK" if good else "FAIL"}')
        if not good:
            replay_ok = False
    checker.check(
        'witness replay: all six minimal words as stated, replay to 1, '
        'margin identity, level-0 congruence, oddness', replay_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
