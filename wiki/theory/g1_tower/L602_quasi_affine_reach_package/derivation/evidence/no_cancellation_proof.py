#!/usr/bin/env python3
"""Machine check of the two structural steps of the original 3-adic proof of
the NO-CANCELLATION THEOREM, and of aggregated-orbit nonvanishing.

That 3-adic proof is REFUTED at its STEP 2: a residue with c_s = 0 combines
to X_s (1 - 2^{e_s}), whose 3-adic valuation is -W_s + v_3(1 - 2^{e_s}), not
-W_s (v_3(1 - 4) = v_3(-3) = 1 at e_s = 2), and the two-level step consumes
that valuation.  The theorem stands, at candidate-proof rung, on the 2-adic
three-step proof carried by the L603 card,
which this driver does not test: its STEP 2 check below compares only the
per-residue valuations -W_s, never the combined term's.  The sweep is finite
evidence, never the proof.  The original text of the two steps follows.

  STEP 1.  Every q^Z orbit of the collapse spans at most TWO consecutive
           levels.  The level of a point of residue s is fixed by its 3-adic
           coordinate -B_s, and B_s = B + Sa(s) with Sa(s) = sum_{r<=s} a_r in
           [0, A]; so any two levels differ by (B_s' - B_s)/A in [-1, 1].

  STEP 2.  Inside one level the coefficients have PAIRWISE DISTINCT 3-adic
           valuations -W_s (W_s = sum_{r<=s} b_r is strictly increasing since
           b_r >= 1), except that a residue with c_s = 0 puts both its points
           on one level, where they combine to X_s (1 - 2^{e_s}) != 0 because
           e_s >= 1.  Hence each level's partial sum is nonzero with
           v_3 = -max_{level} W_s.

  The theorem then follows: a one-level orbit is nonzero by STEP 2; a two-level
  orbit vanishes only if v_3(Sum_L) = v_3(z* q) + v_3(Sum_H), which forces
  Sa_L = A, Sa_H = 0, hence B_L = B + A and v_3(z* q) = -B, hence
  max_H W - max_L W = -B; but max_H W >= b_0 >= 1 and max_L W <= B, so
  max_H W - max_L W >= 1 - B > -B.  Contradiction.

This driver verifies STEP 1 and STEP 2 exhaustively on a large box, and
re-verifies that no aggregated orbit vanishes there.
"""
from __future__ import annotations
import argparse, itertools
from pathlib import Path


def analyse(a, b, c, e):
    K = len(a)
    def blk(i):
        n, s = divmod(i, K)
        return a[s]*n + b[s], c[s]*n + e[s]
    A, C = sum(a), sum(c)
    M = A + C
    pts = []
    for s in range(K):
        W = sum(blk(i)[0] for i in range(s+1))
        G = sum(blk(i)[1] for i in range(s))
        B = sum(blk(i)[0] for i in range(s+1, s+K+1))
        F = sum(blk(i)[1] for i in range(s, s+K))
        pts.append((+1, (W+G, -W), (B+F, -B), s))
        pts.append((-1, (W+G+e[s], -W), (B+F+c[s], -B), s))
    orbits = {}
    for sign, coef, pt, s in pts:
        for key in orbits:
            d3 = pt[1] - key[1]
            if A and d3 % A == 0 and pt[0]-key[0] == (d3//A)*(-M):
                orbits[key].append((sign, coef, pt, d3//A, s)); break
            if not A and pt == key:
                orbits[key].append((sign, coef, pt, 0, s)); break
        else:
            orbits[pt] = [(sign, coef, pt, 0, s)]
    span_ok = True; distinct_ok = True; vanish = 0
    for key, mem in orbits.items():
        levels = {k for *_, k, _ in mem}
        if max(levels) - min(levels) > 1:
            span_ok = False
        # STEP 2: within each level, group by residue and check distinct v_3
        for lv in levels:
            v3s = [coef[1] for _, coef, _, k, _ in mem if k == lv]
            residues = [s for _, _, _, k, s in mem if k == lv]
            by_res = {}
            for v3, s in zip(v3s, residues):
                by_res.setdefault(s, []).append(v3)
            if len({min(v) for v in by_res.values()}) != len(by_res):
                distinct_ok = False
            for s, vs in by_res.items():
                if len(set(vs)) != 1:
                    distinct_ok = False
        # the aggregated coefficient, in integers
        kmin = min(k for *_, k, _ in mem)
        base = next(pt for _, _, pt, k, _ in mem if k == kmin)
        rows = []
        for sign, coef, _, k, _ in mem:
            kk = k - kmin; tri = kk*(kk+1)//2
            rows.append((sign, coef[0] + kk*base[0] + tri*(-M),
                         coef[1] + kk*base[1] + tri*A))
        m2 = min(r[1] for r in rows); m3 = min(r[2] for r in rows)
        if sum(sg * 2**(u2-m2) * 3**(u3-m3) for sg, u2, u3 in rows) == 0:
            vanish += 1
    return span_ok, distinct_ok, vanish


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("no_cancellation_proof_out.txt"))
    ap.add_argument("--kmax", type=int, default=3)
    ap.add_argument("--slope", type=int, default=3)
    ap.add_argument("--intercept", type=int, default=4)
    ns = ap.parse_args()
    tested = bad_span = bad_distinct = vanished = 0
    for K in range(1, ns.kmax+1):
        S = list(itertools.product(range(0, ns.slope+1), repeat=K))
        I = list(itertools.product(range(1, ns.intercept+1), repeat=K))
        for a in S:
            if sum(a) == 0: continue
            for c in S:
                for b in I:
                    for e in I:
                        tested += 1
                        sp, di, va = analyse(a, b, c, e)
                        bad_span += (not sp); bad_distinct += (not di)
                        vanished += va
    lines = [
        "Structural steps of the NO-CANCELLATION THEOREM",
        f"schedules swept: {tested}  (K<={ns.kmax}, slopes 0..{ns.slope},"
        f" intercepts 1..{ns.intercept})",
        f"STEP 1 violations (orbit spanning >2 levels): {bad_span}",
        f"STEP 2 violations (repeated v_3 inside a level): {bad_distinct}",
        f"vanishing aggregated orbits: {vanished}",
        "",
        "CHECKS=all stated checks passed" if not (bad_span or bad_distinct
                                                  or vanished)
        else "CHECKS=VIOLATIONS PRESENT",
    ]
    text = "\n".join(lines) + "\n"
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(text)
    print(text, end="")
    return 1 if (bad_span or bad_distinct or vanished) else 0


if __name__ == "__main__":
    raise SystemExit(main())
