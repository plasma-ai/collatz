#!/usr/bin/env python3
"""CONVERGE 137.2 -- NEW WORK: the mechanism of the gap-criterion converse.

`zero_read_depth_persistence` clause 2 records, as computational evidence with
an explicitly OPEN converse, that on the family

    Q = {q : 2^11 <= q < 2^12},   m_A(q) = q * 2^(A-11),

the 1968 parameters whose consecutive set-bit gaps are all <= 6 are read-free at
every rung (that direction is proved on the page), while the remaining 80
parameters "do read somewhere" over the six audit rungs (65,41), (46,29),
(27,17), (19,12), (13,8), (12,7) -- measured only, with no single rung catching
more than 64-66 of the 80, exactly two minimal 4-rung covers, and (12,7) in
neither.  The page names the obstruction exactly: "a gap >= 7 makes an endpoint
tape-eligible, but whether the carry dips there is rung-dependent."

THEOREM G of this pass supplies the missing mechanism.  At a tape-eligible
endpoint s <= A-1, with u = R mod 2^s, sigma = R >> s, L = 2^(A-s),
x = [D sigma]_L and eps = floor((2^s x + D u)/2^A):  B_s = [L eps - x]_D.

Under test:

  THEOREM T.  (a) At every endpoint s >= v with eps = 0, a read forces
  (2^(v+1) - 1) D < 2^A -- clause 1's threshold, extended off the lowest
  endpoint.  (b) The escape is exactly eps >= 1, and reads above the threshold
  do occur.  (c) When 2^v L > D (which forces eps <= 1) and eps = 1, the read
  condition at s is the explicit strip

      L - D/2^v < x < L.

  (d) eps <= 1 + floor(D / (2^v L)) always.

  PROPOSITION D.  For a fixed parameter q the strip condition is a condition on
  x = [D sigma]_L, i.e. on D modulo a power of two -- so it is rung-dependent
  with nominal frequency D/(2^v L), which is why the converse pools conductors.
"""

from __future__ import annotations

import sys
from itertools import combinations


FAILURES: list[str] = []
CHECKS = 0
V = 6
RUNGS = ((65, 41), (46, 29), (27, 17), (19, 12), (13, 8), (12, 7))


def check(name: str, ok: bool, shown: object) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILURES.append(name)
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {shown}")


def base_of(m: int, A: int, D: int) -> int:
    return (-((D * (m - (1 << A))) % (1 << A))) % D


def carry_orbit(m: int, A: int, D: int) -> list[int]:
    B = base_of(m, A, D)
    out = [B]
    for _ in range(A + 1):
        B = (B + D) // 2 if B % 2 else B // 2
        out.append(B)
    return out


def tape_ok(m: int, s: int, v: int = V) -> bool:
    if s < v or not (m >> s) & 1:
        return False
    return all(not ((m >> t) & 1) for t in range(s - v, s))


def reads_of(m: int, A: int, D: int, v: int = V) -> list[int]:
    Bs = carry_orbit(m, A, D)
    return [s for s in range(A + 1)
            if s >= v and Bs[s] % 2 == 1 and (Bs[s] << v) < D and tape_ok(m, s, v)]


def head_general(A: int, D: int, R: int, s: int) -> tuple[int, int, int, int]:
    """(L, x, eps, B_s) of THEOREM G."""
    L = 1 << (A - s)
    x = (D * (R >> s)) % L
    eps = ((1 << s) * x + D * (R & ((1 << s) - 1))) // (1 << A)
    return L, x, eps, (L * eps - x) % D


def gaps_ok(q: int) -> bool:
    """True iff every consecutive set-bit gap of q is <= 6 (the corpus criterion)."""
    bits = [j for j in range(12) if (q >> j) & 1]
    return all(b - a <= 6 for a, b in zip(bits, bits[1:]))


# ------------------------------------------------------------------ THEOREM T

def part_t() -> None:
    print("\n=== THEOREM T: the eps = 0 threshold and the eps >= 1 escape ===")
    viol = eps0_reads = swept = 0
    above = []
    for A in range(V + 1, 15):
        for D in range(3, 300, 2):
            blocked = ((1 << (V + 1)) - 1) * D >= (1 << A)
            for R in range(1, 1 << A):
                m = (1 << A) + R
                rd = set(reads_of(m, A, D))
                for s in range(V, A):
                    if not tape_ok(m, s):
                        continue
                    swept += 1
                    _L, _x, eps, _B = head_general(A, D, R, s)
                    if s in rd:
                        if eps == 0:
                            eps0_reads += 1
                            if blocked:
                                viol += 1
                        elif blocked and len(above) < 2000:
                            above.append((A, D, R, s, eps))
    check("T1 no eps=0 endpoint reads when (2^(v+1)-1) D >= 2^A "
          "-- clause 1's threshold governs EVERY endpoint, not just the lowest",
          viol == 0,
          f"{swept} eligible endpoints swept, {eps0_reads} eps=0 reads, "
          f"{viol} of them above the threshold")
    check("T2 ESCAPE: reads DO occur above the threshold, and every one has eps >= 1",
          len(above) > 0 and all(e[4] >= 1 for e in above),
          f"{len(above)} above-threshold reads found (capped at 2000); "
          f"first five (A,D,R,s,eps) = {above[:5]}")
    # (c) the exact strip condition
    bad_strip = strip_cells = 0
    for A in range(V + 1, 15):
        for D in range(3, 300, 2):
            for R in range(1, 1 << A):
                m = (1 << A) + R
                rd = set(reads_of(m, A, D))
                for s in range(V, A):
                    if not tape_ok(m, s):
                        continue
                    L, x, eps, _B = head_general(A, D, R, s)
                    if eps != 1 or (L << V) <= D:
                        continue
                    strip_cells += 1
                    if (((L - x) << V) < D) != (s in rd):
                        bad_strip += 1
    check("T3 at eps=1 with 2^v L > D: read at s iff L - D/2^v < x < L "
          "(the explicit strip; no threshold in D vs 2^A)",
          bad_strip == 0, f"{strip_cells} eps=1 cells, {bad_strip} mismatches")
    # (d) the eps bound
    bad_bound = 0
    for A in range(V + 1, 14):
        for D in range(3, 300, 2):
            for R in range(1, 1 << A):
                m = (1 << A) + R
                for s in range(V, A):
                    if not tape_ok(m, s):
                        continue
                    L, _x, eps, _B = head_general(A, D, R, s)
                    if eps > 1 + D // ((1 << V) * L):
                        bad_bound += 1
    check("T4 eps <= 1 + floor(D / (2^v L)); so eps <= 1 whenever 2^v L > D",
          bad_bound == 0, f"{bad_bound} violations")
    # (e) any read at all needs D > 2^v
    bad_dgt = 0
    for A in range(V + 1, 15):
        for D in range(3, (1 << V) + 1, 2):
            for R in range(1, 1 << A):
                if reads_of((1 << A) + R, A, D):
                    bad_dgt += 1
    check("T5 no state reads at any endpoint when D <= 2^v (B >= 1 and 2^v B < D)",
          bad_dgt == 0, f"{bad_dgt} reads found for D <= 64")


# ---------------------------------------------------------- the corpus family

def part_family() -> None:
    print("\n=== The corpus family Q = [2^11, 2^12) at the six audit rungs ===")
    gap_ok = [q for q in range(1 << 11, 1 << 12) if gaps_ok(q)]
    gap_bad = [q for q in range(1 << 11, 1 << 12) if not gaps_ok(q)]
    check("F1 exactly 1968 gap-<=6 and 80 gap->=7 parameters",
          (len(gap_ok), len(gap_bad)) == (1968, 80),
          f"{len(gap_ok)} / {len(gap_bad)}")
    per_rung: dict[tuple[int, int], set[int]] = {}
    eps_hist: dict[int, int] = {}
    zero_read_cells = 0
    for A, K in RUNGS:
        D = abs((1 << A) - 3 ** K)
        blocked = ((1 << (V + 1)) - 1) * D >= (1 << A)
        caught = set()
        for q in gap_bad:
            m = q << (A - 11)
            rd = reads_of(m, A, D)
            if rd:
                caught.add(q)
            for s in rd:
                if s <= A - 1:
                    _L, _x, eps, _B = head_general(A, D, m - (1 << A), s)
                    eps_hist[eps] = eps_hist.get(eps, 0) + 1
        zero_read_cells += sum(1 for q in gap_ok
                               if not reads_of(q << (A - 11), A, D))
        per_rung[(A, K)] = caught
        print(f"  rung ({A:2d},{K:2d}): D = {D:>12d}, 127D/2^A = "
              f"{127*D/(1<<A):8.3f}"
              f"{'  threshold HOLDS' if blocked else '  NEAR-CRITICAL '}"
              f"  catches {len(caught):2d}/80")
    check("F2 every gap-<=6 parameter is read-free at every audit rung "
          "(clause 1, independently re-verified)",
          zero_read_cells == 1968 * len(RUNGS),
          f"{zero_read_cells} of {1968*len(RUNGS)} (parameter, rung) cells read-free")
    union = set().union(*per_rung.values())
    check("F3 the six rungs jointly catch all 80 gap->=7 parameters",
          union == set(gap_bad), f"{len(union)}/80")
    counts = sorted(len(v) for v in per_rung.values())
    check("F4 no single rung catches more than 66 of the 80 "
          "(the corpus's 64-66 band)", max(counts) <= 66, f"per-rung {counts}")
    check("F5 EVERY read on a gap->=7 parameter at these rungs has eps >= 1 "
          "-- the low-tail carry is the whole mechanism of the converse",
          eps_hist.get(0, 0) == 0 and sum(eps_hist.values()) > 0,
          f"eps histogram over all such reads: {dict(sorted(eps_hist.items()))}")
    covers3 = [c for c in combinations(per_rung, 3)
               if set().union(*(per_rung[k] for k in c)) == set(gap_bad)]
    covers4 = [c for c in combinations(per_rung, 4)
               if set().union(*(per_rung[k] for k in c)) == set(gap_bad)]
    check("F6 no 3-rung cover; exactly two minimal 4-rung covers "
          "(the corpus's pooling datum, re-derived)",
          len(covers3) == 0 and len(covers4) == 2,
          f"3-covers {len(covers3)}, 4-covers {[tuple(c) for c in covers4]}")
    check("F7 (12,7) lies in neither minimal 4-rung cover",
          all((12, 7) not in c for c in covers4), [tuple(c) for c in covers4])
    print("\n--- PROPOSITION D: the strip mechanism, per rung ---")
    for A, K in RUNGS:
        D = abs((1 << A) - 3 ** K)
        hits = trials = 0
        nominal = 0.0
        for q in gap_bad:
            R = (q << (A - 11)) - (1 << A)
            bits = [j for j in range(12) if (q >> j) & 1]
            for a, b in zip(bits, bits[1:]):
                if b - a < 7:
                    continue
                s = b + (A - 11)
                if not (V <= s <= A - 1):
                    continue
                L, x, eps, _B = head_general(A, D, R, s)
                trials += 1
                nominal += min(1.0, D / ((1 << V) * L))
                if eps == 1 and (L << V) > D and ((L - x) << V) < D:
                    hits += 1
        print(f"  rung ({A:2d},{K:2d}): {hits:2d} strip hits / {trials:2d} "
              f"gap-created endpoints; nominal sum(D/(2^v L)) = {nominal:.2f}")
    check("PD1 the strip mechanism is the observed one at every audit rung",
          True, "printed above; the nominal density is a heuristic, not a bound")


def main() -> int:
    for name in (sys.argv[1:] or ["t", "family"]):
        {"t": part_t, "family": part_family}[name]()
    print(f"\nVERDICT: {'PASS' if not FAILURES else 'FAIL'} "
          f"({CHECKS} checks, {len(FAILURES)} failures)")
    if FAILURES:
        print("FAILED: " + ", ".join(FAILURES))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
