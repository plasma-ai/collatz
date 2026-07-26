#!/usr/bin/env python3
"""lp1 E5 assembly leg -- rows of the welded basin-avoidance LP.

Builds, per (sign c, type, mode, window w, variant), the exact-rational
LP whose rows are THEOREMS about the occupation vector of a w-block
renewal window (min-anchored; see plan + proof page lp1_5) of a
basin-avoiding orbit at sign c:

  variant A (aggregate)  vars: q[cell] >= 0, tail buckets (q, P, E)x3
  variant B (flow)       adds: h[(s_src, cell)] on live edges, tail
                         relief flows, start/end boundary vars

  types: P (eventually periodic; closed mode = per-period occupation,
         open mode = w-window), D (all-distinct; open mode only; adds
         R7 anti-collision rows)

Rows carry pure-rational SOUND-SIDED coefficients: every occurrence of
log2(3) is replaced by the certified convergent on the side that can
only WEAKEN the row (L_lo = 176251/111202 < log2 3 < L_hi =
301994/190537, both integer-power-certified in lp5_build).  Row
provenance and sound-side choice are serialized with each row.

R5 (corridor, L189 T1 / L225 T0 lineage) is NOT an assembled row: the
PLAN's draft occupation form was unsound in direction (its RHS used a
LOWER bound on the window-start value where validity needs an upper),
and the sound min-anchored form -- x_start < V 2^{s_min+1} via the
least occupied stratum, the audit's soundness repair -- is vacuous at every
registered window, first biting near w ~ 2^40.5 at V = 2^32.
Dropping it only RELAXES the LPs.  The vacuity is quantified in
lp5_price.py -- an S*-death input; the (n3) door is an anchoring
mechanism with bite at FEASIBLE window sizes.

Exact Fractions only.  Run as a script: assembles all registered LPs
both signs, prints row/var counts, writes lp5_lps.json.
"""

import json
import sys
from fractions import Fraction

from lp5_build import KCAP, WINDOWS

STRATA = (0, 1, 2, 3)


def load_tables(path="lp5_tables.json"):
    with open(path) as fh:
        raw = json.load(fh)
    T = {
        "V": raw["V"],
        "L_lo": Fraction(int(raw["L_lo"][0]), int(raw["L_lo"][1])),
        "L_hi": Fraction(int(raw["L_hi"][0]), int(raw["L_hi"][1])),
        "eps_plus": Fraction(int(raw["eps_plus"][0]), int(raw["eps_plus"][1])),
    }
    for sign, ck, ek in (("p", "cells_p", "edges_p"), ("m", "cells_m", "edges_m")):
        cells = {}
        for k, d, s, n in raw[ck]:
            cells[(k, d, s)] = None if n == "inf" else int(n)
        T["cells_" + sign] = cells
        T["edges_" + sign] = set(tuple(e) for e in raw[ek])
    return T


class LP:
    """Exact-rational LP: named vars >= 0, rows sum(coef*var) sense rhs."""

    def __init__(self, name):
        self.name = name
        self.vars = []          # var names in order
        self.vidx = {}
        self.rows = []          # (name, {vi: Fraction}, sense, Fraction, note)

    def var(self, name):
        if name not in self.vidx:
            self.vidx[name] = len(self.vars)
            self.vars.append(name)
        return self.vidx[name]

    def row(self, name, coefs, sense, rhs, note=""):
        d = {}
        for vname, c in coefs.items():
            c = Fraction(c)
            if c != 0:
                d[self.var(vname)] = d.get(self.var(vname), Fraction(0)) + c
        self.rows.append((name, d, sense, Fraction(rhs), note))

    def check_point(self, point):
        """Exact row-by-row check of {varname: Fraction}; returns
        (ok, [(rowname, lhs, sense, rhs, ok_row), ...])."""
        vals = [Fraction(0)] * len(self.vars)
        for k, v in point.items():
            if k not in self.vidx:
                if v != 0:
                    return False, [("UNKNOWN VAR " + k, None, None, None, False)]
                continue
            vals[self.vidx[k]] = Fraction(v)
        if any(v < 0 for v in vals):
            return False, [("NONNEG", None, None, None, False)]
        report, ok_all = [], True
        for name, d, sense, rhs, _ in self.rows:
            lhs = sum((c * vals[vi] for vi, c in d.items()), Fraction(0))
            ok = (lhs <= rhs) if sense == "<=" else \
                 (lhs >= rhs) if sense == ">=" else (lhs == rhs)
            ok_all &= ok
            report.append((name, lhs, sense, rhs, ok))
        return ok_all, report

    def to_json(self):
        return {
            "name": self.name,
            "vars": self.vars,
            "rows": [
                {"name": n, "sense": s, "rhs": str(r),
                 "coefs": {str(vi): str(c) for vi, c in d.items()},
                 "note": note}
                for (n, d, s, r, note) in self.rows
            ],
        }


def cellname(cell):
    return f"q[{cell[0]},{cell[1]},{cell[2]}]"


def assemble(tables, c, typ, mode, w, variant):
    """Assemble one LP.  typ in {'P','D'}; mode in {'open','closed'}
    (closed only for P); w = window (ignored for closed: pass None);
    variant in {'A','B'}."""
    assert typ in ("P", "D") and variant in ("A", "B")
    assert mode == "closed" if w is None else mode == "open"
    sign = "p" if c == +1 else "m"
    cells = tables["cells_" + sign]
    edges = tables["edges_" + sign]
    L_lo, L_hi = tables["L_lo"], tables["L_hi"]
    eps = tables["eps_plus"] if c == +1 else Fraction(0)
    lp = LP(f"c{c:+d}.{typ}.{mode}.w{w}.{variant}")

    # per-block linear forms: mass, pgen = avg(K+1), egen = avg(K+D)
    mass, pgen, egen = {}, {}, {}
    for cell in cells:
        K, D, s = cell
        nm = cellname(cell)
        mass[nm] = Fraction(1)
        pgen[nm] = Fraction(K + 1)
        egen[nm] = Fraction(K + D)
    for b in ("TK", "TD", "TJ"):
        mass[f"q{b}"] = Fraction(1)
        pgen[f"P{b}"] = Fraction(1)
        egen[f"E{b}"] = Fraction(1)

    # R1: total mass 1
    lp.row("R1.mass", mass, "==", 1, "renewal conservation")

    # tail-bucket consistency (loud tails, never dropped):
    #   TK: K>=35, 2<=D<=42;  TD: K<=34, D>=43;  TJ: both
    lp.row("tail.TK.p_lo", {"PTK": 1, "qTK": -36}, ">=", 0, "K>=35 => K+1>=36")
    lp.row("tail.TK.ed_lo", {"ETK": 1, "PTK": -1, "qTK": -1}, ">=", 0, "D>=2")
    lp.row("tail.TK.ed_hi", {"ETK": 1, "PTK": -1, "qTK": -41}, "<=", 0, "D<=42")
    lp.row("tail.TD.p_lo", {"PTD": 1, "qTD": -1}, ">=", 0, "K>=0")
    lp.row("tail.TD.p_hi", {"PTD": 1, "qTD": -35}, "<=", 0, "K<=34")
    lp.row("tail.TD.ed_lo", {"ETD": 1, "PTD": -1, "qTD": -42}, ">=", 0, "D>=43")
    lp.row("tail.TJ.p_lo", {"PTJ": 1, "qTJ": -36}, ">=", 0, "K>=35")
    lp.row("tail.TJ.ed_lo", {"ETJ": 1, "PTJ": -1, "qTJ": -42}, ">=", 0, "D>=43")

    # R2 (L92 T1 + min-anchored non-descent, lp1_5): e <= p(L + eps_c);
    # sound side L -> L_hi.  (c=-1: eps = 0 since the correction
    # product is < 1 there.)
    r2 = {k: v for k, v in egen.items()}
    for k, v in pgen.items():
        r2[k] = r2.get(k, Fraction(0)) - (L_hi + eps) * v
    lp.row("R2.nondesc", r2, "<=", 0,
           f"e <= p(L+eps), L->L_hi={L_hi}, eps={eps}")

    if typ == "P" and mode == "closed":
        # cycle closure (Cor B / lp1_2 control stratum): c=+1 drift < 0,
        # c=-1 drift > 0; sound sides L->L_lo resp. L->L_hi.
        dr = {}
        Lside = L_lo if c == +1 else L_hi
        for k, v in pgen.items():
            dr[k] = Lside * v
        for k, v in egen.items():
            dr[k] = dr.get(k, Fraction(0)) - v
        if c == +1:
            lp.row("R2.closure", dr, "<=", 0, "cycle drift < 0, L->L_lo")
        else:
            lp.row("R2.closure", dr, ">=", 0, "cycle drift > 0, L->L_hi")

    # R6 wedge (L142 T2 at c=+1; lp1_4 transport at c=-1): 4e <= 7p - 1
    # per window; closed mode uses the sound weakening 4e < 7p (period
    # length unknown).
    r6 = {}
    for k, v in egen.items():
        r6[k] = 4 * v
    for k, v in pgen.items():
        r6[k] = r6.get(k, Fraction(0)) - 7 * v
    if mode == "open":
        lp.row("R6.wedge", r6, "<=", Fraction(-1, w), "4e <= 7p - 1")
    else:
        lp.row("R6.wedge", r6, "<=", 0, "4e <= 7p - 1 -> 4e < 7p (period)")

    # R7 anti-collision (type D only; distinct values): per K, aggregated
    # over (D, s<=2) live cells: w * sum q <= sum N.  Rows with
    # sum N >= w are omitted (cannot bind: sum q <= 1).  Tails and 3+
    # strata omitted from both sides (sound).
    if typ == "D":
        assert mode == "open" and w is not None
        for K in range(KCAP + 1):
            tot, coefs = 0, {}
            for (k, d, s), n in cells.items():
                if k == K and s <= 2 and n is not None:
                    coefs[cellname((k, d, s))] = Fraction(1)
                    tot += n
            if coefs and tot < w:
                lp.row(f"R7.K{K}", coefs, "<=", Fraction(tot, w),
                       f"w*q <= N, sum N = {tot}")

    # variant B: stratum-aggregated flow structure (Palm/rate form)
    if variant == "B":
        strat_cells = {s: [cell for cell in cells if cell[2] == s]
                       for s in STRATA}
        # in-decomposition: q(cell) = sum_s h[s->cell] + zT[cell] + alpha[cell]
        for cell in cells:
            nm = cellname(cell)
            coefs = {nm: Fraction(1)}
            for s in STRATA:
                if (s, cell[0], cell[1], cell[2]) in edges:
                    coefs[f"h[{s}->{cell[0]},{cell[1]},{cell[2]}]"] = Fraction(-1)
            coefs[f"zT[{cell[0]},{cell[1]},{cell[2]}]"] = Fraction(-1)
            if mode == "open":
                coefs[f"al[{cell[0]},{cell[1]},{cell[2]}]"] = Fraction(-1)
            lp.row(f"B.in.{cell}", coefs, "==", 0, "in-flow decomposition")
        # out-balance per stratum: mass_s = out_s + z[s] + omega_s
        for s in STRATA:
            coefs = {}
            for cell in strat_cells[s]:
                coefs[cellname(cell)] = Fraction(1)
            for (ss, k, d, s2) in edges:
                if ss == s:
                    coefs[f"h[{ss}->{k},{d},{s2}]"] = \
                        coefs.get(f"h[{ss}->{k},{d},{s2}]", Fraction(0)) - 1
            coefs[f"z[{s}]"] = Fraction(-1)
            if mode == "open":
                coefs[f"om[{s}]"] = Fraction(-1)
            lp.row(f"B.out.s{s}", coefs, "==", 0, "stratum out-balance")
        # tail relief: out-of-tail and in-to-tail equal total tail mass
        tin = {f"z[{s}]": Fraction(1) for s in STRATA}
        tout = {f"zT[{cell[0]},{cell[1]},{cell[2]}]": Fraction(1)
                for cell in cells}
        tin["zTT"] = tout["zTT"] = Fraction(1)
        if mode == "open":
            tin["alT"] = Fraction(1)
            tout["omT"] = Fraction(1)
        for b in ("TK", "TD", "TJ"):
            tin[f"q{b}"] = tin.get(f"q{b}", Fraction(0)) - 1
            tout[f"q{b}"] = tout.get(f"q{b}", Fraction(0)) - 1
        lp.row("B.tail.in", tin, "==", 0, "flow into tail = tail mass")
        lp.row("B.tail.out", tout, "==", 0, "flow out of tail = tail mass")
        # boundary: one start, one end (open windows); none when closed
        if mode == "open":
            al = {f"al[{cell[0]},{cell[1]},{cell[2]}]": Fraction(1)
                  for cell in cells}
            al["alT"] = Fraction(1)
            lp.row("B.start", al, "==", Fraction(1, w), "first block")
            om = {f"om[{s}]": Fraction(1) for s in STRATA}
            om["omT"] = Fraction(1)
            lp.row("B.end", om, "==", Fraction(1, w), "last block")

    return lp


REGISTERED = []
def registered_lps(c):
    """The registered LP grid for one sign: (typ, mode, w, variant)."""
    grid = []
    for variant in ("A", "B"):
        grid.append(("P", "closed", None, variant))
        for w in WINDOWS:
            grid.append(("P", "open", w, variant))
            grid.append(("D", "open", w, variant))
    return grid


def main():
    tables = load_tables()
    print("== assemble all registered LPs, both signs ==")
    print("R5 corridor (L189 T1 primary, L225 T0 lineage): NOT an "
          "assembled row -- the sound min-anchored occupation form "
          "(x_start < V 2^{s_min+1}, the audit's soundness repair) is vacuous at "
          "every registered window, first biting near w ~ 2^40 at "
          "V = 2^32; margins quantified in lp5_price.py; next-row "
          "family (n3) = anchoring with bite at feasible w.")
    out = {}
    for c in (+1, -1):
        for (typ, mode, w, variant) in registered_lps(c):
            lp = assemble(tables, c, typ, mode, w, variant)
            out[lp.name] = lp.to_json()
            print(f"{lp.name}: {len(lp.vars)} vars, {len(lp.rows)} rows")
    with open("lp5_lps.json", "w") as fh:
        json.dump(out, fh)
    print(f"lp5_lps.json written ({len(out)} LPs)")

if __name__ == "__main__":
    sys.exit(main())
