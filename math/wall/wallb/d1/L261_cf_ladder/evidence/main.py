#!/usr/bin/env python3
"""Evidence for L261 (CF ladder).

What this checks (exact integer/Fraction arithmetic in every verdict
path; T(x) = (3x+1)/2 for odd x, x/2 for even x; parity word records
the parity BEFORE each step):

1. Theorem B: sign law by formula on the full p <= 10 census (411
   supercritical words: core = -c_w/D < 0 with D = 3^k - 2^p >= 1
   odd; subcritical cores >= 0); the floor D x + c_w >= 2^{pR} at
   the minimal sustaining witness of every supercritical (word, R)
   with p <= 6, R <= 3 (114 cases; witness realizes w^R, is minimal
   in its class); TIGHTNESS iff in both directions (equality attained
   exactly when (2^{pR} - c_w)/D is a POSITIVE integer), the all-ones
   c_w = D >= 2^{pR} exhibit, and the divisor-test counterexample
   (0,1,1) (D = 1 divides 8 - 10, equality point negative, minimal
   witness 6 sits strictly above the floor); (110)^R minimal witness
   = 2^{3R} - 5 exactly; the 3n-1 transport of the (110) core; the
   rotation family (constant D, all rotated cores negative, exact
   c_max).
2. Theorem A: run lemma 2^Lambda <= D y + c_max on EVERY maximal
   defect-free run (boundary-truncated included) over sampled orbits
   with values to ~2^200, profiles (110) and a p = 12 supercritical
   word, all phases; the window certificate
   2^{L-d} <= (D X + c_max)^{d+1} on the sampled windows; the tight
   boundary x = 2^{3R} - 5 (zero-defect prefix exactly 3R, then a
   forced break, with x + 5 = 2^{3R} attained).
3. Lemma QC: the exact window product identity
   x_N 2^N prod(3 x_j) = x_0 3^O prod(3 x_j + 1) (odd j); the
   quasi-cycle value cap x_N 123^O <= x_0 124^O on subcritical
   windows with odd points >= 41; the independent replay of the
   anchored density floor 2^N 123^O <= x_0 372^O (odd points >= 41).
4. CF ladder: CF(L3) prefix [1;1,1,2,2,3,1,5,2,23] recomputed by
   exact integer power comparisons; the ten certified convergents
   through 24727/15601; the committed enclosure by integer powers
   (3^53 > 2^84, 3^306 < 2^485); rung alternation; exact D at the
   supercritical rungs (D(1,1) = D(3,2) = 1, D(19,12) = 7153,
   D(84,53) 76 bits, D(1054,665) 1040 bits); rung 0 = all-ones with
   core -1 and floor x >= 2^R - 1.
5. Theorem Z: the mechanical word bracket ones(N) = e(N) exact; the
   per-scale kill table (kill = some phase violates the Theorem-A
   certificate) reproducing every certified cell — b0 = 60: (84,53)
   at L = 600 and (1054,665) at L in {2400, 4200, 12000, 18000,
   26000}; b0 in {180, 1000}: (1054,665) at L in {4200, 12000,
   18000, 26000} — with the coarse rungs (3,2)/(19,12) never
   firing; linear defect supply at the (3,2) rung (density gap);
   the three-distance tracking datum at (84,53) (defects within a
   factor 2 of L^2/(2*84*485)).
6. Sign asymmetry: the (8,5) Christoffel realizer 842/13 > 0 with
   minimal class member 242 and one-block descent 242 -> 233 (and
   the two-block member 5106 -> 4607); the straddle exhibit ((19,12)
   sustainers obey the floor, (8,5) sustainers exist small).
7. Hygiene: two independent word evaluators (direct big-integer
   orbit vs residue stepper) agree on a sample sweep.

Runtime: --quick ~0.4 s (Z table cut at L <= 4200 — still covering
the four kernel-delivered cells — and lighter sampling); full
(default) ~0.6 s (Z table to L = 26000, full sampling).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L261 (CF ladder): the profile-uniform positivity floor, '
    'the chained defect certificate, the quasi-cycle value cap, the '
    'certified CF ladder of log2 3, the per-scale zero-entropy kill '
    'table, and the sign-asymmetry witnesses.').parse_args()
checker = Checker()

# Fences (quick / full).
Z_LENGTHS = [600, 2400, 4200] if arguments.quick \
    else [600, 2400, 4200, 12000, 18000, 26000]
N_ORBIT_STARTS = 12 if arguments.quick else 43
N_QC_WINDOWS = 120 if arguments.quick else 400
CENSUS_P = 10
WINDOW_L = 400


def t(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def word_of(x, length):
    out = []
    for _ in range(length):
        out.append(x & 1)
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


def affine(w):
    """(k, c_w): following w maps x to (3^k x + c_w)/2^p."""
    k, c, pw3 = sum(w), 0, 1
    for j in range(len(w) - 1, -1, -1):
        if w[j]:
            c += pw3 << j
            pw3 *= 3
    return k, c


def core(w):
    k, c = affine(w)
    return Fraction(c, (1 << len(w)) - 3 ** k)


def word_class(w):
    """The residue r mod 2^p with: x realizes w iff x == r mod 2^p."""
    p = len(w)
    k, c = affine(w)
    modulus = 1 << p
    return c * pow(((1 << p) - 3 ** k) % modulus, -1, modulus) % modulus


def words(period):
    for m in range(1 << period):
        yield tuple((m >> i) & 1 for i in range(period))


def christoffel(p, k):
    """Lower Christoffel word of slope k/p (mechanical, intercept 0)."""
    return tuple(((i + 1) * k) // p - (i * k) // p for i in range(p))


def rotations(w):
    return [w[r:] + w[:r] for r in range(len(w))]


def profile_constants(w):
    p, k = len(w), sum(w)
    d = 3 ** k - (1 << p)
    c_max = max(affine(rot)[1] for rot in rotations(w))
    return p, k, d, c_max


# Deterministic pseudo-random orbit starts (LCG; no imports needed).
def lcg_starts(count, bits, seed):
    state, out = seed, []
    for _ in range(count):
        state = (state * 6364136223846793005 + 1442695040888963407) \
            % (1 << 128)
        out.append((state % (1 << bits)) | 1 | (1 << (bits - 1)))
    return out


# ---------------------------------------------------------------
# 1. Theorem B: sign law, floor, tightness, specializations.
# ---------------------------------------------------------------
ok_sign, n_super = True, 0
for p in range(1, CENSUS_P + 1):
    for w in words(p):
        k = sum(w)
        x_w = core(w)
        if 3 ** k > (1 << p):
            n_super += 1
            d = 3 ** k - (1 << p)
            ok_sign &= d >= 1 and d % 2 == 1 and x_w == Fraction(
                -affine(w)[1], d) and x_w < 0 \
                and d % x_w.denominator == 0
        elif k >= 0:
            ok_sign &= x_w >= 0
checker.check('B sign law by formula: every supercritical core is '
              '-c_w/D < 0 with D >= 1 odd (denominator | D); every '
              f'subcritical core >= 0 (all words p <= {CENSUS_P}, '
              f'{n_super} supercritical)', ok_sign and n_super == 411)

ok_floor, ok_iff, n_cases, n_eq = True, True, 0, 0
for p in range(2, 7):
    for w in words(p):
        k, c = affine(w)
        d = 3 ** k - (1 << p)
        if d <= 0:
            continue
        for repeat in (1, 2, 3):
            length = p * repeat
            if length > 24:
                continue
            modulus = 1 << length
            r = word_class(w * repeat)
            x_min = r if r > 0 else modulus
            n_cases += 1
            ok_floor &= d * x_min + c >= modulus
            ok_floor &= word_of(x_min, length) == w * repeat
            ok_floor &= x_min <= modulus  # minimality in the class
            quotient_attains = (modulus - c) % d == 0 and modulus - c > 0
            attains = d * x_min + c == modulus
            ok_iff &= attains == quotient_attains
            n_eq += attains
checker.check('B floor: D x + c >= 2^{pR} at the minimal sustaining '
              f'witness of every supercritical (word, R) case '
              f'({n_cases} cases, p <= 6, pR <= 24)',
              ok_floor and n_cases == 114)
checker.check('B tightness iff (both directions): equality attained '
              'exactly when (2^{pR} - c)/D is a POSITIVE integer',
              ok_iff and 0 < n_eq < n_cases)

all_ones_exhibit = True
for p in range(2, 8):
    w = (1,) * p
    k, c = affine(w)
    all_ones_exhibit &= c == 3 ** p - (1 << p) and c >= (1 << p)
w011 = (0, 1, 1)
k011, c011 = affine(w011)
d011 = 3 ** k011 - 8
x011 = word_class(w011)
checker.check('B tightness hazard exhibits: all-ones at R = 1 has '
              'c_w = D >= 2^p (p in 2..7); at (0,1,1) D = 1 divides '
              '2^3 - c = -2 yet the equality point is negative — '
              'minimal witness 6 with D x + c = 16 > 2^3 strict',
              all_ones_exhibit and d011 == 1 and c011 == 10
              and x011 == 6 and word_of(6, 3) == w011
              and d011 * 6 + c011 == 16)

ok = True
for repeat in range(1, 8):
    modulus = 1 << (3 * repeat)
    r = word_class((1, 1, 0) * repeat)
    x_min = r if r > 0 else modulus
    ok &= x_min == modulus - 5
    ok &= word_of(x_min, 3 * repeat) == (1, 1, 0) * repeat
checker.check('B (110) specialization: minimal witness of (110)^R is '
              '2^{3R} - 5 exactly (D, c) = (1, 5), R <= 7', ok)


def t_minus(y):
    return (3 * y - 1) // 2 if y % 2 else y // 2


checker.check('B 3n-1 transport: core((110)) = -5 and 5 -> 7 -> 10 '
              '-> 5 is a 3n-1 cycle',
              core((1, 1, 0)) == -5 and t_minus(5) == 7
              and t_minus(7) == 10 and t_minus(10) == 5)

W12 = (1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1)  # p = 12, k = 8: 3^8 > 2^12
p12, k12, d12, c12_max = profile_constants(W12)
ok = d12 == 3 ** 8 - 4096 and d12 > 0
for rot in rotations(W12):
    ok &= sum(rot) == 8 and core(rot) < 0
checker.check('B rotation family: all rotations of the p = 12 profile '
              'share D = 3^8 - 2^12 > 0 and have negative cores '
              '(feeds Theorem A c_max)', ok)

# ---------------------------------------------------------------
# 2. Theorem A: run lemma, window certificate, tight boundary.
# ---------------------------------------------------------------
def maximal_runs(word, profile, phase):
    p = len(profile)
    runs, i = [], 0
    while i < len(word):
        if word[i] != profile[(i + phase) % p]:
            i += 1
            continue
        j = i
        while j < len(word) and word[j] == profile[(j + phase) % p]:
            j += 1
        runs.append((i, j - i))
        i = j
    return runs


starts = lcg_starts(N_ORBIT_STARTS - 3, 40, seed=2026) \
    + lcg_starts(3, 200, seed=713) \
    + [(1 << 45) - 5, (1 << 60) - 5, 3 ** 30 - 2]
profiles = [(1, 1, 0), W12]
ok_run, ok_window, n_runs, n_windows = True, True, 0, 0
for profile in profiles:
    p, k, d, c_max = profile_constants(profile)
    for x0 in starts:
        values = [x0]
        for _ in range(WINDOW_L):
            values.append(t(values[-1]))
        word = word_of(x0, WINDOW_L)
        for phase in range(p):
            for (i, lam) in maximal_runs(word, profile, phase):
                n_runs += 1
                ok_run &= (1 << lam) <= d * values[i] + c_max
        runs0 = maximal_runs(word, profile, 0)
        big_x = max((values[i] for (i, _) in runs0), default=1)
        defects = sum(1 for i, b in enumerate(word)
                      if b != profile[i % p])
        n_windows += 1
        ok_window &= (1 << (WINDOW_L - defects)) \
            <= (d * big_x + c_max) ** (defects + 1)
checker.check('A run lemma: 2^Lambda <= D y + c_max on every maximal '
              'defect-free run, boundary-truncated included '
              f'({n_runs} runs, values to ~2^200, all phases)', ok_run)
checker.check('A window certificate: 2^{L-d} <= (D X + c_max)^{d+1} '
              f'at phase 0 on every sampled window ({n_windows} '
              f'windows of length {WINDOW_L})', ok_window)

ok = True
for repeat in (5, 10, 15):
    x = (1 << (3 * repeat)) - 5
    word = word_of(x, 3 * repeat + 6)
    first_defect = next(i for i, b in enumerate(word)
                        if b != (1, 1, 0)[i % 3])
    ok &= first_defect >= 3 * repeat and x + 5 == 1 << (3 * repeat)
checker.check('A tight boundary: x = 2^{3R} - 5 runs a zero-defect '
              'prefix of exactly 3R letters then breaks, with '
              'x + 5 = 2^{3R} attained (R in {5, 10, 15})', ok)

# ---------------------------------------------------------------
# 3. Lemma QC: identity, value cap, anchored-floor replay.
# ---------------------------------------------------------------
ok_id, ok_cap, ok_floor41 = True, True, True
n_id, n_cap, n_floor = 0, 0, 0
qc_starts = lcg_starts(N_QC_WINDOWS, 80, seed=41)
for index, x0 in enumerate(qc_starts):
    if x0 < 41:
        continue
    n_steps = 10 + (index * 37) % 291  # deterministic 10..300
    values = [x0]
    for _ in range(n_steps):
        values.append(t(values[-1]))
    odd_j = [j for j in range(n_steps) if values[j] % 2]
    o_count = len(odd_j)
    lhs = values[n_steps] * (1 << n_steps)
    rhs = values[0] * 3 ** o_count
    for j in odd_j:
        lhs *= 3 * values[j]
        rhs *= 3 * values[j] + 1
    n_id += 1
    ok_id &= lhs == rhs
    if any(values[j] < 41 for j in odd_j):
        continue
    n_floor += 1
    ok_floor41 &= (1 << n_steps) * 123 ** o_count \
        <= x0 * 372 ** o_count
    if 3 ** o_count <= (1 << n_steps):
        n_cap += 1
        ok_cap &= values[n_steps] * 123 ** o_count \
            <= x0 * 124 ** o_count
checker.check('QC exact window product identity '
              f'({n_id} deterministic windows, N in 10..300)',
              ok_id and n_id >= N_QC_WINDOWS - 2)
checker.check('QC quasi-cycle value cap: x_N 123^O <= x_0 124^O on '
              f'every subcritical window with odd points >= 41 '
              f'({n_cap} qualifying windows)', ok_cap and n_cap > 50)
checker.check('QC anchored-floor replay: 2^N 123^O <= x_0 372^O on '
              f'every window with odd points >= 41 ({n_floor} '
              'qualifying windows; independent recompute)',
              ok_floor41 and n_floor > 50)

# ---------------------------------------------------------------
# 4. The CF ladder by integer power comparisons.
# ---------------------------------------------------------------
def cf_log2_3(n_terms):
    """Exact CF of log2 3: tail recurrence log_u v = m + log_{v/u^m} u,
    every floor extracted by integer power comparison."""
    from math import gcd
    vn, vd, un, ud = 3, 1, 2, 1
    terms = []
    for _ in range(n_terms):
        m = 0
        while un ** (m + 1) * vd <= vn * ud ** (m + 1):
            m += 1
        terms.append(m)
        vn, vd, un, ud = un, ud, vn * ud ** m, vd * un ** m
        g_v, g_u = gcd(vn, vd), gcd(un, ud)
        vn, vd, un, ud = vn // g_v, vd // g_v, un // g_u, ud // g_u
    return terms


CF_TERMS = cf_log2_3(10)
checker.check('CF prefix: CF(log2 3) = [1;1,1,2,2,3,1,5,2,23] by '
              'exact integer power comparisons',
              CF_TERMS == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23])

convergent_list = []
h0, h1, q0, q1 = 1, CF_TERMS[0], 0, 1
convergent_list.append((h1, q1))
for a in CF_TERMS[1:]:
    h0, h1 = h1, a * h1 + h0
    q0, q1 = q1, a * q1 + q0
    convergent_list.append((h1, q1))
checker.check('CF convergents: the ten certified convergents are '
              '1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306, '
              '1054/665, 24727/15601',
              convergent_list == [(1, 1), (2, 1), (3, 2), (8, 5),
                                  (19, 12), (65, 41), (84, 53),
                                  (485, 306), (1054, 665),
                                  (24727, 15601)])
checker.check('CF committed enclosure by integer powers: 3^53 > 2^84 '
              'and 3^306 < 2^485 (84/53 < L3 < 485/306)',
              3 ** 53 > 1 << 84 and 3 ** 306 < 1 << 485)

flags = [3 ** k > (1 << p) for (p, k) in convergent_list]
checker.check('CF rung alternation: convergents alternate around L3 '
              '(supercritical iff 3^k > 2^p)',
              all(flags[i] != flags[i + 1] for i in range(9))
              and flags[0] and flags[2])

D_8453 = 3 ** 53 - (1 << 84)
D_1054 = 3 ** 665 - (1 << 1054)
checker.check('CF rung D exact: D(1,1) = D(3,2) = 1, '
              'D(19,12) = 7153, D(84,53) 76 bits, '
              'D(1054,665) 1040 bits',
              3 - 2 == 1 and 9 - 8 == 1 and 3 ** 12 - (1 << 19) == 7153
              and D_8453 > 0 and D_8453.bit_length() == 76
              and D_1054 > 0 and D_1054.bit_length() == 1040)
checker.check('CF rung 0: the all-ones word has core -1 and floor '
              'x >= 2^R - 1 (climb anchor family x == -1 mod 2^t)',
              core((1,)) == -1
              and all(word_class((1,) * r) == (1 << r) - 1
                      for r in range(1, 12)))

# ---------------------------------------------------------------
# 5. Theorem Z: mechanical word, per-scale kill table.
# ---------------------------------------------------------------
MECH_L = max(Z_LENGTHS)
mechanical = []
e_prev, power3, power2 = 0, 1, 1
for n in range(1, MECH_L + 1):
    power2 *= 2
    e = e_prev
    while power3 * 3 <= power2:
        power3 *= 3
        e += 1
    mechanical.append(e - e_prev)
    e_prev = e
ones_total = sum(mechanical)
checker.check('Z mechanical word: letters in {0, 1} and '
              'ones(N) = e(N) exactly (3^ones <= 2^N < 3^{ones+1}) '
              f'at N = {MECH_L}',
              all(b in (0, 1) for b in mechanical)
              and 3 ** ones_total <= (1 << MECH_L)
              and 3 ** (ones_total + 1) > (1 << MECH_L))

mech_bits = 0
for i, b in enumerate(mechanical):
    if b:
        mech_bits |= 1 << i


def phase_defect_counts(profile, length):
    p = len(profile)
    reps = (length + p) // p + 1
    profile_bits = 0
    for i, b in enumerate(profile * reps):
        if b:
            profile_bits |= 1 << i
    mask = (1 << length) - 1
    window = mech_bits & mask
    return [((profile_bits >> phase) & mask ^ window).bit_count()
            for phase in range(p)]


RUNGS = [(3, 2), (19, 12), (84, 53), (1054, 665)]
kill_cells = set()
for (p, k) in RUNGS:
    profile = christoffel(p, k)
    _, _, d, _ = profile_constants(profile)
    c_phase = [affine(rot)[1] for rot in rotations(profile)]
    for b0 in (60, 180, 1000):
        big_x = 1 << b0
        for length in Z_LENGTHS:
            defect_vector = phase_defect_counts(profile, length)
            for phase, defects in enumerate(defect_vector):
                base = d * big_x + c_phase[phase]
                # cheap necessary precheck before the big power
                if (defects + 1) * (base.bit_length() - 1) \
                        >= length - defects:
                    continue
                if 1 << (length - defects) > base ** (defects + 1):
                    kill_cells.add((p, k, b0, length))
                    break

expected_kills = {(84, 53, 60, 600)} \
    | {(1054, 665, 60, length) for length in
       (2400, 4200, 12000, 18000, 26000) if length <= MECH_L} \
    | {(1054, 665, b0, length) for b0 in (180, 1000) for length in
       (4200, 12000, 18000, 26000) if length <= MECH_L}
checker.check('Z kill table: certified kill cells reproduced exactly '
              f'(lengths {Z_LENGTHS}; {len(expected_kills)} cells, '
              'incl. all four kernel-delivered cells (600,60), '
              '(2400,60), (4200,180), (4200,1000))',
              kill_cells == expected_kills
              and {(84, 53, 60, 600), (1054, 665, 60, 2400),
                   (1054, 665, 180, 4200),
                   (1054, 665, 1000, 4200)} <= kill_cells)
checker.check('Z coarse rungs: (3,2) and (19,12) never fire',
              not any(cell[:2] in [(3, 2), (19, 12)]
                      for cell in kill_cells))

profile32 = christoffel(3, 2)
min_defects_32 = min(phase_defect_counts(profile32, 4200))
ones_gap = abs(2 * 4200 // 3 - sum(mechanical[:4200]))
checker.check('Z (3,2) supply is linear (positive density gap): '
              f'min defects {min_defects_32} >= ones-gap {ones_gap} '
              '> 140 at L = 4200',
              min_defects_32 >= ones_gap > 140)

profile8453 = christoffel(84, 53)
ok = True
tracked = []
for length in [cell for cell in (2400, 4200, 12000) if cell <= MECH_L]:
    observed = min(phase_defect_counts(profile8453, length))
    predicted = length * length // (2 * 84 * 485)   # display only
    tracked.append((length, observed, predicted))
    # strict factor 2 of the exact rational L^2/(2*84*485): the
    # former +4 slop and floor division never decided an outcome
    denom = 2 * 84 * 485
    ok &= (length * length <= 2 * observed * denom
           and observed * denom <= 2 * length * length)
checker.check('Z three-distance datum: (84,53) defect supply within '
              f'a strict factor 2 of L^2/(2*84*485), exact rationals '
              f'({tracked})', ok)

# ---------------------------------------------------------------
# 6. Sign asymmetry at the subcritical rungs.
# ---------------------------------------------------------------
W85 = christoffel(8, 5)
k85, c85 = affine(W85)
x85 = word_class(W85)
x85_next = (3 ** 5 * x85 + c85) >> 8
w85_double = W85 + W85
x85_2 = word_class(w85_double)
k85_2, c85_2 = affine(w85_double)
x85_2_next = (3 ** 10 * x85_2 + c85_2) >> 16
checker.check('S subcritical rung (8,5): D\' = 2^8 - 3^5 = 13, '
              'Christoffel core 842/13 POSITIVE; minimal class '
              'member 242 descends to 233 in one block, and the '
              'two-block member 5106 descends to 4607',
              (1 << 8) - 3 ** 5 == 13 and core(W85) == Fraction(842, 13)
              and x85 == 242 and word_of(242, 8) == W85
              and (3 ** 5 * 242 + c85) % 256 == 0 and x85_next == 233
              and x85 > x85_next
              and x85_2 == 5106 and word_of(5106, 16) == w85_double
              and x85_2_next == 4607 and x85_2 > x85_2_next)

W1912 = christoffel(19, 12)
d1912 = 3 ** 12 - (1 << 19)
r1912 = word_class(W1912 + W1912)
x1912 = r1912 if r1912 > 0 else 1 << 38
checker.check('S straddle: the minimal (19,12)^2 sustainer obeys '
              'D x + c >= 2^38 (floor side) while the (8,5)^2 '
              'sustainer exists small (descent side)',
              d1912 * x1912 + affine(W1912 + W1912)[1] >= 1 << 38
              and word_of(x1912, 38) == W1912 + W1912
              and x85_2 < 1 << 13
              and all(core(rot) > 0 for rot in rotations(W85)))

# ---------------------------------------------------------------
# 7. Hygiene: two independent evaluators.
# ---------------------------------------------------------------
ok = True
for x in list(range(1, 200)) + [(1 << 60) - 5, (1 << 60) + 1]:
    ok &= word_of(x, 40) == residue_word(x % (1 << 40), 40, 40)
checker.check('Hygiene: direct big-integer orbit and residue stepper '
              'agree (independent implementations, sample sweep + '
              'two ~2^60 points)', ok)

sys.exit(checker.finish())
