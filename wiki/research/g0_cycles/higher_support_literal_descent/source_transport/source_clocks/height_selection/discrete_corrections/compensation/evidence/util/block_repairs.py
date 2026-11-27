"""Literal block exchanges and exact finite source-conditioned completion."""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json, sys
from word_core import comps, carry, canon, prim, info


def phases(w, m, b):
    D = 2 ** sum(w) - m ** len(w)
    x = [Fraction(b * carry(w[i:] + w[:i], m), D) for i in range(len(w))]
    for i, e in enumerate(w):
        require(
            2**e * x[(i + 1) % len(w)] == m * x[i] + b,
            "2 ** e * x[(i + 1) % len(w)] == m * x[i] + b",
        )
        require(
            x[i].numerator % 2 and x[i].denominator % 2,
            "x[i].numerator % 2 and x[i].denominator % 2",
        )
    return x


def record(w, t, m, b, **kw):
    x = phases(w, m, b)
    y = phases(t, m, b)
    return {
        "source": w,
        "target": t,
        "m": m,
        "b": b,
        "source_C": carry(w, m),
        "target_C": carry(t, m),
        "source_phases": list(map(str, x)),
        "target_phases": list(map(str, y)),
        "source_rank": [len(prim(w)), str(max(x))],
        "target_rank": [len(prim(t)), str(max(y))],
        **kw,
    }


def blocks(w, m, b, required_factor=None):
    K = len(w)
    D = 2 ** sum(w) - m**K
    d = abs(D) // gcd(abs(D), abs(b))
    x = phases(w, m, b)
    require(
        all((t.denominator == 1 for t in x)), "all((t.denominator == 1 for t in x))"
    )
    oldrank = (len(prim(w)), max(x))
    orig = canon(w)
    st = Counter()
    seen = set()
    examples = []
    if required_factor is not None:
        st["required_factor_admitted"] = 0
    for anchor in range(K):
        rw = w[anchor:] + w[:anchor]
        for cuts in combinations(range(1, K), 3):
            arcs = tuple((rw[a:z] for a, z in zip((0,) + cuts, cuts + (K,))))
            for rest in permutations(range(1, 4)):
                order = (0,) + rest
                if order == (0, 1, 2, 3):
                    continue
                t = sum((arcs[j] for j in order), ())
                ct = canon(t)
                if ct == orig or ct in seen:
                    continue
                seen.add(ct)
                st["distinct_candidates"] += 1
                if carry(t, m) % d:
                    continue
                st["full_native_admitted"] += 1
                if required_factor is not None:
                    if carry(t, m) % required_factor:
                        continue
                    st["required_factor_admitted"] += 1
                y = phases(t, m, b)
                require(
                    all((v.denominator == 1 for v in y)),
                    "all((v.denominator == 1 for v in y))",
                )
                if (len(prim(t)), max(y)) < oldrank:
                    st["lower_classes"] += 1
                    if len(examples) < 2:
                        examples.append(
                            record(
                                w, t, m, b, anchor=anchor, cuts=cuts, order=order, d=d
                            )
                        )
                else:
                    st["rank_fail_classes"] += 1
    return {
        "source": w,
        "m": m,
        "b": b,
        "d": d,
        "required_factor": required_factor,
        "counts": dict(st),
        "examples": examples,
    }


def levels(w, m, b, depth):
    """Depth repair via edge-pruned DFS; all normalized levels are visited."""
    K = len(w)
    D = 2 ** sum(w) - m**K
    d = abs(D) // gcd(abs(D), abs(b))
    x = phases(w, m, b)
    require(
        all((t.denominator == 1 for t in x)), "all((t.denominator == 1 for t in x))"
    )
    orig = canon(w)
    oldrank = (len(prim(w)), max(x))
    W = []
    S = 0
    for i, e in enumerate(w):
        W.append(m ** (K - 1 - i) * 2**S)
        S += e
    st = Counter()
    seen = set()
    examples = []
    h = [0] * K

    def visit(i, c, low):
        if i == K:
            if low != 0 or w[-1] + h[0] - h[-1] < 1:
                return
            st["edge_feasible"] += 1
            if c % d:
                return
            st["admitted_heights"] += 1
            t = tuple((w[j] + h[(j + 1) % K] - h[j] for j in range(K)))
            ct = canon(t)
            if ct in seen:
                return
            seen.add(ct)
            if ct == orig:
                st["source_rotation_classes"] += 1
                return
            st["other_classes"] += 1
            y = phases(t, m, b)
            require(
                all((z.denominator == 1 for z in y)),
                "all((z.denominator == 1 for z in y))",
            )
            if (len(prim(t)), max(y)) < oldrank:
                st["lower_classes"] += 1
                if len(examples) < 2:
                    examples.append(record(w, t, m, b, h=tuple(h), d=d))
            else:
                st["rank_fail_classes"] += 1
            return
        lo = 0 if i == 0 else max(0, h[i - 1] + 1 - w[i - 1])
        for z in range(lo, depth + 1):
            h[i] = z
            visit(i + 1, (c + W[i] * (1 << z)) % d, min(low, z))

    visit(0, 0, depth)
    return {
        "source": w,
        "m": m,
        "b": b,
        "depth": depth,
        "d": d,
        "counts": dict(st),
        "examples": examples,
    }


out = {}


def put(k, v):
    out[k] = v
    print(json.dumps({"name": k, "data": v}), flush=True)


old = json.loads((OUT / "compensation_search.json").read_text())
for k, v in old.items():
    if k.startswith("kernel_"):
        w = tuple(v["source"])
        m = v["m"]
        b = v["b"]
        put("blocks_" + k, blocks(w, m, b))
        put("depth2_" + k, levels(w, m, b, 2))
for name, w, m, b in [
    ("minus5", (1, 2), 3, -1),
    ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1),
    ("five13", (1, 1, 5), 5, 1),
    ("five17", (1, 3, 3), 5, 1),
    ("negative1", (1,), 3, 1),
    ("negative5", (1, 2), 3, 1),
    ("negative17", (1, 1, 1, 2, 1, 1, 4), 3, 1),
    ("offset59_181", (1, 1, 1, 3, 1, 3), 3, 59),
    ("offset59_217", (1, 2, 1, 2, 1, 3), 3, 59),
    ("offset281", (1, 2, 3, 5), 3, 281),
    ("retained", (1,) * 12 + (2, 3, 7), 3, 2428309),
]:
    put(
        "blocks_control_" + name,
        blocks(w, m, b, 186793 if name == "retained" else None),
    )
    if len(w) <= 7:
        put("depth2_control_" + name, levels(w, m, b, 2))
s = (1,) * 12 + (2, 3, 7)
t = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
source = phases(s, 3, 1)
target = phases(t, 3, 1)
require(
    target[0]
    == -13561 * source[7] + 100198 * source[11] - 86610 * source[13] - 26 * source[14],
    "target[0] == -13561 * source[7] + 100198 * source[11] - 86610 * source[13] - 26 * source[14]",
)
require(target[0] == Fraction(131, 13), "target[0] == Fraction(131, 13)")
require(
    max(target) < max(source) and len(prim(t)) == 15,
    "max(target) < max(source) and len(prim(t)) == 15",
)
put(
    "retained_four_phase",
    record(
        s,
        t,
        3,
        1,
        support=[7, 11, 13, 14],
        coefficients=[-13561, 100198, -86610, -26],
        source_q=source[0].denominator,
        target_q=target[0].denominator,
    ),
)
(OUT / "block_repairs.json").write_text(json.dumps(out, indent=2) + "\n")
