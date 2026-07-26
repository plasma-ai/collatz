#!/usr/bin/env python3
"""lp1 E5 independent certificate re-check (dsc1-PATTERN harness).

Re-checks EVERY emitted exact certificate against the SERIALIZED LP
rows (lp5_lps.json, regenerated deterministically by lp5_assemble.py
if absent) with its own row-evaluation code path: JSON -> Fraction ->
row-by-row comparison.  Nothing here calls the solver or the LP class;
independence scope: the checking arithmetic and the spot re-derivation
of row coefficients are independent; the row SET is the object under
test and is read from the serialized bytes.

  1. all 14 c=+1 verdict points (lp5_certs.json) satisfy every row of
     their serialized LP;
  2. the twin (5,7) control points satisfy every row of the serialized
     c=-1 type-P LPs (closed + open x windows, A and B);
  3. spot re-derivation: R2/R6 coefficients of the spiral cell and the
     R7.K1 row bound are recomputed from the theorem statements
     (L92 + certified enclosure; L142; N-count) and compared to the
     serialized bytes;
  4. the V = 2^40 secondary certificates re-checked against an
     in-memory re-assembly (declared shared-assembly scope).

Exit 0 iff every certificate re-verifies.
"""

import json
import os
import subprocess
import sys
from fractions import Fraction

checks = 0
def ck(label, cond):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(f"FAIL: {label}")
    print(f"PASS  {label}")


def load_lps(path="lp5_lps.json"):
    if not os.path.exists(path):
        print("lp5_lps.json absent -- regenerating deterministically")
        subprocess.run([sys.executable, "lp5_assemble.py"], check=True)
    with open(path) as fh:
        return json.load(fh)


def check_point_serialized(lpj, point):
    """Independent row check: point {varname: Fraction} vs serialized
    rows.  Returns (ok, first_bad_row)."""
    vidx = {v: i for i, v in enumerate(lpj["vars"])}
    vals = [Fraction(0)] * len(lpj["vars"])
    for k, v in point.items():
        if k not in vidx:
            if v != 0:
                return False, f"unknown var {k}"
            continue
        if v < 0:
            return False, f"negative {k}"
        vals[vidx[k]] = v
    for row in lpj["rows"]:
        lhs = Fraction(0)
        for vi, c in row["coefs"].items():
            lhs += Fraction(c) * vals[int(vi)]
        rhs = Fraction(row["rhs"])
        ok = (lhs <= rhs) if row["sense"] == "<=" else \
             (lhs >= rhs) if row["sense"] == ">=" else (lhs == rhs)
        if not ok:
            return False, row["name"]
    return True, None


def twin_point(mode, w, variant):
    pt = {"q[1,2,0]": Fraction(1)}
    if variant == "B":
        if mode == "closed":
            pt["h[0->1,2,0]"] = Fraction(1)
        else:
            pt["h[0->1,2,0]"] = Fraction(w - 1, w)
            pt["al[1,2,0]"] = Fraction(1, w)
            pt["om[0]"] = Fraction(1, w)
    return pt


def main():
    lps = load_lps()
    with open("lp5_certs.json") as fh:
        certs = json.load(fh)

    print("== 1. c=+1 verdict certificates vs serialized rows ==")
    n_ok = 0
    for name, cert in certs.items():
        assert cert["verdict"] == "FEASIBLE"
        pt = {k: Fraction(v) for k, v in cert["point"].items()}
        ok, bad = check_point_serialized(lps[name], pt)
        if not ok:
            raise AssertionError(f"cert fails re-check: {name} at {bad}")
        n_ok += 1
    ck(f"all {n_ok} c=+1 certificates re-verified row-by-row "
       f"(independent evaluator)", n_ok == 14)

    print("== 2. twin control points vs serialized c=-1 rows ==")
    n_ok = 0
    for variant in ("A", "B"):
        for (mode, w) in (("closed", None), ("open", 16),
                          ("open", 64), ("open", 256)):
            name = f"c-1.P.{mode}.w{w}.{variant}"
            ok, bad = check_point_serialized(
                lps[name], twin_point(mode, w, variant))
            if not ok:
                raise AssertionError(f"twin fails re-check: {name} at {bad}")
            n_ok += 1
    ck(f"twin (5,7) point re-verified on all {n_ok} serialized "
       f"c=-1 type-P LPs", n_ok == 8)

    print("== 3. spot re-derivation of row coefficients ==")
    # R2.nondesc coefficient of q[1,2,0] in c+1.D.open.w64.A:
    # (K+D) - (L_hi + eps)(K+1) with K=1, D=2, L_hi = 301994/190537,
    # eps = (1/(3*2^32))*(100/69)  (theorem: L92 + non-descent +
    # certified enclosure/ln2 bounds)
    L_hi = Fraction(301994, 190537)
    eps = Fraction(1, 3 * 2**32) * Fraction(100, 69)
    lpj = lps["c+1.D.open.w64.A"]
    vidx = {v: i for i, v in enumerate(lpj["vars"])}
    r2 = next(r for r in lpj["rows"] if r["name"] == "R2.nondesc")
    got = Fraction(r2["coefs"][str(vidx["q[1,2,0]"])])
    want = Fraction(3) - (L_hi + eps) * 2
    ck("R2.nondesc coef of q[1,2,0] = 3 - 2(L_hi + eps) exactly "
       "(re-derived from L92 + enclosure)", got == want)
    r6 = next(r for r in lpj["rows"] if r["name"] == "R6.wedge")
    got6 = Fraction(r6["coefs"][str(vidx["q[1,2,0]"])])
    ck("R6.wedge coef of q[1,2,0] = 4*3 - 7*2 = -2 exactly "
       "(re-derived from L142's 4e <= 7p - 1)",
       got6 == Fraction(-2) and Fraction(r6["rhs"]) == Fraction(-1, 64))
    # R7 rows exist only where sum N < w; K=1 has huge N -> no row
    ck("no R7.K1 row at w=64 (N(1,*,*) >> w; omitted rows cannot bind)",
       not any(r["name"] == "R7.K1" for r in lpj["rows"]))

    print("== 4. V = 2^40 secondary certificates ==")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from lp5_build import build_tables, enclose_log2_3, eps_plus
    from lp5_assemble import assemble, load_tables, registered_lps
    tables = load_tables()
    V40 = 2**40
    cells40, edges40 = build_tables(+1, V40)
    L_lo_, L_hi_ = enclose_log2_3()
    t40 = {"V": V40, "L_lo": L_lo_, "L_hi": L_hi_,
           "eps_plus": eps_plus(V40),
           "cells_p": cells40, "edges_p": edges40,
           "cells_m": tables["cells_m"], "edges_m": tables["edges_m"]}
    with open("lp5_certs_v40.json") as fh:
        certs40 = json.load(fh)
    n_ok = 0
    for (typ, mode, w, variant) in registered_lps(+1):
        lp = assemble(t40, +1, typ, mode, w, variant)
        cert = certs40[lp.name]
        pt = {k: Fraction(v) for k, v in cert["point"].items()}
        ok, _ = lp.check_point(pt)
        if not ok:
            raise AssertionError(f"V40 cert fails: {lp.name}")
        n_ok += 1
    ck(f"all {n_ok} V=2^40 certificates re-verified "
       f"(in-memory re-assembly, declared shared-assembly scope)",
       n_ok == 14)

    print(f"\nALL {checks} CHECKS PASS (exit 0)")

if __name__ == "__main__":
    sys.exit(main())
