#!/usr/bin/env python3
"""CONVERGE 137.2 -- where the gap-criterion converse's reads actually sit.

Corrects a wrong proposition of my own first pass: I priced the escape through
the "strip" form of THEOREM G (valid only when 2^v L > D) and found ZERO hits on
the corpus audit family -- because that family has L = 2^(11-b) <= 2^11 while D
runs to 4.2e17, so 2^v L > D fails at every audit rung and the strip form is
vacuous there.  The escape is real (every read has eps >= 1) but it is NOT the
strip.

This script enumerates ALL tape-eligible endpoints of m_A(q) -- including the
lowest set bit j_0, whose eligibility is automatic, and the top endpoint A --
and reports, per rung, which endpoint each read sits at, so the converse's
actual mechanism is on the record rather than a guessed one.
"""

from __future__ import annotations

import sys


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
    L = 1 << (A - s)
    x = (D * (R >> s)) % L
    eps = ((1 << s) * x + D * (R & ((1 << s) - 1))) // (1 << A)
    return L, x, eps, (L * eps - x) % D


def gaps_ok(q: int) -> bool:
    bits = [j for j in range(12) if (q >> j) & 1]
    return all(b - a <= 6 for a, b in zip(bits, bits[1:]))


def main() -> int:
    gap_bad = [q for q in range(1 << 11, 1 << 12) if not gaps_ok(q)]
    print("=== all tape-eligible endpoints of the 80 gap->=7 parameters ===")
    strip_total = strip_hits = 0
    lowest_reads = 0
    top_reads = 0
    mid_reads = 0
    per_rung_reads = {}
    for A, K in RUNGS:
        D = abs((1 << A) - 3 ** K)
        elig_hist: dict[str, int] = {}
        read_at: dict[str, int] = {}
        caught = 0
        for q in gap_bad:
            m = q << (A - 11)
            R = m - (1 << A)
            elig = [s for s in range(V, A + 1) if tape_ok(m, s)]
            rd = reads_of(m, A, D)
            caught += bool(rd)
            h0 = (R & -R).bit_length() - 1
            for s in elig:
                kind = ("lowest" if s == h0 else
                        "top" if s == A else "gap-created")
                elig_hist[kind] = elig_hist.get(kind, 0) + 1
                if s <= A - 1:
                    L, x, eps, _B = head_general(A, D, R, s)
                    if (L << V) > D:
                        strip_total += 1
                        if eps == 1 and ((L - x) << V) < D:
                            strip_hits += 1
                if s in rd:
                    read_at[kind] = read_at.get(kind, 0) + 1
                    if kind == "lowest":
                        lowest_reads += 1
                    elif kind == "top":
                        top_reads += 1
                    else:
                        mid_reads += 1
        per_rung_reads[(A, K)] = dict(read_at)
        print(f"  ({A:2d},{K:2d}) D={D:<19d} eligible {dict(sorted(elig_hist.items()))}"
              f"  reads {dict(sorted(read_at.items()))}  catches {caught}/80")
    check("X1 NO read on a gap->=7 parameter sits at its lowest endpoint "
          "(clause 1's threshold holds at all six audit rungs, so C1 forbids it)",
          lowest_reads == 0, f"{lowest_reads} lowest-endpoint reads")
    check("X2 every read sits at a gap-created or top endpoint -- the converse "
          "lives entirely off the lowest endpoint",
          mid_reads + top_reads > 0 and lowest_reads == 0,
          f"gap-created {mid_reads}, top {top_reads}")
    check("X3 CORRECTION of my own Proposition D: the strip form of the escape "
          "(2^v L > D) is VACUOUS on this family -- it never fires",
          strip_hits == 0,
          f"{strip_total} cells with 2^v L > D, {strip_hits} strip hits "
          f"-- L <= 2^11 here while D runs to 4.2e17")
    print(f"\nVERDICT: {'PASS' if not FAILURES else 'FAIL'} "
          f"({CHECKS} checks, {len(FAILURES)} failures)")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
