#!/usr/bin/env python3
"""Evidence for L309 (the forge).

What this checks
----------------
Rebuilds both engineered checkpoint-tower members deterministically
from their schedules with a fresh 2-adic planter and verifies every
claimed property IN VIVO with a certified D3 stack (exact integer
arithmetic throughout; floats nowhere):

1.  FG1a-d  F1 saturated staircase: entry depths (5, 9, 17, 29, 49,
    83) exact and pd, entries 0..4 TIED / last strictly pd, the six
    entries consecutive pd times with ALL five hops saturated
    (Q = 2g - 3dv = 0), rate exactly 2/3, all 104 interior odd
    steps fd, every hop Phi-positive.
2.  FG2a-d  F2 band staircase: entries (5, 10, 20, 40, 80) exact
    and STRICTLY pd, every stage window density exactly 1/2,
    ledger-funded (integer Phi_pd compare), rate exactly 1/2,
    cone-slack, band placement by integer brackets
    (29/17 < log2(10/3) < 30/17), interior pd anatomy (15 release
    cash points).
3.  FG3a/b  seed-bit budgets exact: 201 = 117 + 83 + 1 and
    231 = 150 + 80 + 1 (1 pinned bit per planted step).
4.  FG4a/b  release control: post-horizon max depth 8 / 12, descent
    to 1 at post-horizon step 1,243 / 1,224 (the frozen record
    pinned these events as absolute orbit indices 1,443 / 1,454
    under a "post-horizon step" label; repaired here to the
    relative count -- same events, 1,443 = span 200 + 1,243).
5.  FG5     wall classification: 62^5 < 41^5 2^3 and
    62^29 > 41^29 2^17 place log2(62/41) in (17/29, 3/5); F1's
    rate 2/3 above (LOCK-mortal, 117 < 15 (201 + 1)), F2's 1/2
    below.
6.  SA1-4   saturated-stage exact anatomy on F1's five stages
    (folded from the scale ledger): the recurrence
    2^(t'+e) m' = 3^t m + 2^e - 1 with EQUALITY, dv even at every
    hop, the OL4 boundary 3t' >= 5t + 2 at minimal gap
    g >= t + 1, and the drain m'^15 2^g <= m^15 (certificate
    3^5 < 2^8), bits 197 -> 195 -> 189 -> 186 -> 182 -> 175.

Failing inputs (one per leg family): perturbing the F1 member by
+2^150 breaks a pinned bit and misses entry depths (FG1a); e_2 = 1
instead of 3 makes hop 2's Q = 2 (FG1b); F1 and F2 are each
other's realized negative controls (tied entries fail FG2a's
strictness, slack windows fail FG1b's saturation); any redundant
demand breaks FG3's exact equality; appending a planted stage
moves the release out of FG4's window; transposed certificates
fail FG5/SA4; m + 2 breaks SA1's equality.

Conventions: T(x) = (3x+1)/2 for odd x, x/2 for even;
v(x) = v_2(x+1); D3(x) = max_k (3 v(T^k x) - 2k); pd iff D3 = 3v;
Phi_pd(x) = x^24 * 2^(15 v(x)) (compare only, never a log).

Runtime: < 1 s (--quick and full run the same checks; nothing here
is expensive).  Exit 0 = all checks pass.
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

# frozen pins (realized construction values; deterministic)
F1_T = [5, 9, 17, 29, 49, 83]
F1_E = [1, 3, 1, 1, 2]  # e_i == -t_i (mod 3): every hop tied
F2_T = [5, 10, 20, 40, 80]
F2_E = [5, 10, 20, 40]  # e_i = t_i: density exactly 1/2
POST = 30000  # post-horizon continuation cap

PINS = {
    'F1_seed_bits': 201,
    'F1_interior_fdodd': 104,
    'F2_seed_bits': 231,
    'F2_interior_pd': 15,
    'F3_f1_maxv': 8,
    'F3_f1_one': 1243,  # post-horizon steps (old record pinned the
    # absolute orbit index 1443 = span 200 + 1243 under a
    # "post-horizon step" label; repaired to the relative count)
    'F3_f2_maxv': 12,
    'F3_f2_one': 1224,  # = old absolute 1454 - span 230
    'F1_mbits': [197, 195, 189, 186, 182, 175],
}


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


def phi_pd(x: Any, vx: Any) -> Any:
    """Integer pd-potential x^24 * 2^(15 v) -- compare only."""
    return x**24 << (15 * vx)


# -- the planter: forward 2-adic steering with lazy bit pinning ---------


class Planter:
    """Track the orbit of the 2-adic unknown x_0 along a fixed word: x_j * 2^j = a_j * x_0 + b_j with a_j = 3^(odd steps so far).

    A demand "x_j == target (mod 2^w)" pulls back through the unit a_j to a residue demand on x_0 mod 2^(j + w); demands must agree with already-pinned bits (raise otherwise).  Between demands every step's parity must already be determined by pinned bits (asserted): the planted word is dynamics-forced, so the seed cost is exactly the demand widths.
    """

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
        """Concrete member: pinned residue with bit n set (definite positive (n+1)-bit seed)."""
        return self.r + (1 << self.n)


def build_staircase(ts: Any, es: Any) -> Any:
    """Plant entries of depth ts[i] separated by forced climbs and demanded even-gaps es[i]; returns (member, entry times, pinned bits)."""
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
    return P.member(), taus, P.n


def analyze(member: Any, taus: Any, ts: Any) -> Any:
    """Compute analyze."""
    span = taus[-1] + ts[-1]
    xs = orbit(member, span + POST)
    d3, J = d3_profile(xs)
    if not (span <= J):
        raise AssertionError('certified prefix too short')
    return xs, d3, span


# -- checks -------------------------------------------------------------


def check_f1(checker: Checker) -> Any:
    """Check f1."""
    member, taus, nbits = build_staircase(F1_T, F1_E)
    xs, d3, span = analyze(member, taus, F1_T)
    ok_entry = all(v(xs[taus[i]]) == F1_T[i] for i in range(6))
    ok_pd = all(d3[taus[i]] == 3 * F1_T[i] for i in range(6))
    ok_tie = all(d3[taus[i]] == d3[taus[i] + 1] - 2 for i in range(5))
    ok_last = d3[taus[5] + 1] - 2 < 3 * F1_T[5]
    checker.check(
        'FG1a F1 entries exact depth + pd; 0..4 tied, last strictly pd',
        ok_entry and ok_pd and ok_tie and ok_last,
    )
    pdt = [j for j in range(taus[-1] + 1) if d3[j] == 3 * v(xs[j])]
    Qs = [2 * (taus[i + 1] - taus[i]) - 3 * (F1_T[i + 1] - F1_T[i]) for i in range(5)]
    checker.check(
        'FG1b F1 hops consecutive-pd, all saturated (Q = 0)',
        pdt == taus and Qs == [0] * 5,
    )
    checker.check(
        'FG1c F1 checkpoint rate exactly 2/3', 3 * (F1_T[-1] - F1_T[0]) == 2 * taus[-1]
    )
    fdodd = 0
    ok_fd = True
    for i in range(5):
        for j in range(taus[i] + 1, taus[i + 1]):
            if xs[j] & 1:
                fdodd += 1
                if d3[j] == 3 * v(xs[j]):
                    ok_fd = False
    pos = all(
        phi_pd(xs[taus[i + 1]], F1_T[i + 1]) > phi_pd(xs[taus[i]], F1_T[i])
        for i in range(5)
    )
    checker.check(
        'FG1d F1 interior odd steps all fd, hops Phi-positive '
        f'(interior fd-odd = {fdodd})',
        ok_fd and pos and fdodd == PINS['F1_interior_fdodd'],
    )
    checker.check(
        'FG3a F1 seed-bit budget exact: n = span + t_last + 1 = 201',
        nbits == taus[-1] + F1_T[-1] + 1 and nbits == PINS['F1_seed_bits'],
    )
    return xs, taus, span


def check_f2(checker: Checker) -> Any:
    """Check f2."""
    member, taus, nbits = build_staircase(F2_T, F2_E)
    xs, d3, span = analyze(member, taus, F2_T)
    ok_entry = all(v(xs[taus[i]]) == F2_T[i] for i in range(5))
    ok_pd = all(d3[taus[i]] == 3 * F2_T[i] for i in range(5))
    ok_strict = all(d3[taus[i] + 1] - 2 < 3 * F2_T[i] for i in range(5))
    checker.check(
        'FG2a F2 entries exact depth + strictly pd (all 5)',
        ok_entry and ok_pd and ok_strict,
    )
    ok_dens = ok_fund = ok_rate = ok_slack = True
    for i in range(4):
        a, b = taus[i], taus[i + 1]
        N = b - a
        odd_cnt = sum(1 for j in range(a, b) if xs[j] & 1)
        if 2 * odd_cnt != N:
            ok_dens = False
        if phi_pd(xs[b], F2_T[i + 1]) < phi_pd(xs[a], F2_T[i]):
            ok_fund = False
        dv = F2_T[i + 1] - F2_T[i]
        if 2 * dv != N:
            ok_rate = False
        if not (3 * dv < 2 * N):
            ok_slack = False
    checker.check(
        'FG2b F2 windows: density exactly 1/2, ledger-funded, '
        'rate exactly 1/2, cone-slack',
        ok_dens and ok_fund and ok_rate and ok_slack,
    )
    c1 = 10**17 > 3**17 * 2**29
    c2 = 10**17 < 3**17 * 2**30
    checker.check(
        'FG2c F2 rate in the committed band by integer brackets '
        '(29/17 < log2(10/3) < 30/17; floor < 4/17 <= 1/2 <= 2/3)',
        c1 and c2,
    )
    ipd = 0
    for i in range(4):
        for j in range(taus[i] + 1, taus[i + 1]):
            if d3[j] == 3 * v(xs[j]):
                ipd += 1
    checker.check(
        f'FG2d F2 interior pd anatomy (release cash points = {ipd})',
        ipd == PINS['F2_interior_pd'],
    )
    checker.check(
        'FG3b F2 seed-bit budget exact: n = span + t_last + 1 = 231',
        nbits == taus[-1] + F2_T[-1] + 1 and nbits == PINS['F2_seed_bits'],
    )
    return xs, taus, span


def check_release(
    checker: Checker, tag: Any, xs: Any, span: Any, pin_maxv: Any, pin_one: Any
) -> None:
    """Check release."""
    L = len(xs) - 1
    maxv = max(v(xs[j]) for j in range(span, L + 1))
    one = next((j for j in range(span, L + 1) if xs[j] == 1), None)
    rel = None if one is None else one - span
    checker.check(
        f'FG4{tag} release: post-horizon max depth {maxv}, '
        f'descent to 1 at post-horizon step {rel}',
        rel is not None and maxv == PINS[pin_maxv] and rel == PINS[pin_one],
    )


def check_wall(checker: Checker) -> None:
    """Check wall."""
    lowcert = 62**29 > 41**29 * 2**17  # log2(62/41) > 17/29
    highcert = 62**5 < 41**5 * 2**3  # log2(62/41) < 3/5
    f1_above = 2 * 5 > 3 * 3  # 2/3 > 3/5
    f2_below = 1 * 29 < 2 * 17  # 1/2 < 17/29
    nstar = 15 * (PINS['F1_seed_bits'] + 1)  # N* < (n+1)/(2/3 - 3/5)
    checker.check(
        'FG5 wall classification: F1 rate 2/3 above log2(62/41) '
        f'(LOCK-mortal, 117 < N* bound {nstar}), F2 rate 1/2 below',
        lowcert and highcert and f1_above and f2_below and nstar > 117,
    )


def check_anatomy(checker: Checker, xs: Any, taus: Any) -> None:
    """Saturated-stage exact anatomy on F1's five stages (folded from the scale ledger): entry values x + 1 = 2^t m."""
    ms = [(xs[taus[i]] + 1) >> F1_T[i] for i in range(6)]
    ok_rec = True
    for i in range(5):
        t, tn, e = F1_T[i], F1_T[i + 1], F1_E[i]
        if (1 << (tn + e)) * ms[i + 1] != 3**t * ms[i] + (1 << e) - 1:
            ok_rec = False
    checker.check(
        "SA1 stage recurrence 2^(t'+e) m' = 3^t m + 2^e - 1 exact "
        'on all five F1 stages',
        ok_rec,
    )
    checker.check(
        'SA2 dv even at every saturated hop (3 dv = 2g forces it)',
        all((F1_T[i + 1] - F1_T[i]) % 2 == 0 for i in range(5)),
    )
    ok_ol4 = all(3 * F1_T[i + 1] >= 5 * F1_T[i] + 2 for i in range(5))
    ok_gap = all(taus[i + 1] - taus[i] >= F1_T[i] + 1 for i in range(5))
    checker.check(
        "SA3 OL4 boundary 3t' >= 5t + 2 ridden at minimal gap g >= t + 1",
        ok_ol4 and ok_gap,
    )
    drain = all(
        ms[i + 1] ** 15 * (1 << (taus[i + 1] - taus[i])) <= ms[i] ** 15
        for i in range(5)
    )
    mbits = [m.bit_length() for m in ms]
    checker.check(
        f"SA4 odd-part drain m'^15 2^g <= m^15 (3^5 < 2^8); m-account bits {mbits}",
        drain and 3**5 < 2**8 and mbits == PINS['F1_mbits'],
    )


def main() -> Any:
    """Run the evidence verification suite."""
    evidence_parser(
        'L309 forge: rebuild both tower members, verify in vivo '
        '(quick and full identical; < 1 s)'
    )
    checker = Checker()
    xs1, taus1, span1 = check_f1(checker)
    xs2, _taus2, span2 = check_f2(checker)
    check_release(checker, 'a-F1', xs1, span1, 'F3_f1_maxv', 'F3_f1_one')
    check_release(checker, 'b-F2', xs2, span2, 'F3_f2_maxv', 'F3_f2_one')
    check_wall(checker)
    check_anatomy(checker, xs1, taus1)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
