"""Lift actual C=2,T paired covers to parameter progressions.

The native seam at e=24m+3 reads (2*3**(16*m+1)*(17*r-2)-73)/17
modulo 2**(A+2). The same leaf and right exit therefore survive every
m lift modulo 2**max(0,A-5). Every early left exit is priced too.
"""

import json
from outputs import output_path
from fractions import Fraction
import sys
from cylinders import cover


def require(ok, tag):
    if not ok:
        raise RuntimeError(tag)


def signature(c):
    return [
        (
            l["word"],
            l["A"],
            l["r"],
            l["stop"]["phase"],
            l["stop"]["forbidden_exponent_at_least"],
            l["stop"]["precision"],
            l["stop"]["tail"],
        )
        for l in c["certificate"]
    ]


def merge(classes):
    # Dyadic congruences, represented by b and 0<=r<2**b. This is exact
    # LSB-trie reduction; no density argument is a coverage assertion.
    cs = set(classes)
    for b, r in tuple(cs):
        if any((h, r % 2**h) in cs for h in range(b)):
            cs.discard((b, r))
    changed = True
    while changed:
        changed = False
        for b, r in sorted(cs, reverse=True):
            if b and (b, r ^ (1 << (b - 1))) in cs:
                cs.discard((b, r))
                cs.discard((b, r ^ (1 << (b - 1))))
                cs.add((b - 1, r % 2 ** (b - 1)))
                changed = True
                break
    return sorted(cs)


def complement(cs):
    known = set(cs)
    maxb = max((b for b, r in cs), default=0)
    result = []
    todo = [(0, 0)]
    while todo:
        b, r = todo.pop()
        if (b, r) in known:
            continue
        descendants = [(bb, rr) for bb, rr in cs if bb > b and rr % 2**b == r]
        if not descendants:
            result.append((b, r))
            continue
        require(b < maxb, "trie termination")
        todo.extend(((b + 1, r), (b + 1, r + 2**b)))
    return sorted(result)


def intersect(x, y):
    out = []
    for b, r in x:
        for c, s in y:
            if r % 2 ** min(b, c) == s % 2 ** min(b, c):
                out.append((b, r) if b >= c else (c, s))
    return merge(out)


def main():
    params = sorted(
        set(range(1, 33))
        | {(1 << t) * n for t in (1, 3, 7, 15, 31) for n in (1, 3, 5, 7)}
    )
    classes = {0: [], 3: []}
    certificates = []
    lift_count = 0
    min_margin = None
    for m in params:
        for p in (0, 3):
            c = cover(24 * m + 3, 2, p, max_depth=100, cap=200000, retain=True)
            require(c["complete"], ("incomplete original", m, p))
            b = max([max(0, l["A"] - 5) for l in c["certificate"]] + [0])
            period = 1 << b
            residue = m % period
            least = residue or period
            prices = []
            for l in c["certificate"]:
                j = l["word"].find("1")
                if j < 0:
                    j = len(l["word"])
                Q = sum(l["stop"]["tail"]) - 1 - 2 * j
                margin = 11 * (24 * least + 3) - 5 * Q - 80
                require(
                    margin > 0,
                    ("unpaid least representative", m, p, b, residue, least, l),
                )
                prices.append(Q)
                min_margin = margin if min_margin is None else min(min_margin, margin)
            # In an early left failure the number of preceding legal left rows
            # never exceeds the maximum leaf depth.
            require(
                16 * (24 * least + 3) - 10 * c["max_left_rows"] > 80,
                ("early left price", m, p, least),
            )
            for mult in (1, 3, 17):
                mm = least + mult * period
                cc = cover(24 * mm + 3, 2, p, max_depth=100, cap=200000, retain=True)
                require(
                    cc["complete"] and signature(cc) == signature(c),
                    ("progression mismatch", m, mm, p, b),
                )
                require(
                    all(
                        l["stop"]["pure_rows"] == 16 * mm + 1 for l in cc["certificate"]
                    ),
                    ("pure count", mm, p),
                )
                lift_count += 1
            classes[p].append((b, residue))
            certificates.append(
                {
                    "m": m,
                    "p": p,
                    "b": b,
                    "residue": residue,
                    "least": least,
                    "leaves": c["leaves"],
                    "max_left_rows": c["max_left_rows"],
                    "max_Q": max(prices),
                    "max_A": max(l["A"] for l in c["certificate"]),
                    "certificate": c["certificate"],
                }
            )
    reduced = {str(p): merge(classes[p]) for p in (0, 3)}
    both = intersect(reduced["0"], reduced["3"])
    missing = complement(both)
    require(
        len(certificates) == 92 and sum(c["leaves"] for c in certificates) == 413,
        "declared original cover domain",
    )
    require(
        len(reduced["0"]) == 24
        and len(reduced["3"]) == 19
        and len(both) == 31
        and len(missing) == 97,
        "declared dyadic partition",
    )
    density = sum((Fraction(1, 1 << b) for b, r in both), Fraction())
    require(
        density + sum((Fraction(1, 1 << b) for b, r in missing), Fraction()) == 1,
        "dyadic partition",
    )
    result = {
        "certificates": certificates,
        "lift_tests": lift_count,
        "minimum_margin": min_margin,
        "phase_classes": reduced,
        "both_phase_classes": both,
        "uncovered_classes": missing,
        "covered_measure": str(density),
        "maximum_b": max(b for b, r in both),
    }
    output_path("parameter_progressions.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(
        "original certificates",
        len(certificates),
        "lift tests",
        lift_count,
        "minimum margin",
        min_margin,
    )
    print(
        "reduced classes by phase",
        {p: len(v) for p, v in reduced.items()},
        "both",
        len(both),
        "uncovered",
        len(missing),
        "max b",
        result["maximum_b"],
    )
    print("covered measure", density)
    print("uncovered classes", missing)


if __name__ == "__main__":
    main()
