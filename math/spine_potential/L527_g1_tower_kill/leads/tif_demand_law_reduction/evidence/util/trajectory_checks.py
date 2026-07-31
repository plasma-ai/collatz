#!/usr/bin/env python3
"""Exact checks for the G1 demand-law lane: cylinder equivalence and obstruction.

All arithmetic is Python ``int`` arithmetic.  The script imports no corpus
implementation.  Its first positional argument is the output directory and
defaults beside this file, so a verifier can rerun it without overwriting the
filed artifacts:

    python trajectory_checks.py fresh_output --length 4096

The finite computation checks:

* the unique parity-cylinder lift at every hop;
* agreement with R_N = [-C_N 3^{-O_N}]_(2^N);
* both signs of the affine-square bridge and conductor projection;
* three requested word families;
* the finite witness and combinatorial fixtures in the L614 obstruction.

The all-K conclusion also has an analytic leg, recorded on the lead page
(``_index.md``, section "The band-to-digit collision does not fire here").
This driver checks every finite premise of that leg;
it does not pretend that a finite loop proves an asymptotic statement.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path
from typing import Any, Callable

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


CHECKS: list[dict[str, Any]] = []
MUTATIONS: list[dict[str, Any]] = []


def check(name: str, condition: bool, detail: Any = None) -> None:
    if not condition:
        raise AssertionError(f"{name}: {detail!r}")
    CHECKS.append({"name": name, "detail": detail})


def convict(name: str, mutant_holds: bool, witness: Any = None) -> None:
    """Record a mutation only when its false assertion is actually false."""
    if mutant_holds:
        raise AssertionError(f"mutation survived: {name}: {witness!r}")
    MUTATIONS.append({"name": name, "witness": witness})


def require(name: str, condition: bool, detail: Any = None) -> None:
    """Fail immediately without adding one report row per loop iteration."""
    if not condition:
        raise AssertionError(f"{name}: {detail!r}")


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def saturation_word(length: int) -> tuple[list[int], dict[str, Any]]:
    """L614's canonical linear ray d_i = 4+i, g_i = 1."""
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (4 + i))
        word.append(0)
        i += 1
    return word[:length], {
        "definition": "product_i 1^(4+i) 0",
        "complete_blocks_generated": i,
    }


def ramp_word(length: int) -> tuple[list[int], dict[str, Any]]:
    """The card's executable AP-ramp object a=1,b=2,g=1."""
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (2 * i + 2))
        word.append(0)
        i += 1
    return word[:length], {
        "definition": "w_(1,2,1) = product_i 1^(2i+2) 0",
        "complete_blocks_generated": i,
    }


def greedy_word(length: int) -> tuple[list[int], dict[str, Any]]:
    """Near-critical c=2 depth word, generated from its exact threshold."""
    word: list[int] = []
    depths: list[int] = []
    depth_sum = 0
    seam: int | None = None
    j = 0
    while len(word) < length:
        below = (
            3**depth_sum
            < (1 << (depth_sum + j)) * (j + 2) ** 2
        )
        if seam is None and not below:
            seam = j
        d = 2 if below else 1
        depths.append(d)
        word.extend([1] * d)
        word.append(0)
        depth_sum += d
        j += 1
    return word[:length], {
        "definition": (
            "d_j=2 iff 3^D_j < 2^(D_j+j)(j+2)^2; parity blocks 1^d_j 0"
        ),
        "depth_blocks_generated": j,
        "seam": seam,
        "depth_prefix_74_90": depths[74:90],
    }


def word_digest(word: list[int]) -> str:
    packed = bytes(word)
    return hashlib.sha256(packed).hexdigest()


def selected_checkpoints(length: int) -> set[int]:
    out = {1, 2, 3, 4, 8, 16, 32, length}
    n = 64
    while n <= length:
        out.add(n)
        n *= 2
    return out


def walk_cylinders(name: str, word: list[int]) -> dict[str, Any]:
    """Walk the cylinder tower independently and check every identity."""
    r = 0
    endpoint = 0
    pow3 = 1
    carry = 0
    odd_count = 0
    eta: list[int] = []
    odd_positions: list[tuple[int, int]] = []
    rows: list[dict[str, Any]] = []
    checkpoints = selected_checkpoints(len(word))
    bridge_cases = 0
    hop_cases = 0
    wrong_lift_mutants_convicted = 0

    for k, want in enumerate(word):
        old_r = r
        old_endpoint = endpoint
        old_pow3 = pow3

        # The two lifts differ at time k by 3^{O_k}, an odd number, so
        # their endpoint parities are opposite and exactly one realizes want.
        alternatives = (old_endpoint, old_endpoint + old_pow3)
        require(
            f"{name}: lift alternatives have opposite parity at hop {k}",
            (alternatives[0] ^ alternatives[1]) & 1 == 1,
        )
        candidates = [
            bit for bit, candidate in enumerate(alternatives)
            if (candidate & 1) == want
        ]
        require(
            f"{name}: exactly one lift realizes hop {k}",
            len(candidates) == 1,
            {"want": want, "candidates": candidates},
        )
        lift_bit = candidates[0]
        if lift_bit:
            r += 1 << k
            endpoint += pow3
        eta.append(lift_bit)
        require(
            f"{name}: selected endpoint has requested parity at hop {k}",
            (endpoint & 1) == want,
        )
        require(
            f"{name}: wrong-lift mutation escaped at hop {k}",
            (alternatives[1 - lift_bit] & 1) != want,
            {"hop": k, "want": want},
        )
        wrong_lift_mutants_convicted += 1

        endpoint = shortcut_t(endpoint)
        if want:
            carry = 3 * carry + (1 << k)
            odd_count += 1
            pow3 *= 3
            odd_positions.append((k, odd_count))

        n = k + 1
        modulus = 1 << n
        require(
            f"{name}: affine orbit identity at prefix {n}",
            modulus * endpoint == pow3 * r + carry,
        )
        closed = (-carry * pow(pow3, -1, modulus)) % modulus
        require(
            f"{name}: lift equals closed cylinder at prefix {n}",
            r == closed,
        )
        require(
            f"{name}: cylinder compatibility at prefix {n}",
            r - old_r in (0, 1 << k)
            and (k == 0 or r % (1 << k) == old_r),
        )

        # Affine-square bridge at the actual denominator Q=2^N.
        delta = modulus - pow3
        for sigma in (1, -1):
            r_sigma = r if sigma == 1 else (-r) % modulus
            numerator = pow3 * r_sigma + sigma * carry
            require(
                f"{name}: sign {sigma:+d} endpoint integral at prefix {n}",
                numerator % modulus == 0,
            )
            s_sigma = numerator // modulus
            require(
                f"{name}: sign {sigma:+d} affine-square identity at prefix {n}",
                sigma * carry
                == modulus * (s_sigma - r_sigma) + delta * r_sigma,
            )
            conductor = abs(delta)
            if conductor > 1:
                z = (
                    sigma * carry * pow(modulus, -1, conductor)
                ) % conductor
                require(
                    (
                        f"{name}: sign {sigma:+d} conductor projection "
                        f"at prefix {n}"
                    ),
                    (s_sigma - r_sigma - z) % conductor == 0,
                )
            bridge_cases += 1

        require(
            f"{name}: twin residue is additive negation at prefix {n}",
            (r + ((-r) % modulus)) % modulus == 0,
        )
        hop_cases += 1

        if n in checkpoints:
            twin = (-r) % modulus
            rows.append({
                "N": n,
                "O_N": odd_count,
                "C_N": str(carry),
                "C_N_bits": carry.bit_length(),
                "R_N": str(r),
                "R_N_hex": hex(r),
                "R_N_bits": r.bit_length(),
                "R_N_ones": r.bit_count(),
                "lift_digit": lift_bit,
                "twin_R_N": str(twin),
                "twin_R_N_bits": twin.bit_length(),
                "endpoint": str(endpoint),
                "endpoint_bits": endpoint.bit_length(),
            })

    carry_sum = sum(
        (1 << k) * 3 ** (odd_count - o_after)
        for k, o_after in odd_positions
    )
    check(
        f"{name}: explicit +1 carry sum equals recurrence",
        carry_sum == carry,
        {"odd_letters": odd_count},
    )
    check(
        f"{name}: R_N is the binary number with lift digits eta",
        r == sum(bit << k for k, bit in enumerate(eta)),
    )
    check(
        f"{name}: representative trajectory is nondecreasing",
        all(
            int(rows[i]["R_N"]) <= int(rows[i + 1]["R_N"])
            for i in range(len(rows) - 1)
        ),
    )
    check(
        f"{name}: all hop-by-hop lift/cylinder assertions executed",
        hop_cases == len(word),
        {"hops": hop_cases},
    )
    check(
        f"{name}: all wrong-lift mutations were convicted",
        wrong_lift_mutants_convicted == len(word),
        {"mutations": wrong_lift_mutants_convicted},
    )
    check(
        f"{name}: both-sign affine-square assertions executed at every hop",
        bridge_cases == 2 * len(word),
        {"sign_cases": bridge_cases},
    )
    MUTATIONS.append({
        "name": f"{name}: wrong lift parity mutation",
        "witness": {"convicted_at_every_hop": wrong_lift_mutants_convicted},
    })
    if carry:
        # A sign-blind mutant is convicted on the first nonzero carry:
        # changing sigma but not C cannot satisfy the minus endpoint equation.
        modulus = 1 << len(word)
        wrong_minus_r = r
        convict(
            f"{name}: twin keeps the plus representative instead of negating it",
            (pow3 * wrong_minus_r - carry) % modulus == 0,
            {"N": len(word)},
        )

    return {
        "name": name,
        "length": len(word),
        "word_sha256": word_digest(word),
        "ones": odd_count,
        "zeros": len(word) - odd_count,
        "final_C_N": str(carry),
        "final_R_N": str(r),
        "final_R_N_hex": hex(r),
        "final_R_N_bits": r.bit_length(),
        "final_R_N_ones": r.bit_count(),
        "final_endpoint": str(endpoint),
        "eta_hex": hex(r),
        "bridge_sign_cases": bridge_cases,
        "checkpoints": rows,
    }


def saturation_zero_position(i: int) -> int:
    """Position of zero i in 1^4 0 1^5 0 ..., zero-indexed."""
    return (i + 1) * 5 + i * (i + 1) // 2 - 1


def factor_fixture(K: int) -> dict[str, Any]:
    """Construct >=K^2/100 distinct two-zero length-K saturation factors."""
    s_lo = (2 * K + 4) // 5  # ceil(2K/5)
    s_hi = K // 2
    patterns: set[bytes] = set()
    count_by_formula = 0
    max_end = 0
    specs: list[tuple[int, int, int]] = []
    for s in range(s_lo, s_hi + 1):
        # Adjacent zero pair (i,i+1) has separation i+6=s.
        i = s - 6
        z = saturation_zero_position(i)
        lower = max(0, K - 2 * s)
        upper = s - 2
        if lower > upper:
            continue
        count_by_formula += upper - lower + 1
        for a in range(lower, upper + 1):
            start = z - a
            specs.append((start, a, s))
            max_end = max(max_end, start + K)

    word, _ = saturation_word(max_end)
    for start, a, s in specs:
        factor = bytes(word[start:start + K])
        zero_slots = [j for j, bit in enumerate(factor) if bit == 0]
        require(
            f"L614 factor fixture K={K}, a={a}, s={s}",
            zero_slots == [a, a + s],
            {"zero_slots": zero_slots},
        )
        patterns.add(factor)

    check(
        f"L614 factor fixture K={K}: coordinate pairs give distinct factors",
        len(patterns) == count_by_formula == len(specs),
        {"count": len(patterns)},
    )
    check(
        f"L614 factor fixture K={K}: every constructed factor inspected",
        len(specs) > 0,
        {"inspected": len(specs)},
    )
    check(
        f"L614 factor fixture K={K}: p_w(K) >= K^2/100",
        100 * len(patterns) >= K * K,
        {"constructed": len(patterns), "K2_over_100": K * K / 100},
    )
    return {
        "K": K,
        "constructed_distinct_two_zero_factors": len(patterns),
        "K_squared_over_100_ceiling": (K * K + 99) // 100,
        "s_interval": [s_lo, s_hi],
    }


def p2_obstruction(saturation: dict[str, Any]) -> dict[str, Any]:
    """Finite premises for the analytic all-K L614 obstruction."""
    fixtures = [factor_fixture(K) for K in (261, 300, 512)]

    # The floor/ceiling estimates used in the proof are checked over a broad
    # range; the lead page's obstruction section proves them symbolically for
    # every K>=261.
    arithmetic_bad: list[int] = []
    for K in range(261, 5001):
        number_s = K // 2 - ((2 * K + 4) // 5) + 1
        min_a_count = min(
            s - 2 - max(0, K - 2 * s) + 1
            for s in range((2 * K + 4) // 5, K // 2 + 1)
        )
        if number_s * min_a_count * 100 < K * K:
            arithmetic_bad.append(K)
    check(
        "L614 factor-count floor arithmetic on K=261..5000",
        not arithmetic_bad,
        {"bad": arithmetic_bad[:5]},
    )

    # n/2 - 2 sqrt(2n) > K follows from n>=K^2/100 and
    # sqrt(2)<3/2 once K^2/200 - 3K/10 > K, i.e. K(K-260)>0.
    check(
        "large-K exponent margin starts exactly after K=260",
        261 * (261 - 260) > 0 and 260 * (260 - 260) == 0,
    )

    row512 = next(
        row for row in saturation["checkpoints"] if row["N"] == 512
    )
    r512 = int(row512["R_N"])
    check(
        "L614 finite cylinder witness R_512 > 2^511",
        r512 > (1 << 511),
        {"R_512_bits": r512.bit_length(), "R_512_ones": r512.bit_count()},
    )

    # Exact positional formulas behind H1 and DIV* for the canonical ray.
    check(
        "L614 score decrement 3d_(i+1)-5d_i-2 = 1-2d_i is negative",
        all(1 - 2 * (4 + i) < 0 for i in range(5000)),
    )
    check(
        "L614 clearance Q_i=3d_(i+1)-2=3d_i+1 rises",
        all(
            3 * (4 + i) + 1 < 3 * (4 + i + 1) + 1
            for i in range(4999)
        ),
    )
    check(
        "L614 every block multiplier 3^d/2^(d+1) exceeds one",
        all(3**d > 2 ** (d + 1) for d in range(4, 512)),
    )
    convict(
        "start the L614 ray at d=1 and retain the block-growth conclusion",
        3**1 > 2 ** (1 + 1),
        {"3": 3, "4": 4},
    )

    return {
        "factor_fixtures": fixtures,
        "large_K_threshold": 261,
        "finite_K_upper": 260,
        "R_512": str(r512),
        "R_512_hex": hex(r512),
        "R_512_bits": r512.bit_length(),
        "analytic_margin_identity": "K^2/200 - 3K/10 - K = K(K-260)/200",
    }


def write_summary_table(
    path: Path, families: list[dict[str, Any]]
) -> None:
    columns = [
        "family", "N", "O_N", "C_N_bits", "R_N_bits", "R_N_ones",
        "twin_R_N_bits", "endpoint_bits",
    ]
    lines = ["\t".join(columns)]
    for family in families:
        for row in family["checkpoints"]:
            lines.append("\t".join(str({
                "family": family["name"],
                **row,
            }[column]) for column in columns))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("evidence_output"),
    )
    parser.add_argument("--length", type=int, default=4096)
    args = parser.parse_args()
    if args.length < 512:
        parser.error("--length must be at least 512 (P2 uses R_512)")

    generators: list[
        tuple[str, Callable[[int], tuple[list[int], dict[str, Any]]]]
    ] = [
        ("L614_linear_saturation_d0_4", saturation_word),
        ("tschakaloff_AP_ramp_a1_b2_g1", ramp_word),
        ("near_critical_greedy_c2", greedy_word),
    ]
    families: list[dict[str, Any]] = []
    metadata: dict[str, Any] = {}
    for name, generator in generators:
        word, meta = generator(args.length)
        metadata[name] = meta
        families.append(walk_cylinders(name, word))

    check(
        "near-critical greedy seam is 74",
        metadata["near_critical_greedy_c2"]["seam"] == 74,
        metadata["near_critical_greedy_c2"],
    )
    obstruction = p2_obstruction(families[0])

    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "schema": "g1_demand_law_trajectory_checks_v1",
        "arithmetic": "Python arbitrary-precision integers; no floats in verdicts",
        "python": platform.python_version(),
        "length": args.length,
        "family_metadata": metadata,
        "families": families,
        "p2_obstruction": obstruction,
        "checks": CHECKS,
        "mutations_convicted": MUTATIONS,
        "tally": {
            "checks": len(CHECKS),
            "mutations": len(MUTATIONS),
            "failures": 0,
        },
        "result": "PASS",
    }
    (output_dir / "report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    write_summary_table(output_dir / "summary.tsv", families)
    (output_dir / "environment.json").write_text(
        json.dumps({
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "platform": platform.platform(),
            "dependencies": [],
        }, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        "PASS g1_demand_law_trajectory_checks "
        f"families={len(families)} length={args.length} "
        f"checks={len(CHECKS)} mutations={len(MUTATIONS)}"
    )
    for family in families:
        print(
            f"  {family['name']}: R_N bits={family['final_R_N_bits']} "
            f"ones={family['final_R_N_ones']} O_N={family['ones']}"
        )
    print(
        "  L614 obstruction: "
        f"R_512 bits={obstruction['R_512_bits']}, "
        f"large-K threshold={obstruction['large_K_threshold']}"
    )
    print(f"  report={output_dir / 'report.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
