#!/usr/bin/env python3
"""Evidence for L268 (chi-completeness with rotation identity).

What this checks
----------------
1. Rotation identity: 2^{a_1} R(sigma W) = 3 R(W) + d(W) for EVERY
   word with r <= 5, E <= 14, plus a corrupted-R probe (the identity
   must fail on every corruption -- the check has teeth).
2. Chi-completeness forward: for c in {-1, +1, +5}, the realized
   words are enumerated FRESHLY from the part-(a) criterion alone
   (sector sign + one divisibility per word, exact integers, no data
   files); every hit is then re-verified by exact orbit simulation
   -- the trajectory of x(W) = c R(W)/d(W) follows W letter by
   letter with exact 2-adic valuations and closes after r steps, and
   every rotation value is a positive odd integer.
3. Census reproduction at reduced depth: the enumerated realized
   sets equal, as SETS of words, the rotations of powers of the
   pinned primitive necklaces -- c = -1: (1), (1,2),
   (1,1,1,2,1,1,4); c = +1: (2); c = +5 control: (2), (3), (1,1,3),
   (1,2,2). Depths: quick r <= 10 / 8 / 6, full r <= 14 / 12 / 8
   (the c = +5 full depth reproduces the complete 28-word control
   pin). The certified full-depth pins (r <= 26 both twins: 73 and
   26 words) are recorded as constants below, NOT re-derived here.
4. Chi-completeness converse (independent route): an odd-x orbit
   sweep with cycle detection finds positive cycles with no
   reference to the criterion; every found cycle's word must pass
   the criterion and (within census depth) appear in the enumerated
   set, and the expected cycles are all found.
5. Sector condition is load-bearing: at c = +1 the word (1) passes
   the bare divisibility but sits in the wrong sector (its realizer
   -1 is the negative fixed point); chi must reject it.
6. Bridge to the shared tools layer: c R(W)/d(W) equals
   tools.realizer on the parity-word translation of W, for every
   atom of every c.

Exact integer arithmetic only; deterministic. Exit 0 iff all pass.
Runtime: ~0.7 s (--quick), ~3.5 s (full; dominated by the c = +1
r <= 12 exhaustive enumeration, ~3.5M words).
"""

import sys
from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser, realizer, v2

# ------------------------------------------------------- word calculus

# Certified full-depth census pins (recorded constants; base-case data
# certified elsewhere at r <= 26 twins / r <= 8 control -- the depths
# re-derived below are reduced, the pins are context, never re-proved).
PIN_ATOMS = {
    -1: ((1,), (1, 2), (1, 1, 1, 2, 1, 1, 4)),
    +1: ((2,),),
    +5: ((2,), (3,), (1, 1, 3), (1, 2, 2)),
}
PIN_FULL_DEPTH_WORDS = {-1: (26, 73), +1: (26, 26), +5: (8, 28)}
PIN_CYCLES = {
    -1: ({1}, {5, 7}, {17, 25, 37, 41, 55, 61, 91}),
    +1: ({1},),
    +5: ({5}, {1}, {19, 31, 49}, {23, 29, 37}),
}


def R_of(word):
    """R(W) = SUM_{i=0}^{r-1} 3^{r-1-i} 2^{A_i} with A_0 = 0."""
    r = len(word)
    total, A = 0, 0
    for i in range(r):
        total += 3 ** (r - 1 - i) * 2 ** A
        A += word[i]
    return total


def d_of(word):
    """d(W) = 2^E - 3^r."""
    return 2 ** sum(word) - 3 ** len(word)


def chi(word, c):
    """The part-(a) criterion: sector sign + divisibility."""
    d, R = d_of(word), R_of(word)
    return (d > 0) == (c > 0) and (c * R) % d == 0


def syr_c(x, c):
    """One T_c block on odd x: (next odd value, valuation)."""
    m = 3 * x + c
    a = v2(m)
    return m >> a, a


def simulate_cycle(word, c):
    """Verify by exact orbit simulation that x(W) realizes W:
    positive odd start, exact per-step valuations, closure at r."""
    d, R = d_of(word), R_of(word)
    x0, rem = divmod(c * R, d)
    if rem != 0 or x0 <= 0 or x0 % 2 == 0:
        return False
    x = x0
    for a_expected in word:
        x, a = syr_c(x, c)
        if a != a_expected:
            return False
    return x == x0


def rotations(word):
    return {word[i:] + word[:i] for i in range(len(word))}


def expected_census(c, depth):
    """Rotations of powers of the pinned atoms, to depth r <= depth,
    within the sector window (a set of words)."""
    out = set()
    for atom in PIN_ATOMS[c]:
        m = 1
        while m * len(atom) <= depth:
            out |= rotations(atom * m)
            m += 1
    return out


def sector_window(c, r):
    """Exact integer E-window for realized words at (c, r)."""
    if c < 0:
        E = r
        while 2 ** (E + 1) < 3 ** r:
            E += 1
        return range(r, E + 1)  # r <= E, 2^E < 3^r
    E_min = 1
    while 2 ** E_min <= 3 ** r:
        E_min += 1
    E_cap = {1: 2 * r, 5: 3 * r}[c]
    return range(E_min, E_cap + 1)


def enumerate_realized(c, depth):
    """All realized words with r <= depth, freshly from the
    criterion: per cell (r, E), walk the C(E-1, r-1) words as
    partial-sum combinations, test R mod |d| incrementally."""
    hits = set()
    for r in range(1, depth + 1):
        pow3 = [3 ** k for k in range(r)]
        for E in sector_window(c, r):
            dd = abs(2 ** E - 3 ** r)
            base = pow3[r - 1] % dd  # the A_0 = 0 term
            # M[i][a] = 3^{r-1-(i+1)} 2^a mod dd for combination slot i
            M = [[(pow3[r - 2 - i] << a) % dd for a in range(E)]
                 for i in range(r - 1)]
            c_mod = abs(c) % dd
            for As in combinations(range(1, E), r - 1):
                acc = base
                for i, a in enumerate(As):
                    acc += M[i][a]
                if (c_mod * acc) % dd == 0:
                    word = tuple(b - a for a, b in
                                 zip((0,) + As, As + (E,)))
                    hits.add(word)
    return hits


def sweep_cycles(c, x_max, max_steps=2000):
    """Independent route: orbit sweep over odd x <= x_max with cycle
    extraction; returns (set of frozenset cycles, unsettled count)."""
    cycles, unsettled = set(), 0
    for x in range(1, x_max + 1, 2):
        y = x
        for _ in range(max_steps):
            y, _a = syr_c(y, c)
        seen = [y]
        closed = False
        for _ in range(200):
            y, _a = syr_c(y, c)
            if y == seen[0]:
                closed = True
                break
            seen.append(y)
        if closed:
            cycles.add(frozenset(seen))
        else:
            unsettled += 1
    return cycles, unsettled


def word_of_cycle(cycle_elements, c):
    """Read the word of a positive cycle starting at its minimum."""
    x0 = min(cycle_elements)
    word, x = [], x0
    while True:
        x, a = syr_c(x, c)
        word.append(a)
        if x == x0:
            return tuple(word)


def parity_word(word):
    """Syracuse word -> T-map parity word 1 0^{a_1 - 1} ... ."""
    letters = []
    for a in word:
        letters += [1] + [0] * (a - 1)
    return tuple(letters)


# --------------------------------------------------------------- main

def main():
    args = evidence_parser('Verify L268: chi-completeness via the '
                           'rotation identity, and the reduced-depth '
                           'census reproduction.').parse_args()
    ck = Checker()
    depths = ({-1: 10, +1: 8, +5: 6} if args.quick
              else {-1: 14, +1: 12, +5: 8})
    sweep_max = 2999 if args.quick else 9999

    # 1. rotation identity, exhaustive small shapes + corruption probe
    ok_id, ok_probe, n_words = True, True, 0
    for r in range(1, 6):
        for E in range(r, 15):
            for As in combinations(range(1, E), r - 1):
                word = tuple(b - a for a, b in
                             zip((0,) + As, As + (E,)))
                sig = word[1:] + word[:1]
                lhs = 2 ** word[0] * R_of(sig)
                rhs = 3 * R_of(word) + d_of(word)
                ok_id &= lhs == rhs
                ok_probe &= lhs != rhs + 6  # R(W) corrupted by +2
                n_words += 1
    ck.check(f'rotation identity on all {n_words} words r <= 5, '
             f'E <= 14', ok_id)
    ck.check('corrupted-R probe fails everywhere', ok_probe)

    # 2 + 3. fresh census per c: criterion enumeration == pinned atom
    # structure, every hit re-verified by exact orbit simulation
    census = {}
    for c in (-1, +1, +5):
        depth = depths[c]
        hits = enumerate_realized(c, depth)
        census[c] = hits
        expect = expected_census(c, depth)
        ck.check(f'c = {c:+d}, r <= {depth}: realized set == atom '
                 f'powers/rotations ({len(expect)} words)',
                 hits == expect)
        ck.check(f'c = {c:+d}: every hit re-verified by exact orbit '
                 f'simulation', all(simulate_cycle(w, c) for w in hits))
    if not args.quick:
        ck.check('c = +5 full control pin reproduced: 28 words at '
                 'r <= 8', len(census[+5]) == PIN_FULL_DEPTH_WORDS[+5][1])

    # 4. independent orbit sweep: found cycles obey the criterion
    for c in (-1, +1, +5):
        found, unsettled = sweep_cycles(c, sweep_max)
        elements = {frozenset(s) for s in PIN_CYCLES[c]}
        ck.check(f'c = {c:+d}: sweep to {sweep_max} finds the pinned '
                 f'cycles', elements <= found)
        extra = found - elements
        ck.check(f'c = {c:+d}: no unexpected cycle within census '
                 f'depth', all(len(word_of_cycle(f, c)) > depths[c]
                               for f in extra))
        ck.check(f'c = {c:+d}: every found cycle word passes chi and '
                 f'sits in the enumerated census',
                 all(chi(word_of_cycle(f, c), c)
                     and (len(word_of_cycle(f, c)) > depths[c]
                          or word_of_cycle(f, c) in census[c])
                     for f in found))
        ck.check(f'c = {c:+d}: sweep settled everywhere',
                 unsettled == 0)

    # 5. sector condition is load-bearing at c = +1, W = (1)
    w_bad = (1,)
    ck.check('c = +1, W = (1): bare divisibility passes',
             R_of(w_bad) % abs(d_of(w_bad)) == 0)
    ck.check('c = +1, W = (1): chi rejects (wrong sector)',
             not chi(w_bad, +1))
    ck.check('c = +1, W = (1): realizer is the negative fixed point',
             Fraction(1 * R_of(w_bad), d_of(w_bad)) == -1)

    # 6. bridge to tools.realizer on every atom of every c
    ok_bridge = True
    for c, atoms in PIN_ATOMS.items():
        for atom in atoms:
            mine = Fraction(c * R_of(atom), d_of(atom))
            ok_bridge &= mine == realizer(parity_word(atom), m=3, b=c)
    ck.check('c R(W)/d(W) == tools.realizer on all pinned atoms',
             ok_bridge)

    return ck.finish()


if __name__ == '__main__':
    sys.exit(main())
