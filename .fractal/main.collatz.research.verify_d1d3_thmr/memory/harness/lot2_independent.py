#!/usr/bin/env python3
"""Structurally independent checks for frozen lot 2.

The frozen evidence uses bespoke tree recurrences, extracted argmax
antichains, and rational Taylor enclosures.  This leg instead uses:

* direct residue generation (no forward tree builder);
* generic quantifier-free SMT over antichain incidence variables and content
  inequalities (no gauge recursion and no author fixture);
* a high-precision special-function evaluation of the oscillatory slowly
  varying witness (no Taylor-enclosure code); and
* exact ``Fraction`` pushforwards for the resolvent algebra.

SMT calls carry explicit millisecond caps.  Every mathematical decision apart
from the deliberately analytic oscillation leg is exact.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from typing import Iterable

import mpmath as mp
import z3


Node = tuple[int, int]  # (depth, little-endian residue modulo 2^depth)


def ancestor(u: Node, v: Node) -> bool:
    j, r = u
    k, s = v
    return j <= k and s % (1 << j) == r


def comparable(u: Node, v: Node) -> bool:
    return ancestor(u, v) or ancestor(v, u)


def children(u: Node) -> tuple[Node, Node]:
    j, r = u
    return ((j + 1, r), (j + 1, r + (1 << j)))


def exact_antichain(A: Iterable[Node]) -> bool:
    nodes = list(A)
    return all(
        not comparable(nodes[i], nodes[j])
        for i in range(len(nodes))
        for j in range(i + 1, len(nodes))
    )


def level_counts(P: Iterable[Node]) -> list[int]:
    counts: dict[int, int] = defaultdict(int)
    for j, _ in P:
        counts[j] += 1
    return [counts[j] for j in range(max(counts, default=0) + 1)]


def add_antichain_constraints(
    solver: z3.Solver, nodes: list[Node], chosen: list[z3.BoolRef]
) -> None:
    for i, u in enumerate(nodes):
        for j in range(i + 1, len(nodes)):
            if comparable(u, nodes[j]):
                solver.add(z3.Or(z3.Not(chosen[i]), z3.Not(chosen[j])))


def synthesize_levels_witness(timeout_ms: int) -> tuple[set[Node], set[Node]]:
    """SMT-synthesize, rather than replay, the 1,1,2,3,5,6 witness."""
    depth = 5
    counts = [1, 1, 2, 3, 5, 6]
    nodes = [(j, r) for j in range(depth + 1) for r in range(1 << j)]
    present = {u: z3.Bool(f"lw_p_{u[0]}_{u[1]}") for u in nodes}
    chosen = {u: z3.Bool(f"lw_a_{u[0]}_{u[1]}") for u in nodes}
    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    solver.add(present[(0, 0)])
    for j, r in nodes:
        solver.add(z3.Implies(chosen[(j, r)], present[(j, r)]))
        if j:
            solver.add(
                z3.Implies(
                    present[(j, r)],
                    present[(j - 1, r % (1 << (j - 1)))],
                )
            )
    for j, count in enumerate(counts):
        solver.add(
            z3.Sum(
                [z3.If(present[(j, r)], 1, 0) for r in range(1 << j)]
            )
            == count
        )
    add_antichain_constraints(
        solver, nodes, [chosen[u] for u in nodes]
    )
    # At gamma=3/2 and common denominator 3^5, depth-j mass has
    # numerator 2^j 3^(5-j).
    numerators = {
        u: (2 ** u[0]) * (3 ** (depth - u[0])) for u in nodes
    }
    solver.add(
        z3.Sum([z3.If(chosen[u], numerators[u], 0) for u in nodes])
        == 316
    )
    result = solver.check()
    assert result == z3.sat, f"levels-witness SMT result: {result}"
    model = solver.model()
    P = {u for u in nodes if z3.is_true(model.eval(present[u]))}
    A = {u for u in nodes if z3.is_true(model.eval(chosen[u]))}
    assert level_counts(P) == counts
    assert exact_antichain(A)
    mass = sum((Fraction(2, 3) ** j for j, _ in A), Fraction(0))
    assert mass == Fraction(316, 243)
    assert all(Fraction(counts[j]) <= Fraction(3, 2) ** j for j in range(6))

    # A concrete falsifying mutation for the antichain validator.
    deepest = max(A)
    parent = (deepest[0] - 1, deepest[1] % (1 << (deepest[0] - 1)))
    assert not exact_antichain(set(A) | {parent})
    return P, A


def theta_proxy(j: int) -> int:
    return (6637 * j + 9999) // 10000


def direct_congruence_proxy(depth: int) -> list[Node]:
    """Generate each level directly from its residue congruence."""
    return [
        (j, r)
        for j in range(depth + 1)
        for r in range(1 << j)
        if (r + 1) % (1 << min(j, theta_proxy(j))) == 0
    ]


def congruence_antichain(timeout_ms: int) -> tuple[list[Node], list[Node]]:
    depth = 14
    P = direct_congruence_proxy(depth)
    expected_counts = [2 ** (j - theta_proxy(j)) for j in range(depth + 1)]
    assert level_counts(P) == expected_counts

    chosen = [z3.Bool(f"cp_a_{j}_{r}") for j, r in P]
    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    add_antichain_constraints(solver, P, chosen)
    numerators = [(2**j) * (3 ** (depth - j)) for j, _ in P]
    solver.add(z3.Sum([z3.If(x, w, 0) for x, w in zip(chosen, numerators)])
               == 5_344_744)
    solver.add(z3.Sum([z3.If(x, 1, 0) for x in chosen]) == 46)
    result = solver.check()
    assert result == z3.sat, f"congruence-witness SMT result: {result}"
    model = solver.model()
    A = [u for u, x in zip(P, chosen) if z3.is_true(model.eval(x))]
    assert len(A) == 46 and exact_antichain(A)
    mass = sum((Fraction(2, 3) ** j for j, _ in A), Fraction(0))
    assert mass == Fraction(5_344_744, 4_782_969)
    assert mass > 1

    # Mutating by inserting the root must be caught.
    assert not exact_antichain(A + [(0, 0)])
    return P, A


def caterpillar(depth: int) -> set[Node]:
    """Root, a zero-spine, and one side leaf from every positive spine node."""
    P: set[Node] = {(0, 0), (1, 0)}
    for j in range(1, depth):
        P.add((j + 1, 0))
        P.add((j + 1, 1 << j))
    return P


def indicator_caterpillar_check() -> None:
    gamma = Fraction(15, 8)
    first_fail = next(
        j for j in range(1, 100) if 2 ** (j - 1) > gamma**j
    )
    assert first_fail == 11
    assert 2**9 <= gamma**10
    assert 2**10 > gamma**11

    # Infinite-family antichain bound, derived without finite DP.  If no
    # spine node is selected, all side leaves have total q^2/(1-q).  If
    # spine depth m is selected, the only additional eligible descendants
    # of earlier spine nodes are side leaves at depths 2..m.
    q = Fraction(8, 15)
    no_spine = q * q / (1 - q)
    assert no_spine == Fraction(64, 105) < 1
    for m in range(1, 200):
        with_spine = q**m + sum(
            (q**d for d in range(2, m + 1)), Fraction(0)
        )
        assert with_spine < 1


def content_smt(
    P: set[Node], gamma: Fraction, lam: Fraction, timeout_ms: int
) -> z3.CheckSatResult:
    """Generic rational-linear feasibility, not the explicit gauge formula."""
    nodes = sorted(P)
    content = {
        u: z3.Real(f"c_{gamma.numerator}_{gamma.denominator}_"
                   f"{lam.numerator}_{lam.denominator}_{u[0]}_{u[1]}")
        for u in nodes
    }
    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    solver.add(content[(0, 0)] == 1)
    for u in nodes:
        solver.add(content[u] >= 0)
        child_sum = z3.Sum(
            [content[v] for v in children(u) if v in content]
        )
        solver.add(child_sum <= z3.Q(lam.numerator, lam.denominator) * content[u])
        q = lam / gamma
        lower = q ** u[0]
        solver.add(
            content[u] >= z3.Q(lower.numerator, lower.denominator)
        )
    return solver.check()


def shortcut(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def push(mass: dict[int, Fraction]) -> dict[int, Fraction]:
    out: dict[int, Fraction] = defaultdict(Fraction)
    for n, value in mass.items():
        out[shortcut(n)] += value
    return dict(out)


def add_scaled(
    target: dict[int, Fraction],
    source: dict[int, Fraction],
    scale: Fraction,
) -> None:
    for n, value in source.items():
        target[n] = target.get(n, Fraction(0)) + scale * value


def resolvent_check(terms: int) -> None:
    lam = Fraction(3, 2)
    mu = {n: Fraction(1, 2**n) for n in range(1, 25)}
    norm = sum(mu.values(), Fraction(0))
    term = mu
    w: dict[int, Fraction] = {}
    for k in range(terms + 1):
        assert sum(term.values(), Fraction(0)) == norm
        add_scaled(w, term, lam ** (-k))
        term = push(term)
    pw = push(w)
    residual = {
        n: pw.get(n, Fraction(0))
        - lam * (w.get(n, Fraction(0)) - mu.get(n, Fraction(0)))
        for n in set(pw) | set(w) | set(mu)
    }
    expected_tail = {n: lam ** (-terms) * value for n, value in term.items()}
    assert {n: v for n, v in residual.items() if v} == {
        n: v for n, v in expected_tail.items() if v
    }
    partial_norm = sum(w.values(), Fraction(0))
    assert partial_norm == norm * sum(
        (lam ** (-k) for k in range(terms + 1)), Fraction(0)
    )
    assert partial_norm < norm * lam / (lam - 1)

    # A deliberately non-deterministic mutation duplicates the image of 1,
    # and the mass-conservation assertion does go red.
    mutated = push(mu)
    mutated[shortcut(1)] += mu[1]
    assert sum(mutated.values(), Fraction(0)) != norm


def log_L(x: int, a: mp.mpf, phi: mp.mpf) -> mp.mpf:
    """One normalization of the oscillatory slowly varying factor."""
    t = mp.log(x)
    primitive = mp.cos(phi) * mp.ci(4 * t) - mp.sin(phi) * mp.si(4 * t)
    return -a * mp.log(t) - (a / 2) * primitive


def oscillatory_R(x: int, a: mp.mpf, phi: mp.mpf) -> mp.mpf:
    assert x % 3 == 2
    y = (2 * x - 1) // 3
    first = mp.mpf("0.5") * mp.exp(log_L(2 * x, a, phi) - log_L(x, a, phi))
    second = (mp.mpf(x) / y) * mp.exp(log_L(y, a, phi) - log_L(x, a, phi))
    return first + second


def nearest_gated(value: mp.mpf) -> int:
    n = int(mp.nint(value))
    return n + ((2 - n) % 3)


def oscillatory_crossings(dps: int) -> list[tuple[str, int, mp.mpf]]:
    mp.mp.dps = dps
    a = mp.mpf(2)
    phi = mp.mpf(0)
    A = mp.log(2)
    B = mp.log(mp.mpf(3) / 2)
    C = mp.mpf("1.5") * B - mp.mpf("0.5") * A
    H = (
        mp.mpf("1.5") * (1 - mp.exp(-4j * B)) / (4j)
        - mp.mpf("0.5") * (mp.exp(4j * A) - 1) / (4j)
    )
    assert abs(H) / 2 > C > 0
    phases = {
        "above": -mp.arg(H),
        "below": mp.pi - mp.arg(H),
    }
    rows: list[tuple[str, int, mp.mpf]] = []
    for label, phase in phases.items():
        for turn in (40, 80, 160):
            t = (phase + 2 * mp.pi * turn) / 4
            x = nearest_gated(mp.exp(t))
            margin = oscillatory_R(x, a, phi) - 2
            if label == "above":
                assert margin > mp.mpf("1e-5")
            else:
                assert margin < -mp.mpf("1e-5")
            rows.append((label, x, margin))
    return rows


def regular_variation_algebra() -> tuple[mp.mpf, mp.mpf]:
    mp.mp.dps = max(mp.mp.dps, 80)
    K = mp.mpf("1.5") * mp.log(mp.mpf("1.5")) - mp.mpf("0.5") * mp.log(2)
    assert K > 0
    assert Fraction(1, 2) + Fraction(3, 2) == 2
    assert Fraction(1, 4) + Fraction(9, 4) == Fraction(5, 2)
    # F'' is a sum of two positive terms; evaluate it at a hostile wide
    # sample only as an arithmetic guard, while the proof is symbolic.
    fpp_min = min(
        (mp.log(2) ** 2 * 2 ** (-r)
         + mp.log(mp.mpf("1.5")) ** 2 * mp.mpf("1.5") ** r)
        for r in [mp.mpf(k) / 10 for k in range(-100, 201)]
    )
    assert fpp_min > 0
    return K, fpp_min


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--smt-timeout-ms", type=int, default=30_000)
    parser.add_argument("--dps", type=int, default=100)
    parser.add_argument("--resolvent-terms", type=int, default=40)
    args = parser.parse_args()

    K, fpp_min = regular_variation_algebra()
    print(
        "2a algebra: K="
        f"{mp.nstr(K, 30)} > 0; sampled F'' floor={mp.nstr(fpp_min, 20)}; "
        "F(1)=2 and F(2)=5/2 exact"
    )

    crossings = oscillatory_crossings(args.dps)
    print(f"2b oscillatory witness: mpmath dps={args.dps}")
    for label, x, margin in crossings:
        print(
            f"  {label:5s} gated x ({len(str(x))} digits): "
            f"R-2={mp.nstr(margin, 35)}"
        )

    resolvent_check(args.resolvent_terms)
    print(
        f"2c resolvent: {args.resolvent_terms + 1} exact Fraction terms; "
        "mass conservation, finite-tail identity, and geometric norm checked; "
        "duplicated-image mutation rejected"
    )

    levels_P, levels_A = synthesize_levels_witness(args.smt_timeout_ms)
    print(
        "2d strictness SMT synthesis: level counts "
        f"{level_counts(levels_P)}, antichain size {len(levels_A)}, "
        "mass 316/243"
    )

    proxy_P, proxy_A = congruence_antichain(args.smt_timeout_ms)
    proxy_mass = sum(
        (Fraction(2, 3) ** j for j, _ in proxy_A), Fraction(0)
    )
    print(
        "2d congruence direct-residue + SMT witness: counts "
        f"{level_counts(proxy_P)}, antichain size {len(proxy_A)}, "
        f"mass {proxy_mass}"
    )

    indicator_caterpillar_check()
    cat = caterpillar(14)
    for lam in (Fraction(11, 10), Fraction(3, 2), Fraction(19, 10)):
        result = content_smt(cat, Fraction(15, 8), lam, args.smt_timeout_ms)
        assert result == z3.sat, f"caterpillar content SMT at {lam}: {result}"
    infeasible = content_smt(
        levels_P, Fraction(3, 2), Fraction(3, 2), args.smt_timeout_ms
    )
    assert infeasible == z3.unsat, f"strictness content SMT: {infeasible}"
    print(
        "2d feasibility: infinite caterpillar packing bound <1 proved by "
        "geometric sums; indicator first fails at j=11; generic content SMT "
        "is sat at three lambda values, while 316/243 family is unsat"
    )
    print("LOT 2 STRUCTURALLY DISJOINT ASSERTIONS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
