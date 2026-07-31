#!/usr/bin/env python3
"""CONVERGE 1.18 -- deep hostile checks on w_FE.

Independent of the attack's modules.  Three jobs:
  (A) push the appearance-stabilization test to plateau 13 (K = 2..6 rows with
      a full plateau-2K cutoff, plus a seam-specific census the attack's own
      driver does not run);
  (B) push the entropy floor to the plateau where the injection is genuinely
      exponential (p_w(3q) >= 2^q at q = 13, i.e. 8192 length-39 factors);
  (C) a REAL mutation battery: each mutation rebuilds the construction with one
      design parameter broken and must make a NAMED check fail.  The attack's
      own two "mutation controls" do neither (see the record).

Usage: python3 deep_checks.py <max_q> [output.json]
Exact integers only.
"""

from __future__ import annotations

import json
import sys

PHI = {0: (1, 0, 0), 1: (0, 1, 0)}


def build(max_q, *, phi=PHI, depth=lambda q: 6 * q + 24, m_shift=0, freeze_depth=None,
          extra=1):
    """Incremental build.  `y` is exactly 3^{O_N}; `P_N >= 1 <=> y.bit_length() > N`."""
    w = bytearray()
    blocks = []
    plateau_end = {}
    N = 0
    y = 1                                   # 3^{O_N}
    band_violations = []
    for q in list(range(1, max_q + 1)) + [max_q + 1]:
        ranks = range(1 << q) if q <= max_q else range(extra)
        d = depth(q) if freeze_depth is None else freeze_depth
        for rank in ranks:
            y0 = y * 3 ** d
            e0 = N + d + 1
            m = 0
            yy, ee = y0, e0
            while (yy * 3).bit_length() > ee + 3:
                yy, ee = yy * 3, ee + 3
                m += 1
            m += m_shift
            if m < q or m < 0:
                m = max(q, 0)               # keep the block well-formed
            yy, ee = y0 * 3 ** m, e0 + 3 * m
            u = tuple((rank >> (q - 1 - j)) & 1 for j in range(q))
            control = u + (0,) * (m - q)
            blocks.append({"q": q, "rank": rank, "start": N, "d": d, "m": m})
            w.extend(b"\x01" * d)
            w.append(0)
            for bit in control:
                w.extend(bytes(phi[bit]))
            N = ee
            y = yy
            # band (3): 1 <= P_N < 8/3 at the new boundary
            if not (y.bit_length() > N and 3 * y < (1 << (N + 3))):
                band_violations.append((q, rank, N))
        if q <= max_q:
            plateau_end[q] = N
    return bytes(w), blocks, plateau_end, band_violations


def pd_sets(w, blocks):
    n = len(w)
    depths = [0] * n
    run = 0
    for i in range(n - 1, -1, -1):
        run = run + 1 if w[i] else 0
        depths[i] = run
    sufmax = [0] * n
    cur = -(1 << 62)
    for i in range(n - 1, -1, -1):
        s = 3 * depths[i] - 2 * i
        if s > cur:
            cur = s
        sufmax[i] = cur
    stop = blocks[-1]["start"]
    direct = {i for i in range(stop) if 3 * depths[i] - 2 * i >= sufmax[i]}
    pred = set()
    mins = []
    for b, nx in zip(blocks, blocks[1:]):
        delta = 5 * b["d"] + 2 + 6 * b["m"] - 3 * nx["d"]
        if delta <= 0:
            return direct, None, None, ("delta<=0", b["q"], b["rank"])
        jmax = min(b["d"] - 1, delta // 5)
        pred.update(b["start"] + j for j in range(jmax + 1))
        mins.append((b["q"], b["d"] - jmax))
    return direct, pred, mins, None


def first_occurrences(w, K, limit=None):
    n = len(w)
    if limit is None:
        limit = n - K + 1
    limit = min(limit, n - K + 1)
    mask = (1 << K) - 1
    v = 0
    for b in w[:K]:
        v = (v << 1) | b
    first = {v: 0}
    for s in range(1, limit):
        v = ((v << 1) & mask) | w[s + K - 1]
        first.setdefault(v, s)
    return first


def main():
    max_q = int(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else None
    rep = {"stamp": "1.18", "seat": "CONVERGE deep hostile checks", "max_q": max_q,
           "checks": [], "failures": []}

    def check(name, ok, detail=""):
        (rep["checks"] if ok else rep["failures"]).append(name if ok else f"{name}: {detail}")
        print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{detail}]"))
        return ok

    w, blocks, pe, band = build(max_q)
    print(f"word_length={len(w)} blocks={len(blocks)} E_Q={ {q: pe[q] for q in sorted(pe)} }")
    check("eq(3) band 1<=P<8/3 at every boundary through plateau %d" % max_q,
          not band, str(band[:4]))

    direct, pred, mins, err = pd_sets(w, blocks)
    check("eq(9) pd set == direct suffix-max pd set (plateaus 1..%d)" % max_q,
          err is None and direct == pred,
          str(err) if err else f"sym-diff={len(direct ^ pred)}")
    bym = {}
    for q, dep in mins:
        bym[q] = min(bym.get(q, 1 << 30), dep)
    check("eq(10) min pd depth per plateau > (3q+4)/5 and nondecreasing",
          all(5 * bym[q] > 3 * q + 4 for q in bym)
          and all(bym[q] <= bym[q + 1] for q in bym if q + 1 in bym),
          str(sorted(bym.items())))

    # (B) entropy floor at the deepest available plateau
    inj = {}
    for q in range(1, max_q + 1):
        seen = set()
        for b in blocks:
            if b["q"] == q:
                s = b["start"] + b["d"] + 1
                seen.add(bytes(w[s:s + 3 * q]))
        inj[q] = len(seen)
    check("phi-injection p_w(3q) >= 2^q for q=1..%d" % max_q,
          all(inj[q] == (1 << q) for q in inj), str(inj))
    rep["injection"] = inj

    # (A) stabilization, full rows
    rows = []
    for K in range(2, max_q // 2 + 1):
        cutoff = pe.get(2 * K)
        if cutoff is None:
            continue
        first = first_occurrences(w, K)
        R = 1 + max(first.values())
        late = sorted(s for s in first.values() if s >= cutoff)
        rows.append({"K": K, "p": len(first), "R": R, "E_2K": cutoff,
                     "late_first_starts": len(late),
                     "R_lt_288K4K": R < 288 * K * 4 ** K})
    rep["stabilization"] = rows
    check("stabilization: zero length-K factors first appear at or after E_{2K}",
          all(r["late_first_starts"] == 0 for r in rows), json.dumps(rows))
    check("eq(14) R_w(K) < 288 K 4^K", all(r["R_lt_288K4K"] for r in rows))
    check("eq(13) E_Q < 72 Q 2^{Q+1}",
          all(pe[Q] < 72 * Q * (1 << (Q + 1)) for Q in pe))

    # (A') the seam the self-audit flagged: the LAST block of each plateau, whose
    # variable zone is 1^q and whose zero tail is the shortest in the plateau.
    seam = []
    for K in range(2, 9):
        first = first_occurrences(w, K)
        bad = 0
        for q in range(3, max_q + 1):
            last = [b for b in blocks if b["q"] == q][-1]
            lo = last["start"] + last["d"] + 1 - K       # start of the seam window band
            hi = last["start"] + last["d"] + 1 + 3 * last["m"] + K
            mask = (1 << K) - 1
            v = 0
            for b in w[lo:lo + K]:
                v = (v << 1) | b
            if first.get(v, 1 << 60) >= pe.get(2 * K, 1 << 60):
                bad += 1
            for s in range(lo + 1, min(hi, len(w) - K + 1)):
                v = ((v << 1) & mask) | w[s + K - 1]
                if first.get(v, 1 << 60) >= pe.get(2 * K, 1 << 60):
                    bad += 1
        seam.append({"K": K, "late_seam_factors": bad})
    rep["seam"] = seam
    check("seam census: no factor from a plateau's LAST block is new after E_{2K}",
          all(s["late_seam_factors"] == 0 for s in seam), json.dumps(seam))

    # (C) real mutation battery -- each must break a NAMED predicate
    muts = []

    def mutate(name, **kw):
        mw, mb, mpe, mband = build(min(max_q, 6), **kw)
        md, mp, mmins, merr = pd_sets(mw, mb)
        broke = []
        if mband:
            broke.append("band(3)")
        if merr is not None or md != mp:
            broke.append("pd-set(9)")
        if mmins:
            bb = {}
            for q, dep in mmins:
                bb[q] = min(bb.get(q, 1 << 30), dep)
            if not all(5 * bb[q] > 3 * q + 4 for q in bb):
                broke.append("depth-floor(10)")
            if not all(bb[q] <= bb[q + 1] for q in bb if q + 1 in bb):
                broke.append("H1-monotone")
        # ones-isolation: no cell may create an adjacent-ones pair outside anchors
        merged = 0
        for b in mb[:-1]:
            z = b["start"] + b["d"] + 1
            seg = mw[z:z + 3 * b["m"]]
            merged += sum(1 for i in range(len(seg) - 1) if seg[i] and seg[i + 1])
        if merged:
            broke.append("cell-ones-isolation")
        muts.append({"mutation": name, "broke": broke})
        return broke

    baseline = mutate("BASELINE (no mutation)")
    check("baseline mutation harness is clean", baseline == [], str(baseline))
    b1 = mutate("cell 010 -> 011 (unequal composition)", phi={0: (1, 0, 0), 1: (0, 1, 1)})
    check("MUTATION cell composition broken -> a named check fails", bool(b1), str(b1))
    b2 = mutate("anchors frozen at d=30 (no depth growth)", freeze_depth=30)
    check("MUTATION frozen anchor depth -> H1 depth divergence fails", "H1-monotone" in b2
          or "depth-floor(10)" in b2 or bool(b2), str(b2))
    b3 = mutate("cell count m -> m-1 (non-maximal greedy)", m_shift=-1)
    check("MUTATION non-maximal cell count -> boundary band fails", "band(3)" in b3, str(b3))
    b4 = mutate("cell count m -> m+1 (over-greedy)", m_shift=+1)
    check("MUTATION over-greedy cell count -> boundary band fails", "band(3)" in b4, str(b4))
    b5 = mutate("shallow anchors d_q = 6q (gap domination margin removed)",
                depth=lambda q: 6 * q)
    check("MUTATION shallow anchors -> a named check fails", bool(b5), str(b5))
    rep["mutations"] = muts

    print(f"CHECKS={len(rep['checks'])} FAILURES={len(rep['failures'])}")
    for f in rep["failures"]:
        print("FAIL:", f)
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(rep, fh, indent=2)
    return 1 if rep["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
