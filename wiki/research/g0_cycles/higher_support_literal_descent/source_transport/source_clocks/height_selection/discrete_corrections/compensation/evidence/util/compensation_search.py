"""Source-conditioned residue repairs and scope checks; exact arithmetic."""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json
import sys
from word_core import comps, carry, canon, prim, heights, info


def phi(n, X, Y):
    z = X**n - Y**n
    for d in range(1, n):
        if n % d == 0:
            z //= phi(d, X, Y)
    return z


def decode(w, m=3, b=1):
    D = 2 ** sum(w) - m ** len(w)
    vals = [Fraction(b * carry(w[i:] + w[:i], m), D) for i in range(len(w))]
    for i, e in enumerate(w):
        require(
            (1 << e) * vals[(i + 1) % len(w)] == m * vals[i] + b,
            "(1 << e) * vals[(i + 1) % len(w)] == m * vals[i] + b",
        )
        require(
            vals[i].numerator % 2 and vals[i].denominator % 2,
            "vals[i].numerator % 2 and vals[i].denominator % 2",
        )
    return vals


def witness(s, t, m, **kw):
    xs = decode(s, m)
    ys = decode(t, m)
    return {
        "source": s,
        "target": t,
        "m": m,
        "source_C": carry(s, m),
        "target_C": carry(t, m),
        "source_q": xs[0].denominator,
        "target_q": ys[0].denominator,
        "source_rank": [len(prim(s)), str(max(xs))],
        "target_rank": [len(prim(t)), str(max(ys))],
        "source_phases": [str(x) for x in xs],
        "target_phases": [str(y) for y in ys],
        **kw,
    }


def common_height_P(K, A, m):
    g = gcd(K, A)
    P = phi(g, 2 ** (A // g), m ** (K // g))
    st = Counter()
    example = None
    for w in comps(K, A):
        if carry(w, m) % P or canon(w) != w or prim(w) != w:
            continue
        st["source_classes"] += 1
        byH = defaultdict(list)
        for i, S, H in heights(w)[0]:
            byH[H].append(i)
        for idx in byH.values():
            if not 3 <= len(idx) <= 6:
                continue
            arcs = []
            for j, a in enumerate(idx):
                b = idx[(j + 1) % len(idx)]
                arcs.append(w[a:b] if b > a else w[a:] + w[:b])
            for order0 in permutations(range(1, len(arcs))):
                order = (0,) + order0
                if order == tuple(range(len(arcs))):
                    continue
                t = sum((arcs[j] for j in order), ())
                if canon(t) == w:
                    continue
                st["targets"] += 1
                if carry(t, m) % P:
                    continue
                st["P_admitted"] += 1
                if example is None:
                    example = witness(w, t, m, P=P, arcs=arcs, order=order)
    return {"K": K, "A": A, "m": m, "P": P, "counts": dict(st), "first": example}


def kernel_repair(w, m=3, b=1, depth=1, cap=None):
    """Choose all height changes h_i in [0,depth] from this source only.

    Enumerate all height profiles normalized by min(h)=0.
    Modulus d is derived from the source's offset and determinant.
    h ranges are finite first tests, never a completeness theorem.
    """
    K = len(w)
    D = 2 ** sum(w) - m**K
    d = abs(D) // gcd(abs(D), abs(b))
    x = decode(w, m, b)
    oldrank = (len(prim(w)), max(x))
    require(
        all((z.denominator == 1 for z in x)), "all((z.denominator == 1 for z in x))"
    )
    weights = []
    S = 0
    for i, e in enumerate(w):
        weights.append(m ** (K - 1 - i) * 2**S)
        S += e
    st = Counter()
    found = []
    seen = set()
    for h in product(range(depth + 1), repeat=K):
        if min(h) != 0:
            continue
        t = tuple((w[i] + h[(i + 1) % K] - h[i] for i in range(K)))
        if min(t) < 1:
            continue
        st["edge_feasible"] += 1
        Ch = sum((W * 2**a for W, a in zip(weights, h)))
        if Ch % d:
            continue
        st["admitted_heights"] += 1
        ct = canon(t)
        if ct in seen:
            continue
        seen.add(ct)
        vals = decode(t, m, b)
        require(
            all((y.denominator == 1 for y in vals)),
            "all((y.denominator == 1 for y in vals))",
        )
        rk = (len(prim(t)), max(vals))
        if ct == canon(w):
            st["source_rotation_classes"] += 1
            continue
        st["other_classes"] += 1
        if rk < oldrank:
            st["lower_classes"] += 1
            if len(found) < 2:
                found.append(
                    witness(
                        w,
                        t,
                        m,
                        h=h,
                        b=b,
                        d=d,
                        native_source=[str(z) for z in x],
                        native_target=[str(z) for z in vals],
                    )
                )
        else:
            st["rank_fail_classes"] += 1
    return {
        "source": w,
        "m": m,
        "b": b,
        "d": d,
        "depth": depth,
        "counts": dict(st),
        "examples": found,
    }


out = {}


def put(k, v):
    out[k] = v
    print(json.dumps({"name": k, "data": v}), flush=True)


for args in [(6, 12, 3), (6, 18, 3), (9, 18, 3), (12, 24, 3)]:
    put("height_P_" + "_".join(map(str, args)), common_height_P(*args))
for K, A, m, P in [(10, 20, 3, 181), (12, 20, 3, 1753), (14, 24, 3, 6283)]:
    D = 2**A - m**K
    pool = []
    for w in comps(K, A):
        if carry(w, m) % P == 0 and canon(w) == w and (prim(w) == w):
            q, _, rk = info(w, m)
            pool.append((rk, w, q))
    pool.sort(reverse=True)
    for z, (rk, w, q) in enumerate(pool[:2]):
        put(f"kernel_{K}_{A}_{m}_{z}", kernel_repair(w, m, q))
controls = [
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
]
for name, w, m, b in controls:
    put("control_" + name, kernel_repair(w, m, b))
(OUT / "compensation_search.json").write_text(json.dumps(out, indent=2) + "\n")
