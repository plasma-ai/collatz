#!/usr/bin/env python3
"""CONVERGE 137.2 -- NEW WORK: the top endpoint, and the converse closed.

THEOREM C settled the sub-top half of `zero_read_depth_persistence` clause 2's
open converse and left the top endpoint (s = A) as the residual.  The same
identity closes it, with an explicit parity criterion.

THEOREM C' (top endpoint).  Family as before: w >= 1, q in [2^w, 2^(w+1)),
A >= w, m = q 2^(A-w), D odd.  Write q = 2^w + g with 0 <= g < 2^w.  Then:

  (1) the top endpoint s = A is tape-eligible iff  g < 2^(w-v)
      (bits w-v .. w-1 of q vanish, and bit w is set by construction);

  (2) at a tape-eligible top endpoint,  B_A = k = floor(D g / 2^w), and the
      dip's SIZE condition is automatic:
          2^v B_A <= 2^v D g / 2^w  <  2^v D 2^(w-v) / 2^w  =  D;

  (3) hence, with the clip A >= v,

          m_A(q) reads at A   <=>   g < 2^(w-v)  and  floor(D g / 2^w) is ODD.

So the ONLY unforced condition at the top endpoint is a single parity bit, and
it is genuinely conductor-dependent -- which is exactly why clause 2's measured
converse had to pool conductors.

COROLLARY (the family, completely).  At w = 11, v = 6: the parameters with a
gap >= 7 ending only at the top bit are exactly q = 2^11 + g for
1 <= g <= 2^(w-v) - 1 = 31 (g = 0 is the corner, k = 0, even, no read).  So the
80 gap->=7 parameters of clause 2 split as 49 + 31, and

  * the 49 read at EVERY rung with D > 2^w                    (THEOREM C)
  * the 31 read exactly when floor(D g / 2^11) is odd         (THEOREM C')

Together these give a complete, rung-explicit description of clause 2's
converse, with no measurement left in it.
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


def part_theorem_cprime() -> None:
    print("\n=== THEOREM C': the top endpoint, exhaustively ===")
    bad_elig = bad_bA = bad_size = bad_crit = 0
    cells = elig_cells = 0
    for w in range(V + 1, 13):
        for A in range(max(w, V), w + 8):
            for D in range(3, 700, 2):
                for g in range(0, 1 << w):
                    q = (1 << w) + g
                    m = q << (A - w)
                    if m - (1 << A) < 0:
                        continue
                    cells += 1
                    elig = tape_ok(m, A)
                    if elig != (g < (1 << (w - V)) and A >= V):
                        bad_elig += 1
                    if not elig:
                        continue
                    elig_cells += 1
                    k = (D * g) // (1 << w)
                    Bs = carry_orbit(m, A, D)
                    if Bs[A] != k % D:
                        bad_bA += 1
                    if (k % D) and ((k % D) << V) >= D:
                        bad_size += 1
                    predicted = (k % 2 == 1)
                    if predicted != (A in reads_of(m, A, D)):
                        bad_crit += 1
    check("CP1 the top endpoint is tape-eligible iff g < 2^(w-v)",
          bad_elig == 0, f"{cells} (w,A,D,g) cells, {bad_elig} mismatches")
    check("CP2 B_A = floor(D g / 2^w) (= k of Lemma K) at a tape-eligible top",
          bad_bA == 0, f"{elig_cells} eligible cells, {bad_bA} mismatches")
    check("CP3 the dip SIZE condition 2^v B_A < D is automatic there",
          bad_size == 0, f"{bad_size} violations")
    check("CP4 read at the top iff floor(D g / 2^w) is ODD -- the only "
          "unforced condition is one parity bit",
          bad_crit == 0, f"{bad_crit} mismatches over {elig_cells} eligible cells")


def part_family_complete() -> None:
    print("\n=== The corpus family, completely described ===")
    w = 11

    def gaps_ok(q):
        bits = [j for j in range(12) if (q >> j) & 1]
        return all(b - a <= 6 for a, b in zip(bits, bits[1:]))

    gap_bad = [q for q in range(1 << w, 1 << (w + 1)) if not gaps_ok(q)]
    toponly = []
    for q in gap_bad:
        bits = [j for j in range(12) if (q >> j) & 1]
        if not any(b - a >= 7 and b <= w - 1 for a, b in zip(bits, bits[1:])):
            toponly.append(q)
    check("Y1 the 31 top-only parameters are exactly q = 2^11 + g, 1 <= g <= 31",
          sorted(toponly) == [(1 << w) + g for g in range(1, 1 << (w - V))],
          f"{len(toponly)} parameters, g-range "
          f"{min(q - (1<<w) for q in toponly)}..{max(q - (1<<w) for q in toponly)}")
    caught_by: dict[tuple[int, int], set[int]] = {}
    for A, K in RUNGS:
        D = abs((1 << A) - 3 ** K)
        pred = {q for q in toponly if ((D * (q - (1 << w))) // (1 << w)) % 2 == 1}
        actual = {q for q in toponly if reads_of(q << (A - w), A, D)}
        caught_by[(A, K)] = actual
        check(f"Y2 ({A},{K}) THEOREM C' parity criterion predicts the top-endpoint "
              f"reads exactly", pred == actual,
              f"predicted {len(pred)}, actual {len(actual)}")
    counts = {k: len(v) for k, v in caught_by.items()}
    check("Y3 per-rung top-only catches reproduce 16/15/17/15/18/16",
          sorted(counts.values()) == [15, 15, 16, 16, 17, 18], counts)
    covers3 = [c for c in combinations(caught_by, 3)
               if set().union(*(caught_by[k] for k in c)) == set(toponly)]
    covers4 = [c for c in combinations(caught_by, 4)
               if set().union(*(caught_by[k] for k in c)) == set(toponly)]
    check("Y4 the pooling datum is a statement about the parities of "
          "floor(D g / 2^11): no 3-cover, exactly two 4-covers",
          len(covers3) == 0 and len(covers4) == 2,
          f"3-covers {len(covers3)}, 4-covers {[tuple(c) for c in covers4]}")
    print("\n  parity table: rows g = 1..31, columns the six conductors "
          "(1 = reads at the top)")
    header = "   g |" + "".join(f" ({A:2d},{K:2d})" for A, K in RUNGS)
    print(header)
    for g in range(1, 1 << (w - V)):
        row = "".join(f"    {((abs((1 << A) - 3 ** K) * g) // (1 << w)) % 2:d}   "
                      for A, K in RUNGS)
        print(f"  {g:2d} |{row}")
    # is any single conductor enough?  is there a conductor catching all 31?
    lonely = [g for g in range(1, 1 << (w - V))
              if not any(((abs((1 << A) - 3 ** K) * g) // (1 << w)) % 2
                         for A, K in RUNGS)]
    check("Y5 every g in 1..31 is caught by some audit conductor (so the six "
          "rungs cover, as clause 2 reports)", not lonely, f"uncovered g: {lonely}")
    # existence of a single conductor covering all 31 -- searched, not claimed
    hits = [D for D in range(3, 200001, 2)
            if all(((D * g) // (1 << w)) % 2 for g in range(1, 1 << (w - V)))]
    check("Y6 a SINGLE odd conductor with floor(Dg/2^11) odd for every "
          "g = 1..31 exists (searched D < 2*10^5)",
          len(hits) > 0, f"{len(hits)} such D below 2*10^5; first five {hits[:5]}")


def part_capstone() -> None:
    print("\n=== CAPSTONE: the four-conductor pooling is an artifact ===")
    # PROPOSITION.  For odd c with 0 < c < 2^w/(2^(w-v) - 1), the conductor
    # D = 2^(w+1) - c makes EVERY top-only parameter read:
    #   floor(Dg/2^w) = 2g + floor(-cg/2^w) = 2g - ceil(cg/2^w) = 2g - 1
    # for 1 <= g <= 2^(w-v) - 1, because 0 < cg < 2^w.  Always odd.
    bad = tested = 0
    for w in range(V + 1, 14):
        gmax = (1 << (w - V)) - 1
        cbound = (1 << w) // gmax if gmax else 1 << w
        for c in range(1, cbound, 2):
            D = (1 << (w + 1)) - c
            for g in range(1, gmax + 1):
                tested += 1
                if ((D * g) // (1 << w)) % 2 != 1:
                    bad += 1
                if (D * g) // (1 << w) != 2 * g - 1:
                    bad += 1
    check("Z1 D = 2^(w+1) - c with odd c < 2^w/(2^(w-v)-1) gives "
          "floor(Dg/2^w) = 2g-1, odd for every top-only g",
          bad == 0, f"{tested} (w,c,g) cells, {bad} violations")
    su = [(A, K, abs((1 << A) - 3 ** K)) for A in range(1, 200)
          for K in range(1, 130)
          if 4031 <= abs((1 << A) - 3 ** K) <= 4095]
    check("Z2 S-unit conductors in the one-conductor window [2^12-65, 2^12) "
          "at w = 11 -- searched A < 200, K < 130", True,
          f"{su if su else 'none'}")


def main() -> int:
    for name in (sys.argv[1:] or ["cp", "family", "capstone"]):
        {"cp": part_theorem_cprime, "family": part_family_complete,
         "capstone": part_capstone}[name]()
    print(f"\nVERDICT: {'PASS' if not FAILURES else 'FAIL'} "
          f"({CHECKS} checks, {len(FAILURES)} failures)")
    if FAILURES:
        print("FAILED: " + ", ".join(FAILURES))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
