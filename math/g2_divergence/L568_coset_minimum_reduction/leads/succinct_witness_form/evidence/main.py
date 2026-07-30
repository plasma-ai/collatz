#!/usr/bin/env python3
"""Exact first probe for the succinct L568 violation-witness candidate.

What is tested
--------------
* S-unit/anchor fidelity at the toy rungs (5,3), (8,5), and (19,12):
  D = |2^A-3^K| and b = sigma*3^beta*D_prev^{-1} (mod D).
* N2: on every unique toy coset, direct square-and-multiply evaluation of
  b*2^{-t} mod D agrees with the walked borrow-machine section at every
  offset.  In full mode every cyclic window (start, positive length at most
  one period) has the same minimum in both presentations.  Hence all integer
  floor predicates, not merely sampled floors, agree.
* Succinctness: a violating offset has fewer than bit_length(D) bits and its
  section value is checked by O(log D) modular multiplications without
  walking to the offset.  Operation counts, not wall-clock timings, are used.
* Corrected N3: accepted witnesses are in bijection with small section
  representatives in the window (#P-style counting), while L568's distinct
  maximal-zero-run census is in bijection with run-closing odd elements
  y satisfying 2y < D.  The proposed equality of those two counts is required
  to fail on the toy docket; this is an obstruction-confirming check.
* Sign site: at D=7153 the plus and negated anchors give different half-section
  counts, so the section predicate really reads the sign-bearing +D carry.

The default full run uses Python exact integers, is deterministic, and takes
roughly 2--8 seconds on a laptop.  ``--quick`` skips the O(period^2) all-window
enumeration but runs every other check.  The output directory is an argument
and defaults to ``output/`` beside this file.

Exit 0 means every positive identity check passed AND the planned N3
conflation was refuted on the declared docket.  It proves no asymptotic
windowed lower bound and no recognition result for L568's unpinned
wall-relevant window/floor family.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


RUNGS = (
    # A, K, D_prev: the first three non-unit rungs used by L568 evidence.
    (5, 3, 1),
    (8, 5, 5),
    (19, 12, 13),
)


@dataclass(frozen=True)
class OrbitReport:
    A: int
    K: int
    D: int
    D_prev: int
    sigma: int
    beta: int
    anchor: int
    coset_minimum: int
    period: int
    all_offsets_checked: int
    all_windows_checked: int
    maximal_zero_runs: int
    run_closing_odd_census: int
    half_section_violations: int
    half_floor: int
    max_witness_bits: int
    square_multiply_count_at_largest_tested_offset: int
    linear_walk_steps_at_largest_tested_offset: int


class Docket:
    def __init__(self) -> None:
        self.ok = True
        self.checks: list[dict[str, Any]] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        condition = bool(condition)
        self.ok &= condition
        self.checks.append({"name": name, "ok": condition, "detail": detail})
        suffix = f" -- {detail}" if detail else ""
        print(f"{'PASS' if condition else 'FAIL'} {name}{suffix}")


def conductor(A: int, K: int) -> int:
    return abs((1 << A) - 3**K)


def borrow_step(b: int, D: int) -> int:
    return (b + (b & 1) * D) // 2


def orbit(anchor: int, D: int) -> list[int]:
    states: list[int] = []
    seen: dict[int, int] = {}
    b = anchor
    while b not in seen:
        seen[b] = len(states)
        states.append(b)
        b = borrow_step(b, D)
    if b != anchor or seen[b] != 0:
        raise AssertionError("orbit did not first close at its anchor")
    return states


def mod_pow_count(base: int, exponent: int, modulus: int) -> tuple[int, int]:
    """Binary modular exponentiation, returning (value, multiplication count)."""
    if exponent < 0:
        raise ValueError("this helper takes a nonnegative exponent")
    result = 1
    factor = base % modulus
    count = 0
    e = exponent
    while e:
        if e & 1:
            result = (result * factor) % modulus
            count += 1
        e >>= 1
        if e:
            factor = (factor * factor) % modulus
            count += 1
    return result, count


def fast_section(anchor: int, t: int, D: int) -> tuple[int, int]:
    """Compute anchor*2^{-t} mod D without walking t borrow transitions."""
    inverse_two = pow(2, -1, D)
    power, count = mod_pow_count(inverse_two, t, D)
    return (anchor * power) % D, count + 1  # final multiplication by anchor


def maximal_zero_runs(states: list[int]) -> list[tuple[int, int, int]]:
    """Return (opening offset, length, closing odd state) for cyclic zero-runs."""
    digits = [b & 1 for b in states]
    n = len(states)
    if not any(digits) or all(digits):
        raise AssertionError("toy orbit must contain both digits")
    runs: list[tuple[int, int, int]] = []
    for start in range(n):
        if digits[start] == 0 and digits[(start - 1) % n] == 1:
            length = 0
            while digits[(start + length) % n] == 0:
                length += 1
                if length > n:
                    raise AssertionError("all-zero cyclic run")
            runs.append((start, length, states[(start + length) % n]))
    return runs


def all_window_minima_equal(states: list[int], fast: list[int]) -> int:
    """Exhaust every cyclic (start,length), 1 <= length <= period."""
    n = len(states)
    checked = 0
    for start in range(n):
        walked_min = states[start]
        fast_min = fast[start]
        for length in range(1, n + 1):
            if length > 1:
                index = (start + length - 1) % n
                walked_min = min(walked_min, states[index])
                fast_min = min(fast_min, fast[index])
            if walked_min != fast_min:
                raise AssertionError(
                    f"window minimum mismatch at start={start}, length={length}"
                )
            checked += 1
    return checked


def coset_key(anchor: int, D: int) -> int:
    return min(orbit(anchor, D))


def run_probe(quick: bool) -> tuple[Docket, dict[str, Any]]:
    docket = Docket()
    reports: list[OrbitReport] = []
    family_members: list[dict[str, int]] = []
    n3_counterexamples: list[dict[str, int]] = []
    sign_half_counts: dict[tuple[int, int], int] = {}

    expected_D = (5, 13, 7153)
    actual_D = tuple(conductor(A, K) for A, K, _ in RUNGS)
    docket.check(
        "toy conductors have the declared S-unit shape",
        actual_D == expected_D,
        f"D={actual_D}",
    )

    for A, K, D_prev in RUNGS:
        D = conductor(A, K)
        docket.check(
            f"D={D} is an odd conductor and D_prev is invertible",
            D >= 3 and D % 2 == 1 and math.gcd(D_prev, D) == 1,
        )
        inv_prev = pow(D_prev, -1, D)

        # Enumerate the exact +/- 3^beta D_prev^{-1}<2> toy family, but run
        # expensive checks once per unique <2>-coset.
        representatives: dict[int, tuple[int, int, int]] = {}
        for sigma in (1, -1):
            for beta in range(K + 1):
                anchor = (sigma * pow(3, beta, D) * inv_prev) % D
                relation_ok = (
                    anchor * D_prev - sigma * pow(3, beta, D)
                ) % D == 0
                docket.check(
                    f"anchor congruence D={D}, sigma={sigma:+d}, beta={beta}",
                    relation_ok and 0 < anchor < D,
                )
                key = coset_key(anchor, D)
                family_members.append(
                    {
                        "A": A,
                        "K": K,
                        "D": D,
                        "D_prev": D_prev,
                        "sigma": sigma,
                        "beta": beta,
                        "anchor": anchor,
                        "coset_minimum": key,
                    }
                )
                representatives.setdefault(key, (sigma, beta, anchor))

        for key, (sigma, beta, anchor) in sorted(representatives.items()):
            states = orbit(anchor, D)
            n = len(states)
            fast_values: list[int] = []
            multiplication_counts: list[int] = []
            for t in range(n):
                value, count = fast_section(anchor, t, D)
                fast_values.append(value)
                multiplication_counts.append(count)

            docket.check(
                f"N2 pointwise no-walk verifier D={D}, coset-min={key}",
                fast_values == states,
                f"all {n} offsets",
            )
            docket.check(
                f"period bound D={D}, coset-min={key}",
                n < D,
                f"period={n}<D={D}",
            )

            windows_checked = 0
            if not quick:
                windows_checked = all_window_minima_equal(states, fast_values)
                docket.check(
                    f"N2 exhaustive cyclic windows D={D}, coset-min={key}",
                    windows_checked == n * n,
                    f"{windows_checked} windows; equality implies every floor",
                )

            # Verify the certificate predicate at every offset and at enough
            # thresholds to exercise both truth values.  Pointwise equality
            # already proves it for every possible integer threshold.
            floors = sorted(
                {
                    1,
                    2,
                    min(D - 1, 3),
                    max(1, D // 8),
                    max(1, D // 4),
                    (D + 1) // 2,
                    D - 1,
                }
            )
            witness_predicate_ok = all(
                ((fast_values[t] < F) == (states[t] < F))
                for t in range(n)
                for F in floors
            )
            docket.check(
                f"N2 threshold witness relation D={D}, coset-min={key}",
                witness_predicate_ok,
                f"{n * len(floors)} offset/floor cases",
            )

            largest_t = 2 * n - 2
            value, mult_count = fast_section(anchor, largest_t, D)
            builtin = anchor * pow(2, -largest_t, D) % D
            docket.check(
                f"square-and-multiply implementation D={D}, coset-min={key}",
                value == builtin
                and mult_count <= 2 * max(1, largest_t.bit_length()) + 1,
                (
                    f"t={largest_t}, bits={largest_t.bit_length()}, "
                    f"modular multiplications={mult_count}, walk steps={largest_t}"
                ),
            )
            docket.check(
                f"witness balance D={D}, coset-min={key}",
                (n - 1).bit_length() <= D.bit_length(),
                f"witness bits={(n - 1).bit_length()}, conductor bits={D.bit_length()}",
            )

            runs = maximal_zero_runs(states)
            closers = [closing for _, _, closing in runs]
            odd_below_half = [y for y in states if y & 1 and 2 * y < D]
            docket.check(
                f"L568 run-closer census D={D}, coset-min={key}",
                sorted(closers) == sorted(odd_below_half)
                and len(set(closers)) == len(closers),
                f"runs={len(runs)}, odd closers={len(odd_below_half)}",
            )

            half_floor = (D + 1) // 2
            small_count = sum(b < half_floor for b in states)
            accepted_count = sum(
                fast_section(anchor, t, D)[0] < half_floor for t in range(n)
            )
            docket.check(
                f"corrected #witness count D={D}, coset-min={key}",
                accepted_count == small_count,
                f"accepted={accepted_count}, small section states={small_count}",
            )
            if small_count != len(runs):
                n3_counterexamples.append(
                    {
                        "D": D,
                        "anchor": anchor,
                        "coset_minimum": key,
                        "floor": half_floor,
                        "small_representative_count": small_count,
                        "maximal_zero_run_count": len(runs),
                    }
                )
            sign_half_counts[(D, sigma)] = small_count

            reports.append(
                OrbitReport(
                    A=A,
                    K=K,
                    D=D,
                    D_prev=D_prev,
                    sigma=sigma,
                    beta=beta,
                    anchor=anchor,
                    coset_minimum=key,
                    period=n,
                    all_offsets_checked=n,
                    all_windows_checked=windows_checked,
                    maximal_zero_runs=len(runs),
                    run_closing_odd_census=len(odd_below_half),
                    half_section_violations=small_count,
                    half_floor=half_floor,
                    max_witness_bits=(n - 1).bit_length(),
                    square_multiply_count_at_largest_tested_offset=mult_count,
                    linear_walk_steps_at_largest_tested_offset=largest_t,
                )
            )

    docket.check(
        "planned N3 equality is refuted rather than silently assumed",
        bool(n3_counterexamples),
        (
            f"{len(n3_counterexamples)} toy counterexamples; "
            f"first={n3_counterexamples[0] if n3_counterexamples else None}"
        ),
    )

    plus = sign_half_counts.get((7153, 1))
    minus = sign_half_counts.get((7153, -1))
    docket.check(
        "section predicate reads the sign split at D=7153",
        plus is not None and minus is not None and plus != minus,
        f"plus half-count={plus}, negated-coset half-count={minus}",
    )

    result = {
        "mode": "quick" if quick else "full",
        "success": docket.ok,
        "scope": {
            "rungs": [list(r) for r in RUNGS],
            "arithmetic": "Python exact integers",
            "full_window_semantics": (
                "all cyclic starts and lengths 1..period"
                if not quick
                else "skipped in quick mode"
            ),
        },
        "checks": docket.checks,
        "family_members": family_members,
        "unique_orbit_reports": [asdict(report) for report in reports],
        "n3_counterexamples": n3_counterexamples,
        "limitations": [
            "No asymptotic windowed lower bound is tested or implied.",
            "Polynomial-time recognition of L568's exact wall-relevant family is not tested.",
            "The full all-instance emptiness fragment is not decided.",
        ],
    }
    return docket, result


def write_outputs(result: dict[str, Any], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "results.json"
    md_path = output_dir / "results.md"
    json_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    reports = result["unique_orbit_reports"]
    rows = [
        "| D | sign | anchor | period | windows | small below half | max zero-runs |",
        "|---:|:---:|---:|---:|---:|---:|---:|",
    ]
    for report in reports:
        rows.append(
            "| {D} | {sigma:+d} | {anchor} | {period} | "
            "{all_windows_checked} | {half_section_violations} | "
            "{maximal_zero_runs} |".format(**report)
        )
    md = [
        "# Succinct-witness toy probe",
        "",
        f"Mode: **{result['mode']}**. Overall success: **{result['success']}**.",
        "",
        *rows,
        "",
        "## N3 obstruction witnesses",
        "",
        "```json",
        json.dumps(result["n3_counterexamples"], indent=2, sort_keys=True),
        "```",
        "",
        "The small-representative count equals the accepted-offset count.  It is",
        "not the maximal-zero-run census, which counts only run-closing odd",
        "states below half the conductor.",
        "",
        "## Limitations",
        "",
        *[f"* {item}" for item in result["limitations"]],
        "",
    ]
    md_path.write_text("\n".join(md))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
        help="destination for results.json and results.md",
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="skip the quadratic exhaustive all-window leg",
    )
    args = parser.parse_args()
    docket, result = run_probe(args.quick)
    write_outputs(result, args.output_dir)
    print(f"WROTE {args.output_dir / 'results.json'}")
    print(f"WROTE {args.output_dir / 'results.md'}")
    return 0 if docket.ok else 1


if __name__ == "__main__":
    sys.exit(main())
