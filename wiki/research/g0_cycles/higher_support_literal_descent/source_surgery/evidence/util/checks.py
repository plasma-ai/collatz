"""Replay declared cells, source-only algorithms and literal witnesses.

All comparisons use exact arithmetic and explicit exceptions, including under -O.
Assets contain mathematical input words and witnesses, never a success receipt.
"""
from fractions import Fraction as F
from pathlib import Path
import json

from common import check, canon, compositions, phases, prefix, rank
from selection import selector, parity, shortcut_phases
from affine import certificate, quotient_product, smooth
from exchange import exact_checks, finite_width_remainder, greedy
from atomic import atomic

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CELLS = None


def read(name):
    return json.loads((ASSETS / (name + ".json")).read_text())


def algebra():
    w, v = (1, 1, 4, 3, 2), (1, 1, 1, 1, 7)
    c = [F(n, 40) for n in (-128, 124, -65, 173, -64)]
    sw, sv = prefix(w), prefix(v)
    h = [cj / 2**sj for cj, sj in zip(c, sw)]
    check(quotient_product(w, h) == [F(2**s) for s in sv][::-1], "ring product")
    k, a = len(w), sum(w)
    ext = sw + [s + a for s in sw]
    rows = [[2**(ext[i+j]-sw[j]) for j in range(k)] for i in range(k)]
    check([sum(x*y for x, y in zip(row, c)) for row in rows] == [2**s for s in sv],
          "all mass rows")
    check(sum(c) == 1, "signed unit mass")
    xs, ys = phases(w), phases(v)
    check(xs[0].denominator == 361 and ys[0].denominator == 1805, "ramified conductor failure")
    check(sum(ci*xi for ci, xi in zip(c, xs)) == ys[0], "literal source transport")
    for word, m, b in [(w, 3, 1), (v, 3, 1), ((1, 2), 3, -1),
                       ((1, 1, 5), 5, 1), ((2, 2, 2), 3, 1), ((1, 1, 3), 3, 5)]:
        k, a = len(word), sum(word)
        sp, xx = prefix(word), phases(word, m, b)
        gamma = [2**s*x for s, x in zip(sp, xx)][::-1]
        product = [-m*g for g in gamma]
        for j, g in enumerate(gamma):
            product[(j+1) % k] += g*(2**a if j+1 == k else 1)
        check(product == [F(b*2**s) for s in sp][::-1], "cycle element")
    check(phases((1, 1, 3), 3, 5) == [19, 31, 49], "integer does not mean b-multiple")
    x = F(165, 101)
    for _ in range(2):
        x = (3*x+1)/4
        check(x.numerator % 2 and x.denominator % 2, "rational common odd prefix")
    check(F(165, 101)-1 == F(64, 101), "grid factor is indispensable")
    return "Exact ring identity, ramified counterexample, forcing and shadow controls"


def selection_cells():
    global CELLS
    CELLS = []
    for expected in read("cells"):
        w = tuple(expected["source"]["word"])
        m, b = expected["m"], expected["b"]
        result = selector(expected["name"], w, m, b, expected["requested_conductor"])
        for key, value in expected.items():
            check(result[key] == value, expected["name"] + ": " + key)
        if sum(w) <= 15:
            admitted = {canon(v) for v in compositions(sum(w), len(w))
                        if expected["requested_conductor"] % phases(v, m, b)[0].denominator == 0}
            check(len(admitted) == result["admitted_rotation_classes"], "independent composition census")
        CELLS.append(result)
    return "Complete full-modulus matching in all sixteen declared cells"


def cells():
    if CELLS is None:
        raise RuntimeError("Run complete cell matching before its consumers")
    return CELLS


def affine_certificates():
    for expected in read("certificates"):
        result = certificate(expected["name"], tuple(expected["source"]), tuple(expected["target"]),
                             F(expected["maps"][0][0]), expected["m"], expected["b"])
        for key, value in expected.items():
            actual = list(result[key]) if key in ("source", "target") else result[key]
            check(actual == value, expected["name"] + ": " + key)
    retained = next(r for r in read("certificates") if r["name"] == "retained")
    states = [tuple(map(F, row)) for row in retained["maps"]]
    edges = []
    for i, (c, d) in enumerate(states):
        for j, (cp, dp) in enumerate(states):
            check(dp != 0, "nonzero state intercept")
            te = (3*d+1-c)/dp
            ta = te*cp/c
            if all(t.denominator == 1 and t >= 2 and int(t) & (int(t)-1) == 0 for t in (te, ta)):
                edges.append((i, j, int(ta).bit_length()-1, int(te).bit_length()-1))
    expected_edges = [(i, (i+1) % 15, retained["source"][i], retained["target"][i]) for i in range(15)]
    check(edges == expected_edges, "complete learned-state graph at all positive exponents")
    return "All incident rows, four-phase evaluations, coefficient seams and exact state graph"


def two_block_obstruction():
    cell = cells()[0]
    w = tuple(cell["source"]["word"])
    xs = phases(w)
    checked = 0
    for row in cell["lower_targets"]:
        v = tuple(row["word"])
        ys = phases(v)
        for i in range(15):
            for j in range(15):
                sa = sb = 0
                for t in range(1, 15):
                    sa += w[(i+t-1) % 15]
                    sb += v[(j+t-1) % 15]
                    if sa != sb or xs[(i+t) % 15] == xs[i]:
                        continue
                    c = (ys[(j+t) % 15]-ys[j])/(xs[(i+t) % 15]-xs[i])
                    d = ys[j]-c*xs[i]
                    checked += 1
                    check(c == 0 or not (smooth(c.denominator, (2, 3)) and
                                        smooth(d.denominator, (2, 3))),
                          "no common nonconstant localized map on two proper blocks")
    check(checked > 0, "nonempty equal-block-count comparison")
    return "Complete eight-target common-affine two-block obstruction"


def local_obstructions():
    check(exact_checks() == 16382, "all binary middles through length twelve")
    check(finite_width_remainder() == read("width_exceptions"), "complete finite width remainder")
    return "Exact exchange/burst identities and all 68833 positive cells below A=1024"


def source_paths():
    for spec in read("paths"):
        w = tuple(spec["words"][0])
        if spec["algorithm"] == "greedy":
            result = greedy(spec["name"], w, spec["m"], spec["b"], spec["desired_q"])
        else:
            result = atomic(spec["name"], w, spec["m"], spec["b"], spec["desired_q"],
                            spec["depth"], spec["guard"], spec["normalize_each"])
        check([row["word"] for row in result["path"]] == spec["words"], "source-selected path")
        original = rank(w, spec["m"], spec["b"])
        previous = original
        for v in spec["words"][1:]:
            r = rank(tuple(v), spec["m"], spec["b"])
            check(r < previous and r < original, "rank against current and original primitives")
            previous = r
    for cell in cells():
        if not cell["source"]["positive"]:
            result = atomic(cell["name"], tuple(cell["source"]["word"]), cell["m"], cell["b"])
            check(result.get("rejected") == "negative source", "negative control guard")
    return "Greedy, retained-factor and primitive-aware atomic paths plus native controls"


def complement_holonomy():
    for expected, cell in zip(read("complements"), cells()[:12]):
        w = tuple(cell["source"]["word"])
        m, b = cell["m"], cell["b"]
        sb = parity(w)
        tb = tuple(1-x for x in sb)
        xs, ys = shortcut_phases(sb, m, b), shortcut_phases(tb, m, b)
        check(ys[0].denominator == expected["target"]["conductor"], "complement conductor")
        check((min(ys) > 0) == expected["target"]["positive"], "complement sign")
        r, d = F(1), ys[0]-xs[0]
        d0 = d
        for i, (a, e) in enumerate(zip(sb, tb)):
            check(r*xs[i]+d == ys[i], "pointwise affine evaluation")
            rp = F(m)**(e-a)*r
            dp = (m**e*d+b*e-rp*b*a)/2
            check(rp*F(m**a, 2) == F(m**e, 2)*r, "binary slope identity")
            check(rp*F(b*a, 2)+dp == F(m**e, 2)*d+F(b*e, 2), "binary forcing identity")
            r, d = rp, dp
        check(r == F(m)**(len(sb)-2*sum(sb)) and d-d0 == (1-r)*xs[0], "coefficient holonomy")
    return "Twelve native complementary returns and point/coefficient closure distinction"


def shadow_support():
    tested = 0
    for cell in cells()[:15]:
        q, m, b = cell["source"]["conductor"], cell["m"], cell["b"]
        sb = parity(cell["source"]["word"])
        xs = shortcut_phases(sb, m, b)
        a, k = len(sb), sum(sb)
        upper = q*F(b*2**(a-k)*(m**k-2**k), (m-2)*(2**a-m**k))
        num_max = upper.numerator//upper.denominator
        for row in cell["lower_targets"]:
            tb = parity(row["word"])
            for r in range(a):
                rb = tb[r:]+tb[:r]
                ys = shortcut_phases(rb, m, b)
                scaled = [q*x for x in xs+ys]
                check(all(x.denominator == 1 for x in scaled), "one odd native grid")
                check(max(scaled) <= num_max, "same-cell shortcut envelope")
                span = int(max(scaled)-min(scaled))
                check(span > 0, "nonzero grid span")
                length = span.bit_length()-1
                h = sum(x != y for x, y in zip(sb, rb))
                lower = (a+length)//(length+1)
                lower += lower % 2
                check(h >= lower, "necessary cyclic support")
                for cut in range(a):
                    ell = 0
                    while sb[(cut+ell) % a] == rb[(cut+ell) % a]:
                        ell += 1
                    delta = q*(xs[cut]-ys[cut])
                    check(delta.denominator == 1 and delta != 0, "nonzero scaled difference")
                    check(int(delta) % 2**ell == 0 and ell <= length, "common-block divisibility")
            tested += 1
    check(tested == 29, "declared lower-target pairs")
    return "All 29 target pairs at every cyclic alignment, including the grid scaling"


def adaptive_support():
    for expected in read("adaptive"):
        name = "retained_family_r4" if expected["name"] == "retained_r4_adaptive" else expected["name"]
        cell = next(c for c in cells() if c["name"] == name)
        sb = parity(cell["source"]["word"])
        candidates = []
        for row in cell["lower_targets"]:
            tb = parity(row["word"])
            changes, cut = min((sum(x != y for x, y in zip(sb, tb[r:]+tb[:r])), r)
                               for r in range(len(sb)))
            check(changes % 2 == 0, "equal-weight edit parity")
            candidates.append(dict(**row, exchanges=changes//2, edit_alignment=cut))
        if not candidates:
            check("outcome" in expected, "declared empty cell")
            continue
        selected = min(candidates, key=lambda r: (r["exchanges"], r["primitive_period"],
                                                   F(r["maximum"]), r["word"]))
        check(selected == expected["selected"], "minimum-support native output")
        q, m, b = cell["source"]["conductor"], cell["m"], cell["b"]
        a, k = len(sb), sum(sb)
        upper = q*F(b*2**(a-k)*(m**k-2**k), (m-2)*(2**a-m**k))
        span_bound = upper.numerator//upper.denominator-1
        check(span_bound > 0, "positive support envelope")
        length = span_bound.bit_length()-1
        lower = (a+length)//(length+1)
        lower += lower % 2
        check(lower//2 == expected["necessary_exchanges"] and
              selected["exchanges"] == expected["minimum_exchanges"] and
              2*selected["exchanges"] >= lower, "adaptive bound and selected support")
    return "Adaptive minimum three/two/six-exchange outputs and all native controls"
