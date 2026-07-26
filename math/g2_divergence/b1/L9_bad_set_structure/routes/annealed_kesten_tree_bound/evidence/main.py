#!/usr/bin/env python3
"""Killed branching-walk probe for L9's predecessor-tree door.

The exact predecessor gates are
  C_+ : second child (n-1)/3 iff n == 4 (mod 6),
  C_- : second child (n+1)/3 iff n == 2 (mod 6).

The coefficient-level annealed surrogate retains parity type, replaces the
affine dividing child (n-s)/3 by its multiplicative displacement n/3, and
Haar-averages the mod-3 gate: an odd node has only its even doubling child; an
even node has its even doubling child and, with intensity 1/3, an odd dividing
child.  This surrogate is therefore exactly sign-blind.  It is not the exact
expectation of the affine tree.

This script:
  * verifies the lower Kesten normalization kappa=1 by exact rational matrix
    algebra (and records the second unit-root normalization kappa=2);
  * computes exact finite-generation Green sums for that annealed
    multiplicative surrogate in [1,x];
  * exhaustively classifies every start n<=200000 for selected actual
    plus/minus predecessor trees;
  * compares full membership with killed/within-window reverse BFS.

The annealed sums are truncated at 800 generations and report the remaining
generation mass; they are computational evidence, not a proof of the infinite
tail.  All actual-orbit classifications are exhaustive over the stated finite
window and assert that no trajectory hit the 10000-step cap.

Runtime: seconds; standard library only; deterministic; exit 0 iff all checks
pass.  Writes output/results.json.
"""

from __future__ import annotations

import json
from collections import deque
from fractions import Fraction
from pathlib import Path


XS = [1_000, 3_000, 10_000, 30_000, 100_000, 200_000]
MAX_X = max(XS)


def charter(n: int, sign: int) -> int:
    assert sign in (-1, 1) and n >= 1
    return n // 2 if n % 2 == 0 else 3 * n + sign


def predecessors(n: int, sign: int) -> tuple[int, ...]:
    out = [2 * n]
    num = n - sign
    if num % 3 == 0:
        q = num // 3
        if q > 0 and q % 2:
            out.append(q)
    return tuple(out)


def gate_checks() -> dict:
    counts = {1: 0, -1: 0}
    for sign in (1, -1):
        for n in range(1, 60_001):
            ps = predecessors(n, sign)
            assert ps[0] == 2 * n
            for q in ps:
                assert charter(q, sign) == n
            has_gate = len(ps) == 2
            expected = n % 6 == (4 if sign == 1 else 2)
            assert has_gate == expected
            counts[sign] += has_gate
        assert counts[sign] == 10_000
    return {
        "range": [1, 60_000],
        "plus_gate_count": counts[1],
        "minus_gate_count": counts[-1],
        "marginal_gate_rate": "1/6 for both signs",
    }


def kesten_matrix_check() -> dict:
    # Rows are parent type O,E; columns are child type O,E.  At kappa=1:
    # O -> E has weight 2^-1; E -> O has intensity (1/3)*3^1=1;
    # E -> E has weight 2^-1.
    M = ((Fraction(0), Fraction(1, 2)),
         (Fraction(1), Fraction(1, 2)))
    h = (Fraction(1, 2), Fraction(1))
    assert tuple(sum(M[i][j] * h[j] for j in range(2))
                 for i in range(2)) == h
    # characteristic polynomial lambda^2-lambda/2-1/2 has roots 1,-1/2.
    trace = M[0][0] + M[1][1]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    assert trace == Fraction(1, 2) and det == Fraction(-1, 2)

    # Doob transform P_ij=M_ij h_j/h_i.
    P = tuple(tuple(M[i][j] * h[j] / h[i] for j in range(2))
              for i in range(2))
    assert P == ((Fraction(0), Fraction(1)),
                 (Fraction(1, 2), Fraction(1, 2)))
    assert all(sum(row) == 1 for row in P)
    stationary = (Fraction(1, 3), Fraction(2, 3))
    assert tuple(sum(stationary[i] * P[i][j] for i in range(2))
                 for j in range(2)) == stationary

    # The same matrix family also has Perron root 1 at kappa=2:
    # [[0,1/4],[3,1/4]].  That normalization has quadratic x-scaling and
    # cannot supply the door's required linear-in-x bound.
    M2 = ((Fraction(0), Fraction(1, 4)),
          (Fraction(3), Fraction(1, 4)))
    h2 = (Fraction(1, 4), Fraction(1))
    assert tuple(sum(M2[i][j] * h2[j] for j in range(2))
                 for i in range(2)) == h2
    return {
        "M_kappa_1": [["0", "1/2"], ["1", "1/2"]],
        "characteristic_polynomial": "(lambda-1)(lambda+1/2)",
        "lower_unit_root_kappa": 1,
        "second_unit_root_kappa": 2,
        "right_Perron_vector_O_E": ["1/2", "1"],
        "tilted_transition_O_E": [["0", "1"], ["1/2", "1/2"]],
        "tilted_stationary_O_E": ["1/3", "2/3"],
        "reading": (
            "The lower unit-root normalization is kappa=1 (kappa=2 is "
            "also a unit root but has quadratic x-scaling).  Standard "
            "Markov-renewal reasoning therefore predicts a coefficient-level "
            "annealed within-window Green count of order x/m, with a "
            "log-phase/type constant.  The matrix contains no affine term "
            "and no sign."
        ),
    }


def annealed_green(m: int, x: int, generations: int = 800) -> dict:
    """Exact expected killed population through a finite generation.

    A state (a,b,type) represents value m*2^a/3^b and carries expected
    mass count/3^b.  The integer `count` is enough because every inverse
    transition increments b and contributes exactly its factor 1/3.
    """
    typ = "O" if m % 2 else "E"
    current = {(0, 0, typ): 1}
    total = Fraction(1)
    checkpoints = []
    for gen in range(1, generations + 1):
        nxt: dict[tuple[int, int, str], int] = {}
        for (a, b, parent_type), count in current.items():
            # Doubling child, always type E.
            aa = a + 1
            if 3 ** b <= m * 2 ** aa <= x * 3 ** b:
                key = (aa, b, "E")
                nxt[key] = nxt.get(key, 0) + count
            # Annealed inverse child from E, intensity 1/3, type O.
            if parent_type == "E":
                bb = b + 1
                if 3 ** bb <= m * 2 ** a <= x * 3 ** bb:
                    key = (a, bb, "O")
                    nxt[key] = nxt.get(key, 0) + count
        generation_mass = sum(
            (Fraction(count, 3 ** b) for (a, b, _), count in nxt.items()),
            Fraction(0),
        )
        total += generation_mass
        current = nxt
        if gen in (100, 200, 400, 600, 800):
            checkpoints.append({
                "generation": gen,
                "cumulative_expected_count": float(total),
                "current_generation_mass": float(generation_mass),
                "live_states": len(current),
            })
    return {
        "root": m, "cutoff": x, "start_type": typ,
        "generations": generations,
        "cumulative_expected_count": float(total),
        "ratio_to_x_over_m": float(total) / (x / m),
        "last_generation_mass": checkpoints[-1]["current_generation_mass"],
        "checkpoints": checkpoints,
    }


def classify_prefix(sign: int, roots: tuple[int, ...]) -> dict:
    root_bit = {r: 1 << i for i, r in enumerate(roots)}
    cache: dict[int, int] = {}
    unresolved = 0
    max_steps = 0
    max_value = 0

    def mask_for(start: int) -> int:
        nonlocal unresolved, max_steps, max_value
        x = start
        path: list[int] = []
        position: dict[int, int] = {}
        for _ in range(10_000):
            max_value = max(max_value, x)
            if x in cache:
                mask = cache[x]
                break
            if x in position:
                cut = position[x]
                cycle = path[cut:]
                mask = 0
                for v in cycle:
                    mask |= root_bit.get(v, 0)
                for v in cycle:
                    cache[v] = mask
                path = path[:cut]
                break
            position[x] = len(path)
            path.append(x)
            x = charter(x, sign)
        else:
            unresolved += 1
            return 0
        max_steps = max(max_steps, len(position))
        for v in reversed(path):
            mask |= root_bit.get(v, 0)
            cache[v] = mask
        return cache.get(start, mask)

    counts = {r: 0 for r in roots}
    rows = []
    for n in range(1, MAX_X + 1):
        mask = mask_for(n)
        for r, bit in root_bit.items():
            counts[r] += bool(mask & bit)
        if n in XS:
            rows.append({
                "x": n,
                "full_membership": dict(counts),
            })
    assert unresolved == 0
    return {
        "sign": sign, "roots": roots, "rows": rows,
        "unresolved_trajectories": unresolved,
        "largest_steps_before_cache_or_cycle": max_steps,
        "largest_value_encountered": max_value,
    }


def within_window_count(root: int, x: int, sign: int) -> int:
    seen = {root}
    q = deque([root])
    while q:
        n = q.popleft()
        for child in predecessors(n, sign):
            if child <= x and child not in seen:
                seen.add(child)
                q.append(child)
    assert all(1 <= n <= x for n in seen)
    return len(seen)


def empirical() -> dict:
    # On +1, 5 and 17 are non-cycle roots.  On -1, the same numbers are
    # representatives of the two nontrivial positive twin cycles.
    roots = (5, 17)
    plus = classify_prefix(1, roots)
    minus = classify_prefix(-1, roots)
    for package in (plus, minus):
        sign = package["sign"]
        for row in package["rows"]:
            x = row["x"]
            row["within_window"] = {
                r: within_window_count(r, x, sign) for r in roots
            }
            row["excursion_membership"] = {
                r: row["full_membership"][r] - row["within_window"][r]
                for r in roots
            }
            for r in roots:
                assert row["excursion_membership"][r] >= 0

    # Exact cycle ground truth for the two twin roots.
    def first_repeat(start: int, sign: int) -> tuple[int, ...]:
        seen = {}
        orbit = []
        x = start
        while x not in seen:
            seen[x] = len(orbit)
            orbit.append(x)
            x = charter(x, sign)
        return tuple(orbit[seen[x]:])

    assert first_repeat(5, -1) == (5, 14, 7, 20, 10)
    assert first_repeat(17, -1) == (
        17, 50, 25, 74, 37, 110, 55, 164, 82,
        41, 122, 61, 182, 91, 272, 136, 68, 34,
    )
    assert 5 not in first_repeat(5, 1)
    assert 17 not in first_repeat(17, 1)
    return {
        "plus_noncycle_roots": plus,
        "minus_cycle_roots": minus,
        "scope": (
            "Every start 1<=n<=200000 was followed exactly to a cached "
            "tail or repeated value; unresolved count is zero.  This finite "
            "classification is not an asymptotic density statement."
        ),
    }


def main() -> None:
    out = {
        "gate_fidelity": gate_checks(),
        "kesten": kesten_matrix_check(),
        "annealed_green": [
            annealed_green(m, x)
            for m in (5, 17)
            for x in XS
        ],
        "empirical": empirical(),
        "twin_verdict": (
            "The coefficient-level annealed matrices and Green sums are "
            "exactly the same for +1 and -1 because the surrogate discards "
            "the affine +/-1 displacement.  The acceptance-test leg "
            "therefore fails: sign can enter only through the affine "
            "correlations of the 4 mod 6 versus 2 mod 6 gate, never through "
            "its marginal."
        ),
        "closing_obstructions": [
            (
                "At kappa=1 the candidate coefficient is h_ann(m)~C/m.  "
                "L9 supplies only density zero for the possible root set; "
                "density zero does not imply sum_m 1/m<infinity.  Thus even "
                "the ideal annealed linear bound does not meet the door's "
                "summable-h requirement."
            ),
            (
                "Ordinary annealed-to-quenched gives at best an almost-every "
                "3-adic environment statement.  S_V is an exceptional "
                "arithmetic set and could lie wholly in the null exceptional "
                "environments.  The required bridge is a uniform/capacity "
                "bound on every m in S_V, not an a.e. quenched theorem."
            ),
            (
                "Killed walks count only chains staying <=x.  The exhaustive "
                "finite experiment shows an order-one excursion contribution "
                "for both signs.  A separate +1-specific excursion invariant "
                "remains necessary."
            ),
        ],
        "route_reading": (
            "The proposed annealed->quenched route is dead in its stated "
            "form, before the named gap: the critical exponent gives a "
            "nonsummable 1/m coefficient and the annealed instrument is "
            "provably twin-blind.  Reopening requires a sign-sensitive "
            "quenched/capacity estimate with decay summable on S_V plus a "
            "separate excursion bound."
        ),
    }
    path = Path(__file__).parent / "output" / "results.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print("P3 exact/finite checks: PASS")
    print(f"wrote {path}")
    print("lower Kesten normalization: kappa=1 in the multiplicative "
          "surrogate (second unit root kappa=2); "
          "candidate count ~ C*x/m")
    print("acceptance test: FAIL (coefficient surrogate exactly twin-blind)")
    print("closure: FAIL (1/m not summable from density zero; a.e. quenched insufficient)")
    for key in ("plus_noncycle_roots", "minus_cycle_roots"):
        pkg = out["empirical"][key]
        row = pkg["rows"][-1]
        print(key, "x=200000", row["full_membership"],
              row["within_window"], row["excursion_membership"])


if __name__ == "__main__":
    main()
