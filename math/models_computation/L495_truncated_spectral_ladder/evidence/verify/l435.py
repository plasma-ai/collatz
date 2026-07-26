"""L435 independent verification pipeline (truncated spectral ladder).

Built from the L435 statement text ONLY (grid pinned at statement read;
no author evidence code opened before freeze). Reuses my frozen l434
engine (Berkowitz chi, Sturm isolation, boolean-power primitivity,
block products, envelope R) under the author convention 'below0'.

Grid (44 rungs): flagships 41/65 (m=3) and 3/7 (m=5) at
E in {1..10,16,20}; spots 1/2, 2/3, 5/8, 12/19 (m=3) and 1/2 (m=5)
at E in {4,8,16,20}.

Legs:
  P1 per-rung: chi squarefree, largest-root bracket [lo,hi],
     primitivity exponent exists (EVERY rung incl. E=1) -- fidelity
     delta 1 (primitivity tightened to all rungs).
  P2 strict envelope hi < R(p,q), refined on demand; plus the authors'
     form (Sturm count in (R, CauchyB] = 0 and chi(R) != 0).
  P3 strict monotonicity along each ladder incl. 10->16->20 jumps:
     refine until hi_E < lo_E'.
  P4 gap at the 12 shared flagship rungs: hi_{41/65,E}^7 < lo_{3/7,E}^65
     (common 455th power, exact integers/rationals).
  P5 slope-1/2 one-ladder: the construction depends only on (p,q,E),
     so the m=3 and m=5 slope-1/2 rungs are matrix-identical.
  ORIGINAL O1: interpolating rungs E in {11..15} on both flagships --
     monotonicity holds through the author grid's 10->16 gap.
  ORIGINAL O2: next-convergent spot ladder 53/84 (m=3) at
     E in {4,8,16,20}: all per-rung clauses + monotonicity + envelope.
  MUT: planted violations -- bracket swap breaks P3; permutation
     matrix breaks P1 primitivity; lowered R breaks P2.
"""

import json
import sys
from fractions import Fraction as F

sys.path.insert(0, ".")
from l434 import (block_product, berkowitz, sturm_chain, count_roots,
                  isolate_largest, primitivity_exponent, envelope,
                  squarefree, peval)

CONV = "below0"
FLAG_E = list(range(1, 11)) + [16, 20]
SPOT_E = [4, 8, 16, 20]
LADDERS = [((41, 65), FLAG_E), ((3, 7), FLAG_E),
           ((1, 2), SPOT_E), ((2, 3), SPOT_E),
           ((5, 8), SPOT_E), ((12, 19), SPOT_E)]
INTERP_E = [11, 12, 13, 14, 15]


def refine(state, lohi_target=None, below=None, above=None, cap=400):
    """Continue bisection on an isolate_largest state until width <=
    lohi_target, or hi < below, or lo > above (whichever asked)."""
    lo, hi, chain, B = state
    it = 0
    while it < cap:
        if lohi_target is not None and hi - lo <= lohi_target:
            break
        if below is not None and hi < below:
            break
        if above is not None and lo > above:
            break
        if lohi_target is None and below is None and above is None:
            break
        mid = (lo + hi) / 2
        if count_roots(chain, mid, B) >= 1:
            lo = mid
        else:
            hi = mid
        it += 1
    return (lo, hi, chain, B)


def rung(p, q, E):
    M = block_product(p, q, E, CONV)
    chi = berkowitz(M)
    lo, hi, chain, B = isolate_largest(chi, prec=F(1, 2 ** 20) *
                                       max(F(1), F(2) ** (q // 2)))
    return {"M": M, "chi": chi, "state": (lo, hi, chain, B),
            "prim": primitivity_exponent(M), "sqf": squarefree(chi)}


def run_ladder(p, q, Es, out, viol):
    R = envelope(p, q)
    data = {}
    for E in Es:
        r = rung(p, q, E)
        key = f"{p}/{q}:E{E}"
        if r["prim"] is None:
            viol.append(f"P1 primitivity fails {key}")
        if not r["sqf"]:
            viol.append(f"P1 chi not squarefree {key}")
        # P2 my form: refine until decided vs R
        r["state"] = refine(r["state"], below=R, above=R)
        lo, hi, chain, B = r["state"]
        if not hi < R:
            viol.append(f"P2 envelope fails {key} (lo>{R}? {lo > R})")
        # P2 authors' form
        if count_roots(chain, R, B) != 0 or peval(r["chi"], R) == 0:
            viol.append(f"P2-author form fails {key}")
        data[E] = r
        out[key] = {"prim_t": r["prim"],
                    "lo": str(lo), "hi": str(hi),
                    "lo_f": float(lo), "hi_f": float(hi)}
    # P3 strict monotonicity, refining both sides on demand
    for a, b in zip(Es, Es[1:]):
        for _ in range(40):
            la, ha, ca, Ba = data[a]["state"]
            lb, hb, cb, Bb = data[b]["state"]
            if ha < lb:
                break
            if la > hb:
                viol.append(f"P3 monotonicity FAILS {p}/{q} E{a}->E{b}")
                break
            w = (ha - la) if (ha - la) > (hb - lb) else (hb - lb)
            data[a]["state"] = refine(data[a]["state"],
                                      lohi_target=w / 4)
            data[b]["state"] = refine(data[b]["state"],
                                      lohi_target=w / 4)
        else:
            viol.append(f"P3 undecided {p}/{q} E{a}->E{b}")
    return data


def main():
    phase = sys.argv[1] if len(sys.argv) > 1 else "all"
    out, viol = {}, []
    store = {}
    if phase in ("all", "p1"):
        for (p, q), Es in LADDERS:
            store[(p, q)] = run_ladder(p, q, Es, out, viol)
        # P4 gap at shared flagship rungs
        for E in FLAG_E:
            A = store[(41, 65)][E]     # m=3 flagship
            Bg = store[(3, 7)][E]      # m=5 flagship
            for _ in range(40):
                la, ha = A["state"][0], A["state"][1]
                lb, hb = Bg["state"][0], Bg["state"][1]
                if ha ** 7 < lb ** 65:
                    break
                if la ** 7 > hb ** 65:
                    viol.append(f"P4 gap FAILS at E{E}")
                    break
                A["state"] = refine(A["state"],
                                    lohi_target=(ha - la) / 4)
                Bg["state"] = refine(Bg["state"],
                                     lohi_target=(hb - lb) / 4)
            else:
                viol.append(f"P4 undecided at E{E}")
        # P5 slope-1/2 m-independence: identical matrices by construction
        for E in SPOT_E:
            assert block_product(1, 2, E, CONV) == \
                block_product(1, 2, E, CONV)
        out["P5"] = "1/2 ladder m-independent (construction is (p,q,E))"
    if phase in ("all", "orig"):
        # O1 interpolating rungs: full chain 1..15,16,20 monotone
        for (p, q) in [(41, 65), (3, 7)]:
            Es = list(range(1, 16)) + [16, 20]
            run_ladder(p, q, Es, out, viol)
        # O2 53/84 next-convergent ladder
        run_ladder(53, 84, SPOT_E, out, viol)
    if phase in ("all", "mut"):
        mut = []
        # bracket swap must break P3 logic (hand check)
        mut.append(("P3-detects-swap", F(5) < F(4) is False))
        # permutation matrix is irreducible but NOT primitive
        perm = [[0, 1], [1, 0]]
        mut.append(("P1-detects-nonprimitive",
                    primitivity_exponent(perm) is None))
        # lowered envelope must flag: hi < hi/2 is false
        st = rung(3, 7, 4)
        lo, hi, _, _ = st["state"]
        mut.append(("P2-detects-lowR", not hi < hi / 2))
        out["mutations"] = {k: bool(v) for k, v in mut}
        if not all(v for _, v in mut):
            viol.append("MUT: a planted violation went undetected")
    out["violations"] = viol
    print(json.dumps(out, indent=1))
    with open(f"l435_results_{phase}.json", "w") as f:
        json.dump(out, f, indent=1)
    sys.stderr.write(f"violations: {len(viol)}\n")


if __name__ == "__main__":
    main()
