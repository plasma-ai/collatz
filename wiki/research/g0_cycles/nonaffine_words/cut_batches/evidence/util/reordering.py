"""Every strict submultiset word of each finite source, modulo rotation.

This tests the arbitrary-arc-reordering repair. Its finite completeness is
only for these retained controls, never for an unknown ordinary source.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F

from .cuts import arc, candidate, canon, carry, controls, determinant, need, phases


def words(counts, limit, prefix=()):
    if prefix:
        yield prefix
    if len(prefix) == limit:
        return
    for e in sorted(counts):
        if counts[e]:
            counts[e] -= 1
            yield from words(counts, limit, prefix + (e,))
            counts[e] += 1


def assign(v, w):
    """Assign each emitted exponent a distinct actual source edge."""
    slots = defaultdict(list)
    for i, e in enumerate(w):
        slots[e].append(i)
    return [slots[e].pop() for e in v]


def main():
    report = {}
    finite_controls = controls + [("U0_native", 3, 4069, (2, 3, 7))]
    for name, m, d, w in finite_controls:
        xs = phases(w, m, d)
        integer_source = all(x.denominator == 1 for x in xs)
        rows = {}
        tested = 0
        for v in words(Counter(w), len(w) - 1):
            # Retain only primitive necklace representatives; repetitions
            # have the same phases and cannot create an additional cycle.
            if v != canon(v):
                continue
            tested += 1
            js = assign(v, w)
            b, seam = 0, 0
            for t, j in enumerate(js):
                b += v[t]
                nxt = js[(t + 1) % len(js)]
                seam += m ** (len(js) - t - 1) * 2**b * (xs[(j + 1) % len(w)] - xs[nxt])
            dv = determinant(v, m)
            z = F(d * carry(v, m), dv)
            need(z == xs[js[0]] + seam / dv, ("seam identity", name, v, js))
            if integer_source:
                need((z.denominator == 1) == (int(seam) % abs(dv) == 0),
                     ("seam cancellation", name, v, js))
            result = candidate(v, m, d)
            if result["integer"] and result["positive"]:
                rows[str(v)] = dict(result, selected_edges=js,
                                    full_seam_defect=str(seam), determinant=dv)
        report[name] = {"tested_necklaces": tested, "positive_integer_targets": rows}
        nonconstant = [x for x in rows.values() if x["nonconstant"]]
        print(name, "tested_necklaces", tested, "positive_nonconstant_targets", len(nonconstant))
        for row in nonconstant:
            print(" ", row["word"], "maximum", row["maximum"],
                  "normalized_conductor", row["normalized_conductor"])
    actual = {int(F(x["phases"][0]) / 186793)
              for x in report["prime_native"]["positive_integer_targets"].values()
              if x["nonconstant"]}
    # Record, rather than assume, the accepted anchor set; the full literal
    # checks above are the test. No search summary is an input to its proof.
    report["prime_native_anchors_div_p"] = sorted(actual)
    return report
