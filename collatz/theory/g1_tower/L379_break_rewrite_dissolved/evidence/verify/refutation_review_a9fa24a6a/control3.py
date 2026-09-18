#!/usr/bin/env python3
"""Evidence for L379 (THEOREM U dissolves the break rewrite).

What this checks
----------------
1. THEOREM U exhaustively on both lanes (all odd anchors below the
   cap): the unified hop identity m'*2^(d'+v) = 3^d*m + (2^v - 1)
   (carry negated on the twin lane), v_2-exactness, the factor
   window 1 + 1/(2x'+1) <= f < 1 + 1/x' with LEFT equality iff
   tight (twin: right equality iff tight), and raw-map faithfulness
   (the hop equals d odd steps then v even steps of the raw
   shortcut map).
2. LEMMA A-dagger on chains harvested from raw T-orbits: the
   general telescope m_W 2^A = 3^D m_0 + C with the explicit
   positive carry pile, the index identity
   A = D - d_0 + d_W + W + X, the sharp per-hop carry bound
   (2^{v_i} - 1) x_{i+1} < 3^{d_i} m_i, and the R-dagger budget
   split (tight hops attain the window's left endpoint exactly:
   3^{d_i} m_i = 2 x_{i+1} + 1).
3. Cycle ledgers, exact: the trivial plus cycle and both twin
   witnesses (5-cycle and the break-crossing 17-cycle with depths
   {4, 3}, closure 2^11 = 3^7 - 139): the exact pinch
   2^A = 3^D P, the plus/twin sign of P, the S-dagger window on
   both sides, and deficit pinning firing on both twin witnesses
   (X = floor(D(L3-1)) - W, floor stable across the L3 bracket).
4. Hand certificates: 3^50 > 2^79 (so 2 L3 - 3 > 4/25),
   3^53 > 2^84, 3^12 > 2^19 (plus mean depth < 12/7),
   3^41 < 2^65 (twin mean-depth repair 41/24), 2^11 < 3^7,
   2^3 < 3^2, and the depth-1 duty ratio
   (12 L3 - 19)/(6 L3 - 6) > 1/186 via 3^2226 > 2^3528.
5. THEOREM K-dagger census: the complete list of all-deep first
   mantissa returns with x_0 below 2*10^6 (--quick: 2^16) is
   x_0 = 3, 23, 39, 5631 with negative spikes -1/-2/-1/-5 paid by
   X = 2/3/2/14; every witness satisfies the K-dagger ledger
   (certified against the upper L3 bracket), and the break-coset
   congruence 2^{v_i} x_{i+1} = -1 (mod 3^{d_i}) holds at every
   break of every witness chain.
6. THEOREM C1-dagger / E2 thresholds: the criterion
   (2^d - 1) d ln2 >= 57 Q^2 has certified minima d*_gen = 80/120/
   199/331/662 at fences Q = 10^12/10^18/10^30/10^50/10^100 (pass
   at d*, fail at d* - 1), and the tight criterion d 3^d ln2 >=
   57 Q^2 has minima 51/418 at 10^12/10^100.
7. THEOREM E1: E1a (512t - 1 >= 511t for t >= 1, boundary equality
   at t = 1), E1b (9 * 511 * ln2 > 360), and the exact
   minimal-hypothesis grid: at each grid D the minimal integer
   depth delta with 2^{10(delta-9)} >= D^143 satisfies the kill
   inequality (delta (2^delta - 1))^10 ln2^10 > 360^10 D^143
   (10th-power exact comparisons, no floats).
8. THEOREM E3: 6 * 729 * ln2 > 3000 > 360 and the analogous
   3-adic grid with 3^{10(d-6)} >= D^143.
9. LEMMA L-dagger: the realization constructor as deterministic
   2-adic lifting for an all-depth-2 word with W = 10, D = 20,
   deficit X = 18 (S-dagger demand only ~1.7): two class
   representatives run forward on the raw map realize the word
   with EXACT valuations, and their m_W agree mod 2*3^20 (one
   class).
10. The mantissa-1 fiber: v_2(3^d - 1) = 1 (d odd) / 2 + v_2(d)
    (d even) up to the cap, and (3^d - 1)/2^{v_2} is a Mersenne
    number only for d in {1, 2}.
11. The small-word cycle census (Mersenne-carry word criterion):
    over all cyclic (d, v) words with W <= 3, entries <= 6, the
    telescope rational C/(2^A - 3^D) is a positive odd integer
    exactly on the all-(1,1) words (the trivial cycle's
    rotations), each realized and closing on the raw map.
12. Negative controls with teeth: a fake carry 2^v + 1 breaks the
    hop identity, and a fake EIM constant 3600 breaks E1b.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~2 s full (the 2*10^6 census and the exhaustive 2^19 lane
sweep dominate), ~0.2 s --quick.
"""

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser, v2
from tools.core.exactlog import log2_enclosure

arguments = evidence_parser(
    'Verify L379: THEOREM U + window exhaustively on both lanes, the '
    'dagger promotions on real orbits and exact cycles, the K-dagger '
    'census with coset congruences, the 80/662 and 51/418 threshold '
    'minima, the E1/E2/E3 splices, and the realization constructor.'
).parse_args()
checker = Checker()

U_CAP = 2**14 if arguments.quick else 2**19
CENSUS_CAP = 2**16 if arguments.quick else 2 * 10**6
SEED_CAP = 2001 if arguments.quick else 12001
LTE_CAP = 128 if arguments.quick else 1024
MERSENNE_CAP = 100 if arguments.quick else 600

# certified constants ------------------------------------------------------
lo3, hi3 = log2_enclosure(3, 800)                       # L3 brackets
ln2_lo = sum(Fraction(1, k * 2**k) for k in range(1, 121))
ln2_hi = ln2_lo + Fraction(1, 121 * 2**120)

S = 320
ONE = 1 << S
L3LO = (lo3.numerator << S) // lo3.denominator          # floor scaling
L3HI = -((-hi3.numerator << S) // hi3.denominator)      # ceil scaling
LN2LO = (ln2_lo.numerator << S) // ln2_lo.denominator
LN2HI = -((-ln2_hi.numerator << S) // ln2_hi.denominator)


def hop_plus(x):
    """One plus-lane hop from odd anchor x: (d, m, v, x_next)."""
    d = v2(x + 1)
    m = (x + 1) >> d
    even = 3**d * m - 1
    v = v2(even)
    return d, m, v, even >> v


def hop_twin(x):
    """One twin-lane (3x-1) hop from odd anchor x != 1."""
    d = v2(x - 1)
    m = (x - 1) >> d
    even = 3**d * m + 1
    v = v2(even)
    return d, m, v, even >> v


def t_orbit_hop(x, d, v, twin=False):
    """Raw shortcut-map check: d odd steps then v even steps from x."""
    for _ in range(d):
        if x % 2 == 0:
            return None
        x = (3 * x - 1) // 2 if twin else (3 * x + 1) // 2
    for _ in range(v):
        if x % 2 == 1:
            return None
        x //= 2
    return x if x % 2 == 1 else None


# 1. THEOREM U exhaustively, both lanes ------------------------------------
bad = 0
for x in range(1, U_CAP, 2):
    d, m, v, x_next = hop_plus(x)
    d2 = v2(x_next + 1)
    m2 = (x_next + 1) >> d2
    if m2 * 2**(d2 + v) != 3**d * m + 2**v + 1:
        bad += 1
    num, den = 2**v - 1, 3**d * m       # f - 1 = num/den, window checks
    if not (num * (2 * x_next + 1) >= den and num * x_next < den):
        bad += 1
    if (num * (2 * x_next + 1) == den) != (v == 1):
        bad += 1
    if t_orbit_hop(x, d, v) != x_next:
        bad += 1
    if x == 1:
        continue
    d, m, v, x_next = hop_twin(x)
    if t_orbit_hop(x, d, v, twin=True) != x_next:
        bad += 1
    if x_next == 1:                     # pole: anchor form undefined there
        continue
    d2 = v2(x_next - 1)
    m2 = (x_next - 1) >> d2
    if m2 * 2**(d2 + v) != 3**d * m - (2**v - 1):
        bad += 1
    num, den = 2**v - 1, 3**d * m       # twin: 1 - 1/x' < f <= 1 - 1/(2x'-1)
    if not (num * (2 * x_next - 1) >= den and num * x_next < den):
        bad += 1
    if (num * (2 * x_next - 1) == den) != (v == 1):
        bad += 1
checker.check(f'THEOREM U + window + equality + raw-map faithfulness, '
              f'exhaustive both lanes below {U_CAP}', bad == 0)

# 2. LEMMA A-dagger + R-dagger budget on harvested chains ------------------
chains = 0
bad = 0
for seed in range(3, SEED_CAP, 2):
    xs, ds, ms, vs = [seed], [], [], []
    x = seed
    for _ in range(30):
        if x == 1:
            break
        d, m, v, x_next = hop_plus(x)
        ds.append(d)
        ms.append(m)
        vs.append(v)
        xs.append(x_next)
        x = x_next
    W = len(ds)
    if W < 2:
        continue
    chains += 1
    d_end = v2(xs[-1] + 1)
    m_end = (xs[-1] + 1) >> d_end
    D = sum(ds)
    X = sum(v - 1 for v in vs)
    A = sum(ds[1:]) + d_end + sum(vs)
    if A != D - ds[0] + d_end + W + X:
        bad += 1
    D_partial, A_partial, C = 0, 0, 0
    for i in range(W):
        D_partial += ds[i]
        C += 3**(D - D_partial) * 2**A_partial * (2**vs[i] - 1)
        A_partial += (ds[i + 1] if i + 1 < W else d_end) + vs[i]
    if m_end * 2**A != 3**D * ms[0] + C or C <= 0:
        bad += 1
    for i in range(W):
        if (2**vs[i] - 1) * xs[i + 1] >= 3**ds[i] * ms[i]:
            bad += 1                    # sharp carry bound (arrival anchor)
        if vs[i] == 1 and 3**ds[i] * ms[i] != 2 * xs[i + 1] + 1:
            bad += 1                    # tight = left endpoint exactly
checker.check(f'LEMMA A-dagger (telescope, index identity, C > 0, sharp '
              f'carry bound) + R-dagger budget split on {chains} chains '
              'from raw T-orbits', bad == 0 and chains > 100)

# 3. exact cycle ledgers ---------------------------------------------------
def cycle_data(anchors, twin=False):
    """Exact (ok, W, D, X, A, P) for a cycle given its anchor list."""
    W = len(anchors)
    D = X = A = 0
    P = Fraction(1)
    ok = True
    for i, x in enumerate(anchors):
        d, m, v, x_next = hop_twin(x) if twin else hop_plus(x)
        if x_next != anchors[(i + 1) % W]:
            ok = False
        D += d
        X += v - 1
        A += v
        sign = -1 if twin else 1
        P *= Fraction(3**d * m + sign * (2**v - 1), 3**d * m)
    A += D                              # on a cycle sum d_{i+1} = D
    return ok, W, D, X, A, P

ok1, W1, D1, X1, A1, P1 = cycle_data([1])
ok5, W5, D5, X5, A5, P5 = cycle_data([5], twin=True)
ok17, W17, D17, X17, A17, P17 = cycle_data([17, 41], twin=True)
checker.check('cycle decompositions exact: trivial plus (W,D,X)=(1,1,0); '
              'twin 5-cycle (1,2,0); twin 17-cycle (2,7,2) with depths '
              '{4,3} and one break',
              ok1 and (W1, D1, X1) == (1, 1, 0)
              and ok5 and (W5, D5, X5) == (1, 2, 0)
              and ok17 and (W17, D17, X17) == (2, 7, 2)
              and v2(17 - 1) == 4 and v2(41 - 1) == 3)
checker.check('exact pinch 2^A = 3^D P on all three cycles; P > 1 on the '
              'plus lane, P < 1 on the twin lane; 17-cycle closure '
              '2^11 = 3^7 - 139',
              2**A1 == 3**D1 * P1 and P1 > 1
              and 2**A5 == 3**D5 * P5 and P5 < 1
              and 2**A17 == 3**D17 * P17 and P17 < 1
              and A17 == 11 and 2**11 == 3**7 - 139)
checker.check('S-dagger window: plus W+X > D(L3-1) via 2^A > 3^D with '
              'log2 P < sum log2(1+1/x_i) (P < 2 on the trivial cycle); '
              'twin flip W+X < D(L3-1) on both witnesses',
              2**A1 > 3**D1 and P1 < 2
              and 2**A5 < 3**D5 and 2**A17 < 3**D17)

def floor_pin(D, scaled_l3):
    """floor(D (L3 - 1)) from a scaled L3 bracket endpoint."""
    return (D * (scaled_l3 - ONE)) >> S

pin5 = floor_pin(D5, L3LO) == floor_pin(D5, L3HI) == X5 + W5
pin17 = floor_pin(D17, L3LO) == floor_pin(D17, L3HI) == X17 + W17
hyp = 5 * LN2LO >= W5 * ONE and 17 * LN2LO >= W17 * ONE
checker.check('deficit pinning fires on both twin witnesses: '
              'X = floor(D(L3-1)) - W (5-cycle: 0; 17-cycle: 2), floor '
              'stable across the bracket, hypothesis x_min >= W/ln2 holds',
              pin5 and pin17 and hyp)

# 4. hand certificates -----------------------------------------------------
checker.check('certificates: 3^50 > 2^79 (2L3-3 > 4/25), 3^53 > 2^84, '
              '3^12 > 2^19 (plus mean depth < 12/7), 3^41 < 2^65 (twin '
              'repair 41/24), 2^11 < 3^7, 2^3 < 3^2, and depth-1 duty '
              'ratio > 1/186 via 3^2226 > 2^3528',
              3**50 > 2**79 and 3**53 > 2**84 and 3**12 > 2**19
              and 3**41 < 2**65 and 2**11 < 3**7 and 2**3 < 3**2
              and 3**2226 > 2**3528)

# 5. K-dagger census: all-deep first mantissa returns ----------------------
witnesses = {}
for x0 in range(3, CENSUS_CAP, 4):          # depth >= 2 iff x = 3 mod 4
    m0 = (x0 + 1) >> v2(x0 + 1)
    x, chain = x0, []
    all_deep = True
    for _ in range(200):
        d, m, v, x_next = hop_plus(x)
        if chain and d < 2:                 # source depth broke all-deep
            all_deep = False
            break
        chain.append((d, m, v, x_next))
        m_next = (x_next + 1) >> v2(x_next + 1)
        if m_next == m0:                    # return test BEFORE the x = 1
            break                           # cutoff (the F5 lesson)
        if x_next == 1:
            all_deep = False
            break
        x = x_next
    else:
        all_deep = False
    if not all_deep or not chain:
        continue
    D = sum(c[0] for c in chain)
    X = sum(c[2] - 1 for c in chain)
    spike = v2(chain[-1][3] + 1) - v2(x0 + 1)
    witnesses[x0] = (D, X, spike, chain)
expected = {3: (2, -1), 23: (3, -2), 39: (2, -1), 5631: (14, -5)}
census_ok = set(witnesses) == set(expected) and all(
    (witnesses[x0][1], witnesses[x0][2]) == expected[x0] for x0 in expected)
ledger_ok = coset_ok = True
for x0, (D, X, spike, chain) in witnesses.items():
    # K-dagger ledger (d_W - d_0) + X > D(L3 - 3/2): certify against the
    # UPPER bracket so the true inequality follows
    if (spike + X) * 2 * ONE <= D * (2 * L3HI - 3 * ONE):
        ledger_ok = False
    for d, m, v, x_next in chain:
        if v >= 2 and (2**v * x_next + 1) % 3**d != 0:
            coset_ok = False
checker.check(f'K-dagger census below {CENSUS_CAP}: all-deep first returns '
              'exactly {3, 23, 39, 5631} with spikes -1/-2/-1/-5 and '
              'X = 2/3/2/14', census_ok)
checker.check('every witness pays the K-dagger ledger '
              "(d_W - d_0) + X > D(L3 - 3/2), and the break-coset "
              "congruence 2^v x' = -1 (mod 3^d) holds at every break",
              ledger_ok and coset_ok)

# 6. threshold minima ------------------------------------------------------
def crit(lhs_unit, Q):
    """lhs_unit * ln2 >= 57 Q^2, certified both ways by the bracket."""
    return (lhs_unit * LN2LO >= 57 * Q * Q * ONE,
            lhs_unit * LN2HI < 57 * Q * Q * ONE)

fences = [(10**12, 80), (10**18, 120), (10**30, 199), (10**50, 331),
          (10**100, 662)]
gen_ok = all(crit((2**d - 1) * d, Q)[0] and crit((2**(d - 1) - 1) * (d - 1),
             Q)[1] for Q, d in fences)
tight_ok = all(crit(3**d * d, Q)[0] and crit(3**(d - 1) * (d - 1), Q)[1]
               for Q, d in [(10**12, 51), (10**100, 418)])
checker.check('C1-dagger/E2 general thresholds criterion-exact: d*_gen = '
              '80/120/199/331/662 at 10^12/10^18/10^30/10^50/10^100 '
              '(pass at d*, fail at d*-1)', gen_ok)
checker.check('tight-stratum thresholds criterion-exact: 51 at 10^12, '
              '418 at 10^100', tight_ok)

# 7. THEOREM E1 ------------------------------------------------------------
e1a = all(512 * t - 1 >= 511 * t for t in (1, 2, 10**6)) and \
    512 * 1 - 1 == 511 * 1
e1b = 9 * 511 * LN2LO > 360 * ONE
grid = [10**k for k in range(1, 13)] + [3**37]
e1_grid_ok = True
for Dv in grid:
    target = Dv**143
    delta = 9
    while 2**(10 * (delta - 9)) < target:
        delta += 1
    if delta > 9 and 2**(10 * (delta - 10)) >= target:      # minimality
        e1_grid_ok = False
    if (delta * (2**delta - 1))**10 * LN2LO**10 <= \
            360**10 * target * ONE**10:
        e1_grid_ok = False
checker.check('E1: E1a exact with boundary equality at t = 1, E1b '
              '9*511*ln2 > 360, and the kill inequality at the minimal '
              f'hypothesis depth on all {len(grid)} grid points '
              '(10th-power exact)', e1a and e1b and e1_grid_ok)

# 8. THEOREM E3 ------------------------------------------------------------
e3b = 6 * 729 * LN2LO > 3000 * ONE
e3_grid_ok = True
for Dv in grid:
    target = Dv**143
    d = 6
    while 3**(10 * (d - 6)) < target:
        d += 1
    if (d * 3**d)**10 * LN2LO**10 <= 360**10 * target * ONE**10:
        e3_grid_ok = False
checker.check('E3: 6*729*ln2 > 3000 > 360 and the 3-adic kill grid',
              e3b and e3_grid_ok)

# 9. LEMMA L-dagger realization --------------------------------------------
def realize(ds, vs):
    """Deterministic 2-adic lifting for the exact (d, v) word.

    ds has W+1 depths, vs has W valuations. Returns (m_0 residue,
    modulus). Each adjustment is a multiple of 2^{e_i}, which cannot
    disturb conditions already fixed (their moduli divide 2^{e_i}),
    and every while-loop strictly raises the fixed 2-adic prefix, so
    the lifting terminates.
    """
    W = len(vs)
    M = 1

    def walk(i):
        x = 2**ds[0] * M - 1
        for _ in range(i):
            x = hop_plus(x)[3]
        return x

    for i in range(W):
        e_i = sum(vs[k] + ds[k + 1] for k in range(i))
        while True:
            m = (walk(i) + 1) >> ds[i]
            Y = 3**ds[i] * m - 1
            if v2(Y) == vs[i]:
                break
            M += 2**(min(v2(Y), vs[i]) + e_i)
        while True:
            m = (walk(i) + 1) >> ds[i]
            Z = ((3**ds[i] * m - 1) >> vs[i]) + 1
            if v2(Z) == ds[i + 1]:
                break
            M += 2**(min(v2(Z), ds[i + 1]) + e_i + vs[i])
    modulus = 2**(sum(vs) + sum(ds[1:]) + 1)
    return M % modulus, modulus

word_ds = [2] * 11                          # W = 10 hops, terminal depth 2
word_vs = [3] * 8 + [2] * 2                 # X = 18 on D = 20
r, mod = realize(word_ds, word_vs)
l_ok = True
mws = []
for m0 in (r, r + mod):
    x = 2**word_ds[0] * m0 - 1
    for i in range(10):
        d, m, v, x_next = hop_plus(x)
        if d != word_ds[i] or v != word_vs[i]:
            l_ok = False
        x = x_next
    if v2(x + 1) != word_ds[10]:
        l_ok = False
    mws.append((x + 1) >> v2(x + 1))
l_ok = l_ok and sum(v - 1 for v in word_vs) == 18 and sum(word_ds[:10]) == 20 \
    and (mws[0] - mws[1]) % (2 * 3**20) == 0
checker.check('L-dagger: the all-depth-2 word with W = 10, D = 20, X = 18 '
              'is realized with exact valuations by two representatives of '
              'one odd class; their m_W agree mod 2*3^20', l_ok)

# 10. mantissa-1 fiber -----------------------------------------------------
lte_ok = all(v2(3**d - 1) == (1 if d % 2 else 2 + v2(d))
             for d in range(1, LTE_CAP))
mersenne_hits = []
for d in range(1, MERSENNE_CAP):
    y = (3**d - 1) >> v2(3**d - 1)
    if (y + 1) & y == 0:                    # y is Mersenne
        mersenne_hits.append(d)
checker.check(f'mantissa-1 fiber: v_2(3^d - 1) LTE formula to {LTE_CAP}, '
              f'Mersenne closure exactly d in {{1, 2}} to {MERSENNE_CAP}',
              lte_ok and mersenne_hits == [1, 2])

# 11. small-word cycle census ----------------------------------------------
def word_m0(ds, vs):
    """Telescope numerator C and denominator 2^A - 3^D for a cyclic word."""
    W = len(ds)
    D, X = sum(ds), sum(v - 1 for v in vs)
    A = D + W + X
    D_partial, A_partial, C = 0, 0, 0
    for i in range(W):
        D_partial += ds[i]
        C += 3**(D - D_partial) * 2**A_partial * (2**vs[i] - 1)
        A_partial += ds[(i + 1) % W] + vs[i]
    return C, 2**A - 3**D

survivors = []
for W in (1, 2, 3):
    for ds in product(range(1, 7), repeat=W):
        for vs in product(range(1, 7), repeat=W):
            C, denom = word_m0(list(ds), list(vs))
            if denom <= 0 or C % denom:
                continue
            m0 = C // denom
            if m0 <= 0 or m0 % 2 == 0:
                continue
            x = x_start = 2**ds[0] * m0 - 1
            good = True
            for i in range(W):
                d, m, v, x_next = hop_plus(x)
                if d != ds[i] or v != vs[i]:
                    good = False
                    break
                x = x_next
            if good and x == x_start:
                survivors.append((ds, vs, m0))
census_words_ok = len(survivors) == 3 and all(
    set(ds) == {1} and set(vs) == {1} and m0 == 1
    for ds, vs, m0 in survivors)
checker.check('small-word cycle census (W <= 3, entries <= 6): the '
              'telescope rational is a positive odd integer exactly on '
              'the all-(1,1) words, realizer m = 1 (the trivial cycle)',
              census_words_ok)

# 12. negative controls ----------------------------------------------------
d, m, v, x_next = hop_plus(7)
fake_identity = ((x_next + 1) >> v2(x_next + 1)) * \
    2**(v2(x_next + 1) + v) == 3**d * m + 2**v + 1
fake_e1b = 9 * 511 * LN2HI > 3600 * ONE
checker.check('negative controls: the fake carry 2^v + 1 breaks the hop '
              'identity, and a fake EIM constant 3600 breaks E1b',
              not fake_identity and not fake_e1b)

sys.exit(checker.finish())
