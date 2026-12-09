#!/usr/bin/env python3
"""Evidence for L308 (the tower ledger).

What this checks
----------------
Re-derives every failable ledger leg from first principles with a
fresh stack (exact integer arithmetic throughout; floats nowhere):

1.  L0   D3 dual-implementation agreement: the certified
    backward-pass D3 (two-seed recurrence, agreement = certificate)
    against a direct definition-sup D3 with an independent integer
    stopping rule (3^306 < 2^485, so terms die past 306 bl / 25),
    exhaustive on x = 1..4095 (--quick: 1..1023).
2.  L1   coast-pin oracle replay: at every realized coast (D3 = 0)
    the first pd arrival depth equals floor(2k/3) exactly -- the
    wall-owned coast pin (L294) consumed as an ORACLE validating
    this stack's v/D3/pd machinery, 8,369 coasts.
3.  L2a  cone/telescope budget: Q = 2g - 3 dv >= 0 at all 216,457
    realized consecutive-pd hops; the telescope
    Sum Q_i = 2 (p_r - p_0) - 3 (v_r - v_0) is its immediate sum.
    L2b saturated hops (Q = 0) REALIZED: 2,116 -- the cone cap is
    attained in vivo, so no committed cone argument kills any rate
    c <= 2/3 by slack alone.
    L2c escape-time floor k >= ceil(3 dv / 2) on 11,494 strided
    distant pd pairs with dv > 0.
4.  L4a  elapsed-clock value chain (x_k + 1) 2^(2k - O) <=
    (x_0 + 1) 3^k on 461,380 window instances [per-step: odd exact
    2(x'+1) = 3(x+1); even 4(x'+1) <= 3(x+1) for x >= 1].
    L4b/c depth/density integer form 2^(v_k) (2B)^O 2^(k-O) <=
    2 x_0 (3B+1)^O on prefixes with all odd points >= B, at B = 3
    (49,835 instances) and B = 41 (33,198 instances) -- the B = 41
    constants (82, 124) are the arithmetic under the elapsed-clock
    rate cap c <= log2(62/41) and the solvency floor
    delta >= (1 + c - (1 + log2 x_0)/N) / log2(124/41); mutation
    control: the no-rebate form (2^k for 2^(k-O)) must break in
    vivo at B = 3 -- the rebate exponent is the bound's falsifiable
    face (the 3B+1 factor cannot fail on real orbits: saturating
    its envelope needs every odd point at exactly B, and orbit odd
    values are distinct).
5.  S1   the >= 41 anchored density floor replayed on this stack:
    41^O 2^N <= x_s 124^O exact on 36,316 window prefixes across
    1,023 maximal >= 41 battery windows plus the two rebuilt forge
    members' planted spans; mutation control: the deflated factor
    bound 124 -> 100 breaks in vivo.
6.  S2   the rational sub-critical window fence: every >= 41 window
    prefix that is sub-critical by integer certificate
    (10^O < 3^O 2^N) sits inside the realized tighter form
    N <= 13 (bitlen(x_s) - 5) -- 9,430 sub-critical prefixes, max
    ratio 9.4 of 13; the planted density-1/2 span obeys its bound;
    mutation control: constant 13 -> 1/2 breaks in vivo.
7.  S3   the pigeonhole fence's failable face: every odd w <= 41
    reaches 1 (max depth 6, max transient 70 steps).
8.  S5   the +1-mirror identity 2^N (x_e+1) prod_even (x_j+1) =
    3^O (x_s+1) prod_even (x_j+2) EXACT on 187,868 same-m
    recurrence windows, with the eta+ bracket
    0 < eta+ <= evens * log2((me+2)/(me+1)) as exact big-int
    compares (realized max even count 29); mutation control: the
    squeezed bracket base fails in vivo.
9.  S0   the certificate battery + ladder/collar table: every
    constant compare on the row as an exact integer certificate
    (incl. the log2(62/41) bracket (17/29, 3/5), the log2(124/41)
    bracket (19/12, 8/5), the L3 brackets, the D3 stopping
    certificate 3^306 < 2^485), the two-sided ladder table for
    log2((3B+1)/B) at B = 3, 41, 2^10, 2^20 with its cross-
    multiplied monotonicity, and the mutation control: the
    certificate reader must REJECT transposed and equal pairs.

The consumed clauses (the L3 - 1 asymptotic refinement, the lock
pinch, the channel kills) are cited on the claim page, never
re-staked here; these legs verify the row's own arithmetic only.

Failing inputs (one per leg family): x = 27 disagrees under a
wrong tail seed or stopping constant (L0); v := v_2(x) in place of
v_2(x+1) fails every coast cell, and 3 | k cells fail first under
off-by-one depth errors (L1); the fd point 62 (D3 = 13 > 0 = 3v)
admitted as pd yields the hop 62 -> 31 with Q = -13 (L2a/L2c);
dropping the 61 -> 23 witness class empties L2b; the pure climb of
x = 255 realizes L4a's odd factors with equality, so any
strengthening or direction error fails there; the odd-factor bound
is attained at x = B (L4b/c); the in-vivo mutation controls pin
S1/S2/S5's failable faces (a deflated floor, a shrunk fence
constant, a squeezed bracket base -- each must break on the same
battery); each certificate transposed flips its compare (S0).

Conventions: T(x) = (3x+1)/2 for odd x, x/2 for even;
v(x) = v_2(x+1); D3(x) = max_k (3 v(T^k x) - 2k); pd iff D3 = 3v.

Runtime: ~1.5 s full, ~1 s with --quick (which shrinks only the
exhaustive L0 range; every pinned count is mode-independent).
Exit 0 = all checks pass.
"""

from __future__ import annotations

import itertools
import sys
from typing import Any

from tools import Checker, evidence_parser

# frozen pins (realized battery counts; mode-independent)
PINS = {
    'L1_tested': 8369,
    'L2_hops': 216457,
    'L2_qzero': 2116,
    'L2_pairs': 11494,
    'L4a_checked': 461380,
    'L4b3_checked': 49835,
    'L4b41_checked': 33198,
    'S1_windows': 1023,
    'S1_prefixes': 36316,
    'S2_subcritical_prefixes': 9430,
    'S2_max_ratio_num': 9400,  # max realized floor(1000 N / (bitlen-5))
    'S3_max_depth': 6,
    'S3_max_steps': 70,
    'S5_same_m_windows': 187868,
    'S5_max_evens': 29,
}

# the forge members' schedules (L309's engineered staircases,
# rebuilt here as deep >= 41 in-vivo instances for S1/S2)
F1_T = [5, 9, 17, 29, 49, 83]
F1_E = [1, 3, 1, 1, 2]
F2_T = [5, 10, 20, 40, 80]
F2_E = [5, 10, 20, 40]

H_SMALL = 420  # scan horizon for the odd battery
H_TAIL = 260  # certification tail beyond the scan horizon


# -- primitives ---------------------------------------------------------


def v2(n: Any) -> Any:
    """Compute v2."""
    return (n & -n).bit_length() - 1


def v(x: Any) -> Any:
    """Compute v."""
    return v2(x + 1)


def T(x: Any) -> Any:
    """Compute T."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x: Any, H: Any) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(H):
        x = T(x)
        xs.append(x)
    return xs


def d3_direct(x: Any) -> Any:
    """D3 by definition-sup with an integer stopping rule: terms 3 v(x_k) - 2k <= 3 log2(x_0 + 1) + k (3 L3 - 5), and 3 L3 - 5 < 3 (485/306) - 5 = -25/102 (integer certificate 3^306 < 2^485), so every term with k > 306 bl / 25 is negative (bl = bit_length(x_0 + 1) > log2(x_0 + 1)) and the sup over k <= K below is the full sup (best >= 3v >= 0)."""
    bl = (x + 1).bit_length()
    K = (306 * bl) // 25 + 2
    best = 3 * v(x)
    y = x
    for k in range(1, K + 1):
        y = T(y)
        t = 3 * v(y) - 2 * k
        if t > best:
            best = t
    return best


def d3_profile(xs: Any) -> Any:
    """Certified backward-pass D3: run the recurrence D3(x_j) = max(3 v(x_j), D3(x_{j+1}) - 2) twice, with an upper tail seed (3 * bit_length(x_L + 1) > D3(x_L)) and a lower tail seed (3 v(x_L) <= D3(x_L)); indices where the two runs agree are certified exact, and agreement propagates backward so the certified set is a prefix."""
    L = len(xs) - 1
    hi = [0] * (L + 1)
    lo = [0] * (L + 1)
    hi[L] = 3 * (xs[L] + 1).bit_length()
    lo[L] = 3 * v(xs[L])
    for j in range(L - 1, -1, -1):
        pj = 3 * v(xs[j])
        hi[j] = pj if pj > hi[j + 1] - 2 else hi[j + 1] - 2
        lo[j] = pj if pj > lo[j + 1] - 2 else lo[j + 1] - 2
    J = -1
    for j in range(L + 1):
        if hi[j] == lo[j]:
            J = j
        else:
            break
    if J < 0:
        raise RuntimeError('d3_profile: no certified prefix')
    return lo, J


def pd_times(xs: Any, d3: Any, hor: Any) -> Any:
    """Compute pd times."""
    return [j for j in range(hor + 1) if d3[j] == 3 * v(xs[j])]


# -- the planter: rebuild the forge members (S1/S2 deep instances) ------


class Planter:
    """Track the orbit of the 2-adic unknown x_0 along a fixed word: x_j * 2^j = a_j * x_0 + b_j with a_j = 3^(odd steps so far); a demand "x_j == target (mod 2^w)" pulls back through the unit a_j to a residue demand on x_0 (raising on any inconsistency)."""

    def __init__(self, t1: Any) -> None:
        """Initialize the instance."""
        self.n = t1 + 1
        self.r = (1 << t1) - 1  # v(x_0) = t1 exactly
        self.a = 1
        self.b = 0
        self.j = 0

    def cur(self, width: Any) -> Any:
        """Compute cur."""
        if not (self.n - self.j >= width):
            raise AssertionError('unpinned bits read')
        m = 1 << (self.j + width)
        val = (self.a * self.r + self.b) % m
        if not (val % (1 << self.j) == 0):
            raise AssertionError('non-integer orbit point')
        return (val >> self.j) % (1 << width)

    def step(self, expect_parity: Any) -> None:
        """Compute step."""
        par = self.cur(1)
        if not (par == expect_parity):
            raise AssertionError('word deviates from plan')
        if par == 1:
            self.b = 3 * self.b + (1 << self.j)
            self.a *= 3
        self.j += 1

    def demand(self, width: Any, target: Any) -> None:
        """Compute demand."""
        M = 1 << (self.j + width)
        ainv = pow(self.a, -1, M)
        want = (ainv * ((target << self.j) - self.b)) % M
        low = min(self.n, self.j + width)
        if (want - self.r) % (1 << low) != 0:
            raise RuntimeError('inconsistent demand')
        if self.j + width > self.n:
            self.n = self.j + width
            self.r = want

    def member(self) -> Any:
        """Compute member."""
        return self.r + (1 << self.n)


def build_staircase(ts: Any, es: Any) -> Any:
    """Plant entries of depth ts[i] separated by forced climbs and demanded even-gaps es[i]; returns (member, entry times)."""
    P = Planter(ts[0])
    taus = [0]
    for i in range(len(ts) - 1):
        for _ in range(ts[i]):  # the climb: forced odd
            P.step(1)
        P.demand(es[i] + 1, 1 << es[i])  # v_2(climb end) = e_i
        for _ in range(es[i]):  # the even gap: forced even
            P.step(0)
        P.demand(ts[i + 1] + 1, (1 << ts[i + 1]) - 1)  # next entry
        taus.append(P.j)
    return P.member(), taus


# -- batteries ----------------------------------------------------------


def odd_battery() -> Any:
    """Compute odd battery."""
    return list(range(3, 2002, 2))


def engineered_battery() -> Any:
    """Deep germ(-1) members 2^t (2w+1) - 1."""
    return [(2**t) * (2 * w + 1) - 1 for (t, w) in ((8, 5), (40, 3), (120, 7))]


# -- legs ---------------------------------------------------------------


def leg_l0(checker: Checker, quick: bool) -> None:
    """D3 dual-implementation agreement, exhaustive small battery."""
    top = 1024 if quick else 4096
    bad = 0
    for x in range(1, top):
        xs = orbit(x, 700)
        d3, J = d3_profile(xs)
        if J < 0 or d3[0] != d3_direct(x):
            bad += 1
    checker.check(
        f'L0 D3 dual-impl agreement (x 1..{top - 1} exhaustive, disagreements = {bad})',
        bad == 0,
    )


def leg_l1(checker: Checker) -> None:
    """Coast-pin oracle replay: coast -> first pd arrival depth floor(2k/3) (the wall-owned coast pin L294 as stack oracle)."""
    tested = 0
    bad = 0
    for x in odd_battery():
        xs = orbit(x, H_SMALL + H_TAIL)
        d3, J = d3_profile(xs)
        hor = min(H_SMALL, J)
        pdt = pd_times(xs, d3, hor)
        coasts = [j for j in pdt if d3[j] == 0]
        pd_after = {}
        nxt = None
        for j in reversed(pdt):
            pd_after[j] = nxt
            nxt = j
        for s in coasts:
            p = pd_after[s]
            if p is None:
                continue
            k = p - s
            tested += 1
            if v(xs[p]) != (2 * k) // 3:
                bad += 1
    checker.check(
        f'L1 coast-pin oracle replay (tested = {tested}, violations = {bad})',
        bad == 0 and tested == PINS['L1_tested'],
    )


def leg_l2(checker: Checker) -> None:
    """Cone/telescope budget + escape floor at realized pd structure."""
    hops = 0
    qzero = 0
    bad_q = 0
    pairs = 0
    bad_esc = 0
    for x in odd_battery() + engineered_battery():
        big = x.bit_length() > 60
        H = (3 * x.bit_length() + 900) if big else (H_SMALL + H_TAIL)
        xs = orbit(x, H)
        d3, J = d3_profile(xs)
        hor = J if big else min(H_SMALL, J)
        pdt = pd_times(xs, d3, hor)
        for a, b in itertools.pairwise(pdt):
            g = b - a
            dv = v(xs[b]) - v(xs[a])
            Q = 2 * g - 3 * dv
            hops += 1
            if Q < 0:
                bad_q += 1
            if Q == 0:
                qzero += 1
        for i in range(0, len(pdt), 7):
            for j in range(i + 1, min(i + 40, len(pdt)), 5):
                a, b = pdt[i], pdt[j]
                dv = v(xs[b]) - v(xs[a])
                if dv > 0:
                    pairs += 1
                    need = (3 * dv + 1) // 2
                    if b - a < need:
                        bad_esc += 1
    checker.check(
        f'L2a consecutive-pd cone Q = 2g - 3dv >= 0 '
        f'(hops = {hops}, violations = {bad_q})',
        bad_q == 0 and hops == PINS['L2_hops'],
    )
    checker.check(
        f'L2b saturated hops (Q = 0) realized (count = {qzero})',
        qzero > 0 and qzero == PINS['L2_qzero'],
    )
    checker.check(
        f'L2c escape-time k >= ceil(3 dv / 2) at distant pd pairs '
        f'(pairs = {pairs}, violations = {bad_esc})',
        bad_esc == 0 and pairs == PINS['L2_pairs'],
    )


def leg_l4(checker: Checker) -> None:
    """Elapsed-clock value/density integer forms (a) and (b)."""
    bad_a = 0
    checked_a = 0
    bad_b3 = 0
    checked_b3 = 0
    bad_b41 = 0
    checked_b41 = 0
    mut_b3 = 0
    for x in odd_battery() + engineered_battery():
        big = x.bit_length() > 60
        H = min((3 * x.bit_length() + 400) if big else 700, 700)
        xs = orbit(x, H)
        KMAX = min(H, 460)
        odd_cnt = 0
        ok3 = True
        ok41 = x >= 41
        p3 = 1  # (2B)^O * 2^(k-O) accumulator, B = 3
        q3 = 1  # (3B+1)^O accumulator, B = 3
        p41 = 1
        q41 = 1
        for k in range(1, KMAX + 1):
            prev = xs[k - 1]
            if prev & 1:
                odd_cnt += 1
                if prev < 3:
                    ok3 = False
                if prev < 41:
                    ok41 = False
                p3 *= 6
                q3 *= 10
                p41 *= 82
                q41 *= 124
            else:
                p3 *= 2
                p41 *= 2
            xk = xs[k]
            checked_a += 1
            if (xk + 1) * (1 << (2 * k - odd_cnt)) > (x + 1) * 3**k:
                bad_a += 1
            vk = v(xk)
            if ok3:
                checked_b3 += 1
                if (1 << vk) * p3 > 2 * x * q3:
                    bad_b3 += 1
                # mutation control: the no-rebate form (2^k for
                # 2^(k-O), i.e. an extra 2^O on the left) must
                # break in vivo -- the rebate is load-bearing
                if (1 << (vk + odd_cnt)) * p3 > 2 * x * q3:
                    mut_b3 += 1
            if ok41:
                checked_b41 += 1
                if (1 << vk) * p41 > 2 * x * q41:
                    bad_b41 += 1
    checker.check(
        f'L4a value chain (x_k+1) 2^(2k-O) <= (x_0+1) 3^k '
        f'(checked = {checked_a}, violations = {bad_a})',
        bad_a == 0 and checked_a == PINS['L4a_checked'],
    )
    checker.check(
        f'L4b depth/density integer form at B = 3 '
        f'(checked = {checked_b3}, violations = {bad_b3})',
        bad_b3 == 0 and checked_b3 == PINS['L4b3_checked'],
    )
    checker.check(
        f'L4c depth/density integer form at B = 41 '
        f'(checked = {checked_b41}, violations = {bad_b41})',
        bad_b41 == 0 and checked_b41 == PINS['L4b41_checked'],
    )
    checker.check(
        f'L4b mutation control: no-rebate form (2^k for 2^(k-O)) '
        f'breaks in vivo at B = 3 ({mut_b3} realized failures)',
        mut_b3 > 0,
    )


def max41_windows() -> Any:
    """All maximal battery-orbit index runs whose odd points are all >= 41, run length >= 8, over the odd battery at horizon 420."""
    wins = []
    for x0 in odd_battery():
        xs = orbit(x0, H_SMALL)
        s = None
        for j, x in enumerate(xs):
            bad = (x & 1) and x < 41
            if not bad and s is None:
                s = j
            if (bad or j == len(xs) - 1) and s is not None:
                e = j if bad else j + 1
                if e - s >= 8:
                    wins.append((xs, s, e))
                s = None
    return wins


def leg_s1(checker: Checker) -> None:
    """The >= 41 anchored density floor replayed on this stack."""
    wins = max41_windows()
    # the rebuilt forge members' planted spans as deep instances
    for ts, es in ((F1_T, F1_E), (F2_T, F2_E)):
        m, taus = build_staircase(ts, es)
        span = taus[-1]
        xs = orbit(m, span)
        if not (all(x >= 41 for x in xs if x & 1)):
            raise AssertionError('check failed: all(x >= 41 for x in xs if x & 1)')
        wins.append((xs, 0, span + 1))
    viol = 0
    mut_viol = 0
    prefixes = 0
    for xs, s, e in wins:
        x_s = xs[s]
        odd_cnt = 0
        for N in range(1, e - s):
            if xs[s + N - 1] & 1:
                odd_cnt += 1
            prefixes += 1
            # the >= 41 floor: 41^O 2^N <= x_s 124^O exact
            if x_s * 124**odd_cnt < 41**odd_cnt * 2**N:
                viol += 1
            # mutation control: the DEFLATED false floor (odd-step
            # factor pretended <= 100/82 < 3/2) must break in vivo
            if x_s * 100**odd_cnt < 41**odd_cnt * 2**N:
                mut_viol += 1
    checker.check(
        f'S1 >= 41 anchored density floor on own stack '
        f'(windows = {len(wins)}, prefixes = {prefixes}, '
        f'violations = {viol})',
        viol == 0
        and len(wins) == PINS['S1_windows']
        and prefixes == PINS['S1_prefixes'],
    )
    checker.check(
        f'S1 mutation control: deflated factor bound 124 -> 100 '
        f'breaks in vivo ({mut_viol} realized failures)',
        mut_viol > 0,
    )


def leg_s2(checker: Checker) -> None:
    """The rational sub-critical window fence (realized tighter form 13 (bitlen(x_s) - 5), conservatively below 13 log2 x_s)."""
    wins = max41_windows()
    sub = 0
    bound_viol = 0
    mut_viol = 0
    max_ratio_num = 0  # floor(1000 N / (bitlen - 5)) maximal realized
    for xs, s, e in wins:
        x_s = xs[s]
        cap = 13 * (x_s.bit_length() - 5)
        odd_cnt = 0
        for N in range(1, e - s):
            if xs[s + N - 1] & 1:
                odd_cnt += 1
            # sub-critical by integer certificate: O/N < delta*_3
            #   <=> O log2(10/3) < N <=> 10^O < 3^O 2^N
            if 10**odd_cnt < 3**odd_cnt * 2**N:
                sub += 1
                if cap < N:
                    bound_viol += 1
                if (x_s.bit_length() - 5) < 2 * N:  # constant 13 -> 1/2
                    mut_viol += 1
                r = 1000 * N // (x_s.bit_length() - 5)
                if r > max_ratio_num:
                    max_ratio_num = r
    checker.check(
        f'S2 sub-critical >= 41 windows obey N <= 13 (bitlen(x_s) - 5) '
        f'(sub-critical prefixes = {sub}, over bound = {bound_viol}, '
        f'max ratio {max_ratio_num}/1000 of 13)',
        bound_viol == 0
        and sub == PINS['S2_subcritical_prefixes']
        and max_ratio_num == PINS['S2_max_ratio_num'],
    )
    # the planted density-1/2 window: 75 odds in 150 steps, seed
    # 232 bits -- sub-critical, inside its bound, mutation fails
    m2, taus2 = build_staircase(F2_T, F2_E)
    span2, bits2 = taus2[-1], m2.bit_length()
    checker.check(
        f'S2 planted density-1/2 span: sub-critical, inside its bound '
        f'({span2} <= {13 * (bits2 - 5)}), mutated cap '
        f'{(bits2 - 5) // 2} < {span2}',
        10**75 < 3**75 * 2**150
        and span2 <= 13 * (bits2 - 5)
        and 2 * span2 > (bits2 - 5),
    )
    checker.check(
        f'S2 mutation control: constant 13 -> 1/2 breaks in vivo '
        f'({mut_viol} realized failures)',
        mut_viol > 0,
    )


def leg_s3(checker: Checker) -> None:
    """The pigeonhole fence's failable face: every odd w <= 41 reaches 1."""
    CAP = 1000
    maxv = 0
    maxsteps = 0
    all_reach = True
    for w in range(1, 42, 2):
        x = w
        steps = 0
        while x != 1:
            maxv = max(maxv, v(x))
            x = T(x)
            steps += 1
            if steps > CAP:
                break
        if x != 1:
            all_reach = False
        maxsteps = max(maxsteps, steps)
    checker.check(
        f'S3 every odd w <= 41 reaches 1 (max depth {maxv}, '
        f'max transient {maxsteps} steps)',
        all_reach and maxv == PINS['S3_max_depth'] and maxsteps == PINS['S3_max_steps'],
    )


def mirror_identity(xs: Any, s: Any, e: Any) -> Any:
    """Exact big-int check of 2^N (x_e + 1) prod_even (x_j + 1) == 3^O (x_s + 1) prod_even (x_j + 2) over the window [s, e); returns (holds, O, N, evens, min_even)."""
    N = e - s
    odd_cnt = sum(1 for j in range(s, e) if xs[j] & 1)
    lhs = 2**N * (xs[e] + 1)
    rhs = 3**odd_cnt * (xs[s] + 1)
    evens = 0
    min_even = None
    for j in range(s, e):
        if not xs[j] & 1:
            evens += 1
            lhs *= xs[j] + 1
            rhs *= xs[j] + 2
            if min_even is None or xs[j] < min_even:
                min_even = xs[j]
    return lhs == rhs, odd_cnt, N, evens, min_even


def leg_s5(checker: Checker) -> None:
    """The +1-mirror identity and the same-m window pin."""
    found = 0
    id_viol = 0
    br_viol = 0
    mut_viol = 0
    max_evens = 0
    for x0 in odd_battery():
        xs = orbit(x0, H_SMALL)
        # odd points' m-values; consecutive same-m recurrence windows
        seen = {}
        for j, x in enumerate(xs):
            if not x & 1:
                continue
            m = (x + 1) >> v(x)
            if m in seen:
                s = seen[m]
                if j - s >= 2:
                    holds, odd_cnt, N, evens, me = mirror_identity(xs, s, j)
                    found += 1
                    if not holds:
                        id_viol += 1
                    if me is None:
                        # all-odd window (evens == 0): the identity
                        # is exact equality of the bare sides
                        if 2**N * (xs[j] + 1) != 3**odd_cnt * (xs[s] + 1):
                            br_viol += 1
                    else:
                        # eta+ bracket 0 < eta+ <= evens *
                        # log2((me+2)/(me+1)) as exact compares
                        lo = 3**odd_cnt * (xs[s] + 1) <= 2**N * (xs[j] + 1)
                        hi = (
                            2**N * (xs[j] + 1) * (me + 1) ** evens
                            <= 3**odd_cnt * (xs[s] + 1) * (me + 2) ** evens
                        )
                        if not (lo and hi):
                            br_viol += 1
                        # mutation: the squeezed bracket base
                        # (2me+3)/(2me+2) must fail in the battery
                        if not (
                            2**N * (xs[j] + 1) * (2 * me + 2) ** evens
                            <= 3**odd_cnt * (xs[s] + 1) * (2 * me + 3) ** evens
                        ):
                            mut_viol += 1
                        if evens > max_evens:
                            max_evens = evens
                seen[m] = j
            else:
                seen[m] = j
    checker.check(
        f'S5 +1-mirror identity EXACT on all same-m recurrence '
        f'windows (windows = {found}, identity violations = '
        f'{id_viol}, bracket violations = {br_viol}, '
        f'max evens = {max_evens})',
        id_viol == 0
        and br_viol == 0
        and found == PINS['S5_same_m_windows']
        and max_evens == PINS['S5_max_evens'],
    )
    checker.check(
        f'S5 mutation control: squeezed bracket base fails in vivo '
        f'({mut_viol} realized failures)',
        mut_viol > 0,
    )


def cert(a: Any, b: Any) -> Any:
    """Certificate a < b as exact integers."""
    return a < b


def leg_s0(checker: Checker) -> None:
    """Certificate battery + the ladder/collar table."""
    # mutation control: the certificate reader must REJECT
    # transposed and equal pairs -- if cert() cannot fail, every
    # certificate below is tautological.
    checker.check(
        'S0 checker validation: cert() rejects transposed/equal pairs',
        (not cert(410, 372)) and (not cert(7, 7)) and cert(372, 410),
    )
    certs = [
        # (name, lhs, rhs) each asserting lhs < rhs
        ('372 < 410 : 124/41 < 10/3 (delta*_41 > delta*_3)', 372, 410),
        ('186 < 205 : 62/41 < 5/3 (odd-step factor ladder)', 186, 205),
        ('3^3 < 2^5 : L3 < 5/3 (stopping certificate)', 3**3, 2**5),
        ('3^5 < 2^8 : L3 < 8/5', 3**5, 2**8),
        ('2^19 < 3^12 : L3 > 19/12', 2**19, 3**12),
        ('3^306 < 2^485 : L3 < 485/306 (D3 direct-sup stopping rule)', 3**306, 2**485),
        ('124^5 < 2^8 41^5 : log2(124/41) < 8/5', 124**5, 2**8 * 41**5),
        ('2^19 41^12 < 124^12 : log2(124/41) > 19/12', 2**19 * 41**12, 124**12),
        ('3^15 2^26 < 10^15 : log2(10/3) > 26/15', 3**15 * 2**26, 10**15),
        ('10^4 < 3^4 2^7 : log2(10/3) < 7/4', 10**4, 3**4 * 2**7),
        ('120 < 130 : 15/26 < 5/8 (delta*_3 upper < delta*_41 lower)', 120, 130),
        ('44^29 < 2 * 43^29 : eta+ per even step at >= 42 < 1/29', 44**29, 2 * 43**29),
        (
            '62^5 < 41^5 2^3 : log2(62/41) < 3/5 (TL3 rate-cap bracket)',
            62**5,
            41**5 * 2**3,
        ),
        (
            '41^29 2^17 < 62^29 : log2(62/41) > 17/29 (TL3 rate-cap bracket)',
            41**29 * 2**17,
            62**29,
        ),
    ]
    failed = [name for name, a, b in certs if not cert(a, b)]
    checker.check(
        f'S0 certificate battery ({len(certs)} exact integer '
        'compares, incl. both TL3 brackets and the L3 brackets; '
        f'failures = {failed})',
        not failed,
    )
    # the ladder/collar table: two-sided brackets per B, exact
    # big-int -- 2^lo_p B^lo_q < (3B+1)^lo_q and
    # (3B+1)^hi_q < 2^hi_p B^hi_q bracket log2((3B+1)/B); the
    # density floor delta*_B = 1/log2((3B+1)/B) rises to 1/L3 and
    # the rate cap log2((3B+1)/(2B)) (same brackets minus 1) falls
    # to L3 - 1.
    table = [
        # (B, (lo_p, lo_q), (hi_p, hi_q))
        (3, (26, 15), (7, 4)),
        (41, (46, 29), (8, 5)),  # the TL3 (17/29, 3/5) shifted +1
        (2**10, (19, 12), (27, 17)),
        (2**20, (19, 12), (27, 17)),
    ]
    ok = True
    for B, (lp, lq), (hp, hq) in table:
        m3 = 3 * B + 1
        if not ((2**lp) * (B**lq) < m3**lq and m3**hq < (2**hp) * (B**hq)):
            ok = False
    checker.check(
        'S0 ladder/collar table: log2((3B+1)/B) bracketed two-sided '
        'at B = 3, 41, 2^10, 2^20',
        ok,
    )
    checker.check(
        'S0 ladder monotone: delta*_3 < delta*_41 < delta*_1024 '
        '< delta*_2^20 (cross-multiplied exact)',
        all(
            (3 * b + 1) * bp > (3 * bp + 1) * b
            for b, bp in [(3, 41), (41, 2**10), (2**10, 2**20)]
        ),
    )


def main() -> Any:
    """Run the evidence verification suite."""
    parser = evidence_parser(
        'L308 tower ledger: re-derive the ledger legs (D3 stack, '
        'coast-pin oracle, cone/telescope, elapsed-clock integer '
        'forms, certificate table); ~1.5 s full, ~1 s --quick'
    )
    arguments = parser.parse_args()
    checker = Checker()
    leg_l0(checker, arguments.quick)
    leg_l1(checker)
    leg_l2(checker)
    leg_l4(checker)
    leg_s1(checker)
    leg_s2(checker)
    leg_s3(checker)
    leg_s5(checker)
    leg_s0(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
