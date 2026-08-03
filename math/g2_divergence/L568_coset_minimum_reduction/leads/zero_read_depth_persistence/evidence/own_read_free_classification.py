#!/usr/bin/env python3
"""CONVERGE 137.1 -- own new mathematics beside the verified 137.1 attack.

Three results, each exit-bound:

  P1  ALL-VISITS RECOUNT.  SUMMARY C2 asserts 83/100 for the all-visits
      quantifier.  Leg A's one-command battery does NOT print or record that
      number (its census.json records only the designated-visit counts), so it
      is recomputed here from the stated definition.

  P2  READ-FREE TAPE CRITERION (new, candidate proof).  A designated state
      m = q 2^{A-11} can read only at an endpoint h = A-11+j where bit j of q
      is set and the six bits below j vanish.  The LOWEST set bit j0 = v2(q)
      always satisfies the tape clause but carries an EVEN completion state
      (whenever the odd cofactor is below D), hence never reads.  Therefore
      every q whose consecutive set-bit gaps are all <= 6 is read-free at
      EVERY rung -- a whole exactly-characterised family of boundary rays,
      not the single ray q=3072 of the attack's C5.

  P3  MARGINAL READ RATE.  The census collapse 100 -> 37 -> 4 -> 2 is the
      SHEET filter, not read extinction: over all 2048 threads the reading
      count barely moves as rungs are added.  Quantified per added rung.

Rule re-derived from tmp/attack/ZERO_READ_DEPTH_THEOREM.md Definitions and the
corpus read law (endpoint_height_reach clauses 7, 10).  No attack code is
imported.  Sheet machinery is reused from own_depth_law.py (this seat's code).

Exit-bound: prints OWN READ-FREE CLASSIFICATION: PASS/FAIL, nonzero on FAIL.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from own_depth_law import (V, QLO, QHI, Sheets, state, KEYHOLE, t_step,  # noqa: E402
                           BASE_FAMILY, EXTENSIONS)

MASK = (1 << (V + 1)) - 1


class Verdict:
    def __init__(self) -> None:
        self.checks = 0
        self.failed: list[str] = []

    def check(self, name: str, cond: bool, shown) -> None:
        self.checks += 1
        if not cond:
            self.failed.append(name)
        print(f"[{'ok' if cond else 'FAIL'}] {name}: {shown}")


def set_bits(q: int) -> list[int]:
    return [j for j in range(q.bit_length()) if (q >> j) & 1]


def eligible_endpoints(q: int) -> list[int]:
    """Bit positions j of q at which the 7-bit tape block of q 2^{A-11} is 64.

    Independent of A: block(h=A-11+j) = 64 iff bit j of q is set and bits
    j-1..j-6 of q (those that exist) are all zero.
    """
    out = []
    for j in set_bits(q):
        low = q & ((1 << j) - 1)
        if low >> max(0, j - 6) == 0:
            out.append(j)
    return out


def reads_at(q: int, A: int, D: int) -> list[int]:
    """Read endpoints of m = q 2^{A-11} at conductor D, from the stated rule."""
    m = q << (A - 11)
    xhat = (D * (m - (1 << A))) % (1 << A)
    b = (-xhat) % D
    out = []
    for h in range(A + 1):
        if h >= V and b % 2 == 1 and (b << V) < D and \
                ((m >> (h - V)) & MASK) == (1 << V):
            out.append(h)
        b = (b + (b % 2) * D) // 2
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    v = Verdict()
    report: dict[str, object] = {}

    rungs = tuple(EXTENSIONS[::-1]) + BASE_FAMILY          # (65,41)...(12,7)
    D_of = {(A, K): abs((1 << A) - 3 ** K) for (A, K) in rungs}
    sheets = {r: Sheets(D_of[r]) for r in rungs}
    cells = {(q, r): state(q, r[0], r[1], D_of[r], sheets[r])
             for r in rungs for q in range(QLO, QHI)}

    # ---------------------------------------------------------------- P1
    # F = {N = 2M : 2^19 <= M < 2^20, 2^8 | M}; designated states M, M/2^6,
    # M/2^7 at heights 19, 13, 12.  "All visits" counts EVERY orbit state of N
    # whose height is 19, 13 or 12, not only the designated three.
    HEIGHTS = {19: 12, 13: 8, 12: 7}
    base3 = BASE_FAMILY                                     # (19,12),(13,8),(12,7)
    admissible = [q for q in range(QLO, QHI)
                  if all(cells[(q, r)]["sheet"] in KEYHOLE for r in base3)]
    v.check("designated-visit admissible thread count is 100", len(admissible) == 100,
            len(admissible))

    zero_designated = [q for q in admissible
                       if sum(len(cells[(q, r)]["reads"]) for r in base3) == 0]
    v.check("designated-visit zero-read count is 92", len(zero_designated) == 92,
            len(zero_designated))

    zero_allvisits, visit_stats = [], []
    for q in admissible:
        N = q << 9                                          # N = 2M, M = q 2^8
        n, seen, total_reads, nvisits = N, 0, 0, 0
        while n != 1 and seen < 5000:
            A = n.bit_length() - 1
            if A in HEIGHTS:
                nvisits += 1
                total_reads += len(reads_at_state(n, A, D_of[(A, HEIGHTS[A])]))
            n = t_step(n)
            seen += 1
        visit_stats.append((q, nvisits, total_reads))
        if total_reads == 0:
            zero_allvisits.append(q)
    report["all_visits"] = {"admissible": len(admissible),
                            "zero_all_visits": len(zero_allvisits),
                            "zero_designated": len(zero_designated)}
    print("all_visits_recount=" + json.dumps(report["all_visits"]))
    v.check("SUMMARY C2's all-visits count 83/100 reproduces independently",
            len(zero_allvisits) == 83, f"{len(zero_allvisits)}/{len(admissible)}")
    v.check("all-visits zero set is a subset of the designated zero set",
            set(zero_allvisits) <= set(zero_designated),
            (len(zero_allvisits), len(zero_designated)))
    v.check("every admissible thread visits at least the three designated heights",
            all(nv >= 3 for _, nv, _ in visit_stats),
            min(nv for _, nv, _ in visit_stats))

    # ---------------------------------------------------------------- P2
    # (a) the endpoint-eligibility reduction, checked cell by cell
    mism = []
    for r in rungs:
        A = r[0]
        for q in range(QLO, QHI):
            m = q << (A - 11)
            tape_ok = {h for h in range(V, A + 1)
                       if ((m >> (h - V)) & MASK) == (1 << V)}
            predicted = {A - 11 + j for j in eligible_endpoints(q)
                         if A - 11 + j >= V}
            if tape_ok != predicted:
                mism.append((q, r))
    v.check("tape-block endpoints equal the A-independent bit-gap prediction",
            not mism, len(mism))

    # (b) the lowest-set-bit endpoint never reads
    lowbit_reads = []
    for r in rungs:
        A, D = r[0], D_of[r]
        for q in range(QLO, QHI):
            j0 = (q & -q).bit_length() - 1
            h0 = A - 11 + j0
            if h0 < V:
                continue
            if h0 in cells[(q, r)]["reads"]:
                lowbit_reads.append((q, r, h0))
    v.check("no state reads at its lowest-set-bit endpoint (any q, any rung)",
            not lowbit_reads, len(lowbit_reads))

    # the mechanism, checked as an identity rather than an observation.
    # h0 = A-11+j0 is the lowest set bit of m, v2(xhat) = h0, and
    # x' = xhat >> h0 is odd with 0 < x' < 2^{A-h0} = 2^{11-j0} <= 2^11.
    # Writing B_{h0} = j D - x' (j >= 1): D odd and x' odd give B odd iff j
    # even, and a dip additionally needs B < D/64, i.e. jD - D/64 < x' < 2^11,
    # which for j >= 2 forces D < 2^11/(2 - 1/64) < 1033.
    mech_bad, dip_bound_bad = [], []
    for r in rungs:
        A, D = r[0], D_of[r]
        for q in range(QLO, QHI):
            j0 = (q & -q).bit_length() - 1
            h0 = A - 11 + j0
            xhat = cells[(q, r)]["xhat"]
            if xhat == 0:               # q = 2^11 only: base 0 is a nonunit,
                continue                # never keyhole-admissible
            xprime = xhat >> h0
            if xhat != (xprime << h0) or xprime % 2 == 0 \
                    or not 0 < xprime < (1 << (11 - j0)):
                mech_bad.append(("v2", q, r, j0, xhat))
                continue
            B = (-xprime) % D
            jj = (xprime + B) // D
            if jj * D - B != xprime or (B % 2 == 1) != (jj % 2 == 0):
                mech_bad.append(("parity", q, r))
            # the size bound: a dip at h0 needs jj even AND B < D/64
            if B % 2 == 1 and (B << V) < D and D >= 1033:
                dip_bound_bad.append((q, r, jj, B, D))
    v.check("v2(xhat) = h0 with odd cofactor x' < 2^{11-j0}, and the carry "
            "parity at h0 is exactly 'j even'", not mech_bad, len(mech_bad))
    v.check("no rung with D >= 1033 admits a dip at the lowest-set-bit "
            "endpoint (the proved hypothesis, tested on every cell)",
            not dip_bound_bad, len(dip_bound_bad))
    v.check("all six enumerated conductors clear the D >= 1033 hypothesis",
            all(D_of[r] >= 1033 for r in rungs),
            sorted(D_of[r] for r in rungs))

    # (c) the classification: gaps <= 6 implies read-free at every rung
    gapfree = [q for q in range(QLO, QHI)
               if all(b - a <= 6 for a, b in zip(set_bits(q), set_bits(q)[1:]))]
    report["gap_criterion_count"] = len(gapfree)
    print("q_with_all_setbit_gaps_le_6=" + str(len(gapfree)) + " of 2048")
    viol = [(q, r) for q in gapfree for r in rungs if cells[(q, r)]["reads"]]
    v.check("every gap<=6 parameter is read-free at all six enumerated rungs",
            not viol, len(viol))

    # hostile rectangle: the criterion off the spine, A=11..34, K=1..55
    rect_fail, rect_cells = None, 0
    for A in range(11, 35):
        for K in range(1, 56):
            D = abs((1 << A) - 3 ** K)
            if D <= 1:
                continue
            rect_cells += 1
            for q in gapfree:
                if reads_at(q, A, D):
                    rect_fail = (A, K, q)
                    break
            if rect_fail:
                break
        if rect_fail:
            break
    v.check(f"gap<=6 family read-free across a hostile ({rect_cells}-rung) rectangle",
            rect_fail is None, {"rungs": rect_cells, "params": len(gapfree),
                                "first_failure": rect_fail})

    # (d) the converse, measured.  Proved direction: gap<=6 => read-free at
    #     EVERY rung.  Converse is NOT proved (a gap>=7 makes an endpoint
    #     tape-eligible, but the dip is rung-dependent) -- so it is measured
    #     over the six enumerated rungs and recorded as computational evidence.
    gapfree_set = set(gapfree)
    gappy = [q for q in range(QLO, QHI) if q not in gapfree_set]
    gappy_reading = [q for q in gappy
                     if any(cells[(q, r)]["reads"] for r in rungs)]
    report["converse"] = {"gap_ge_7_params": len(gappy),
                          "of_which_read_somewhere_in_the_six_rungs":
                              len(gappy_reading)}
    print("converse=" + json.dumps(report["converse"]))
    v.check("over the six enumerated rungs the criterion is an exact iff: "
            "every gap>=7 parameter does read somewhere",
            len(gappy_reading) == len(gappy),
            f"{len(gappy_reading)}/{len(gappy)}")
    ambient_zero = {q for q in range(QLO, QHI)
                    if not any(cells[(q, r)]["reads"] for r in rungs)}
    v.check("SET EQUALITY: the depth-6 ambient zero-read set IS the gap<=6 set",
            ambient_zero == gapfree_set, (len(ambient_zero), len(gapfree_set)))
    # the converse is rung-dependent: how many single rungs suffice?
    per_rung = {f"{r}": sum(1 for q in gappy if cells[(q, r)]["reads"])
                for r in rungs}
    print("gap_ge_7_params_reading_at_each_single_rung=" + json.dumps(per_rung))
    v.check("no SINGLE rung witnesses the converse (so the iff is a property "
            "of the six-rung family, not of one conductor)",
            all(n < len(gappy) for n in per_rung.values()),
            sorted(per_rung.values()))

    # (e) the attack's ray q=3072 and its sibling 3584 are members
    v.check("attack's C5 ray q=3072 is a member of the gap<=6 family",
            3072 in gapfree, sorted(set_bits(3072)))
    v.check("the other depth-6 survivor q=3584 is a member too",
            3584 in gapfree, sorted(set_bits(3584)))
    universal_rays = [(1 << 12) - (1 << (12 - t)) for t in range(2, 13)]
    v.check("all 11 pure-run rays 2^12-2^{12-t} are members",
            all(x in gapfree for x in universal_rays), universal_rays)

    # ---------------------------------------------------------------- P3
    fams = [BASE_FAMILY,
            (EXTENSIONS[0],) + BASE_FAMILY,
            tuple(EXTENSIONS[:2][::-1]) + BASE_FAMILY,
            tuple(EXTENSIONS[::-1]) + BASE_FAMILY]
    marg = []
    for fam in fams:
        reading = sum(1 for q in range(QLO, QHI)
                      if any(cells[(q, r)]["reads"] for r in fam))
        adm = sum(1 for q in range(QLO, QHI)
                  if all(cells[(q, r)]["sheet"] in KEYHOLE for r in fam))
        marg.append({"depth": len(fam), "reading_of_2048": reading,
                     "zero_read_of_2048": 2048 - reading, "keyhole": adm})
    report["marginal"] = marg
    print("marginal_rates=" + json.dumps(marg))
    added_reads = marg[-1]["reading_of_2048"] - marg[0]["reading_of_2048"]
    killed_by_sheet = marg[0]["keyhole"] - marg[-1]["keyhole"]
    v.check("three added rungs create <=5 new reading threads out of 2048",
            0 <= added_reads <= 5, added_reads)
    v.check("the same three rungs remove 98 of the 100 admissible threads "
            "by the SHEET filter alone", killed_by_sheet == 98, killed_by_sheet)
    v.check("sheet attrition exceeds read attrition by more than an order "
            "of magnitude", killed_by_sheet >= 10 * max(added_reads, 1),
            (killed_by_sheet, added_reads))

    # (f) the conditional density is NOT monotone -- correcting the loose
    #     'rises to 4/4 and 2/2' phrasing in OBSTRUCTION_LOG.
    dens = []
    for fam in fams:
        adm = [q for q in range(QLO, QHI)
               if all(cells[(q, r)]["sheet"] in KEYHOLE for r in fam)]
        z = [q for q in adm if not any(cells[(q, r)]["reads"] for r in fam)]
        dens.append((len(z), len(adm)))
    report["conditional_density"] = dens
    print("conditional_density=" + json.dumps(dens))
    v.check("conditional density dips at depth 4 before rising (not monotone)",
            dens[1][0] / dens[1][1] < dens[0][0] / dens[0][1],
            [f"{a}/{b}" for a, b in dens])

    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=1, sort_keys=True))

    status = "PASS" if not v.failed else "FAIL"
    print(f"OWN READ-FREE CLASSIFICATION: {status} checks={v.checks} "
          f"failed={v.failed or 'none'}")
    return 0 if not v.failed else 1


def reads_at_state(n: int, A: int, D: int) -> list[int]:
    """Read endpoints of an arbitrary height-A orbit state n (not just q 2^{A-11})."""
    xhat = (D * (n - (1 << A))) % (1 << A)
    b = (-xhat) % D
    out = []
    for h in range(A + 1):
        if h >= V and b % 2 == 1 and (b << V) < D and \
                ((n >> (h - V)) & MASK) == (1 << V):
            out.append(h)
        b = (b + (b % 2) * D) // 2
    return out


if __name__ == "__main__":
    sys.exit(main())
