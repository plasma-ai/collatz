"""Exact finite evidence for selected-zero P5 matching counts.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/main.py

Full default coverage: original CRT cylinders through band 60; 1480 nonempty
mixed cells through B=54; 764 ternary cells across three past thresholds;
literal 14-edge and 34-edge witnesses; thirteen retained phase assignments;
three guarded transport graphs; signed/quinary and scope controls. No orbit
census or independent-residue assumption. Python integers and fractions only.
One thread, typically under two minutes and below 4 GiB. No files are written.
Inputs resolve relative to this script; the canonical cylinder generator is
the only mathematical implementation dependency. Successful finite tests do
not prove a uniform estimate, P5 exclusion, or L528. Failures remain active
under python -O. --quick checks controls and fixtures through B=31 only.
"""

import json
import time
from pathlib import Path

from util import blocks, fixtures, matching, phases, scope, transport
from util.cylinders import direct_past, future_set, past_set, require, targets

from tools import Checker, evidence_parser


def normal(x):
    return json.loads(json.dumps(x))


def main():
    args = evidence_parser(__doc__).parse_args()
    fixture = json.loads((Path(__file__).parent / "assets/models.json").read_text())
    checker = Checker()

    def check(name, fn):
        start = time.monotonic()
        try:
            fn()
            checker.check(name, True)
        except (RuntimeError, ValueError) as exc:
            checker.check(name, False, str(exc))
        print(f"Elapsed seconds: {time.monotonic() - start:.2f}", flush=True)

    def controls():
        matching.controls()
        phases.literal_test()
        blocks.scope_controls()
        scope.spread()
        scope.amplification()
        scope.telescoping_and_fourier()

    check("literal polynomial, zero, native and scope controls", controls)
    families = {k: [] for k in ("original", "plus1", "plus2")}
    profiles = {k: [] for k in families}
    maximum = 31 if args.quick else 60
    if args.quick:
        print("REDUCED COVERAGE: band cap 31; full mixed grid omitted.", flush=True)

    def cylinders_and_blocks():
        for b in range(3, maximum + 1):
            F, _ = future_set(b)
            P, _, _ = past_set(b)
            _, K = targets(b)
            for name, extra in (("original", 0), ("plus1", 1), ("plus2", 2)):
                pp = P if extra == 0 else [p for p in P if direct_past(p, K + extra)]
                families[name].append(
                    (sorted(a // 4 for a in F), sorted(p // 4 for p in pp))
                )
                profiles[name].append(blocks.profile(b, families[name]))
            require(
                not any(direct_past(p, 2 * K) for p in P),
                "finite doubled past is empty",
            )
            require(
                not any(direct_past(p, 3 * b) for p in P), "finite 3b past is empty"
            )
        for name, models in profiles.items():
            summary = {
                "nonempty_cells": sum(len(r["rows"]) for r in models),
                "one_digit_failures": sum(r["one_digit_failures"] for r in models),
                "two_digit_failures": sum(r["two_digit_failures"] for r in models),
                "three_digit_failures": sum(r["three_digit_failures"] for r in models),
                "unrepaired_cells": sum(len(r["unrepaired_cells"]) for r in models),
            }
            require(
                summary["two_digit_failures"] == summary["three_digit_failures"] == 0,
                "both block estimates pass the stated finite cells",
            )
            if not args.quick:
                require(
                    summary == fixture["block_summary"][name],
                    "full block coverage counts",
                )
        require(
            sum(len(set(F) & set(P)) for F, P in families["original"]) == 0,
            "finite original zero intersections",
        )

    check(
        "complete cylinders and original/extended block profiles", cylinders_and_blocks
    )
    if not checker.passed:
        return checker.finish()

    def witness():
        require(
            normal(blocks.witness(families["plus2"][:29]))
            == fixture["extra_past_witness"],
            "full thirty-four-edge witness and literal polynomials",
        )

    check("extended-past local failure and signed block repair", witness)
    check(
        "retained phase permutations and true affine-guard failures",
        lambda: fixtures.phases(
            families["original"],
            [r for r in fixture["phase_models"] if r["B"] <= maximum],
        ),
    )

    def transports():
        for model in fixture["transport"]:
            if model["B"] <= maximum:
                result = transport.transport(
                    model["B"], model["m"], families["original"][: model["B"] - 2]
                )
                require(normal(result) == model, "exact transport witness")

    check("guarded inverse transports, polynomial and interval invariants", transports)
    if not args.quick:
        check(
            "mixed local failure by independent literal triples",
            lambda: fixtures.mixed(families["original"], fixture["mixed_witness"]),
        )

        def grid():
            cells = 0
            for B in range(3, 55):
                row = matching.test(B, families["original"][: B - 2])
                require(row["path_toll"] == "0", "finite adaptive zero-toll path")
                cells += len(row["cells"])
            require(
                cells == fixture["mixed_cells"] == 1480, "complete mixed grid coverage"
            )

        check("all selected mixed-grid paths through B=54", grid)
        F40, P40 = families["original"][37]
        require(
            1157610476636 // 4 in F40 and 1442575119452 // 4 in P40,
            "native band-40 edge",
        )
        F46, P46 = families["original"][43]
        require(
            all(
                a // 4 in F46 and p // 4 in P46 and a - p == 1740118957192
                for a, p in (
                    (86964497809404, 85224378852212),
                    (95209853112924, 93469734155732),
                )
            ),
            "native double collision",
        )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
