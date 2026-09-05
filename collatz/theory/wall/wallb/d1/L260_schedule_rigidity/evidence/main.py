#!/usr/bin/env python3
"""Evidence for L260 (schedule rigidity).

What this checks (exact integer/rational arithmetic in every verdict
path; T(x) = (3x+1)/2 for odd x, x/2 for even x; parity word records
the parity BEFORE each step):

1. T1 composite: the letter recursion equals the closed formula
   A_w(x) = (3^k x + c_w)/2^p with c_w = sum 3^{k_i} 2^i over
   one-positions (all words p <= 7), the denominator 2^p - 3^k is odd
   on the full census, x_w = c_w/(2^p - 3^k) is the fixed point, and
   the length-l words <-> residues mod 2^l map is a bijection
   (residue stepper vs direct big-integer orbit: two independent
   evaluators agreeing).
2. T2 census (FENCE p <= 12, all 8190 words): 3^k = 2^p never;
   supercritical words all have x_w < 0 (no positive realizer);
   integer realizers are EXACTLY positives {1, 2} and the 15
   negatives = the three 3n-1 cycles ({-1}, {-5, -7, -10}, the
   11-member 17-cycle), each realizing its own word rotation and
   returning to itself in p steps (rigidity at the witnesses);
   worked core (1,1,0) <-> -5 <-> the 3n-1 cycle 5 -> 7 -> 10 -> 5.
3. T3: tight witnesses x = 2^l - 5 agree with (1,1,0)^inf to
   EXACTLY l (2-adic leg AND direct-word leg) with x + 5 = 2^l
   attained; phase realizers {-5, -7, -10} and the phase-uniform
   floor 2^l <= x + 10; the window exhibit from 2^60 - 5 (N = 3000):
   per-block floor at every block start, exact growth ledger
   2^o (x_j + 1) <= 3^o (x_0 + 1) at every step, 1447 agreement
   blocks, maximal block 60 = the constructed prefix (first block).
4. T4: q in {5, 9} censuses (FENCE p <= 8): sign law q-uniform;
   negative integer realizers {-1, -2} (= the 5n-1 cycle {1, 2}) and
   {-1, -2, -4} (= the 9n-1 cycle {1, 4, 2}).
5. T2-sigma: independent c = -1 composition; involution
   x_w(-c) = -x_w(c); sign law sign(x_w(c)) = c sign(2^p - 3^k) for
   k >= 1; kill both signs (c = +1 positive integer cores all
   subcritical = {1, 2}; c = -1 all supercritical = the 15 members);
   inhabitation both sides; the 17-cycle denominator
   2^11 - 3^7 = -139 with x_w(-1) = 17; no per-schedule existence
   ((1, 0, 0) has x_w = 1/5).
6. Parity consistency: every census word's x_w realizes w^inf to
   depth 26 (residue arithmetic mod 2^26).

Runtime: --quick < 1 s; full (default) ~2 s (the full p <= 12
census runs in both modes; full mode extends the bijection leg to
l = 14 and the tight witnesses to l in [3, 60] u {180}).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L260 (schedule rigidity): the periodic-schedule realizer, '
    'the supercritical sign theorem, the defect floor, general q, and '
    'the sigma sign law.').parse_args()
checker = Checker()

# Fences (quick / full).
BIJECTION_L = 11 if arguments.quick else 14
TIGHT_LS = (list(range(3, 25)) + [60]) if arguments.quick \
    else (list(range(3, 61)) + [180])
SIGMA_P = 12
CENSUS_P = 12
DEPTH = 26


def t(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def t_minus(y):
    """The 3n-1 map (q-analog with c = -1 transported to positives)."""
    return (3 * y - 1) // 2 if y % 2 else y // 2


def t_q(x, q):
    return (q * x + 1) // 2 if x % 2 else x // 2


def affine(w, q=3, c=1):
    """Letter recursion: returns (q^k, c_w(c), 2^p) for the word w."""
    a, cw, b = 1, 0, 1
    for letter in w:
        if letter:
            a, cw, b = q * a, q * cw + c * b, 2 * b
        else:
            b = 2 * b
    return a, cw, b


def c_w_formula(w):
    """Closed form: c_w = sum over one-positions i of 3^{k_i} 2^i."""
    total = 0
    for i, letter in enumerate(w):
        if letter:
            ones_after = sum(w[j] for j in range(i + 1, len(w)))
            total += 3 ** ones_after * 2 ** i
    return total


def word_of(x, length):
    """Direct big-integer evaluator: parity word of the T-orbit."""
    out = []
    for _ in range(length):
        out.append(x & 1 if x >= 0 else abs(x) & 1)
        x = t(x)
    return tuple(out)


def residue_word(r, length, modulus_bits):
    """Residue stepper: parity word from x mod 2^modulus_bits alone
    (independent implementation; needs modulus_bits >= length)."""
    out = []
    bits = modulus_bits
    for _ in range(length):
        parity = r & 1
        out.append(parity)
        r = (3 * r + 1) // 2 if parity else r // 2
        bits -= 1
        r %= 1 << bits
    return tuple(out)


def agreement(x, x_w, cap=512):
    """2-adic agreement length of integer x with realizer x_w:
    v2 of the numerator of x - x_w (denominators here are odd)."""
    numerator = (Fraction(x) - Fraction(x_w)).numerator
    if numerator == 0:
        return cap
    return min(v2(numerator), cap)


def words(period):
    for m in range(1 << period):
        yield tuple((m >> i) & 1 for i in range(period))


# ---------------------------------------------------------------
# 1. T1: composite, odd denominator, fixed point, bijection.
# ---------------------------------------------------------------
ok = True
for p in range(1, 8):
    for w in words(p):
        a, cw, b = affine(w)
        ok &= (a, cw, b) == (3 ** sum(w), c_w_formula(w), 2 ** p)
        # A_w by direct per-letter application at two rational points
        # (an affine map is determined by two points).
        for x0 in (Fraction(7), Fraction(-11, 5)):
            value = x0
            for letter in w:
                value = (3 * value + 1) / 2 if letter else value / 2
            ok &= value == (a * x0 + cw) / b
checker.check('T1 composite: letter recursion = closed formula, and '
              'the composite equals per-letter application (all words '
              'p <= 7, two evaluation points)', ok)

census = {}  # word -> (k, p, x_w) over p <= CENSUS_P
ok = True
for p in range(1, CENSUS_P + 1):
    for w in words(p):
        a, cw, b = affine(w)
        ok &= (b - a) % 2 == 1
        x_w = Fraction(cw, b - a)
        ok &= (a * x_w + cw) / b == x_w
        census[w] = (sum(w), p, x_w)
checker.check('T1 realizer: 2^p - 3^k is odd and x_w = '
              'c_w/(2^p - 3^k) is the fixed point (full census '
              f'p <= {CENSUS_P}, {len(census)} words)', ok)

ok = True
for length in range(1, BIJECTION_L + 1):
    seen = {residue_word(r, length, length) for r in range(1 << length)}
    ok &= len(seen) == 1 << length
checker.check('T1 bijection: length-l words <-> residues mod 2^l '
              f'(residue stepper, l <= {BIJECTION_L})', ok)

ok = True
for x in list(range(1, 200)) + [(1 << 60) - 5, (1 << 60) + 1]:
    ok &= word_of(x, 40) == residue_word(x % (1 << 40), 40, 40)
checker.check('T1 evaluators: direct big-integer orbit and residue '
              'stepper agree (independent implementations, sample '
              'sweep + two ~2^60 points)', ok)

# ---------------------------------------------------------------
# 2. T2: sign theorem and the p <= 12 census.
# ---------------------------------------------------------------
ok_eq = all(3 ** k != 2 ** p for (k, p, _) in census.values())
checker.check('T2 threshold: 3^k = 2^p never (full census)', ok_eq)

ok = all(x_w < 0 for (k, p, x_w) in census.values()
         if k >= 1 and 3 ** k > 2 ** p)
checker.check('T2 kill: every supercritical census word has x_w < 0 '
              '(no positive realizer of any supercritical periodic '
              'schedule)', ok)

positives = sorted({int(x_w) for (_, _, x_w) in census.values()
                    if x_w.denominator == 1 and x_w > 0})
negatives = sorted({int(x_w) for (_, _, x_w) in census.values()
                    if x_w.denominator == 1 and x_w < 0})
cycle_17 = []
y = 17
for _ in range(11):
    cycle_17.append(y)
    y = t_minus(y)
expected_negatives = sorted({-1, -5, -7, -10} | {-m for m in cycle_17})
checker.check('T2 census positives: positive integer realizers = '
              '{1, 2} exactly (FENCE p <= 12)', positives == [1, 2])
checker.check('T2 census negatives: negative integer realizers = '
              'the 15 members of the three 3n-1 cycles ({-1}, '
              '{-5, -7, -10}, the 11-member 17-cycle) exactly '
              '(FENCE p <= 12)',
              negatives == expected_negatives and y == 17
              and sum(1 for m in cycle_17 if m % 2) == 7
              and 3 ** 7 > 2 ** 11)

ok = True
for w, (k, p, x_w) in census.items():
    if x_w.denominator == 1 and x_w != 0:
        x = int(x_w)
        ok &= word_of(x, 2 * p) == w + w
        point = x
        for _ in range(p):
            point = t(point)
        ok &= point == x
checker.check('T2/T1 rigidity at the witnesses: every integer census '
              'realizer realizes its own word (2 periods checked) and '
              'returns to itself in p steps', ok)

checker.check('T2 worked core: (1,1,0) has x_w = 5/(8 - 9) = -5, and '
              '5 -> 7 -> 10 -> 5 is a 3n-1 cycle',
              census[(1, 1, 0)][2] == Fraction(-5)
              and t_minus(5) == 7 and t_minus(7) == 10
              and t_minus(10) == 5)

# ---------------------------------------------------------------
# 3. T3: tight witnesses, phase-uniform floor, window exhibit.
# ---------------------------------------------------------------
W110 = (1, 1, 0)
phases = {}
for r in range(3):
    rotation = tuple(W110[(i + r) % 3] for i in range(3))
    phases[rotation] = census[rotation][2]
checker.check('T3 phase realizers: the rotations of (1,1,0) realize '
              '{-5, -7, -10} (the transported cycle itself)',
              sorted(phases.values()) == [-10, -7, -5])

ok_tight, ok_attained, ok_word, ok_phase = True, True, True, True
for ell in TIGHT_LS:
    x = (1 << ell) - 5
    ok_tight &= agreement(x, -5) == ell
    ok_attained &= 1 * x + 5 == 1 << ell
    pattern = tuple(W110[i % 3] for i in range(ell + 1))
    observed = word_of(x, ell + 1)
    ok_word &= observed[:ell] == pattern[:ell] and observed != pattern
    for x_w in phases.values():
        ok_phase &= (1 << agreement(x, x_w)) <= 1 * x + 10
checker.check('T3 tight: x = 2^l - 5 agrees with (1,1,0)^inf to '
              f'EXACTLY l (2-adic leg, l in {TIGHT_LS[0]}..'
              f'{TIGHT_LS[-2]} and l = {TIGHT_LS[-1]})', ok_tight)
checker.check('T3 attained: d x + a = x + 5 = 2^l exactly at every '
              'tight witness', ok_attained)
checker.check('T3 direct-word leg: agreement exactly l by letterwise '
              'comparison (independent of the 2-adic leg)', ok_word)
checker.check('T3 phase-uniform floor: 2^l <= x + 10 for agreement '
              'with ANY rotation, at every tight witness', ok_phase)

x0, n_steps = (1 << 60) - 5, 3000
ok_block, ok_growth, blocks = True, True, []
x, j, ones = x0, 0, 0
while j < n_steps:
    best = max(agreement(x, x_w) for x_w in phases.values())
    for x_w in phases.values():
        numerator = (Fraction(x) - Fraction(x_w)).numerator
        if numerator != 0:
            ok_block &= (1 << min(v2(numerator), 512)) <= abs(numerator)
    if best >= 1:
        blocks.append(best)
    for _ in range(max(best, 1)):
        ones += x & 1
        x = t(x)
        j += 1
        ok_growth &= 2 ** ones * (x + 1) <= 3 ** ones * (x0 + 1)
        if j >= n_steps:
            break
checker.check('T3 per-block floor: 2^l <= |d x + a| at every block '
              'start of the 3000-step window from 2^60 - 5', ok_block)
checker.check('T3 growth ledger: 2^o (x_j + 1) <= 3^o (x_0 + 1) '
              'exactly at every step of the window', ok_growth)
checker.check('T3 window exhibit: 1447 agreement blocks, maximal '
              'block 60 = the constructed prefix (first block), '
              'never again',
              len(blocks) == 1447 and max(blocks) == 60
              and blocks[0] == 60 and blocks.count(60) == 1)

# ---------------------------------------------------------------
# 4. T4: general q in {5, 9}, census p <= 8.
# ---------------------------------------------------------------
expected_q = {5: [-2, -1], 9: [-4, -2, -1]}
cycles_q = {5: (1, 2), 9: (1, 4, 2)}
for q in (5, 9):
    ok_sign, negs = True, set()
    for p in range(1, 9):
        for w in words(p):
            a, cw, b = affine(w, q=q)
            x_w = Fraction(cw, b - a)
            k = sum(w)
            if k == 0:
                ok_sign &= x_w == 0
            elif a > b:
                ok_sign &= x_w < 0
            else:
                ok_sign &= x_w > 0
            if x_w.denominator == 1 and x_w < 0:
                negs.add(int(x_w))
    members = cycles_q[q]
    ok_cycle = True
    for i, m in enumerate(members):
        step = (q * m - 1) // 2 if m % 2 else m // 2
        ok_cycle &= step == members[(i + 1) % len(members)]
    checker.check(f'T4 sign law at q = {q}: q^k > 2^p -> x_w < 0 '
                  f'(census FENCE p <= 8); negative integer realizers '
                  f'= {expected_q[q]} = the {q}n-1 cycle '
                  f'{list(members)}',
                  ok_sign and sorted(negs) == expected_q[q] and ok_cycle)

# ---------------------------------------------------------------
# 5. T2-sigma: involution, sign law, kill + inhabitation.
# ---------------------------------------------------------------
ok_inv, ok_law, ok_kill = True, True, True
pos_plus, pos_minus = set(), set()
for p in range(1, SIGMA_P + 1):
    for w in words(p):
        a, cw_plus, b = affine(w, c=1)
        a2, cw_minus, b2 = affine(w, c=-1)
        x_plus = Fraction(cw_plus, b - a)
        x_minus = Fraction(cw_minus, b2 - a2)
        ok_inv &= x_minus == -x_plus
        k = sum(w)
        if k >= 1:
            sign_denominator = 1 if b > a else -1
            for c, x_c in ((1, x_plus), (-1, x_minus)):
                observed = 0 if x_c == 0 else (1 if x_c > 0 else -1)
                ok_law &= observed == c * sign_denominator
        for c, x_c, bucket in ((1, x_plus, pos_plus),
                               (-1, x_minus, pos_minus)):
            if x_c.denominator == 1 and x_c > 0 and k >= 1:
                bucket.add(int(x_c))
                supercritical = a > b
                ok_kill &= supercritical == (c == -1)
checker.check('S1 involution: x_w(-c) = -x_w(c) by independent c = -1 '
              f'composition (census p <= {SIGMA_P})', ok_inv)
checker.check('S2 sign law: sign(x_w(c)) = c sign(2^p - 3^k) for '
              'k >= 1, both signs', ok_law)
checker.check('S3 kill both signs: positive integer cores at c = +1 '
              'are all subcritical, at c = -1 all supercritical',
              ok_kill and pos_plus == {1, 2}
              and pos_minus == {1, 5, 7, 10} | set(cycle_17))
checker.check('S4 inhabitation: {1, 2} realizes subcritical (1, 0) at '
              'c = +1; {1}, {5, 7, 10}, the 17-cycle realize their '
              'supercritical words at c = -1',
              census[(1, 0)][2] == 1 and census[(0, 1)][2] == 2
              and pos_minus == {1, 5, 7, 10} | set(cycle_17))
word_17 = tuple(m % 2 for m in cycle_17)
a17, cw17, b17 = affine(word_17, c=-1)
checker.check('S5 17-cycle cell: realizer denominator 2^11 - 3^7 = '
              '-139 and x_w(-1) = 17 at the cycle word',
              b17 - a17 == -139 and Fraction(cw17, b17 - a17) == 17)
checker.check('S-scope: no per-schedule existence — subcritical '
              '(1, 0, 0) has x_w = 1/5, no integer core',
              census[(1, 0, 0)][2] == Fraction(1, 5))

# ---------------------------------------------------------------
# 6. Parity consistency to depth 26 (full census).
# ---------------------------------------------------------------
modulus = 1 << DEPTH
ok = True
for w, (k, p, x_w) in census.items():
    inverse = pow(x_w.denominator % modulus, -1, modulus)
    residue = x_w.numerator * inverse % modulus
    expected = tuple(w[i % p] for i in range(DEPTH))
    ok &= residue_word(residue, DEPTH, DEPTH) == expected
checker.check(f'T1 parity consistency: x_w realizes w^inf to depth '
              f'{DEPTH} on the full census (residue arithmetic '
              f'mod 2^{DEPTH})', ok)

sys.exit(checker.finish())
