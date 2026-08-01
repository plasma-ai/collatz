#!/usr/bin/env python3
"""Evidence for L605 (toll-selected sub-critical families ATS0/ATS2).

Exact Python integers only; no floating point. Four legs:

* FAMILY LEG -- builds ATS0 and ATS2 (d_0 = 24, 26 runs / 25 run
  pairs) with the adjacent-gap toll selector and checks the theorem's
  five conclusions structurally on every pair: toll activity
  r_i >= 2^(g_i) with density one, selector consistency, strictly
  decreasing anchor scores B_i = 3 d_i - 2 t_i (every anchor pd),
  positive growing clearances Q_i = 3 d_{i+1} - 2 g_i, the carry
  contraction 2^(d+g+1) < 3^d (so A_i <= 2^-i and C_t/3^O < 2), the
  exact sub-critical test 3^(O_i) >= 2^(t_i + d_i) holding
  contiguously from its first index, growing seed floors
  F_i = 2^(t_i+d_i+g_i)/3^(O_i), and sampled least-prefix
  representatives M with the exact seed lift and the floor
  (M + 3) 3^(O_i) > 2^(t_i+d_i+g_i); the whole-prefix representative
  is checked independently on every pair.  Certificates asserted
  exactly: 3^12 > 2^19 (sub-critical margin) and 2^5 > 3^3 (floor
  growth).

* ADJACENT-GAP BRUTE AUDIT -- brute small-modulus residues over
  d in 1..8, d' in 3..8, g in 1..6: at least one of the windows g,
  g+1 is toll-active, the residue equation 3^d r + 2^g - 1 == 0
  (mod 2^(g+d')) holds at both, and the selector's fallback branch is
  exercised; plus the scope guard that the unrestricted odd-U
  adjacent assertion is FALSE (U = -1 is inactive at every window).

* FIXED-GAP FALSIFIER (labeled finite counterexample search) -- for
  both offsets c, scans every d in 24..4000 for a toll-inactive fixed
  gap G = ceil(d/4) + c.  Finding none in range is a reproduced
  finite observation and proves NOTHING about the tail; a hit would
  not refute the claim (the selector's fallback covers it) but would
  end the observation, so the scan asserts its recorded emptiness.

* MUTATIONS (--mutation): drop_sign_site, inverse_direction,
  modulus_plus_one corrupt the claimed residue law inside the sampled
  seed lifts and must make the run exit nonzero.

Output (a JSON report) is written only under output/ beside this
script. Expected runtime: about a minute. Exit 0 = green.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import traceback
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Sequence

MUTATIONS = ("drop_sign_site", "inverse_direction", "modulus_plus_one")

OUTPUT_DIR = Path(os.path.dirname(os.path.abspath(__file__))) / "output"


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


@lru_cache(maxsize=None)
def inv3pow_mod2(d: int, exponent: int) -> int:
    modulus = 1 << exponent
    return pow(pow(3, d, modulus), -1, modulus)


@lru_cache(maxsize=None)
def toll_residue(d: int, g: int, d_next: int) -> int:
    """Least residue of 3^-d (1-2^g) modulo 2^(g+d_next)."""

    exponent = g + d_next
    modulus = 1 << exponent
    return ((1 - (1 << g)) * inv3pow_mod2(d, exponent)) % modulus


def claimed_toll_residue(
    d: int, g: int, d_next: int, mutation: str | None
) -> tuple[int, int]:
    """Return (claimed residue, claimed exponent), possibly corrupted."""

    exponent = g + d_next
    if mutation == "modulus_plus_one":
        exponent += 1
    modulus = 1 << exponent
    factor = 1 - (1 << g)
    if mutation == "drop_sign_site":
        # Delete the +1 which turns the even-step numerator into 2^g-1.
        factor = -(1 << g)
    if mutation == "inverse_direction":
        inverse = pow(3, d, modulus)
    else:
        inverse = inv3pow_mod2(d, exponent)
    return (factor * inverse) % modulus, exponent


@dataclass(frozen=True)
class RunSchedule:
    name: str
    depths: tuple[int, ...]
    gaps: tuple[int, ...]
    selected_offsets: tuple[int, ...]

    def __post_init__(self) -> None:
        assert len(self.depths) == len(self.gaps) + 1
        assert all(d >= 1 for d in self.depths)
        assert all(g >= 1 for g in self.gaps)


def build_ats(c: int, d0: int = 24, runs: int = 26) -> RunSchedule:
    """Adjacent-gap toll selector, with base gap ceil(d/4)+c."""

    depths = [d0]
    for _ in range(runs - 1):
        depths.append(ceil_div(4 * depths[-1], 3))
    gaps: list[int] = []
    offsets: list[int] = []
    for d, d_next in zip(depths, depths[1:]):
        base = ceil_div(d, 4) + c
        c0 = toll_residue(d, base, d_next) < (1 << base)
        c1 = toll_residue(d, base + 1, d_next) < (1 << (base + 1))
        # Exact adjacent-gap lemma.  Both failures would force
        # 3^d == -1 (mod 8), impossible.
        assert not (c0 and c1), ("adjacent activity lemma failed", d, base)
        gaps.append(base + int(c0))
        offsets.append(int(c0))
    return RunSchedule(f"ATS{c}", tuple(depths), tuple(gaps), tuple(offsets))


def run_start_states(schedule: RunSchedule) -> list[tuple[int, int, int]]:
    """Return (t_i,O_i,C_i) using closed exact block updates."""

    states: list[tuple[int, int, int]] = []
    t = 0
    O = 0
    C = 0
    for i, d in enumerate(schedule.depths):
        states.append((t, O, C))
        p3 = pow(3, d)
        C = p3 * C + (1 << t) * (p3 - (1 << d))
        O += d
        t += d
        if i < len(schedule.gaps):
            t += schedule.gaps[i]
    return states


def representative_from_cylinder(N: int, C: int, O: int) -> int:
    modulus = 1 << N
    return (-C * pow(pow(3, O, modulus), -1, modulus)) % modulus


def cylinder_after_run(t: int, O: int, C: int, d: int) -> tuple[int, int, int]:
    p3 = pow(3, d)
    return (
        t + d,
        O + d,
        p3 * C + (1 << t) * (p3 - (1 << d)),
    )


def pair_prefix_representative(
    schedule: RunSchedule, states: Sequence[tuple[int, int, int]], i: int
) -> int:
    """Least representative through the ones of run i+1."""

    assert 0 <= i < len(schedule.gaps)
    t_next, O_next, C_next = states[i + 1]
    N, O_end, C_end = cylinder_after_run(
        t_next, O_next, C_next, schedule.depths[i + 1]
    )
    return representative_from_cylinder(N, C_end, O_end)


def verify_whole_prefix(
    schedule: RunSchedule, mutation: str | None
) -> dict[str, int | str]:
    """Hit recurrence, residue, and seed lift on every pair of the word."""

    states = run_start_states(schedule)
    t_last, O_last, C_last = states[-1]
    N, O_end, C_end = cylinder_after_run(
        t_last, O_last, C_last, schedule.depths[-1]
    )
    seed = representative_from_cylinder(N, C_end, O_end)
    assert seed > 0

    checked = 0
    for i, (d, g, d_next) in enumerate(
        zip(schedule.depths, schedule.gaps, schedule.depths[1:])
    ):
        t, O, C = states[i]
        t_next, O_next, C_next = states[i + 1]
        numerator = pow(3, O) * seed + C
        assert numerator % (1 << t) == 0
        x = numerator >> t
        assert (x + 1) % (1 << d) == 0
        H = (x + 1) >> d
        numerator_next = pow(3, O_next) * seed + C_next
        assert numerator_next % (1 << t_next) == 0
        x_next = numerator_next >> t_next
        assert (x_next + 1) % (1 << d_next) == 0
        H_next = (x_next + 1) >> d_next
        assert H & 1
        assert pow(3, d) * H + (1 << g) - 1 == (1 << (g + d_next)) * H_next
        claimed_r, exponent = claimed_toll_residue(d, g, d_next, mutation)
        assert H % (1 << exponent) == claimed_r, (
            "whole-prefix toll residue mismatch",
            schedule.name,
            i,
            mutation,
        )
        baseline_r = toll_residue(d, g, d_next)
        modulus = 1 << (g + d_next)
        assert (H - baseline_r) % modulus == 0
        k = (H - baseline_r) // modulus
        assert k >= 0
        assert (
            pow(3, O) * seed
            == (1 << (t + d)) * (baseline_r + k * modulus)
            - C
            - (1 << t)
        )
        checked += 1
    assert checked == len(schedule.gaps)
    return {
        "name": schedule.name,
        "word_length": N,
        "least_seed_bits": seed.bit_length(),
        "run_pairs_checked": checked,
    }


def verify_family(c: int, mutation: str | None) -> dict[str, object]:
    """Structural checks of the five conclusions on ATS_c (d_0 = 24)."""

    assert pow(3, 12) > (1 << 19)  # sub-critical margin certificate
    assert (1 << 5) > pow(3, 3)  # floor growth certificate

    schedule = build_ats(c)
    states = run_start_states(schedule)
    active = 0
    score_prev: int | None = None
    clearances: list[int] = []
    delta_nonnegative: list[int] = []
    floor_bits: list[int] = []
    prefix_seed_bits: list[int] = []
    sampled_seed_lifts = 0
    pair_count = len(schedule.gaps)
    sample_indices = {
        0,
        1,
        2,
        pair_count // 2,
        pair_count - 3,
        pair_count - 2,
        pair_count - 1,
    }

    for i, (d, g, d_next) in enumerate(
        zip(schedule.depths, schedule.gaps, schedule.depths[1:])
    ):
        t, O, C = states[i]
        baseline_r = toll_residue(d, g, d_next)
        # Conclusion 4: every boundary window toll-active by selection.
        assert baseline_r & 1
        assert baseline_r >= (1 << g)
        active += 1
        base = ceil_div(d, 4) + c
        c0 = toll_residue(d, base, d_next) < (1 << base)
        c1 = toll_residue(d, base + 1, d_next) < (1 << (base + 1))
        assert not (c0 and c1)
        assert g == base + int(c0)

        # Conclusion 1: every anchor score strictly decreases (all pd);
        # the first later anchor gives the clearance in this schedule.
        score = 3 * d - 2 * t
        if score_prev is not None:
            assert score < score_prev
        score_prev = score
        Q = 3 * d_next - 2 * g
        assert Q > 0
        clearances.append(Q)

        # Conclusion 2 scaffolding: P grows by at least two per block.
        # Equivalently A=2^t/3^O contracts by less than one half, which
        # also bounds C/3^O < 2.
        assert (1 << (d + g + 1)) < pow(3, d)
        assert (1 << t) <= pow(3, O)
        assert C < 2 * pow(3, O)

        # Conclusion 3: exact sub-critical test at the anchor,
        # floor(O log2 3) - t - d >= 0.
        if pow(3, O) >= (1 << (t + d)):
            delta_nonnegative.append(i)

        # Conclusion 5 scaffolding: the seed floor F_i, computed exactly;
        # sampled prefix seeds are lifted and floor-checked.
        floor_numerator = 1 << (t + d + g)
        floor_bits.append((floor_numerator // pow(3, O)).bit_length())
        if i in sample_indices:
            M = pair_prefix_representative(schedule, states, i)
            assert M > 0
            prefix_seed_bits.append(M.bit_length())
            numerator = pow(3, O) * M + C
            assert numerator % (1 << t) == 0
            x_i = numerator >> t
            assert (x_i + 1) % (1 << d) == 0
            H = (x_i + 1) >> d
            assert H & 1
            claimed_r, exponent = claimed_toll_residue(d, g, d_next, mutation)
            assert H % (1 << exponent) == claimed_r, (
                "sampled toll residue mismatch",
                schedule.name,
                i,
                mutation,
            )
            modulus = 1 << (g + d_next)
            assert (H - baseline_r) % modulus == 0
            k = (H - baseline_r) // modulus
            assert k >= 0
            assert (
                pow(3, O) * M
                == (1 << (t + d)) * (baseline_r + k * modulus)
                - C
                - (1 << t)
            )
            # The floor M > F_i - 3, without division.
            assert (M + 3) * pow(3, O) > floor_numerator
            sampled_seed_lifts += 1

    # Finite checks of the two asymptotic directions.  The proof, not
    # these samples, supplies the limits.
    assert active == pair_count
    assert clearances[-1] > clearances[0]
    assert floor_bits[-1] > floor_bits[0]
    assert prefix_seed_bits[-1] > prefix_seed_bits[0]
    assert sampled_seed_lifts == len(sample_indices)
    assert delta_nonnegative
    first_subcritical = delta_nonnegative[0]
    assert delta_nonnegative == list(range(first_subcritical, pair_count))

    whole = verify_whole_prefix(schedule, mutation)
    return {
        "name": schedule.name,
        "runs": len(schedule.depths),
        "pairs": pair_count,
        "active_pairs": active,
        "selector_plus_one_count": sum(schedule.selected_offsets),
        "first_exact_subcritical_pair": first_subcritical,
        "first_clearance": clearances[0],
        "last_clearance": clearances[-1],
        "first_floor_bits": floor_bits[0],
        "last_floor_bits": floor_bits[-1],
        "first_prefix_seed_bits": prefix_seed_bits[0],
        "last_prefix_seed_bits": prefix_seed_bits[-1],
        "whole_prefix": whole,
    }


def brute_residue(d: int, g: int, d_next: int) -> int:
    """Least odd residue found by brute search, independent of inverses."""

    modulus = 1 << (g + d_next)
    carry = (1 << g) - 1
    p3 = pow(3, d)
    for h in range(1, modulus, 2):
        if (p3 * h + carry) % modulus == 0:
            return h
    raise AssertionError("odd residue not found")


def adjacent_gap_brute_audit() -> dict[str, object]:
    """Brute audit of the adjacent-gap lemma and its exact scope."""

    adjacent = 0
    fallback_cases = 0
    first_fallback: dict[str, int] | None = None
    for d in range(1, 9):
        for d_next in range(3, 9):
            for g in range(1, 7):
                r0 = brute_residue(d, g, d_next)
                r1 = brute_residue(d, g + 1, d_next)
                assert r0 >= (1 << g) or r1 >= (1 << (g + 1))
                if r0 < (1 << g):
                    # Exercise the nontrivial branch of the selector rather
                    # than merely checking cases where its first choice wins.
                    assert r1 >= (1 << (g + 1))
                    fallback_cases += 1
                    if first_fallback is None:
                        first_fallback = {
                            "d": d,
                            "g": g,
                            "d_next": d_next,
                            "r_g": r0,
                            "r_g_plus_one": r1,
                        }
                assert (
                    pow(3, d) * r0 + (1 << g) - 1
                ) % (1 << (g + d_next)) == 0
                assert (
                    pow(3, d) * r1 + (1 << (g + 1)) - 1
                ) % (1 << (g + 1 + d_next)) == 0
                adjacent += 1
    assert fallback_cases > 0 and first_fallback is not None

    # Scope guard: the unrestricted odd-U adjacent assertion is false.
    # U=-1 has r_g=2^g-1 at every offset.
    d_next = 5
    modulus0 = 1 << (2 + d_next)
    modulus1 = 1 << (3 + d_next)
    broad_r0 = ((modulus0 - 1) * (1 - (1 << 2))) % modulus0
    broad_r1 = ((modulus1 - 1) * (1 - (1 << 3))) % modulus1
    assert broad_r0 < (1 << 2) and broad_r1 < (1 << 3)

    return {
        "adjacent_cases": adjacent,
        "adjacent_fallback_cases": fallback_cases,
        "first_adjacent_fallback": first_fallback,
        "broad_odd_U_counterexample": {
            "U": "-1",
            "gaps": [2, 3],
            "residues": [broad_r0, broad_r1],
            "both_inactive": True,
        },
    }


def fixed_gap_falsifier(d_max: int = 4000) -> dict[str, object]:
    """FINITE COUNTEREXAMPLE SEARCH, labeled: scan the fixed gaps.

    For both offsets c and every d in [24, d_max], test whether the
    FIXED gap G = ceil(d/4) + c is toll-inactive against d' =
    ceil(4d/3).  This is a finite observation, not a proof: emptiness
    here says nothing about the tail, and a hit would not refute the
    claim (the selector's fallback covers it) -- it would only end the
    observation.  The scan asserts the recorded emptiness of its own
    finite range so a re-run reproduces the same observation.
    """

    checked = 0
    inactive: list[tuple[int, int]] = []
    for c in (0, 2):
        for d in range(24, d_max + 1):
            d_next = ceil_div(4 * d, 3)
            base = ceil_div(d, 4) + c
            if toll_residue(d, base, d_next) < (1 << base):
                inactive.append((c, d))
            checked += 1
    assert checked == 2 * (d_max - 23)
    assert inactive == []
    return {
        "label": "finite counterexample search only; proves nothing",
        "d_range": [24, d_max],
        "offsets": [0, 2],
        "windows_checked": checked,
        "inactive_fixed_gaps_found": len(inactive),
    }


def run(mutation: str | None) -> dict[str, object]:
    result: dict[str, object] = {
        "arithmetic": "exact Python integers; no floating point",
        "mutation": mutation,
        "certificates": {
            "subcritical": "3^12 > 2^19",
            "floor_growth": "2^5 > 3^3",
            "mod8_obstruction": "3^d mod 8 is 1 or 3, never 7",
        },
        "families": [verify_family(0, mutation), verify_family(2, mutation)],
    }
    result["adjacent_gap_brute_audit"] = adjacent_gap_brute_audit()
    result["fixed_gap_falsifier"] = fixed_gap_falsifier()
    return result


def write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT_DIR,
        help="output directory (default: output/ beside this script)",
    )
    parser.add_argument("--mutation", choices=MUTATIONS)
    args = parser.parse_args(argv)
    name = f"mutation_{args.mutation}.json" if args.mutation else "report.json"
    try:
        payload = run(args.mutation)
    except Exception as exc:  # mutation artifacts must record why they fired
        payload = {
            "status": "mutation_fired" if args.mutation else "failure",
            "mutation": args.mutation,
            "exception_type": type(exc).__name__,
            "message": str(exc),
            "traceback": traceback.format_exc(),
        }
        write_json(args.output / name, payload)
        print(json.dumps(payload, sort_keys=True), file=sys.stderr)
        return 1
    payload["status"] = "baseline_passed"
    write_json(args.output / name, payload)
    families = payload["families"]
    print(
        "PASS: L605 toll-selected sub-critical family evidence green "
        f"(ATS0 first exact sub-critical pair "
        f"{families[0]['first_exact_subcritical_pair']}, ATS2 "
        f"{families[1]['first_exact_subcritical_pair']}; all "
        f"{families[0]['pairs']}+{families[1]['pairs']} pairs toll-active)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
