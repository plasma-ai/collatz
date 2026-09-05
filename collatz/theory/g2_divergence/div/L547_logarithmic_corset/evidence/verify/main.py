#!/usr/bin/env python3
"""Independent exact-arithmetic verification harness for the L547 row
(verify vehicle verify_l547; frozen pin
ad19553d879e3e6fa09c922a75dd2da959ef9a69; see the report header for the
authoritative freeze block; this harness re-derives, it does not read
the artifact).

Every verdict-bearing comparison is exact int/Fraction arithmetic; floats
appear only in printed diagnostics.  Exit 0 = all legs green; any
falsifying input exits nonzero and names it.

Structural independence from the author's evidence leg (which imports the
shared tools harness, certifies the C_log tail by corset-value grouping
with a closed-form step-contraction ratio, scans a ceil-log minorant for
the divergence clause, and runs four reference orbits):

* no shared code: no tools import, own check machinery;
* leg C certifies C_log(1) by DYADIC-BLOCK tail grouping (j in
  (2^k, 2^(k+1)] share the corset value k+1 exactly at c = 1), a
  different decomposition from the author's corset-value groups with
  over-counted membership;
* leg D computes sum_j L*(j)^2 2^-j = 787/98 in closed form by the
  period-3 split of L* and quadratic-geometric series identities -- a
  constant the author's L547 evidence cites from L343 and never checks;
* leg E checks clause (b)'s per-block inequality against a rational
  BRACKET of log2 j (integer power comparisons, escalating precision),
  strictly stronger than the author's (ceil(log2 j) - 1) minorant scan;
* leg F sweeps an EXHAUSTIVE odd-seed range (plus two long-orbit seeds)
  instead of four reference seeds, and additionally checks the L330(a)
  dyadic bracket and the 787/98 hover cap on every orbit.

Domains are printed at run time.  --quick shrinks every bound.

Named falsifying inputs (what would make each leg fail):
  A: replacing the L* formula by ceil(2j/3)+1 fails at j = 2 (scan-min 3
     vs formula 2); any j with scan-min != ceil(2(j+1)/3)+1 fails A.
  B: replacing tail's even-L constant 12/7 by 11/7 breaks the recurrence
     tail(L) = 2^-E_min(L+1) + tail(L+1) at every even L.
  C: a claim cap of 19.5 would fail (certified bound exceeds it); any
     partial sum crossing 21 fails immediately.
  D: the value 786/98 (or any other rational) fails the exact equality.
  E: any j with block term < c*(lower bracket of log2 j)/j at c <= 2/3
     is a genuine counterexample to clause (b)'s displayed inequality
     and fails the leg, naming j.
  F: any orbit containing a j-run of dwell >= 2 L*(j) fails (this would
     refute the L343(a) cap L547(c) consumes); an orbit with mid-band
     mass above the certified C_log(1) bound fails clause (a) itself.
Two-sided controls (leg G) prove legs E and the envelope can convict:
  at c = 4/5 > 2/3 the per-block inequality must genuinely fail for some
  j (convergence forbids it holding everywhere), and the envelope with
  coefficient L/2 must fail below L = 40.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

FAILURES: list[str] = []
CHECKS = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(f"  [{'ok' if ok else 'FAIL'}] {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


# ---------------------------------------------------------------- objects ----
def e_min(L: int) -> int:
    return (L - 1) + (L - 1) // 2


def l_star_scan(j: int) -> int:
    L = 1
    while e_min(L) < j + 1:
        L += 1
    return L


def l_star(j: int) -> int:
    # period-3 closed form, derived independently: j=3m -> 2m+2,
    # j=3m+1 -> 2m+3, j=3m+2 -> 2m+3 (m from the residue split).
    m, r = divmod(j, 3)
    return 2 * m + 2 if r == 0 else 2 * m + 3


def tail_closed(L: int) -> Fraction:
    if L % 2 == 0:
        return Fraction(12, 7) / 8 ** (L // 2)
    return Fraction(5, 7) / 8 ** ((L - 1) // 2)


def delta_prime(L: int) -> Fraction:
    return Fraction(L, 2 ** e_min(L)) + tail_closed(L)


def q_j(j: int, L0: int) -> int:
    hi = l_star(j) - 1
    ramp = (hi * (hi + 1) - L0 * (L0 + 1)) // 2 if hi > L0 else 0
    return L0 * L0 + ramp


def log2_bracket(j: int, q: int) -> tuple[Fraction, Fraction]:
    """Exact rationals lb <= log2 j <= ub with ub - lb <= 1/q."""
    target = j**q
    p = target.bit_length() - 1  # 2^p <= j^q < 2^(p+1)
    if 2**p == target:
        return Fraction(p, q), Fraction(p, q)
    return Fraction(p, q), Fraction(p + 1, q)


def corset(c: Fraction, j: int) -> int:
    """max(2, ceil(c log2 j)): least n >= c log2 j via 2^(n den) >= j^num."""
    num, den = c.numerator, c.denominator
    n = 0
    jn = j**num
    while 2 ** (n * den) < jn:
        n += 1
    return max(2, n)


def block_term(c: Fraction, j: int) -> Fraction | None:
    """The series' block-j term delta'(L0) + Q_j(L0) 2^-j, None off-series."""
    L0 = corset(c, j)
    if L0 >= l_star(j):
        return None
    return delta_prime(L0) + Fraction(q_j(j, L0), 2**j)


# ------------------------------------------------------------------- leg A ---
def leg_a(hi: int) -> None:
    print(f"leg A: L*/E_min identities, exhaustive j = 2..{hi}")
    check(
        "E_min parity forms (3L-4)/2 even / (3L-3)/2 odd, L = 2..2000",
        all(
            2 * e_min(L) == (3 * L - 4 if L % 2 == 0 else 3 * L - 3)
            for L in range(2, 2001)
        ),
    )
    bad = [
        j
        for j in range(2, hi + 1)
        if l_star_scan(j) != l_star(j) or l_star(j) != -((-2 * (j + 1)) // 3) + 1
    ]
    check(
        f"L*(j) = min{{L : E_min(L) >= j+1}} = ceil(2(j+1)/3)+1, j = 2..{hi}",
        not bad,
        "" if not bad else f"first violation j={bad[0]}",
    )
    check(
        f"band geometry: 3 <= L*(j) <= j+3 and L*(j) >= 2 nonempty checks, j = 2..{hi}",
        all(3 <= l_star(j) <= j + 3 for j in range(2, hi + 1)),
    )


# ------------------------------------------------------------------- leg B ---
def leg_b() -> None:
    print("leg B: tail closed forms and the delta' envelope")
    check(
        "tail recurrence tail(L) = 2^-E_min(L+1) + tail(L+1), L = 2..800",
        all(
            tail_closed(L) == Fraction(1, 2 ** e_min(L + 1)) + tail_closed(L + 1)
            for L in range(2, 801)
        ),
    )
    # Independent normalization: direct partial sum + fail-loud remainder cap.
    ok_norm = True
    for L in (2, 3, 10, 11, 40, 41):
        partial = sum(Fraction(1, 2 ** e_min(K)) for K in range(L + 1, L + 121))
        remainder_cap = Fraction(2, 2 ** e_min(L + 121))
        ok_norm = ok_norm and partial <= tail_closed(L) <= partial + remainder_cap
    check("tail normalization: closed form within [partial, partial+cap]", ok_norm)
    check(
        "delta'(L)^2 <= ((4L + 41/20)^2)/8^L (squared envelope), L = 2..600",
        all(
            delta_prime(L) ** 2 <= (4 * L + Fraction(41, 20)) ** 2 / Fraction(8**L)
            for L in range(2, 601)
        ),
    )
    check("delta'(2) = 17/14 (clause (b)'s floor-case constant)",
          delta_prime(2) == Fraction(17, 14))


# ------------------------------------------------------------------- leg C ---
def geom_moment_tail(J: int) -> tuple[Fraction, Fraction, Fraction]:
    """Exact sum_{j>J} j^i 2^-j for i = 0,1,2 (derived, then self-checked)."""
    s0 = Fraction(1, 2**J)
    s1 = Fraction(J + 2, 2**J)
    s2 = Fraction(J * J + 4 * J + 6, 2**J)
    return s0, s1, s2


def leg_c(J_pow: int) -> Fraction:
    J = 2**J_pow
    print(f"leg C: C_log(1) certification, exact partial j = 2..{J} + dyadic tail")
    s0, s1, s2 = geom_moment_tail(50)
    brute = [
        sum(Fraction(j**i, 2**j) for j in range(51, 51 + 240)) for i in (0, 1, 2)
    ]
    check(
        "moment closed forms sum_{j>J} j^i 2^-j match brute partials (i=0,1,2)",
        all(b <= s <= b + Fraction(1, 2**250) for b, s in zip(brute, (s0, s1, s2))),
    )
    partial = Fraction(0)
    for j in range(2, J + 1):
        t = block_term(Fraction(1), j)
        if t is not None:
            partial += t
    # delta'-tail: j in (2^k, 2^(k+1)] has corset value exactly k+1 at c = 1
    # (log2 j in (k, k+1]), 2^k members; terms a_k = 2^k delta'(k+1) decay
    # with exact per-parity two-step ratio < 1, decreasing in k, so a finite
    # head plus a geometric remainder bounds the whole tail.
    M = 40

    def a(k: int) -> Fraction:
        return (2**k) * delta_prime(k + 1)

    head = sum(a(k) for k in range(J_pow, J_pow + M))
    r_even = a(J_pow + M + 2) / a(J_pow + M) if a(J_pow + M) else Fraction(0)
    r_odd = a(J_pow + M + 3) / a(J_pow + M + 1)
    rho = max(r_even, r_odd)
    check("dyadic tail contraction rho < 1 (exact two-step ratio)", rho < 1,
          f"rho = {float(rho):.6f}")
    remainder = (a(J_pow + M) + a(J_pow + M + 1)) / (1 - rho)
    # Q-tail: Q_j(L0) <= (3/2)(j+3)^2 on nonempty bands (L0 < L* <= j+3),
    # so sum_{j>J} Q_j 2^-j <= (3/2) sum_{j>J} (j^2 + 6j + 9) 2^-j.
    t0, t1, t2 = geom_moment_tail(J)
    tail_q = Fraction(3, 2) * (t2 + 6 * t1 + 9 * t0)
    total = partial + head + remainder + tail_q
    check(
        f"C_log(1) < 21: certified upper bound (partial + dyadic tail)",
        total < 21,
        f"partial={float(partial):.6f} tail<={float(head + remainder + tail_q):.6f} "
        f"total<={float(total):.6f}",
    )
    check("Q_j(L0) <= (3/2)(j+3)^2 spot audit, j = 2..3000",
          all(q_j(j, corset(Fraction(1), j)) * 2 <= 3 * (j + 3) ** 2
              for j in range(2, 3001)))
    return total


# ------------------------------------------------------------------- leg D ---
def leg_d() -> None:
    print("leg D: sum_{j>=2} L*(j)^2 2^-j = 787/98, closed form by period-3 split")
    x = Fraction(1, 8)
    s0 = 1 / (1 - x)
    s1 = x / (1 - x) ** 2
    s2 = x * (1 + x) / (1 - x) ** 3
    # j = 3m+2 (m>=0): L* = 2m+3;  j = 3m (m>=1): L* = 2m+2;
    # j = 3m+1 (m>=1): L* = 2m+3.
    part_r2 = Fraction(1, 4) * (4 * s2 + 12 * s1 + 9 * s0)
    part_r0 = 4 * s2 + 8 * s1 + 4 * (s0 - 1)
    part_r1 = Fraction(1, 2) * (4 * s2 + 12 * s1 + 9 * (s0 - 1))
    closed = part_r2 + part_r0 + part_r1
    check("closed form equals 787/98 exactly", closed == Fraction(787, 98),
          f"closed = {closed}")
    partial = sum(Fraction(l_star(j) ** 2, 2**j) for j in range(2, 121))
    check(
        "partial sum j <= 120 brackets 787/98 from below within 2^-100",
        partial < Fraction(787, 98) < partial + Fraction(1, 2**100),
    )
    check("787/98 < 9 (the claim's display)", Fraction(787, 98) < 9)


# ------------------------------------------------------------------- leg E ---
def leg_e(hi: int) -> None:
    print(f"leg E: clause (b) per-block bound term >= c (log2 j)/j, j = 2..{hi}")
    for c in (Fraction(2, 3), Fraction(1, 2), Fraction(1, 3)):
        counterexample = None
        certified = 0
        for j in range(2, hi + 1):
            t = block_term(c, j)
            if t is None:
                continue
            for q in (16, 256, 4096):
                lb, ub = log2_bracket(j, q)
                if t >= c * ub / j:
                    certified += 1
                    break
                if t < c * lb / j:
                    counterexample = (j, q)
                    break
            else:
                counterexample = (j, "bracket exhausted")
            if counterexample:
                break
        check(
            f"c = {c}: block term >= c log2(j)/j for every in-series j",
            counterexample is None,
            f"certified {certified} blocks"
            if counterexample is None
            else f"violation at j={counterexample[0]} ({counterexample[1]})",
        )


# ------------------------------------------------------------------- leg F ---
def syracuse_odds(seed: int, cap: int = 10**6) -> list[int]:
    x, out = seed, []
    while x != 1:
        out.append(x)
        y = 3 * x + 1
        x = y >> (y & -y).bit_length() - 1
        if len(out) > cap:
            raise RuntimeError(f"orbit of {seed} exceeded {cap} odd steps")
    out.append(1)
    return out


def runs_of(points: list[int]) -> list[tuple[int, int]]:
    """(j, dwell) per maximal same-block group of consecutive odd points."""
    out: list[tuple[int, int]] = []
    prev_j, dwell = -1, 0
    for x in points:
        j = x.bit_length() - 1
        if j == prev_j:
            dwell += 1
        else:
            if prev_j >= 0:
                out.append((prev_j, dwell))
            prev_j, dwell = j, 1
    out.append((prev_j, dwell))
    return out


def leg_f(sweep_hi: int, clog_bound: Fraction) -> None:
    seeds = list(range(3, sweep_hi + 1, 2)) + [837799, (1 << 25) - 1]
    print(
        f"leg F: exhaustive odd-seed sweep 3..{sweep_hi} (+837799, 2^25-1): "
        "L343(a) cap, corset partition, L330(a) bracket, hover cap"
    )
    worst = Fraction(0)
    cap_bad = mid_bad = bracket_bad = hover_bad = 0
    total_runs = 0
    for seed in seeds:
        pts = syracuse_odds(seed)
        rr = [(j, d) for j, d in runs_of(pts) if j >= 2]
        total_runs += len(rr)
        if any(d > 2 * l_star(j) - 1 for j, d in rr):
            cap_bad += 1
            print(f"    CAP VIOLATION at seed {seed}")
        mid = sum(
            Fraction(d, 2**j)
            for j, d in rr
            if corset(Fraction(1), j) <= d < l_star(j)
        )
        hov = sum(Fraction(d, 2**j) for j, d in rr if d >= l_star(j))
        worst = max(worst, mid)
        if mid > clog_bound:
            mid_bad += 1
        if hov > Fraction(787, 98):
            hover_bad += 1
        run_mass = sum(Fraction(d, 2**j) for j, d in rr)
        recip = sum(Fraction(1, x) for x in pts if x >= 4)
        if not (2 * recip > run_mass and recip <= run_mass):
            bracket_bad += 1
            print(f"    BRACKET VIOLATION at seed {seed}")
    check(
        f"L343(a) cap dwell <= 2L*(j)-1 on every run ({total_runs} runs)",
        cap_bad == 0,
        f"{cap_bad} violating orbits" if cap_bad else "no violation",
    )
    check(
        "clause (a) on real orbits: mid-band mass <= certified C_log(1) bound",
        mid_bad == 0,
        f"worst mid mass {float(worst):.6f}",
    )
    check("L330(a) dyadic bracket (1/2)M < sum 1/x <= M on the j>=2 portion",
          bracket_bad == 0)
    check("hover mass <= 787/98 on every orbit", hover_bad == 0)


# ------------------------------------------------------------------- leg G ---
def leg_g(hi: int) -> None:
    print("leg G: two-sided controls (legs must be able to convict)")
    violated = None
    for j in range(2, hi + 1):
        t = block_term(Fraction(4, 5), j)
        if t is None:
            continue
        lb, _ = log2_bracket(j, 256)
        if t < Fraction(4, 5) * lb / j:
            violated = j
            break
    check(
        "control: at c = 4/5 (> 2/3) the per-block bound genuinely FAILS somewhere",
        violated is not None,
        f"first failure at j={violated}" if violated else "no failure found",
    )
    check(
        "control: envelope with coefficient L/2 is refuted below L = 40",
        any(
            delta_prime(L) ** 2 > (Fraction(L, 2)) ** 2 / Fraction(8**L)
            for L in range(2, 40)
        ),
    )


# ------------------------------------------------------------------ driver ---
def main() -> None:
    ap = argparse.ArgumentParser(
        description="Independent exact-arithmetic verification harness for L547"
    )
    ap.add_argument("--quick", action="store_true", help="reduced bounds")
    args = ap.parse_args()
    if args.quick:
        a_hi, c_pow, e_hi, f_hi, g_hi = 2_000, 11, 2_000, 2_001, 4_000
    else:
        a_hi, c_pow, e_hi, f_hi, g_hi = 20_000, 12, 8_192, 20_001, 8_192
    mode = "quick" if args.quick else "full"
    print(f"independent_check ({mode}): exact Fraction arithmetic throughout")
    leg_a(a_hi)
    leg_b()
    bound = leg_c(c_pow)
    leg_d()
    leg_e(e_hi)
    leg_f(f_hi, bound)
    leg_g(g_hi)
    print(f"{CHECKS} checks, {len(FAILURES)} failures")
    if FAILURES:
        for f in FAILURES:
            print(f"FAILED: {f}")
        sys.exit(1)
    print("ALL LEGS GREEN")
    sys.exit(0)


if __name__ == "__main__":
    main()
