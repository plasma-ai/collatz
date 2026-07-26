#!/usr/bin/env python3
"""Machine evidence for L380 (THEOREM ND + price atlas + twin rigidity).

What this checks (exit 0 = all green):
  1. the certificate battery C1/C5/C6/C8 and the strong ND-B majorant
     certificate P_up^72 < 2^35 with its 2^34 sharpness (P_up built
     exactly: 61 head factors + Weierstrass tail);
  2. the exact-rational LP assembly of _proof.md sec 6: the c_A
     brackets (576/95, 744/95), the -9 Dd-coefficient collapse, the
     corner margins 46/15 (= 874/285) and 1819/285, the N_2 slope
     6971/285, the consistent-ends second-assembly margin 1378/285,
     and the Dd <= 0 completion constants;
  3. anchor pairs harvested from real T-orbits under the claim's
     pd/suffix-min convention: V-0 and the per-step ledger as exact
     integer identities, the endpoint bracket, THEOREM ND, the
     consumed climb input C_s >= 3d - 4 with the full LEMMA ND-A
     conclusion chain at every Dd >= 1 pair, LEMMA ND-B's leg
     structure (4/5-decay, y_last >= 15, per-leg product <= P_up),
     and the gated form X-2' at every pair;
  4. the recorded gap-regime witness x_0 = 48314527 walked step by
     step (Dd = 4, O = 15, E_1 = 3, N_2 = 1, A_2 = 8, margin 2613);
  5. the E-7 rigidity line: plus positivity and the twin equality
     case (2, 1) unique over a scan, plus the exhaustive deep-top
     box walk under the tight-inclusive anchor hop map — zero
     in-box cycles (quick B(28,14); default B(40,18); --full the
     recorded B(64,22), 132,120,576 states);
  6. the break-inclusive twin cycle census to V <= 600: exactly the
     5-cycle and the 17-cycle (7 odd / 4 even steps,
     N = 11 = floor(7 log2 3));
  7. the recorded twin Dd = 3 scope witnesses walked end to end:
     x_0 = 25104713858611985 and its class siblings x_0 + 2^57,
     x_0 + 3 2^57 each carry consecutive qualifying twin anchors
     (0, 25) with (O, E_0, E_1, N_2, A_2) = (17, 0, 7, 1, 7),
     v_s = 4, v_q = 1, Dd = 3, the naked twin rate genuinely
     violated (41 A_2 = 287 <= 289 = 17 O) inside the priced
     surviving corner 8 (E_0 + N_2) <= 3 Dd — the Dd <= 2 twin
     scope is sharp;
  8. atlas spot certificates: 228 * 14431 = 3290268, the 2^341/2^342
     fence-death compares with sharpness, the PN brackets
     (L3 - 3/2 > 1/12 and > 849/10000), the A3 density sums 247 and
     55, the 3-adic sheet exclusion, the twin spike constant
     log2(13/12) > 1/9;
  9. negative controls: a fake rate the witness must violate and a
     planted ledger defect that must break the exact identity.

Expected runtime: ~2 s default, ~0.3 s --quick, ~45 s --full (the
full box walk is the recorded 132M-state computation). Deterministic.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

parser = evidence_parser(__doc__)
parser.add_argument('--full', action='store_true',
                    help='walk the recorded B(64,22) box (~10 min)')
arguments = parser.parse_args()
checker = Checker()

lo3, hi3 = log2_enclosure(3, 800)          # certified L3 brackets
L3LO, L3HI = Fraction(64, 41), Fraction(65, 41)   # C1 form

# 1. certificates ---------------------------------------------------------
c1 = 2**64 < 3**41 < 2**65
c5 = 14**24 < 8 * 13**24
c6 = 20**24 < 2**15 * 13**24
c8 = 2**281 < 15**72
checker.check('certificates C1 (3^41 brackets), C5 (14^24 bridge), '
              'C6 (20^24 climb descent), C8 (16/15 eps cap)',
              c1 and c5 and c6 and c8 and lo3 > L3LO and hi3 < L3HI)

head = Fraction(1)
for j in range(61):
    head *= 1 + Fraction(4, 5)**j / 15
P_UP = head / (1 - Fraction(4, 5)**61 / 3)
checker.check('strong ND-B certificate P_up^72 < 2^35, sharp (> 2^34)',
              P_UP**72 < 2**35 and P_UP**72 > 2**34)

# 2. the LP assembly, exact -----------------------------------------------
def assembly(l3):
    """The sec-6 coefficient chain at a rational stand-in l3."""
    beta = 39 - 24 * l3
    r = Fraction(285, 576) * (15 - beta)
    e1c = 9 + beta - r                     # E_1 coefficient after (i)
    ca = Fraction(576, 285) * e1c          # A_2 coefficient after (ii)
    dd_after = -(9 + beta - r) + (beta - r)    # the collapse
    return beta, r, e1c, ca, dd_after


ca_ends = []
collapse_ok = True
for l3 in (L3LO, L3HI, Fraction(8, 5)):    # collapse is identity in l3
    beta, r, e1c, ca, dd_after = assembly(l3)
    collapse_ok &= dd_after == -9
    if l3 in (L3LO, L3HI):
        ca_ends.append(ca)
ca_hi, ca_lo = ca_ends                     # ca decreasing in l3
checker.check('LP assembly: -9 collapse exact; c_A brackets '
              '(576/95, 744/95); E_1 coefficient >= 3 at the C1 '
              'ends (= 3 exactly at 65/41), > 3 strictly inside',
              collapse_ok and ca_lo == Fraction(576, 95)
              and ca_hi == Fraction(744, 95)
              and assembly(L3LO)[2] > 3
              and assembly(L3HI)[2] == 3
              and assembly(hi3)[2] > 3)

dd_c = 5 * ca_lo / 3 - 9                   # 21/19
n2_c = 2 * ca_lo + 24                      # 3432/95
const = ca_hi + 3                          # 1029/95
cap = Fraction(35, 3)
margin = lambda dd, n2, e0: dd_c * dd + n2_c * n2 + 24 * e0 - const \
    - cap * (n2 + 1)
checker.check('corner margins: 46/15 at (1,1,0), 1819/285 at (4,1,0); '
              'N_2 slope 6971/285 > 0; consistent-ends margin 1378/285',
              dd_c == Fraction(21, 19) and n2_c == Fraction(3432, 95)
              and const == Fraction(1029, 95)
              and margin(1, 1, 0) == Fraction(46, 15)
              and margin(1, 1, 0) == Fraction(874, 285)
              and margin(4, 1, 0) == Fraction(1819, 285)
              and n2_c - cap == Fraction(6971, 285)
              and (5 * ca_lo / 3 - 9) + (2 * ca_lo + 24)
              - (ca_lo + 3) - 2 * cap == Fraction(1378, 285))

# Dd <= 0 completion constants: r > beta at both ends; the N_2 >= 1 kill
comp_ok = all(assembly(l3)[1] > assembly(l3)[0] for l3 in (L3LO, L3HI))
n2_kill = Fraction(10296, 285) - 3 - 2 * cap    # at N_2 = 1
checker.check('Dd <= 0 completion: r > beta (both C1 ends); '
              'E_1 floor 1152/285 per N_2; N_2 = 1 margin 2791/285 > 0',
              comp_ok and 3 * Fraction(1152, 285) + 24
              == Fraction(10296, 285)
              and n2_kill == Fraction(2791, 285) and n2_kill > 0)

# 3. the orbit battery ----------------------------------------------------
def v2(n):
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v(x):
    return v2(x + 1)


def phiy(x):
    return (x + 1) ** 24 << (15 * v(x))


def phi(x):
    return x ** 24 << (15 * v(x))


INF = float('inf')


def orbit_to_one(x0, maxlen=200000):
    xs = [x0]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
        if len(xs) > maxlen:
            raise RuntimeError('orbit too long')
    return xs


def is_pd(xs, j):
    """Certified pd test. Sound: values grow by at most 3/2 per step,
    so 3 (log2 value + 1) - 2i drifts down at -(2 - 3 log2(3/2)) < 0
    per step; once 3 (bitlen + 1) - 2i <= target - 6 no future odd
    term can reach the target (the 6 covers the transient bitlen
    slack)."""
    target = 3 * v(xs[j])
    for i in range(1, len(xs) - j):
        z = xs[j + i]
        if z & 1 and 3 * v(z) - 2 * i > target:
            return False
        if 3 * ((z + 1).bit_length() + 1) - 2 * i <= target - 6:
            return True
    return True                            # orbit ended at 1: decayed


def mine_window(x0):
    """Window anchors under the claim convention (plus lane)."""
    xs = orbit_to_one(x0)
    pdidx = [k for k in range(len(xs) - 1)
             if xs[k] & 1 and xs[k] != 1 and is_pd(xs, k)]
    if not pdidx:
        return xs, []
    phis = {k: phi(xs[k]) for k in pdidx}
    best = max(phis.values())
    kpeak = min(k for k in pdidx if phis[k] == best)
    win = [k for k in pdidx if k <= kpeak]
    sufmin, cur = {}, None
    for k in reversed(win):
        cur = phis[k] if cur is None or phis[k] < cur else cur
        sufmin[k] = cur
    return xs, [k for k in win if phis[k] == sufmin[k]]


def stretch_stats(xs, s, q):
    o = e0 = e1 = n2 = a2 = 0
    for k in range(s, q):
        if xs[k] & 1:
            o += 1
        else:
            dv = v(xs[k + 1])
            if dv == 0:
                e0 += 1
            elif dv == 1:
                e1 += 1
            else:
                n2 += 1
                a2 += dv
    return o, e0, e1, n2, a2


def c_s_repay(xs, s, d):
    """(C_s, k*): sup of 3 v(x_k) - 2(k - s) over odd k >= s + d."""
    best, kstar = None, None
    for k in range(s + d, len(xs)):
        if xs[k] & 1:
            t = 3 * v(xs[k]) - 2 * (k - s)
            if best is None or t > best:
                best, kstar = t, k
    return best, kstar


SEEDS = [27, 255, 447, 639, 703, 1819, 4255, 4591, 9663, 20895,
         26623, 31911, 60975, 77671, 113383, 138367, 159487, 270271,
         665215, 704511, 837799, 48314527]
SEEDS += [(m << d) - 1 for d in range(2, 13) for m in (1, 3, 5, 7, 11)]

pairs = dd1_pairs = 0
ledger_ok = bracket_ok = nd_ok = v0_ok = x2_ok = True
nda_ok = ndb_ok = climb_ok = True
for x0 in sorted(set(SEEDS)):
    xs, anchors = mine_window(x0)
    for i in range(len(anchors) - 1):
        s, q = anchors[i], anchors[i + 1]
        if min(xs[s:q + 1]) < 13:
            continue
        pairs += 1
        o, e0, e1, n2, a2 = stretch_stats(xs, s, q)
        dd = v(xs[s]) - v(xs[q])
        # V-0 and THEOREM ND and X-2'
        v0_ok &= o == e1 + a2 + dd
        nd_ok &= 861 * a2 > 285 * o
        ms = (xs[s] + 1) >> v(xs[s])
        mq = (xs[q] + 1) >> v(xs[q])
        x2_ok &= 2 ** (65 * o) * ms ** 41 >= mq ** 41
        # exact per-step ledger identities (UC-1 forms)
        for k in range(s, q):
            x, xn = xs[k], xs[k + 1]
            if x & 1:
                ledger_ok &= phiy(xn) << 39 == phiy(x) * 3**24
            else:
                y = x + 1
                ledger_ok &= (phiy(xn) * y**24 << 24
                              == phiy(x) * (y + 1)**24
                              << (15 * v(xn)))
        # endpoint bracket
        bracket_ok &= 8 * phiy(xs[q]) > phiy(xs[s])
        # ND-B leg structure
        legs, cur = [], []
        for k in range(s, q):
            if not xs[k] & 1:
                cur.append(xs[k] + 1)
                if v(xs[k + 1]) >= 2:
                    legs.append(cur)
                    cur = []
        if cur:
            legs.append(cur)
        ndb_ok &= len(legs) <= n2 + 1
        for leg in legs:
            ndb_ok &= leg[-1] >= 15
            prod = Fraction(1)
            for y in leg:
                prod *= 1 + Fraction(1, y)
            for j in range(len(leg) - 1):
                ndb_ok &= 5 * leg[j + 1] <= 4 * leg[j]
            ndb_ok &= prod <= P_UP
        # the climb input and LEMMA ND-A at Dd >= 1
        if dd >= 1:
            dd1_pairs += 1
            d = v(xs[s])
            cs, kstar = c_s_repay(xs, s, d)
            climb_ok &= 3 * d - 4 <= cs <= 3 * d
            nda_ok &= q >= s + d + 1 and kstar < q
            nda_ok &= not xs[kstar - 1] & 1
            d1 = v(xs[kstar])
            nda_ok &= 3 * d1 >= 5 * d - 2 and d1 >= 3 and n2 >= 1
            nda_ok &= 3 * a2 >= 5 * dd + 3 + 6 * (n2 - 1)

checker.check(f'battery: {pairs} qualifying plus anchor pairs '
              f'({dd1_pairs} with Dd >= 1) — V-0 exact, per-step '
              'ledger exact, endpoint bracket, THEOREM ND, X-2\' at '
              'every pair',
              pairs >= 60 and dd1_pairs >= 10 and v0_ok and nd_ok
              and ledger_ok and bracket_ok and x2_ok)
checker.check('climb input C_s in [3d-4, 3d] and full LEMMA ND-A '
              'chain at every Dd >= 1 pair; ND-B legs (count, 4/5 '
              'decay, y_last >= 15, product <= P_up) at every pair',
              climb_ok and nda_ok and ndb_ok)

# 4. the recorded gap-regime witness --------------------------------------
xs, anchors = mine_window(48314527)
wit_ok = 0 in anchors and 19 in anchors and v(xs[0]) == 5 \
    and v(xs[19]) == 1
o, e0, e1, n2, a2 = stretch_stats(xs, 0, 19)
wit_ok &= (o, e0, e1, n2, a2) == (15, 0, 3, 1, 8)
wit_ok &= 861 * a2 - 285 * o == 2613
wit_ok &= a2 == -(-(5 * 5 - 2) // 3)       # exactly ND-A's floor
checker.check('witness x_0 = 48314527: anchors 0 and 19, Dd = 4, '
              '(O, E_0, E_1, N_2, A_2) = (15, 0, 3, 1, 8), margin '
              '2613, A_2 at the crossing floor',
              bool(wit_ok))

# 5. E-7 rigidity ---------------------------------------------------------
e7_ok = True
eq_cells = []
for d in range(2, 61):
    g = 3**d - 2**(d + 1)
    e7_ok &= g >= 1
    for m in range(1, 2**14, 2):
        if g * m == 1:
            eq_cells.append((d, m))
        e7_ok &= 3**d * m + 1 > 2**(d + 1) * m
checker.check('E-7 line: plus strict positivity and twin equality '
              'iff (d, m) = (2, 1), over d <= 60, m < 2^14',
              e7_ok and eq_cells == [(2, 1)])


def box_walk(V, t):
    """Exhaustive anchor-hop walk of B(V, t); returns (states, cycles).
    Hop: (v, m) -> (v'', m'') with m'' 2^{v'' + u} = 3^v m + 2^u - 1,
    u = v_2(3^v m - 1) (the tight-inclusive anchor hop of the plus
    lane). Exits: v'' = 1, v'' > V, or m'' >= 2^t."""
    NM, NV = 1 << (t - 1), V - 1
    status = bytearray(NM * NV)            # 0 unknown 1 done 2 path
    p3 = [3**k for k in range(V + 1)]
    cycles = 0
    for m0 in range(1, 1 << t, 2):
        for v0 in range(2, V + 1):
            sid = (m0 >> 1) * NV + (v0 - 2)
            if status[sid]:
                continue
            path = []
            vv, mm, cur = v0, m0, sid
            while True:
                status[cur] = 2
                path.append(cur)
                w = p3[vv] * mm - 1
                u = v2(w)
                z1 = (w >> u) + 1          # next anchor's y
                vv2 = v2(z1)
                mm2 = z1 >> vv2
                if vv2 < 2 or vv2 > V or mm2 >= (1 << t):
                    break
                nxt = (mm2 >> 1) * NV + (vv2 - 2)
                if status[nxt] == 2:
                    cycles += 1
                    break
                if status[nxt] == 1:
                    break
                vv, mm, cur = vv2, mm2, nxt
            for sid2 in path:
                status[sid2] = 1
    return NM * NV, cycles


if arguments.quick:
    V, t = 28, 14
elif arguments.full:
    V, t = 64, 22
else:
    V, t = 40, 18
n_states, n_cycles = box_walk(V, t)
expect = {(64, 22): 132120576, (40, 18): 5111808,
          (28, 14): 221184}[(V, t)]
checker.check(f'deep-top box walk B({V},{t}): {n_states} states '
              'exhaustively walked, zero in-box cycles',
              n_cycles == 0 and n_states == expect)

# 6. the twin census to V <= 600 ------------------------------------------
def Tm(x):
    return (3 * x - 1) // 2 if x & 1 else x // 2


found = set()
for n in range(3, 601, 2):
    seen, x = {}, n
    for step in range(3000):
        if x in seen:
            cyc = []
            y = x
            while True:
                cyc.append(y)
                y = Tm(y)
                if y == x:
                    break
            if max(cyc) <= 600:
                found.add(min(cyc))
            break
        seen[x] = step
        x = Tm(x)
census_ok = found == {1, 5, 17}            # the 1-chain, 5- and 17-cycle
cyc17, y = [], 17
while True:
    cyc17.append(y)
    y = Tm(y)
    if y == 17:
        break
odd17 = sum(1 for z in cyc17 if z & 1)
census_ok &= odd17 == 7 and len(cyc17) - odd17 == 4
census_ok &= 2**11 < 3**7 < 2**12          # N = 11 = floor(7 L3)
checker.check('break-inclusive twin census V <= 600: exactly the '
              '5-cycle and the 17-cycle (plus the trivial chain); '
              '17-cycle has 7 odd / 4 even, N = 11 = floor(7 L3)',
              census_ok)

# 7. the recorded twin Dd = 3 scope witnesses ------------------------------
def vt(x):
    return v2(x - 1) if x != 1 else INF


def twin_pd(xs, j):
    """Certified twin pd test; extends the orbit list in place as
    needed. Sound stopping rule: twin y = x - 1 grows by exactly 3/2
    per odd step and shrinks per even step, so 3 bitlen(y) - 2i
    drifts down and once it closes the envelope it stays closed."""
    d = vt(xs[j])
    i = 0
    while True:
        i += 1
        while len(xs) <= j + i:
            xs.append(Tm(xs[-1]))
        z = xs[j + i]
        if z == 1:
            return False
        if z & 1 and 3 * vt(z) - 2 * i > 3 * d:
            return False
        if 3 * (z - 1).bit_length() - 2 * i <= 3 * d:
            return True


def twin_window(x0):
    """Twin window anchors: the plus-lane convention transported
    (pd points to the first Phi-argmax, suffix-min anchors) on the
    cycle-closed orbit prefix plus one period."""
    xs, seen, n = [x0], {}, 0
    while xs[n] not in seen:
        seen[xs[n]] = n
        xs.append(Tm(xs[n]))
        n += 1
    n += n - seen[xs[n]]                   # + one period
    if 1 in xs[:n + 1]:
        return xs, []                      # pole orbit: out of scope
    pdidx = [k for k in range(n + 1)
             if xs[k] & 1 and xs[k] != 1 and twin_pd(xs, k)]
    if not pdidx:
        return xs, []
    phis = {k: xs[k] ** 24 << (15 * vt(xs[k])) for k in pdidx}
    best = max(phis.values())
    kpeak = min(k for k in pdidx if phis[k] == best)
    win = [k for k in pdidx if k <= kpeak]
    sufmin, cur = {}, None
    for k in reversed(win):
        cur = phis[k] if cur is None or phis[k] < cur else cur
        sufmin[k] = cur
    return xs, [k for k in win if phis[k] == sufmin[k]]


W0 = 25104713858611985
twin_ok = True
for x0 in (W0, W0 + 2**57, W0 + 3 * 2**57):
    txs, anchors = twin_window(x0)
    twin_ok &= 0 in anchors and 25 in anchors \
        and anchors[anchors.index(0) + 1] == 25
    twin_ok &= min(txs[:26]) >= 13
    o = e0 = e1 = n2 = a2 = 0
    for k in range(25):
        if txs[k] & 1:
            o += 1
        else:
            dv = vt(txs[k + 1])
            if dv == 0:
                e0 += 1
            elif dv == 1:
                e1 += 1
            else:
                n2 += 1
                a2 += dv
    dd = vt(txs[0]) - vt(txs[25])
    twin_ok &= (o, e0, e1, n2, a2) == (17, 0, 7, 1, 7)
    twin_ok &= vt(txs[0]) == 4 and vt(txs[25]) == 1 and dd == 3
    twin_ok &= not 41 * a2 > 17 * o        # the naked rate FAILS
    twin_ok &= 41 * a2 == 287 and 17 * o == 289
    twin_ok &= 8 * (e0 + n2) <= 3 * dd     # inside the priced corner
checker.check('twin Dd = 3 scope witnesses: x_0 = 25104713858611985 '
              'and class siblings +2^57, +3*2^57 — consecutive '
              'qualifying anchors (0, 25), counters (17, 0, 7, 1, 7), '
              'Dd = 3, naked rate 287 <= 289 violated inside the '
              'corner 8 (E_0 + N_2) <= 3 Dd',
              bool(twin_ok))

# 8. atlas spot certificates ----------------------------------------------
spots = 228 * 14431 == 3290268
spots &= 10**4 * 2**341 > 3290268 * 10**100
spots &= not 10**4 * 2**340 > 3290268 * 10**100     # sharp
spots &= 10**4 * 2**342 > 4935402 * 10**100
spots &= not 10**4 * 2**341 > 4935402 * 10**100     # sharp
spots &= 2**19 < 3**12                               # L3 - 3/2 > 1/12
spots &= 2**15849 < 3**10000                         # > 849/10000
r_d = [4, 6, 9, 14, 22, 36, 59, 97]
spots &= sum(r_d) == 247 and sum(r_d[:5]) == 55
spots &= 13**9 > 2 * 12**9                           # log2(13/12) > 1/9
# 3-adic sheet: tight return with 3 | m forces 3 | 1
spots &= all((3**d * (3 * mm) + 1) % 3 == 1
             for d in range(2, 8) for mm in range(1, 20, 2))
checker.check('atlas spots: 3290268 = 228*14431; fence-death 2^341 '
              '(plus) / 2^342 (twin) sharp; PN brackets; A3 density '
              'sums 247/55; 3-adic sheet; twin spike > 1/9',
              spots)

# 9. negative controls ----------------------------------------------------
o, e0, e1, n2, a2 = stretch_stats(xs, 0, 19)
fake_rate = 861 * a2 > 500 * o             # must FAIL at the witness
x = 27
bad = phiy(T(x)) << 39 == phiy(x) * 3**24 + 1   # planted defect
checker.check('negative controls: fake rate 861 A_2 > 500 O fails at '
              'the witness; planted ledger defect breaks exactness',
              (not fake_rate) and (not bad))

sys.exit(checker.finish())
