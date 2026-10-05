#!/usr/bin/env python3
"""Independent exact checks for the finite seams of L614.

This deliberately does not import the author's driver.  In particular, its
realization leg exhausts a parity cylinder in descending residue order instead
of composing the author's closed source-class recurrence.
"""

from __future__ import annotations

import argparse
import json


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    return (n & -n).bit_length() - 1


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def linear_ray(d0: int, hops: int) -> list[int]:
    return [d0 + i for i in range(hops + 1)]


def variant_ray(d0: int, hops: int) -> list[int]:
    out = [d0]
    while len(out) <= hops:
        out.append((3 * out[-1] + 1) // 2)
    return out


def parity_word(ds: list[int]) -> list[int]:
    return [bit for d in ds for bit in ([1] * d + [0])]


def raw_replay(x0: int, steps: int) -> tuple[list[int], list[int]]:
    xs = [x0]
    word: list[int] = []
    x = x0
    for _ in range(steps):
        word.append(x & 1)
        x = shortcut_t(x)
        xs.append(x)
    return xs, word


def anchors(xs: list[int]) -> list[tuple[int, int, int]]:
    """Return (time, depth, mantissa) for maximal-odd-run starts."""
    out: list[tuple[int, int, int]] = []
    for k, x in enumerate(xs):
        if x & 1 and (k == 0 or not (xs[k - 1] & 1)):
            d = v2(x + 1)
            out.append((k, d, (x + 1) >> d))
    return out


def word_level_checks(ds: list[int]) -> dict[str, bool]:
    """Check (a)--(d) directly from the schedule, without an orbit engine."""
    hops = len(ds) - 1
    rs = [sum(ds[j] + 1 for j in range(i)) for i in range(len(ds))]
    scores = [3 * d - 2 * r for d, r in zip(ds, rs)]

    q_suffix: list[int] = []
    for i in range(hops):
        e_i = rs[i] + ds[i]
        q_suffix.append(
            max(0, max(3 * ds[j] - 2 * (rs[j] - e_i)
                       for j in range(i + 1, len(ds))))
        )
    q_formula = [3 * ds[i + 1] - 2 for i in range(hops)]

    return {
        "scores_strictly_decrease": all(
            scores[i + 1] < scores[i] for i in range(hops)
        ),
        "suffix_max_is_first_later_anchor": q_suffix == q_formula,
        "clearance_strictly_increases_on_sample": all(
            q_formula[i + 1] > q_formula[i]
            for i in range(len(q_formula) - 1)
        ),
        "pd_demand": all(5 * ds[i] >= q_formula[i] for i in range(hops)),
        "score_telescope": all(
            scores[i] - scores[i + 1] == 5 * ds[i] - q_formula[i]
            for i in range(hops)
        ),
        "block_endpoint_P_factors_exceed_one": all(
            3 ** d > 2 ** (d + 1) for d in ds
        ),
        "bank_rise_criterion": all(
            3 ** ds[i] > 2 ** (ds[i + 1] + 1) for i in range(hops)
        ),
    }


def exhaustive_cylinder(ds: list[int], floor: int) -> dict[str, object]:
    """Find the finite-prefix class by exhaustive descending enumeration.

    The modulus follows only from the number of post-source parity bits.  No
    source-class formula, carry recurrence, or author function is used.
    """
    expected = parity_word(ds)
    a = sum(d + 1 for d in ds[1:])
    modulus = 1 << (a + 1)
    matches: list[int] = []
    for m0 in range(modulus - 1, 0, -2):
        _, got = raw_replay((1 << ds[0]) * m0 - 1, len(expected))
        if got == expected:
            matches.append(m0)

    residue = matches[0] if len(matches) == 1 else -1
    lift = residue + max(0, (floor - residue) // modulus + 1) * modulus
    xs, got = raw_replay((1 << ds[0]) * lift - 1, len(expected))
    aa = anchors(xs)[: len(ds)]
    times = [a0[0] for a0 in aa]
    depths = [a0[1] for a0 in aa]
    banks = [a0[2] for a0 in aa]
    expected_times = [sum(ds[j] + 1 for j in range(i))
                      for i in range(len(ds))]

    hop_identity = True
    for i in range(len(ds) - 1):
        hop_identity &= (
            banks[i + 1] * 2 ** (depths[i + 1] + 1)
            == 3 ** depths[i] * banks[i] + 1
        )

    return {
        "schedule": ds,
        "modulus": modulus,
        "matching_residues": matches,
        "lift": lift,
        "unique_cylinder": len(matches) == 1,
        "lift_realizes_word": got == expected,
        "anchor_times_match": times == expected_times,
        "anchor_depths_match": depths == ds,
        "hop_identity": hop_identity,
        "banks_strictly_rise": all(
            banks[i + 1] > banks[i] for i in range(len(banks) - 1)
        ),
        "all_banks_above_floor": all(m > floor for m in banks),
        "banks": banks,
    }


def boundary_family_checks() -> tuple[bool, int]:
    """Exercise the actual shortcut primitive and hop identity on the fence."""
    checked_hops = 0
    ok = True
    for nbits in (32, 64, 96):
        for delta in (1, 3, 5):
            seed = 2 ** nbits - delta
            xs, _ = raw_replay(seed, 3 * nbits + 128)
            for x, y in zip(xs, xs[1:]):
                ok &= (2 * y == (3 * x + 1 if x & 1 else x))
            aa = anchors(xs)
            for (r, d, m), (rp, dp, mp) in zip(aa, aa[1:]):
                g = rp - (r + d)
                if g < 1:
                    ok = False
                    continue
                ok &= v2(3 ** d * m - 1) == g
                ok &= mp * 2 ** (dp + g) == 3 ** d * m + (2 ** g - 1)
                checked_hops += 1
    return ok, checked_hops


def bool_leaves(obj: dict[str, object]) -> list[bool]:
    return [value for value in obj.values() if isinstance(value, bool)]


def run(negative_control: str | None) -> int:
    linear = word_level_checks(linear_ray(4, 32))
    variant = word_level_checks(variant_ray(18, 12))
    cylinder = exhaustive_cylinder([4, 5, 6], 10 ** 6)
    boundary_ok, boundary_hops = boundary_family_checks()

    checks: dict[str, bool] = {
        "linear_word_algebra": all(linear.values()),
        "variant_word_algebra": all(variant.values()),
        "linear_base_exact": 3 ** 4 == 81 > 64 == 2 ** 6,
        "variant_base_exact": (
            9 ** 18 == 150094635296999121
            and 8 ** 19 == 144115188075855872
            and 9 ** 18 > 8 ** 19
        ),
        "exhaustive_cylinder": all(bool_leaves(cylinder)),
        "saturation_boundary_family": boundary_ok and boundary_hops > 0,
    }

    failing_input = None
    if negative_control == "score":
        bad = word_level_checks([4, 9])
        checks["negative_score_schedule_claimed_decreasing"] = bad[
            "scores_strictly_decrease"
        ]
        failing_input = "depth schedule [4,9]"
    elif negative_control == "clearance":
        true_q = 3 * 5 - 2
        checks["negative_clearance_plus_one"] = true_q == 3 * 5 - 1
        failing_input = "linear hop (d,d')=(4,5), injected Q+1"
    elif negative_control == "cylinder":
        residue = int(cylinder["matching_residues"][0])
        wrong = (residue + 2) % int(cylinder["modulus"])
        _, got = raw_replay((1 << 4) * wrong - 1, len(parity_word([4, 5, 6])))
        checks["negative_wrong_cylinder_residue"] = got == parity_word([4, 5, 6])
        failing_input = f"wrong mantissa residue {wrong} mod {cylinder['modulus']}"
    elif negative_control == "bank":
        checks["negative_shallow_bank_rise"] = 3 ** 3 > 2 ** 5
        failing_input = "shallow linear hop (d,d')=(3,4)"
    elif negative_control == "boundary":
        seed = 2 ** 32 - 3
        wrong_next = shortcut_t(seed) + 1
        checks["negative_boundary_step"] = 2 * wrong_next == 3 * seed + 1
        failing_input = "seed 2^32-3, step 0, injected shortcut image +1"

    print("L614 independent finite-seam checker")
    print("algorithm: descending exhaustive cylinder enumeration; no author imports")
    print(f"linear={json.dumps(linear, sort_keys=True)}")
    print(f"variant={json.dumps(variant, sort_keys=True)}")
    print(
        "cylinder="
        + json.dumps(
            {
                "schedule": cylinder["schedule"],
                "modulus": cylinder["modulus"],
                "matching_residues": cylinder["matching_residues"],
                "lift": cylinder["lift"],
                "banks": cylinder["banks"],
            },
            sort_keys=True,
        )
    )
    print(f"saturation_boundary_hops_checked={boundary_hops}")
    if failing_input is not None:
        print(f"failing_input={failing_input}")
    for name, value in checks.items():
        print(f"{name}={value}")
    ok = all(checks.values())
    print("RESULT PASS" if ok else "RESULT FAIL")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--negative-control",
        choices=("score", "clearance", "cylinder", "bank", "boundary"),
    )
    args = ap.parse_args()
    return run(args.negative_control)


if __name__ == "__main__":
    raise SystemExit(main())
