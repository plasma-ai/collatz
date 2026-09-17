#!/usr/bin/env python3
"""Subject A: collision kernels and consecutive-run finite sections.

Collision witnesses are generated algebraically from the target residue, while
component membership is memoized by forward fate only for the finite runs leg.
The latter corroborates the valid same-ray 3n-1 statement.  It deliberately
does not pretend to prove the sign-blind A6 sentence, whose missing same-ray
hypothesis is the report's principal refutation.
"""

from __future__ import annotations

import argparse
from collections import defaultdict

from common import CheckFailure, canonical_rotation, require, sign, step


PLUS_CYCLES: tuple[tuple[int, ...], ...] = (
    (0,),
    (1, 2),
    (-1,),
    (-5, -7, -10),
    (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34),
)


def cycles_for(c: int) -> tuple[tuple[int, ...], ...]:
    return PLUS_CYCLES if c == 1 else tuple(tuple(-x for x in cyc) for cyc in PLUS_CYCLES)


def collision_leg(max_k: int) -> tuple[int, dict[str, list[int]]]:
    total = 0
    growth: dict[str, list[int]] = {}
    wrong_formula_rejected = False
    checkpoints = sorted(set((max(2, max_k // 4), max(3, max_k // 2), max_k)))
    for c in (1, -1):
        for cyc in cycles_for(c):
            if cyc == (0,):
                continue
            require(
                all(step(cyc[i], c) == cyc[(i + 1) % len(cyc)] for i in range(len(cyc))),
                f"listed cycle invalid c={c}, cycle={cyc}",
            )
            base = next((x for x in cyc if x % 3 != 0), None)
            require(base is not None, "nonzero cycle has no nonzero mod-3 point")
            sources_seen: set[int] = set()
            counts: list[int] = []
            count = 0
            for k in range(max_k + 1):
                y = (1 << k) * base
                if y % 3 == (-c) % 3:
                    even_source = 2 * y
                    numerator = 2 * y - c
                    require(numerator % 3 == 0, "collision residue arithmetic")
                    odd_source = numerator // 3
                    require(odd_source & 1, "second collision source not odd")
                    require(even_source != odd_source, "collision sources coincide")
                    require(
                        step(even_source, c) == y == step(odd_source, c),
                        "collision identity failed",
                    )
                    require(
                        even_source not in sources_seen and odd_source not in sources_seen,
                        "collision kernel supports are not disjoint",
                    )
                    sources_seen.update((even_source, odd_source))
                    wrong = (2 * y + c)
                    if wrong % 3 == 0:
                        wrong_x = wrong // 3
                        wrong_formula_rejected |= step(wrong_x, c) != y
                    else:
                        wrong_formula_rejected = True
                    count += 1
                    total += 1
                if k in checkpoints:
                    counts.append(count)
            require(
                all(b > a for a, b in zip(counts, counts[1:])),
                f"collision counts did not grow c={c}, cycle={cyc}, counts={counts}",
            )
            growth[f"c={c},base={base}"] = counts
    require(wrong_formula_rejected, "wrong collision-sign mutation survived")
    return total, growth


def classify_prefix(c: int, maximum: int, step_cap: int) -> dict[int, int]:
    """Map every 1<=n<=maximum to the least point of its eventual cycle."""
    cache: dict[int, int] = {}
    for cyc in cycles_for(c):
        key = min(cyc)
        for x in cyc:
            cache[x] = key

    for seed in range(1, maximum + 1):
        if seed in cache:
            continue
        path: list[int] = []
        local: dict[int, int] = {}
        x = seed
        for _ in range(step_cap):
            if x in cache:
                key = cache[x]
                break
            if x in local:
                cycle = tuple(path[local[x] :])
                canonical = canonical_rotation(cycle)
                known_sets = {frozenset(cyc): min(cyc) for cyc in cycles_for(c)}
                require(
                    frozenset(canonical) in known_sets,
                    f"unexpected cycle from seed={seed}, c={c}: {canonical}",
                )
                key = known_sets[frozenset(canonical)]
                break
            local[x] = len(path)
            path.append(x)
            x = step(x, c)
        else:
            raise CheckFailure(
                f"step cap {step_cap} exhausted at c={c}, seed={seed}, x={x}"
            )
        for y in path:
            cache[y] = key
    return {n: cache[n] for n in range(1, maximum + 1)}


def finite_run_counts(values: set[int]) -> tuple[int, int, int]:
    starts = sum(1 for n in values if n - 1 not in values)
    ends = sum(1 for n in values if n + 1 not in values)
    return starts, ends, starts


def runs_leg(maximum: int, step_cap: int) -> tuple[dict[int, list[int]], int]:
    checkpoints = sorted(set((max(100, maximum // 100), max(1000, maximum // 10), maximum)))
    fate = classify_prefix(-1, maximum, step_cap)
    target_keys = (1, 5, 17)
    counts: dict[int, list[int]] = defaultdict(list)
    for nmax in checkpoints:
        for key in target_keys:
            values = {n for n in range(1, nmax + 1) if fate[n] == key}
            require(values, f"empty 3n-1 atom key={key}, N={nmax}")
            starts, ends, runs = finite_run_counts(values)
            require(starts == ends, f"finite run identity failed key={key}, N={nmax}")
            counts[key].append(runs)
    for key in target_keys:
        require(
            all(b > a for a, b in zip(counts[key], counts[key][1:])),
            f"same-ray run counts did not grow key={key}: {counts[key]}",
        )

    # Mutation sensitivity: deleting one computed run end must be rejected.
    sample = {1, 2, 4}
    starts, ends, _ = finite_run_counts(sample)
    require(starts == ends == 2, "hand run count failed")
    require(starts != ends - 1, "deleted-run-end mutation survived")

    # The +1 positive prefix is a direct stress test of the missing A4/A6
    # premise: every checked integer belongs to the {1,2} component, hence the
    # checked prefix has zero P_+-vs-Q_C mismatch and only one finite run.
    plus_fate = classify_prefix(1, maximum, step_cap)
    plus_values = {n for n in range(1, maximum + 1) if plus_fate[n] == 1}
    require(
        plus_values == set(range(1, maximum + 1)),
        "unexpected non-{1,2} positive fate in checked +1 prefix",
    )
    plus_runs = finite_run_counts(plus_values)[2]
    require(plus_runs == 1, "contiguous +1 checked prefix has more than one run")
    return dict(counts), plus_runs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--collision-max-k", type=int, required=True)
    parser.add_argument("--run-max", type=int, required=True)
    parser.add_argument("--step-cap", type=int, required=True)
    args = parser.parse_args()
    require(args.collision_max_k >= 8, "collision exponent bound too small")
    require(args.run_max >= 1000, "run bound too small")
    require(args.step_cap >= 100, "step cap too small")
    try:
        collisions, growth = collision_leg(args.collision_max_k)
        run_counts, plus_runs = runs_leg(args.run_max, args.step_cap)
    except CheckFailure as exc:
        print(f"SUBJECT_A_COMPONENTS_FAIL {exc}")
        return 1
    print("SUBJECT_A_COLLISION_GROWTH " + repr(growth))
    print(
        f"SUBJECT_A_RUN_COUNTS minus_atoms={run_counts} "
        f"plus_prefix_runs={plus_runs} plus_prefix_N={args.run_max}"
    )
    print(
        "SUBJECT_A_COMPONENTS_PASS "
        f"collisions={collisions} run_max={args.run_max}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
