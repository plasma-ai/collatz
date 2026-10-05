#!/usr/bin/env python3
"""Exact probe of Kohl's GC, GT, and G5 class-transposition graphs.

Checks:
  * class-transposition involution/disjoint-support sanity;
  * every displayed identity in Kohl, Proposition 2.1 and 2.2, on a
    deterministic large interval (the identities themselves are algebraic
    residue-class identities; the interval is a mutation-catching replay);
  * Schreier-ball sizes and descent profiles for GT and G5;
  * the exact orbit/component correspondence induced by s: every GT orbit
    maps to one undirected T-component, every T-edge lifts to a GT word, and
    each s-fiber is one a-edge;
  * the negative GT control: exact negative T-cycles and a bounded
    multi-source BFS from -1,...,-200, combined into an exact orbit
    count on that window (witnessed BFS merging bounds it from above,
    distinct forward cycles from below).

The BFS output is evidence only within the stated radius.  It is not treated
as a proof that two infinite orbits are different.  The global residue
identities and lift formulas, however, prove the orbit/component
correspondence used to separate the exhibited cycle components.

Runtime: seconds; standard library only; deterministic; exit 0 iff all exact
checks pass.  Writes ../output/results.json.
"""

from __future__ import annotations

import json
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Tau:
    r1: int
    m1: int
    r2: int
    m2: int
    name: str

    def __post_init__(self) -> None:
        assert 0 <= self.r1 < self.m1 and 0 <= self.r2 < self.m2
        # Two residue classes intersect iff residues agree modulo gcd.
        from math import gcd
        assert (self.r1 - self.r2) % gcd(self.m1, self.m2) != 0

    def __call__(self, n: int) -> int:
        if (n - self.r1) % self.m1 == 0:
            k = (n - self.r1) // self.m1
            return self.r2 + k * self.m2
        if (n - self.r2) % self.m2 == 0:
            k = (n - self.r2) // self.m2
            return self.r1 + k * self.m1
        return n


GC = (
    Tau(1, 2, 4, 6, "a"),
    Tau(1, 3, 2, 6, "b"),
    Tau(2, 3, 4, 6, "c"),
)
GT = (
    Tau(0, 2, 1, 2, "a"),
    Tau(1, 2, 2, 4, "b"),
    Tau(1, 4, 2, 6, "c"),
)
G5 = (
    GT[0],
    GT[1],
    Tau(0, 3, 2, 3, "c5"),
)


def act(n: int, *maps) -> int:
    """Right-action convention n^(g h) = (n^g)^h."""
    for g in maps:
        n = g(n)
    return n


def C(n: int) -> int:
    return n // 2 if n % 2 == 0 else 3 * n + 1


def T(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def C_preimages_positive(n: int) -> set[int]:
    out = {2 * n}
    if n % 3 == 1:
        q = (n - 1) // 3
        if q > 0 and q % 2:
            out.add(q)
    return out


def f(n: int) -> int:
    a, b, c = GT
    if n % 4 == 0:
        return act(n, a, c)
    if n % 4 == 1:
        return c(n)
    if n % 4 == 2:
        return b(n)
    return act(n, a, b, a)


def rmap(n: int) -> int:
    return 2 * n - 1 if n % 3 == 1 else 2 * n - 2


def smap(n: int) -> int:
    return (n + 2) // 2 if n % 2 == 0 else (n + 1) // 2


def fidelity_checks() -> dict:
    # Involutions, and preservation of each sign half-line.
    for group in (GC, GT, G5):
        for g in group:
            for n in range(-20_000, 20_001):
                assert g(g(n)) == n, (g, n)
                if n < 0:
                    assert g(n) < 0, (g, n, g(n))
                if n >= 0:
                    assert g(n) >= 0, (g, n, g(n))

    # Proposition 2.1, full four-case table.
    a, b, c = GC
    case_count = defaultdict(int)
    for n in range(1, 100_001):
        if n % 3 == 0:
            continue
        lhs = {n, a(n), b(n), c(n)}
        rhs = {n, C(n)} | C_preimages_positive(n)
        assert lhs == rhs, (n, lhs, rhs)
        case_count[n % 6] += 1
    assert set(case_count) == {1, 2, 4, 5}

    # The auxiliary residue claims in Proposition 2.1.
    for n in range(-30_000, 30_001):
        assert (C(n) % 3 == 0) == (n % 6 == 0)
        if n % 6 == 3:
            assert a(n) == C(n) and a(n) % 18 == 10
        if n % 18 == 10:
            assert a(n) % 6 == 3

    # Proposition 2.2's f formulas and intertwining.
    a, b, c = GT
    for n in range(-50_000, 50_001):
        formulas = (
            (3 * n + 4) // 2 if n % 4 == 0 else
            (3 * n + 1) // 2 if n % 4 == 1 else
            n // 2 if n % 4 == 2 else
            (n - 3) // 2
        )
        assert f(n) == formulas, (n, f(n), formulas)
        if n % 6:
            assert f(rmap(n)) == rmap(T(n)), ("rf=Tr", n)
        assert f(f(rmap(n))) == rmap(T(T(n))), ("rf2=T2r", n)
        # Right-action notation: r followed by s is the identity, i.e.
        # ordinary-function composition s o r = id.
        assert smap(rmap(n)) == n, ("r followed by s is identity", n)
        assert smap(a(n)) == smap(n), ("as=s", n)
        # Every s-fiber {2k-2,2k-1} is one a-edge, so n and r(s(n))
        # are always GT-connected.
        assert n in (rmap(smap(n)), a(rmap(smap(n))))

        # The missing x=0 mod 6 case in rf=Tr has a direct two-letter lift:
        # r(x)^(ba)=r(Tx).  Together with the f branches, every undirected
        # T-edge lifts to a GT path.
        if n % 6 == 0:
            assert act(rmap(n), b, a) == rmap(T(n)), ("ba lift", n)

        # The six displayed relations in Kohl, Proposition 2.2.
        if n % 4 == 0:
            assert smap(b(n)) == smap(n)
        if n % 4 == 2:
            assert smap(b(n)) == T(smap(n))
        if n % 2 == 1:
            assert T(smap(b(n))) == smap(n)
        if n % 4 == 3 or n % 6 in (0, 4):
            assert smap(c(n)) == smap(n)
        if n % 4 == 1:
            assert smap(c(n)) == T(smap(n))
        if n % 6 == 2:
            assert T(smap(c(n))) == smap(n)

    return {
        "range_prop21": [1, 100_000],
        "prop21_case_counts": dict(sorted(case_count.items())),
        "range_prop22": [-50_000, 50_000],
        "all_displayed_identities": True,
        "orbit_component_lift_checks": {
            "s_fiber_is_a_edge": True,
            "T_edge_off_0_mod_6_lifts_by_f_branch": True,
            "T_edge_on_0_mod_6_lifts_by_ba": True,
        },
    }


def schreier_ball(seed: int, generators: tuple[Tau, ...], radius: int) -> dict:
    seen = {seed}
    frontier = {seed}
    rows = []
    for rad in range(radius + 1):
        below = sum(0 <= n < seed for n in seen)
        rows.append({
            "radius": rad,
            "ball_size": len(seen),
            "below_seed": below,
            "below_fraction": below / len(seen),
            "min": min(seen),
            "max": max(seen),
        })
        nxt = set()
        for n in frontier:
            for g in generators:
                m = g(n)
                if m not in seen:
                    seen.add(m)
                    nxt.add(m)
        frontier = nxt
    return {"seed": seed, "rows": rows}


def first_descent_depth(seed: int, generators: tuple[Tau, ...],
                        radius: int) -> int | None:
    """Least word length <= radius carrying seed strictly downward."""
    seen = {seed}
    frontier = {seed}
    for rad in range(1, radius + 1):
        nxt = set()
        for n in frontier:
            for g in generators:
                m = g(n)
                if m < seed:
                    return rad
                if m not in seen:
                    seen.add(m)
                    nxt.add(m)
        frontier = nxt
    return None


def finite_descent_profile(limit: int = 20_000, radius: int = 16) -> dict:
    """Finite-window shadow of Kohl's finite-descent-set contrast.

    All words of length <= r form one finite candidate set, so the least
    descent depth over each seed directly measures how large that candidate
    set must be on the tested prefix.  It does not extrapolate beyond limit.
    """
    out = {}
    for name, group in (("GT", GT), ("G5", G5)):
        hist = defaultdict(int)
        misses = []
        for n in range(1, limit + 1):
            d = first_descent_depth(n, group, radius)
            hist["unreached" if d is None else str(d)] += 1
            if d is None:
                misses.append(n)
        out[name] = {
            "histogram": dict(sorted(hist.items())),
            "unreached_count": len(misses),
            "first_unreached": misses[:20],
            "last_unreached": misses[-20:],
        }
    return {"limit": limit, "radius": radius, "groups": out}


def g5_global_descent_certificate() -> dict:
    """Explicit five-word descent set for every positive integer.

    Right-action words: a, b, c5, c5*b, a*c5.
    """
    a, b, c5 = G5
    residue_word = {}
    for residue in range(12):
        n = residue if residue > 0 else 12
        candidates = {
            "a": a(n),
            "b": b(n),
            "c5": c5(n),
            "c5_b": act(n, c5, b),
            "a_c5": act(n, a, c5),
        }
        hits = [word for word, value in candidates.items() if value < n]
        assert hits, (residue, candidates)
        residue_word[str(residue)] = hits[0]
    # Mutation-catching sweep.  The residue proof is global because every
    # listed word is affine on each residue class modulo 12.
    for n in range(1, 100_001):
        assert min(
            a(n), b(n), c5(n), act(n, c5, b), act(n, a, c5)
        ) < n
    return {
        "finite_word_set": ["a", "b", "c5", "c5_b", "a_c5"],
        "residue_mod_12_certificate": residue_word,
        "global_reading": (
            "Odd n descend by a; n=2 mod 4 by b; n=2 mod 3 by c5; "
            "the remaining classes 0 and 4 mod 12 descend by c5_b and "
            "a_c5 respectively.  Hence every n>0 descends within length 2."
        ),
    }


class DSU:
    def __init__(self, xs):
        self.p = {x: x for x in xs}

    def find(self, x):
        y = x
        while self.p[y] != y:
            y = self.p[y]
        while self.p[x] != x:
            self.p[x], x = y, self.p[x]
        return y

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x != y:
            self.p[max(x, y)] = min(x, y)


def negative_multisource(radius: int = 16, cap: int = 1_500_000) -> dict:
    seeds = list(range(-200, 0))
    dsu = DSU(seeds)
    owner = {s: s for s in seeds}
    distance = {s: 0 for s in seeds}
    q = deque(seeds)
    capped = False
    while q:
        n = q.popleft()
        if distance[n] == radius:
            continue
        for g in GT:
            m = g(n)
            if m in owner:
                dsu.union(owner[n], owner[m])
                continue
            owner[m] = owner[n]
            distance[m] = distance[n] + 1
            q.append(m)
            if len(owner) >= cap:
                capped = True
                q.clear()
                break
    comps = defaultdict(list)
    for s in seeds:
        comps[dsu.find(s)].append(s)
    return {
        "radius": radius,
        "visited_vertices": len(owner),
        "capped": capped,
        "seed_component_count_within_reach": len(comps),
        "seed_components": sorted(comps.values(), key=lambda c: c[-1]),
        "max_abs_visited": max(abs(n) for n in owner),
    }


def t_cycle(x: int, max_steps: int = 1000) -> tuple[int, ...]:
    seen = {}
    orbit = []
    for _ in range(max_steps):
        if x in seen:
            return tuple(orbit[seen[x]:])
        seen[x] = len(orbit)
        orbit.append(x)
        x = T(x)
    raise AssertionError("cycle search exceeded bound")


def negative_control() -> dict:
    cycles = {
        "0": (0,),
        "-1": (-1,),
        "-5": (-5, -7, -10),
        "-17": (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34),
    }
    for start, expected in cycles.items():
        got = t_cycle(int(start))
        # Cycle rotation is pinned by the chosen start.
        assert got == expected, (start, got, expected)

    # n -> the undirected T-component of s(n) is GT-invariant.  Each
    # generator case follows from the six identities replayed above.  We
    # mutation-check it by forward-cycle labels on a large negative window.
    def cycle_label(x: int) -> int:
        cyc = t_cycle(x, 10_000)
        return max(cyc)  # -1, -5, or -17 for the three known components here

    labels_checked = 0
    for n in range(-20_000, 0):
        lab = cycle_label(smap(n))
        for g in GT:
            assert cycle_label(smap(g(n))) == lab, (n, g.name)
            labels_checked += 1

    anchors = {name: rmap(int(name)) for name in cycles}
    assert len(set(anchors.values())) == 4
    assert {cycle_label(smap(n)) for n in anchors.values()} == {0, -1, -5, -17}

    # Exact count on the window: a DSU union is recorded only on a
    # witnessed meeting of balls, so each seed class lies inside one
    # GT orbit and the classes bound the number of orbits meeting
    # {-200,...,-1} from above; the cycle label is constant on each
    # class and takes four distinct values, bounding it from below.
    # The bounds meet, so the count is exactly four and the classes
    # are the orbits restricted to the window.
    bfs = negative_multisource()
    assert not bfs["capped"]
    class_labels = []
    for comp in bfs["seed_components"]:
        labels = {cycle_label(smap(n)) for n in comp}
        assert len(labels) == 1, (comp[0], comp[-1], labels)
        class_labels.append(labels.pop())
    assert sorted(class_labels) == [-17, -5, -1, 0], class_labels
    exact_count = len(bfs["seed_components"])
    assert exact_count == len(set(class_labels)) == 4
    assert [-2, -1] in bfs["seed_components"]

    return {
        "exact_T_cycles": {k: list(v) for k, v in cycles.items()},
        "GT_anchor_preimages_r(cycle_point)": anchors,
        "component_label_invariance_checks": labels_checked,
        "negative_window_orbit_count": {
            "window": [-200, -1],
            "bfs_class_count_upper_bound": len(bfs["seed_components"]),
            "distinct_cycle_label_lower_bound": len(set(class_labels)),
            "exact_count": exact_count,
            "class_sizes": [len(c) for c in bfs["seed_components"]],
            "class_labels": class_labels,
        },
        "logical_reading": (
            "The six global residue identities, the ba lift on 0 mod 6, "
            "and the a-edge description of every s-fiber prove that s "
            "induces a bijection between GT orbits on Z and undirected T "
            "components on Z.  The three "
            "negative cycles, together with the zero fixed point whose "
            "r-preimage is negative, therefore give at least four distinct "
            "GT orbits on negative integers; this conclusion is not inferred "
            "from truncated BFS nonintersection.  Combining the directions "
            "-- witnessed BFS merging bounds the count from above, distinct "
            "forward cycles bound it from below -- exactly four GT orbits "
            "meet {-200,...,-1}, and the two-element class is the fiber "
            "{-2,-1} over the fixed point 0."
        ),
        "bfs": bfs,
    }


def main() -> None:
    out = {
        "fidelity": fidelity_checks(),
        "positive_schreier_balls": {
            "radius": 12,
            "GT": [schreier_ball(s, GT, 12) for s in (2, 3, 5, 7, 11, 25, 50, 100, 199)],
            "G5": [schreier_ball(s, G5, 12) for s in (2, 3, 5, 7, 11, 25, 50, 100, 199)],
        },
        "finite_descent_profile": finite_descent_profile(),
        "G5_global_descent_certificate": g5_global_descent_certificate(),
        "negative_control": negative_control(),
    }
    path = Path(__file__).resolve().parent.parent / "output" / "results.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print("P1 exact checks: PASS")
    print(f"wrote {path}")
    print("candidate theorem: s bijects GT orbits on Z with undirected "
          "T-components (fiber a-edge + f/ba edge lifts)")
    neg = out["negative_control"]["bfs"]
    print("negative window orbit count:", json.dumps(
        out["negative_control"]["negative_window_orbit_count"],
        sort_keys=True))
    print("negative BFS:", json.dumps({
        k: neg[k] for k in (
            "radius", "visited_vertices", "capped",
            "seed_component_count_within_reach", "max_abs_visited"
        )
    }, sort_keys=True))
    print("finite descent:", json.dumps(out["finite_descent_profile"],
                                        sort_keys=True))
    for group in ("GT", "G5"):
        print(group, "radius-12 summary")
        for item in out["positive_schreier_balls"][group]:
            row = item["rows"][-1]
            print(item["seed"], row["ball_size"], f"{row['below_fraction']:.6f}",
                  row["min"], row["max"])


if __name__ == "__main__":
    main()
