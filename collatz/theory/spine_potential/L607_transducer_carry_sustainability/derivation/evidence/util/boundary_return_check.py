#!/usr/bin/env python3
"""Exact/supporting checks for the derivation's Units A--C.

The quantified arguments live in ../../derivation.md.  This driver supplies
exact-rational identity checks, a finite boundary-return census, and three
subprocess-isolated drop-the-plus-one mutations.  Its output directory is an
argument and defaults beside this file.

Re-run:
  nice -n 15 python3 main.py --out-dir /tmp/afs-boundary-drift --j-max 2000
"""

from __future__ import annotations

import argparse
import bisect
import csv
import json
import subprocess
import sys
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


R = Fraction(3, 2)


def shortcut(n: int) -> int:
    assert n > 0
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n: int) -> int:
    assert n > 0
    ans = 0
    while n % 2 == 0:
        n //= 2
        ans += 1
    return ans


def fpow(q: Fraction, exponent: int) -> Fraction:
    return q**exponent if exponent >= 0 else Fraction(1, 1) / q ** (-exponent)


class Boundaries:
    """The exact sequence n_1=1, n_{j+1}=ceil(3 n_j/2)."""

    def __init__(self, mutation: str | None = None) -> None:
        self.values = [1]
        self.mutation = mutation

    def _next(self, n: int) -> int:
        if self.mutation == "drop_plus_b":
            # Delete the odd boundary's forced +1: ceil(3n/2) -> floor(3n/2).
            return (3 * n) // 2
        return (3 * n + 1) // 2

    def ensure_count(self, count: int) -> None:
        while len(self.values) < count:
            self.values.append(self._next(self.values[-1]))

    def ensure_above(self, n: int) -> None:
        while self.values[-1] <= n:
            nxt = self._next(self.values[-1])
            if nxt <= self.values[-1]:
                raise ValueError("mutated boundary sequence is not increasing")
            self.values.append(nxt)

    def ell(self, n: int) -> int:
        assert n >= 1
        self.ensure_above(n)
        return bisect.bisect_right(self.values, n)

    def index_map(self) -> dict[int, int]:
        return {n: j + 1 for j, n in enumerate(self.values)}


def even_passes(seed: int, max_passes: int = 10000, stop_at_one: bool = True):
    """Return (x,y,h,x_next) for consecutive even sources."""
    z = seed
    while z % 2:
        z = shortcut(z)
    out = []
    for _ in range(max_passes):
        x = z
        y = x // 2
        z = y
        h = 0
        while z % 2:
            z = shortcut(z)
            h += 1
        out.append((x, y, h, z))
        if stop_at_one and y == 1:
            break
    return out


def drift_factor(y: int, h: int, mutation: str | None = None) -> Fraction:
    if mutation == "drop_plus_a":
        # With the odd-map +1 deleted, its multiplicative drift is absent.
        return Fraction(1, 1)
    return Fraction(1, 1) + (Fraction(1, 1) - fpow(R, -h)) / y


def check_unit_a(mutation: str | None = None) -> tuple[dict[str, bool], dict]:
    boundaries = Boundaries()
    exact_ok = True
    window_ok = True
    prefixes = 0
    seeds = list(range(1, 301)) + [703, 26623]
    for seed in seeds:
        recs = even_passes(seed, max_passes=5000, stop_at_one=True)
        if not recs:
            continue
        x0 = recs[0][0]
        k0 = boundaries.ell(x0)
        sum_delta = 0
        drift = Fraction(1, 1)
        for n, (x, y, h, x_next) in enumerate(recs, start=1):
            delta = boundaries.ell(x) - boundaries.ell(y)
            sum_delta += delta
            drift *= drift_factor(y, h, mutation)
            k_next = boundaries.ell(x_next)
            lhs = fpow(R, sum_delta) * drift / (2**n)
            rhs = Fraction(x_next, x0) * fpow(R, k0 - k_next)
            exact_ok &= lhs == rhs
            lower = Fraction(2, 3) * Fraction(x_next, x_next + 1)
            upper = Fraction(3, 2) * Fraction(x0 + 1, x0)
            window_ok &= lower < lhs < upper
            prefixes += 1

    # The terminal cycle has delta=1, h=1, y=1 and d=t exactly:
    # r^(delta-beta+d) = (r/2)*(4/3) = 1.
    terminal_factor = (R / 2) * drift_factor(1, 1, mutation)
    terminal_ok = terminal_factor == 1
    return (
        {
            "A_CONSERVATION_EXACT": exact_ok,
            "A_WINDOW_BOUND": window_ok,
            "A_TERMINAL_EQUALITY": terminal_ok,
        },
        {"prefixes_checked": prefixes, "terminal_factor": str(terminal_factor)},
    )


def check_unit_b(mutation: str | None = None, count: int = 5000) -> tuple[dict[str, bool], dict]:
    b = Boundaries(mutation)
    b.ensure_count(count + 20)
    vals = b.values
    increasing = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    climb_ok = increasing
    exit_ok = increasing
    if increasing:
        index = {n: j for j, n in enumerate(vals)}
        for j in range(count):
            n = vals[j]
            s = v2(n + 1)
            for q in range(s):
                climb_ok &= vals[j + q] % 2 == 1
                climb_ok &= shortcut(vals[j + q]) == vals[j + q + 1]
            endpoint = vals[j + s]
            climb_ok &= endpoint % 2 == 0
            half = endpoint // 2
            exit_ok &= (endpoint == 2 and half == 1) or (half not in index)

    # n_j = 2 n_l has the sole solution (j,l)=(2,1) in this finite audit.
    doubles = []
    if increasing:
        index_one = {n: j + 1 for j, n in enumerate(vals[:count])}
        for j, n in enumerate(vals[:count], start=1):
            if n % 2 == 0 and n // 2 in index_one:
                doubles.append((j, index_one[n // 2]))
    double_ok = doubles == [(2, 1)]

    # Every odd predecessor of n_j, if it exists, is the previous odd boundary.
    entry_ok = increasing
    if increasing:
        for j in range(1, count):
            n = vals[j]
            numer = 2 * n - 1
            has_odd_preimage = numer % 3 == 0
            expected = vals[j - 1] % 2 == 1
            entry_ok &= has_odd_preimage == expected
            if has_odd_preimage:
                z = numer // 3
                entry_ok &= z == vals[j - 1] and shortcut(z) == n

    predicates = {
        "B_CLIMB_LAW": climb_ok,
        "B_EXIT_EXCEPTION": exit_ok,
        "B_ONLY_DOUBLE_EXCEPTION": double_ok,
        "B_ENTRY_CLASSIFICATION": entry_ok,
    }
    details = {"boundaries_checked": count, "double_pairs": doubles[:20]}
    return predicates, details


def orbit_to_one(seed: int, step_cap: int) -> list[int]:
    orbit = [seed]
    for _ in range(step_cap):
        if orbit[-1] == 1:
            return orbit
        orbit.append(shortcut(orbit[-1]))
    return orbit


def boundary_census(out_dir: Path, j_max: int, step_cap: int) -> tuple[dict[str, bool], dict]:
    boundaries = Boundaries()
    boundaries.ensure_count(j_max)
    seeds = list(boundaries.values[:j_max])
    all_reached = True
    all_classified = True
    max_steps = 0
    total_visits = 0
    total_returns = 0
    total_thin_hits = 0
    max_value = 1
    max_return_index = 1
    max_thin_reentry_index = 0
    thin_reentries_at_or_above_seed = 0
    thin_reentries_index_ge_3 = 0
    seeds_with_thin_reentry_index_ge_3: set[int] = set()
    entry_kind_counts: Counter[str] = Counter()
    visit_rows = []
    excursion_rows = []

    for seed_index, seed in enumerate(seeds, start=1):
        orbit = orbit_to_one(seed, step_cap)
        reached = orbit[-1] == 1
        all_reached &= reached
        max_steps = max(max_steps, len(orbit) - 1)
        max_value = max(max_value, max(orbit))
        boundaries.ensure_above(max(orbit))
        bindex = boundaries.index_map()

        # Record every visit, with the exact predecessor classification.
        seed_visits = []
        for time, value in enumerate(orbit):
            if value not in bindex:
                continue
            j = bindex[value]
            max_return_index = max(max_return_index, j)
            if time == 0:
                entry_kind = "seed"
                predecessor = ""
            else:
                prev = orbit[time - 1]
                predecessor = str(prev)
                if prev % 2 == 0 and prev == 2 * value:
                    entry_kind = "thin_even"
                elif (
                    prev % 2 == 1
                    and shortcut(prev) == value
                    and prev in bindex
                    and bindex[prev] + 1 == j
                ):
                    entry_kind = "ladder_odd"
                else:
                    entry_kind = "UNCLASSIFIED"
                    all_classified = False
            seed_visits.append((time, j, value, entry_kind, predecessor))
            entry_kind_counts[entry_kind] += 1
            if time > 0 and entry_kind == "thin_even" and j >= 3:
                thin_reentries_index_ge_3 += 1
                seeds_with_thin_reentry_index_ge_3.add(seed_index)
                max_thin_reentry_index = max(max_thin_reentry_index, j)
                if j >= seed_index:
                    thin_reentries_at_or_above_seed += 1
            visit_rows.append(
                [seed_index, time, j, value, entry_kind, predecessor]
            )
        total_visits += len(seed_visits)
        total_returns += max(0, len(seed_visits) - 1)

        # Maximal consecutive-time boundary excursions spell the ladder climbs.
        if seed_visits:
            block = [seed_visits[0]]
            block_id = 0
            for event in seed_visits[1:]:
                if event[0] == block[-1][0] + 1:
                    block.append(event)
                else:
                    block_id += 1
                    excursion_rows.append(
                        [
                            seed_index,
                            block_id,
                            block[0][0],
                            block[-1][0],
                            block[0][1],
                            block[-1][1],
                            len(block),
                            block[0][3],
                        ]
                    )
                    block = [event]
            block_id += 1
            excursion_rows.append(
                [
                    seed_index,
                    block_id,
                    block[0][0],
                    block[-1][0],
                    block[0][1],
                    block[-1][1],
                    len(block),
                    block[0][3],
                ]
            )

        for value in orbit[:-1]:
            if value % 2 == 0 and value // 2 in bindex:
                total_thin_hits += 1

    with (out_dir / "boundary_seeds.tsv").open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["seed_index", "boundary_seed"])
        writer.writerows(enumerate(seeds, start=1))
    with (out_dir / "boundary_return_census.tsv").open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "seed_index",
                "orbit_time",
                "boundary_index",
                "boundary_value",
                "entry_kind",
                "predecessor",
            ]
        )
        writer.writerows(visit_rows)
    with (out_dir / "boundary_excursions.tsv").open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "seed_index",
                "block_id",
                "start_time",
                "end_time",
                "start_boundary_index",
                "end_boundary_index",
                "boundary_visits",
                "entry_kind",
            ]
        )
        writer.writerows(excursion_rows)

    predicates = {
        "B_CENSUS_ALL_REACH_ONE": all_reached,
        "B_CENSUS_ALL_VISITS_CLASSIFIED": all_classified,
        "B_CENSUS_THIN_REENTRIES_DESCEND_AT_CAP": thin_reentries_at_or_above_seed == 0,
    }
    details = {
        "j_max": j_max,
        "step_cap": step_cap,
        "all_reached_one": all_reached,
        "max_steps_to_one": max_steps,
        "max_orbit_value": str(max_value),
        "total_boundary_visits_including_seeds": total_visits,
        "total_boundary_returns_after_seed": total_returns,
        "total_thin_hits": total_thin_hits,
        "max_return_boundary_index": max_return_index,
        "max_thin_reentry_boundary_index_ge_3": max_thin_reentry_index,
        "thin_reentries_index_ge_3": thin_reentries_index_ge_3,
        "seeds_with_thin_reentry_index_ge_3": len(seeds_with_thin_reentry_index_ge_3),
        "thin_reentries_at_or_above_seed_index": thin_reentries_at_or_above_seed,
        "entry_kind_counts": dict(sorted(entry_kind_counts.items())),
        "visit_rows": len(visit_rows),
        "excursion_rows": len(excursion_rows),
    }
    (out_dir / "census_summary.json").write_text(
        json.dumps(details, indent=2, sort_keys=True) + "\n"
    )
    return predicates, details


def decimal_log_r_one_plus(u: Fraction) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = 90
        ud = Decimal(u.numerator) / Decimal(u.denominator)
        return (Decimal(1) + ud).ln() / (Decimal(3) / Decimal(2)).ln()


def check_unit_c(mutation: str | None = None) -> tuple[dict[str, bool], dict]:
    boundaries = Boundaries()
    boundaries.ensure_count(5005)
    class_ok = True
    for j in range(5000):
        n = boundaries.values[j]
        size = boundaries.values[j + 1] - n
        class_ok &= size == (n + 1) // 2

    u_ok = True
    comparability_ok = True
    occupancy_ok = True
    distinct_ok = True
    terms = 0
    orbits = 0
    for seed in list(range(1, 501)) + [703, 26623]:
        recs = even_passes(seed, max_passes=10000, stop_at_one=True)
        ys = [y for _x, y, _h, _xn in recs]
        distinct_ok &= len(ys) == len(set(ys))
        reciprocal_sum = Fraction(0, 1)
        counts: Counter[int] = Counter()
        for _x, y, h, _xn in recs:
            if h == 0:
                continue
            u = (Fraction(1, 1) - fpow(R, -h)) / y
            u_ok &= Fraction(1, 3 * y) <= u < Fraction(1, y)
            d = Decimal(0) if mutation == "drop_plus_c" else decimal_log_r_one_plus(u)
            with localcontext() as ctx:
                ctx.prec = 80
                lower = Decimal(1) / Decimal(3 * y)
                upper = Decimal(3) / Decimal(y)
                comparability_ok &= lower <= d < upper
            reciprocal_sum += Fraction(1, y)
            counts[boundaries.ell(y)] += 1
            terms += 1
        occupancy = Fraction(0, 1)
        for k, w in counts.items():
            n_k = boundaries.values[k - 1]
            size = boundaries.values[k] - n_k
            occupancy += Fraction(w, size)
        occupancy_ok &= reciprocal_sum <= occupancy
        occupancy_ok &= occupancy == 0 or 3 * reciprocal_sum > occupancy
        orbits += 1

    # Ten passes of the terminal cycle repeat y=1 in class 1 and have h=1.
    cycle = even_passes(2, max_passes=10, stop_at_one=False)
    terminal_ok = (
        len(cycle) == 10
        and all((x, y, h, xn) == (2, 1, 1, 2) for x, y, h, xn in cycle)
        and len({y for _x, y, _h, _xn in cycle}) == 1
    )
    predicates = {
        "C_CLASS_SIZE": class_ok,
        "C_U_BOUNDS": u_ok,
        "C_DRIFT_COMPARABILITY": comparability_ok,
        "C_PREFIX_INJECTIVITY": distinct_ok,
        "C_OCCUPANCY_GROUPING": occupancy_ok,
        "C_TERMINAL_WITNESS": terminal_ok,
    }
    details = {"orbits_checked": orbits, "positive_drift_terms": terms}
    return predicates, details


MUTATIONS = {
    "drop_plus_a": "A_CONSERVATION_EXACT",
    "drop_plus_b": "B_CLIMB_LAW",
    "drop_plus_c": "C_DRIFT_COMPARABILITY",
}


def write_report(out_dir: Path, predicates: dict[str, bool], details: dict) -> None:
    payload = {"predicates": predicates, "details": details}
    (out_dir / "predicates.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    lines = [f"{name}={'PASS' if ok else 'FAIL'}" for name, ok in predicates.items()]
    lines.append("STATUS=" + ("PASS" if all(predicates.values()) else "FAIL"))
    (out_dir / "run.log").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def run_mutation_mode(mutation: str, out_dir: Path) -> int:
    if mutation == "drop_plus_a":
        predicates, details = check_unit_a(mutation)
    elif mutation == "drop_plus_b":
        predicates, details = check_unit_b(mutation, count=100)
    elif mutation == "drop_plus_c":
        predicates, details = check_unit_c(mutation)
    else:
        raise AssertionError(mutation)
    write_report(out_dir, predicates, details)
    return 0 if all(predicates.values()) else 1


def run_normal(out_dir: Path, j_max: int, step_cap: int) -> int:
    predicates: dict[str, bool] = {}
    details: dict[str, object] = {}
    for label, checker in (("unit_a", check_unit_a), ("unit_b", check_unit_b), ("unit_c", check_unit_c)):
        ps, ds = checker()
        predicates.update(ps)
        details[label] = ds
    census_predicates, census_details = boundary_census(out_dir, j_max, step_cap)
    predicates.update(census_predicates)
    details["census"] = census_details

    receipts = {}
    mutation_root = out_dir / "mutations"
    mutation_root.mkdir(exist_ok=True)
    for mutation, expected_name in MUTATIONS.items():
        mutation_out = mutation_root / mutation
        mutation_out.mkdir(exist_ok=True)
        cmd = [
            sys.executable,
            str(Path(__file__).resolve()),
            "--mutation",
            mutation,
            "--out-dir",
            str(mutation_out),
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        combined = proc.stdout + proc.stderr
        observed = proc.returncode != 0 and f"{expected_name}=FAIL" in combined
        predicate_name = f"MUTATION_{mutation.upper()}_BREAKS_{expected_name}"
        predicates[predicate_name] = observed
        receipts[mutation] = {
            "command": cmd,
            "expected_failed_predicate": expected_name,
            "returncode": proc.returncode,
            "observed": observed,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
        }
    (out_dir / "mutation_receipts.json").write_text(
        json.dumps(receipts, indent=2, sort_keys=True) + "\n"
    )
    write_report(out_dir, predicates, details)
    return 0 if all(predicates.values()) else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    parser.add_argument("--j-max", type=int, default=2000)
    parser.add_argument("--step-cap", type=int, default=200000)
    parser.add_argument("--mutation", choices=sorted(MUTATIONS))
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.mutation:
        return run_mutation_mode(args.mutation, args.out_dir)
    return run_normal(args.out_dir, args.j_max, args.step_cap)


if __name__ == "__main__":
    raise SystemExit(main())
