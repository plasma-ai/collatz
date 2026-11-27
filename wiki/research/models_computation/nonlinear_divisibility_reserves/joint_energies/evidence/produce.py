"""Complete mixed three-coordinate hinge cone on literal finite endpoints.

Discovery uses floating LP; retained verdicts require independent Fraction
checks. A positive finite fit is never an all-input payment theorem.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache, reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from util.energies import cd, exit_odd, qenergy, sample


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def primitive(v):
    g = reduce(gcd, v)
    return tuple(x // g for x in v) if g else None


HERE = Path(__file__).resolve().parent / "output"
HERE.mkdir(exist_ok=True)
require = cd.require


def rays(points):
    """A spanning ray set for every central sign cone modulo its lineality."""
    vectors = sorted(set(points))
    directions = {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    normal = None
    for a, b in combinations(vectors, 2):
        d = primitive(cross(a, b))
        if d:
            directions.add(d)
            normal = d
    if normal and all(sum(a * b for a, b in zip(normal, v)) == 0 for v in vectors):
        for v in vectors:
            d = primitive(cross(normal, v))
            if d:
                directions.add(d)
    elif normal is None:
        directions.update(filter(None, map(primitive, vectors)))
    return sorted(directions | {tuple(-a for a in d) for d in directions})


@lru_cache(maxsize=40000)
def observation(n):
    f = cd.model.observations(n)[0]
    H = n.bit_length()
    Q0, Q1 = qenergy(n)
    return f, (H * Q0, Q1, H**3), (Q0, Q1)


def value(n, key):
    if n == 1:
        return 0
    f, V, Q = observation(n)
    q, H = f[:2]
    if key[0] == "H":
        return H
    if key[0] == "f":
        return int(H <= 64 and tuple(key[1:]) == tuple(f))
    if key[1] != q:
        return 0
    if key[0] == "joint":
        return max(0, sum(a * b for a, b in zip(key[2:], V)))
    if key[0] == "power":
        return H ** (key[2] + 2)
    if key[0] == "hinge":
        p = key[2]
        t = Fraction(key[3])
        s = key[4]
        return max(0, s * (t.denominator * Q[p] - t.numerator * H ** (p + 2)))
    raise ValueError(key)


def run():
    regression = "--regressions" in sys.argv
    prefix = "joint_full_regression" if regression else "joint_full"
    sources, packet = sample()
    if regression:
        # The four initial literal failures, plus the first complete-cone
        # fit's native failures. These exact sources are part of this test.
        sources = sorted(
            set(sources)
            | {
                514,
                560,
                517,
                523,
                578,
                580,
                584,
                586,
                590,
                596,
                602,
                608,
                610,
                632,
                634,
            }
        )
    edges = [n for n in sources if n % 2 == 0]
    ends = sorted({x for n in edges for x in (n, exit_odd(n // 2)[0]) if x != 1})
    groups = defaultdict(list)
    knots = defaultdict(lambda: {Fraction(0)})
    for n in ends:
        f, V, Q = observation(n)
        q, H = f[:2]
        groups[q].append(n)
        for p, z in enumerate(Q):
            knots[q, p].add(Fraction(z, H ** (p + 2)))
    keys = [("H",)]
    keys += sorted({("f", *observation(n)[0]) for n in ends if n.bit_length() <= 64})
    ray_counts = {}
    for q, ns in sorted(groups.items()):
        ds = rays([observation(n)[1] for n in ns])
        ray_counts[q] = len(ds)
        keys.extend(("joint", q, *v) for v in ds)
        for p in (0, 1):
            keys.append(("power", q, p))
            keys.extend(
                ("hinge", q, p, str(t), s) for t in sorted(knots[q, p]) for s in (-1, 1)
            )
    print(
        json.dumps(
            {
                "native_sources": len(sources),
                "even_edges": len(edges),
                "endpoints": len(ends),
                "columns": len(keys),
                "max_group": max(map(len, groups.values())),
                "joint_rays": sum(ray_counts.values()),
            }
        ),
        flush=True,
    )
    # Evaluate each q-guarded column only on its matching endpoints.
    incidence = defaultdict(list)
    rhs = []
    for i, n in enumerate(edges):
        e, k = exit_odd(n // 2)
        incidence[n].append((i, 1))
        incidence[e].append((i, -1))
        rhs.append(k + 1)
    rr = []
    cc = []
    vv = []
    columns = []
    scale = []
    for j, key in enumerate(keys):
        vals = defaultdict(int)
        if key[0] in ("joint", "power", "hinge"):
            ns = groups[key[1]]
        elif key[0] == "f":
            ns = groups[key[1]]
        else:
            ns = ends
        for n in ns:
            v = value(n, key)
            if v:
                for i, s in incidence[n]:
                    vals[i] += s * v
        vals = {i: v for i, v in vals.items() if v}
        sc = max((abs(v) for v in vals.values()), default=1)
        scale.append(sc)
        columns.append(vals)
        for i, v in vals.items():
            rr.append(i)
            cc.append(j)
            vv.append(v / sc)
    G = csr_matrix((vv, (rr, cc)), shape=(len(edges), len(keys)))
    opts = {
        "time_limit": 90,
        "threads": 1,
        "primal_feasibility_tolerance": 1e-10,
        "dual_feasibility_tolerance": 1e-10,
    }
    result = linprog(
        np.ones(len(keys)),
        A_ub=-G,
        b_ub=-2 * np.array(rhs, dtype=float),
        bounds=(0, None),
        method="highs-ds",
        options=opts,
    )
    out = {
        "native_sources": len(sources),
        "even_constraints": len(edges),
        "columns": len(keys),
        "joint_rays": sum(ray_counts.values()),
        "status": int(result.status),
        "message": result.message,
        "local_lookup_height_max": 64,
        "complete_joint_family": True,
        "complete_separable_family": True,
        "initial_four_included": regression,
    }
    print(json.dumps(out), flush=True)
    if result.status == 0:
        co = {
            key: Fraction(float(v)).limit_denominator(10**10) / scale[j]
            for j, (key, v) in enumerate(zip(keys, result.x))
            if v > 1e-9
        }
        require(all(v > 0 for v in co.values()), "positive exact coefficients")
        drop = [Fraction(-k + 1) for k in rhs]
        for j, key in enumerate(keys):
            if key in co:
                for i, v in columns[j].items():
                    drop[i] += co[key] * v
        require(min(drop) > 0, "complete finite synthesis exact native payment")
        grouped = defaultdict(list)
        for key, c in co.items():
            grouped[None if key[0] == "H" else key[1]].append((key, c))

        @lru_cache(maxsize=40000)
        def raw(n):
            if n == 1:
                return Fraction()
            q = observation(n)[0][0]
            return sum(
                (c * value(n, key) for key, c in grouped[q] + grouped[None]), Fraction()
            )

        def rank(n):
            e, k = exit_odd(n)
            return raw(e) + k

        require(
            all(rank(n) > rank(cd.model.step(n)) for n in packet),
            "all 191 packet edges",
        )
        if regression:
            require(
                all(rank(n) > rank(cd.model.step(n)) for n in (514, 560, 517, 523)),
                "all four named initial failures paid exactly",
            )
        fails = []
        for n in range(2, 100000, 2):
            if n % 3 and rank(n) <= rank(cd.model.step(n)):
                fails.append(
                    [n, cd.model.step(n), str(rank(n)), str(rank(cd.model.step(n)))]
                )
                if len(fails) == 12:
                    break
        out.update(
            {
                "coefficients": [[list(k), str(c)] for k, c in co.items()],
                "support": len(co),
                "min_native_drop": str(min(drop)),
                "native_failures": fails,
            }
        )
        print(
            json.dumps({k: v for k, v in out.items() if k != "coefficients"}),
            flush=True,
        )
    elif result.status == 2:
        dual = linprog(
            np.zeros(len(edges)),
            A_ub=G.T,
            b_ub=np.zeros(len(keys)),
            A_eq=np.ones((1, len(edges))),
            b_eq=np.ones(1),
            bounds=(0, None),
            method="highs-ds",
            options=opts,
        )
        out["dual_status"] = int(dual.status)
        if dual.status == 0:
            support = [i for i, v in enumerate(dual.x) if v > 1e-16]
            out["numeric_support"] = len(support)
            system = {
                "sources": [edges[i] for i in support],
                "rows": [[col.get(i, 0) for i in support] for col in columns],
                "keys": [list(key) for key in keys],
                "rhs": [rhs[i] for i in support],
            }
            (HERE / f"{prefix}_dual_system.json").write_text(json.dumps(system) + "\n")
            print(json.dumps({"dual_support": len(support)}), flush=True)
    (HERE / f"{prefix}.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    run()
