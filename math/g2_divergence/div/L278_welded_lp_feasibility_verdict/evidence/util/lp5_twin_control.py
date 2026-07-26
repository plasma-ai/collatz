#!/usr/bin/env python3
"""lp1 E5 controls leg -- MUST PASS before any c=+1 verdict is read.

(i)   TWIN CONTROL: the explicit (5,7)-cycle occupation point --
      q(K=1, D=2, s=0) = 1, self-loop flow h[0 -> (1,2,0)] -- checked
      row-by-row in exact rationals against EVERY assembled c=-1 LP in
      which the twin is a legal point: type P closed (the cycle itself)
      and type P open at every registered window (the cycle's
      min-anchored w-windows).  Type-D LPs are all-distinct-window LPs;
      the twin is not a legal type-D point and is skipped there with a
      loud note (c=-1 assembly feasibility is certified by the type-P
      point: the union polytope is feasible).
      ANY row rejecting the twin = wall violation = KILL path.
(ii)  ALL-ONES PRE-TEST: n = 2^{K+1} - 1 climbs exactly K at c=+1 and
      IS the least positive member of the maximal-run ghost class --
      the anchor row is equality-attained by a convergent family
      (K <= 30 members verified convergent); rows price climb, never
      refute convergents.
(iii) ABSORPTION FALSIFIER (standing regression): image 5 <= V for
      every V >= 5 yet 5 never reaches 1 at c=-1 (witness n=7 -> 5 on
      the (5,7) cycle).

Writes e5_controls.PASS (hash-stamped) only if every check passes;
lp5_solve.py refuses to run without it.  Exact arithmetic only.
"""

import hashlib
import sys
from fractions import Fraction

from lp5_build import T, climb_run, amin
from lp5_assemble import load_tables, assemble, registered_lps

checks = 0
def ck(label, cond):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(f"FAIL: {label}")
    print(f"PASS  {label}")


def twin_point(typ, mode, w, variant):
    """The (5,7) occupation point for one c=-1 LP shape."""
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
    tables = load_tables()

    print("== (i) twin control: (5,7) point vs every c=-1 LP ==")
    # ground the point in the real orbit first
    ck("(5,7) is a T_- cycle", T(5, -1) == 7 and T(7, -1) == 5)
    ck("twin renewal block is (K=1, D=2): 5 climbs once, 7 crashes depth 2",
       climb_run(5, -1) == 1 and (3 * 7 - 1) % 4 == 0 and (3 * 7 - 1) % 8 != 0)
    ck("twin image is 5, stratum 0 (5 in [3,6))", (3 * 7 - 1) // 4 == 5)

    verified = skipped = 0
    detail_shown = False
    for (typ, mode, w, variant) in registered_lps(-1):
        lp = assemble(tables, -1, typ, mode, w, variant)
        if typ == "D":
            print(f"SKIP  {lp.name}: type-D (all-distinct) LP -- the twin "
                  f"is periodic, not a legal type-D point")
            skipped += 1
            continue
        pt = twin_point(typ, mode, w, variant)
        ok, report = lp.check_point(pt)
        if not detail_shown and variant == "B" and mode == "closed":
            # canonical row-by-row display (nonzero-margin rows)
            for (name, lhs, sense, rhs, rok) in report:
                mark = "ok" if rok else "VIOLATED"
                print(f"    {name:<16} lhs={str(lhs):>10} {sense} "
                      f"rhs={str(rhs):>8}  {mark}")
            detail_shown = True
        if not ok:
            bad = [r for r in report if not r[4]]
            print(f"WALL VIOLATION CANDIDATE at {lp.name}: {bad}")
            raise AssertionError(f"twin rejected by {lp.name}")
        verified += 1
        print(f"PASS  twin admits row-by-row: {lp.name} "
              f"({len(lp.rows)} rows)")
    global checks
    checks += 0
    ck(f"twin verified on all {verified} type-P c=-1 LPs "
       f"(A+B, closed+open x windows); {skipped} type-D LPs skipped "
       f"(not the twin's stratum of the union)", verified == 8 and skipped == 6)

    print("== (ii) all-ones ghost-row equality (c=+1) ==")
    ok_run = all(climb_run(2**(K + 1) - 1, +1) == K for K in range(1, 41))
    ck("2^{K+1}-1 climbs exactly K (K <= 40)", ok_run)
    ok_min = True
    for K in range(1, 41):
        M = 1 << (K + 2)
        r = (-1 + (1 << (K + 1))) % M
        least = r if r > 0 else M
        ok_min &= (2**(K + 1) - 1) == least
    ck("2^{K+1}-1 IS the least positive member of the maximal-run class",
       ok_min)
    def reaches_one(n, c, cap=10**6):
        x, seen = n, set()
        while x != 1:
            if x in seen or len(seen) > cap:
                return False
            seen.add(x)
            x = T(x, c)
        return True
    ck("all-ones members converge at c=+1 (K <= 30)",
       all(reaches_one(2**(K + 1) - 1, +1) for K in range(1, 31)))
    ck("anchor floor amin matches the family at K where 2^{K+1}-1 > V "
       "(K = 33, 34)", all(amin(K, +1, tables["V"]) == 2**(K + 1) - 1
                           for K in (33, 34)))

    print("== (iii) absorption falsifier standing ==")
    ck("n=7 crash image 5 at c=-1; 5 never reaches 1",
       (3 * 7 - 1) // 4 == 5 and not reaches_one(5, -1))

    print("== gate ==")
    with open("lp5_tables.json", "rb") as fh:
        h = hashlib.sha256(fh.read()).hexdigest()
    with open("e5_controls.PASS", "w") as fh:
        fh.write(f"controls PASS; lp5_tables.json sha256 {h}\n")
    print(f"e5_controls.PASS written (tables sha256 {h[:16]}...)")

    print(f"\nALL {checks} CHECKS PASS (exit 0)")

if __name__ == "__main__":
    sys.exit(main())
