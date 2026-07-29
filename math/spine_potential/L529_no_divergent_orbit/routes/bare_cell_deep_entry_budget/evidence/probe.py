#!/usr/bin/env python3
"""Breadth probe for survey lead E1 (bare-cell deep-entry budget).

The probe deliberately separates the survey's literal arbitrary-cut
"sum(entry depths) = O_K exactly" clause from the boundary-corrected counting
identity actually used by L45:

    N_K = O_K - O_K^{t>=2},     e_K >= O_K + N_K - 2.

All arithmetic is integral.  The command-line bounds make the search finite.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def collatz(n: int) -> int:
    return 3 * n + 1 if n & 1 else n // 2


@dataclass(frozen=True)
class Witness:
    starter: int
    cut: int
    value_after_cut: int
    odd_steps: int
    even_steps: int
    completed_excursions: int
    completed_entry_depth_sum: int
    open_entry_depth: int | None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-start", type=int, required=True)
    ap.add_argument("--max-c-steps", type=int, required=True)
    args = ap.parse_args()
    assert args.max_start >= 1 and args.max_c_steps >= 1

    first_literal_failure: Witness | None = None
    first_plus_one_failure: Witness | None = None
    equality_minus_two: Witness | None = None
    checked_prefixes = 0
    checked_odd_steps = 0
    corrected_failures = 0
    drop_failures = 0
    aligned_cuts_checked = 0
    aligned_identity_failures = 0

    for starter in range(1, args.max_start + 1):
        n = starter
        odd = even = completed = deep = 0
        completed_depth_sum = 0
        # The first odd point encountered is treated as the start of an
        # excursion.  A t=1 odd point closes the current excursion.
        open_entry_depth: int | None = None

        for cut in range(1, args.max_c_steps + 1):
            if n & 1:
                t = v2(n + 1)
                checked_odd_steps += 1
                odd += 1
                if open_entry_depth is None:
                    open_entry_depth = t
                if t >= 2:
                    deep += 1
                    nxt_shortcut = (3 * n + 1) // 2
                    if not (
                        nxt_shortcut & 1
                        and v2(nxt_shortcut + 1) == t - 1
                    ):
                        drop_failures += 1
                else:
                    completed += 1
                    completed_depth_sum += open_entry_depth
                    open_entry_depth = None
                n = 3 * n + 1
            else:
                even += 1
                n //= 2

            checked_prefixes += 1
            w = Witness(
                starter,
                cut,
                n,
                odd,
                even,
                completed,
                completed_depth_sum,
                open_entry_depth,
            )

            # This is the survey's literal pointwise wording: O_K counts all
            # odd steps before an arbitrary cut while only completed entries
            # contribute to the sum.
            if first_literal_failure is None and completed_depth_sum != odd:
                first_literal_failure = w

            # Corrected exact count and its L45 boundary inequality.
            if completed != odd - deep or even < odd + completed - 2:
                corrected_failures += 1

            # Once at least one excursion has closed, a cut after that close
            # and before the next odd entry is boundary-aligned.  Here the
            # entry-depth sum really is exactly the number of odd steps.
            if completed > 0 and open_entry_depth is None:
                aligned_cuts_checked += 1
                if completed_depth_sum != odd:
                    aligned_identity_failures += 1

            if equality_minus_two is None and even == odd + completed - 2:
                equality_minus_two = w
            if first_plus_one_failure is None and even < odd + completed - 1:
                first_plus_one_failure = w

    result = {
        "bounds": {
            "max_start": args.max_start,
            "max_c_steps_per_start": args.max_c_steps,
        },
        "checked_prefixes": checked_prefixes,
        "checked_odd_steps": checked_odd_steps,
        "literal_arbitrary_cut_identity": {
            "claim": "sum(completed entry depths) = O_K at every cut K",
            "first_failure": (
                asdict(first_literal_failure)
                if first_literal_failure is not None
                else None
            ),
        },
        "boundary_corrected_core": {
            "claim": (
                "N_K = O_K - O_K^{t>=2} and "
                "e_K >= O_K + N_K - 2"
            ),
            "failures": corrected_failures,
            "first_equality_for_minus_two": (
                asdict(equality_minus_two)
                if equality_minus_two is not None
                else None
            ),
        },
        "boundary_aligned_excursion_identity": {
            "claim": (
                "sum(completed entry depths) = O_K at cuts after an "
                "excursion closes and before the next odd entry"
            ),
            "cuts_checked": aligned_cuts_checked,
            "failures": aligned_identity_failures,
        },
        "mutation_control_plus_one": {
            "mutated_claim": "e_K >= O_K + N_K - 1",
            "first_failure": (
                asdict(first_plus_one_failure)
                if first_plus_one_failure is not None
                else None
            ),
        },
        "drop_identity_failures": drop_failures,
        "symbolic_checkpoint_controls": {
            "D=1 coefficient negative": "log2(3)-2 < 0 because 3 < 4",
            "D=2 coefficient positive": (
                "log2(3)-3/2 > 0 because 3^2 > 2^3"
            ),
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))

    # The expected probe behavior itself is asserted so a silent script error
    # cannot masquerade as evidence.
    assert first_literal_failure is not None
    assert corrected_failures == 0
    assert aligned_identity_failures == 0
    assert drop_failures == 0
    assert equality_minus_two is not None
    assert first_plus_one_failure is not None


if __name__ == "__main__":
    main()
