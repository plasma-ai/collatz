"""Exact finite evidence for L2285's ordered balanced integer-path family.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence/main.py
Reconstructs the explicit n=32927,c=13481 mechanical word, its complete
rational orbit and all ordinary paths with five incoming exponents. Checks
all incoming/outgoing guards, both strict orders, three shifts, exact total
balance and unequal joins. Standard library and tools.Checker; exact arithmetic;
allow a few minutes and about 2 GiB memory. Reads/writes no files. This is a
family of paths, not an integer cycle or a uniform exclusion theorem.
"""
from fractions import Fraction
import json

from tools import evidence_parser
from util.construction import BLOCKS, CHECKER, common_cycle, fast_order, literal_return, require


def check_controls():
    """Preserve the four actual integer cycles for the affine controls."""
    for q, c, values in ((3, -1, (5, 7)),
                         (3, -1, (17, 25, 37, 55, 41, 61, 91)),
                         (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27))):
        for i, x in enumerate(values):
            n = q*x+c
            a = (n & -n).bit_length()-1
            require(n >> a == values[(i+1) % len(values)], "literal affine control cycle")


def main():
    """Reconstruct the compact witness and test its entire stated scope."""
    evidence_parser(__doc__, quick=False).parse_args()
    check_controls()
    K, E, m = 79335, 125743, 5
    n, c = 2*K-E, 2*E-3*K
    labels = tuple(2*((i+1)*c//n-i*c//n) for i in range(n))
    w = tuple(a for t in labels for a in BLOCKS[t])
    D, xs = common_cycle(w)
    H = (max(xs)//D).bit_length()-2
    require((len(w), sum(w), H) == (K, E, 32), "exact mechanical input and scale")
    full = fast_order(w, D, xs, H, depths=(m,), keep_near=True, past_guards=True)
    require(full["holes"] == n and full["max_return_length"] == 3, "complete hole decomposition")
    data = full["levels"][0]
    require(data["nearest_matching"]["both_orders"], "initial source and target orders")
    v = data["near_replay"]
    ys, zs = v["sources"], v["images"]
    before = sum(zs)-sum(ys)
    unit, shift = 4*3**m, 32*3**m
    require(before % unit == 0, "sum defect in common hole congruence")
    need = -before//unit
    direction = 1 if need >= 0 else -1
    changed = []
    for i, (block, (a, b)) in enumerate(zip(v["blocks"], v["intervals"])):
        if len(changed) == abs(need):
            break
        if block != (1, 2):
            continue
        candidate = ys[i]+direction*shift
        if not Fraction(a) <= candidate < Fraction(b):
            continue
        image = literal_return(candidate, block, H)
        require(image-zs[i] == direction*9*shift//8, "exact P image adjustment")
        ys[i], zs[i] = candidate, image
        changed.append(i)
    require(len(changed) == abs(need), "enough guarded P positions to cancel sum")
    require(sum(zs) == sum(ys), "global source and target sums agree exactly")
    order = v["rank_order"]
    source_gap = min(ys[b]-ys[a] for a, b in zip(order, order[1:]))
    target_gap = min(zs[(b-1) % n]-zs[(a-1) % n] for a, b in zip(order, order[1:]))
    require(source_gap > 0 and target_gap > 0, "both orders survive the correction")
    differences = [zs[i]-ys[(i+1) % n] for i in range(n)]
    require(all(d % unit == 0 for d in differences), "all five-step incoming congruences survive")
    # Independently replay each complete incoming ordinary path and its guards.
    anchor = 0
    for block, initial in zip(v["blocks"], ys):
        require(block == w[anchor:anchor+len(block)], "actual cuts match nominal P/R boundaries")
        y = initial
        for ell in range(len(block)+1):
            ix = (anchor+ell) % K
            upper = 1 << (xs[ix]//D).bit_length()
            require(upper//2 <= y < upper, "outgoing state shares its exact binade")
            if ell < len(block):
                numerator = 3*y+1
                require(numerator % (1 << block[ell]) == 0, "outgoing division integral")
                y = numerator >> block[ell]
                require(y % 2 == 1, "outgoing valuation exact")
        y = initial
        for ell in range(1, m+1):
            ix = (anchor-ell) % K
            a = w[ix]
            numerator = (1 << a)*y-1
            require(numerator % 3 == 0, "actual integer predecessor")
            y = numerator//3
            require(y > 0 and y % 2 == 1, "positive odd incoming predecessor")
            upper = 1 << (xs[ix]//D).bit_length()
            require(upper//2 <= y < upper, "incoming path shares actual dyadic binade")
            rational_hole = a == 1 and (1 << H)*D <= xs[ix] < (2 << H)*D and 3*xs[ix]+D >= (4 << H)*D
            integer_hole = a == 1 and (1 << H) <= y < (2 << H) and 3*y+1 >= (4 << H)
            require(rational_hole == integer_hole, "incoming hole guards agree")
        anchor += len(block)
    require(anchor == K, "the cuts cover the exact full word")
    mismatches = [i for i, d in enumerate(differences) if d]
    require(mismatches, "zero total defect does not glue the cycle")
    j = mismatches[0]
    out = {"input": {"K": K, "E": E, "n": n, "c": c, "H": H, "past_depth": m,
                     "rule": "mechanical P/R word; nearest guarded residue; shift first admissible P positions"},
           "before_total_defect": before, "after_total_defect": 0,
           "all_incoming_real_guards": True,
           "P_source_shift": direction*shift, "modified_positions": changed,
           "minimum_source_gap": source_gap, "minimum_target_gap": target_gap,
           "unequal_joins": len(mismatches), "positive_defects": sum(d > 0 for d in differences),
           "negative_defects": sum(d < 0 for d in differences),
           "first_mismatch": {"cut": j, "source": ys[j], "image": zs[j],
                              "next_source": ys[(j+1) % n], "defect": differences[j]}}
    require(before == -2916 and changed == [0, 1, 3], "specified three-shift construction")
    require((source_gap, target_gap) == (46656, 52488), "stated minimum order gaps")
    require((len(mismatches), sum(d > 0 for d in differences), sum(d < 0 for d in differences))
            == (31361, 15658, 15703), "complete nonzero defect counts")
    require(out["first_mismatch"] == {"cut": 1, "source": 6832019803,
            "image": 7686022279, "next_source": 7686023251, "defect": -972},
            "explicit unequal join")
    print(json.dumps(out, indent=2))
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
