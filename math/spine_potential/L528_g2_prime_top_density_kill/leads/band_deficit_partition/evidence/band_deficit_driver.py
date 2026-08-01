#!/usr/bin/env python3
"""Exact finite evidence for the band-coordinate deficit partition.

This driver checks identities and finite instances only.  It does not prove an
infinite word unrealizable and does not prove L528.  Python stdlib only.

Usage:
    python band_deficit_driver.py [OUTPUT_JSON]

If OUTPUT_JSON is omitted, band_deficit_report.json is written beside this
file.  Every asserted check is exit-determining: the first false predicate
writes a FAIL report and returns nonzero.  Three mutation controls rebuild the
object and require named predicates to fail.
"""

from __future__ import annotations

import json
import platform
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Iterable, Sequence


EXHAUSTIVE_CODE_LEN = 8
LEX_MAX_WORD_LEN = 8
LEX_REALIZER_BLOCKS = 384


class GateFailure(Exception):
    def __init__(self, name: str, detail: str):
        super().__init__(f"{name}: {detail}")
        self.name = name
        self.detail = detail


class Gate:
    def __init__(self) -> None:
        self.checks: list[dict[str, object]] = []

    def require(self, name: str, condition: bool, detail: str = "") -> None:
        if not condition:
            raise GateFailure(name, detail)
        self.checks.append({"name": name, "status": "PASS", "detail": detail})


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def blocks_from_code(code: Sequence[int]) -> list[tuple[int, int]]:
    return [(2 + int(bit), 1) for bit in code]


def parity_word(blocks: Sequence[tuple[int, int]]) -> list[int]:
    out: list[int] = []
    for d, g in blocks:
        out.extend([1] * d)
        out.extend([0] * g)
    return out


def forward_word(seed: int, length: int) -> tuple[list[int], int]:
    x = seed
    out: list[int] = []
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return out, x


def cylinder_min(D: int, N: int, c: int) -> int:
    """Least positive n with 2^N | 3^D n + c."""
    modulus = 1 << N
    residue = (-c * pow(pow(3, D, modulus), -1, modulus)) % modulus
    return residue if residue else modulus


def rep3(D: int, N: int, c: int) -> int:
    """Least positive representative of c*2^{-N} modulo 3^D."""
    q = 3**D
    if q == 1:
        return 1
    residue = (c * pow(pow(2, N, q), -1, q)) % q
    return residue if residue else q


def step_carry_boundaries(
    blocks: Sequence[tuple[int, int]],
) -> list[tuple[int, int, int]]:
    """Return (D,N,C_N) before block 1 and after every full block."""
    D = N = c = 0
    rows = [(D, N, c)]
    for d, g in blocks:
        for _ in range(d):
            c = 3 * c + (1 << N)
            D += 1
            N += 1
        N += g
        rows.append((D, N, c))
    return rows


def block_carry_boundaries(
    blocks: Sequence[tuple[int, int]], *, delete_plus_deposit: bool = False
) -> list[tuple[int, int, int]]:
    D = N = c = 0
    rows = [(D, N, c)]
    for d, g in blocks:
        deposit = 0 if delete_plus_deposit else (1 << N) * (3**d - 2**d)
        c = 3**d * c + deposit
        D += d
        N += d + g
        rows.append((D, N, c))
    return rows


def h2_v(blocks: Sequence[tuple[int, int]], V: int) -> bool:
    return all(
        3 * blocks[j + 1][0] <= 2 * blocks[j][1] + 5 * V
        for j in range(len(blocks) - 1)
    )


def bounded_corner_predicate(
    blocks: Sequence[tuple[int, int]], *, V: int = 2, depth_cap: int = 3
) -> bool:
    return bool(blocks) and max(d for d, _ in blocks) <= depth_cap and h2_v(blocks, V)


def uniform_band_atom(block: tuple[int, int]) -> bool:
    """Exact atom inequality 3^d/2^(d+g) >= 9/8."""
    d, g = block
    return 8 * 3**d >= 9 * 2 ** (d + g)


def transfer_matches_plus_carry(
    blocks: Sequence[tuple[int, int]], *, delete_plus_deposit: bool = False
) -> bool:
    return step_carry_boundaries(blocks) == block_carry_boundaries(
        blocks, delete_plus_deposit=delete_plus_deposit
    )


def lexicographic_code(max_word_len: int) -> list[int]:
    """Concatenate every binary word of lengths 1..max_word_len."""
    code: list[int] = []
    for width in range(1, max_word_len + 1):
        for value in range(1 << width):
            code.extend((value >> shift) & 1 for shift in range(width - 1, -1, -1))
    return code


def contains_all_words(code: Sequence[int], width: int) -> bool:
    seen = {tuple(code[i : i + width]) for i in range(len(code) - width + 1)}
    return len(seen) == 1 << width


def pd_depths_finite(word: Sequence[int]) -> list[int]:
    depths = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        depths[k] = run
    scores = [3 * depths[k] - 2 * k for k in range(len(word))]
    suffix = -10**100
    pd_depths: list[int] = []
    for k in range(len(word) - 1, -1, -1):
        suffix = max(suffix, scores[k])
        if scores[k] == suffix:
            pd_depths.append(depths[k])
    return list(reversed(pd_depths))


def uniform_vacuity_index() -> int:
    """First j with (9/8)^j >= 2^4, an exact sufficient threshold."""
    j = 0
    while 9**j < (1 << (3 * j + 4)):
        j += 1
    return j


def check_one_word(
    gate: Gate, blocks: Sequence[tuple[int, int]], tag: str, *, detailed: bool
) -> dict[str, object]:
    step_rows = step_carry_boundaries(blocks)
    block_rows = block_carry_boundaries(blocks)
    gate.require(f"{tag}:carry-transfer", step_rows == block_rows, f"blocks={len(blocks)}")
    gate.require(f"{tag}:bounded-corner", bounded_corner_predicate(blocks), "V=2 depth<=3")
    gate.require(
        f"{tag}:uniform-band-atoms",
        all(uniform_band_atom(block) for block in blocks),
        "each multiplier >= 9/8",
    )

    gamma_prev = Fraction(0)
    q_prev = 1
    M_prev = 1
    nmin_prev = 0
    phi_prev: Fraction | None = None
    word = parity_word(blocks)
    first_vacuous = None
    min_delta = None
    last_summary: dict[str, object] = {}

    for j, (d, _g) in enumerate(blocks):
        D, N, c = block_rows[j]
        D_step, N_step, c_step = step_rows[j]
        q = 3**D
        Lambda = q + c
        delta = Lambda.bit_length() - 1 - N - d
        # Independently read bridge N1's (O_t,t,C_t) from the parity-letter
        # step recurrence.  This catches a wrong block boundary or carry
        # normalization; it is not a comparison of an expression with itself.
        delta_n1 = (3**D_step + c_step).bit_length() - 1 - N_step - d
        hat_delta = q.bit_length() - 1 - N - d
        gate.require(
            f"{tag}:deficit-carrier:{j}",
            delta == delta_n1,
            f"block_delta={delta} direct_n1_delta={delta_n1}",
        )
        gate.require(
            f"{tag}:full-ge-hat:{j}", delta >= hat_delta, f"delta={delta} hat={hat_delta}"
        )
        min_delta = delta if min_delta is None else min(min_delta, delta)

        if hat_delta >= 1:
            numerator = (1 << (N + d)) - (1 << N) - c
            gate.require(
                f"{tag}:n1-vacuity:{j}",
                numerator <= 0 or 2 * numerator < q,
                f"numerator={numerator} q_bits={q.bit_length()}",
            )
            if first_vacuous is None:
                first_vacuous = j

        # Advance one block and check the exact Gamma increment.
        D1, N1, c1 = block_rows[j + 1]
        gamma = Fraction(c1, 3**D1)
        increment = Fraction(1 << N, q) * (1 - Fraction(2**d, 3**d))
        gate.require(
            f"{tag}:gamma-increment:{j}",
            gamma - gamma_prev == increment,
            f"D={D1} N={N1}",
        )
        gate.require(f"{tag}:plus-sign:{j}", increment > 0, f"d={d}")
        gamma_prev = gamma

        # The exact uniform band product at the completed prefix.
        gate.require(
            f"{tag}:band-product:{j}",
            3**D1 * 8 ** (j + 1) >= (1 << N1) * 9 ** (j + 1),
            f"prefix_blocks={j+1}",
        )

        if detailed:
            nm = cylinder_min(D1, N1, c1)
            rep = rep3(D1, N1, c1)
            q1 = 3**D1
            M1 = 1 << N1
            gate.require(
                f"{tag}:a1:{j}", rep * M1 == q1 * nm + c1, f"n_min_bits={nm.bit_length()}"
            )
            phi = Fraction(rep * M1, q1)
            gate.require(
                f"{tag}:phi:{j}", phi == nm + Fraction(c1, q1), f"prefix_blocks={j+1}"
            )
            gate.require(f"{tag}:nmin-ladder:{j}", nm >= nmin_prev, f"{nm} >= {nmin_prev}")
            if phi_prev is not None:
                gate.require(f"{tag}:phi-strict:{j}", phi > phi_prev, f"prefix_blocks={j+1}")
            realized, endpoint = forward_word(nm, N1)
            gate.require(
                f"{tag}:actual-prefix-realizer:{j}",
                realized == word[:N1],
                f"seed_bits={nm.bit_length()} endpoint_bits={endpoint.bit_length()}",
            )
            # MASTER uses actual realization data, not a cylinder count.
            gate.require(
                f"{tag}:master:{j}",
                (1 << N1) * endpoint == q1 * nm + c1,
                f"prefix_blocks={j+1}",
            )
            nmin_prev, phi_prev = nm, phi
            q_prev, M_prev = q1, M1

        last_summary = {
            "blocks": j + 1,
            "D": D1,
            "N": N1,
            "carry_bits": c1.bit_length(),
            "delta_before_next_block": delta,
            "hat_delta_before_next_block": hat_delta,
        }

    pd_depths = pd_depths_finite(word)
    gate.require(f"{tag}:finite-pd-depth", max(pd_depths, default=0) <= 3, f"pd_count={len(pd_depths)}")
    last_summary.update(
        {
            "first_sampled_vacuous_index": first_vacuous,
            "minimum_sampled_delta": min_delta,
            "finite_pd_count": len(pd_depths),
            "finite_pd_max_depth": max(pd_depths, default=0),
        }
    )
    return last_summary


def run(output: Path) -> int:
    gate = Gate()
    report: dict[str, object] = {
        "status": "RUNNING",
        "python": platform.python_version(),
        "arithmetic": "Python exact int + fractions.Fraction",
        "scope": "finite identity and prefix checks only; no L528 conclusion",
        "parameters": {
            "exhaustive_code_len": EXHAUSTIVE_CODE_LEN,
            "lex_max_word_len": LEX_MAX_WORD_LEN,
            "lex_realizer_blocks": LEX_REALIZER_BLOCKS,
        },
    }

    try:
        word_count = 0
        prefix_count = 0
        for length in range(1, EXHAUSTIVE_CODE_LEN + 1):
            for code in product((0, 1), repeat=length):
                word_count += 1
                prefix_count += length
                check_one_word(gate, blocks_from_code(code), f"E:{length}:{word_count}", detailed=True)

        lex = lexicographic_code(LEX_MAX_WORD_LEN)
        gate.require(
            "L:code-length",
            len(lex) == sum(width * 2**width for width in range(1, LEX_MAX_WORD_LEN + 1)),
            f"length={len(lex)}",
        )
        for width in range(1, LEX_MAX_WORD_LEN + 1):
            gate.require(f"L:all-factors:{width}", contains_all_words(lex, width), f"count={1<<width}")
        lex_summary = check_one_word(
            gate,
            blocks_from_code(lex[:LEX_REALIZER_BLOCKS]),
            "L:realizer-prefix",
            detailed=True,
        )
        # The whole lex code is checked without repeated modular inversion.
        lex_full_summary = check_one_word(gate, blocks_from_code(lex), "L:full-schedule", detailed=False)

        vacuity_j = uniform_vacuity_index()
        gate.require(
            "U:vacuity-threshold",
            9**vacuity_j >= (1 << (3 * vacuity_j + 4))
            and (vacuity_j == 0 or 9 ** (vacuity_j - 1) < (1 << (3 * (vacuity_j - 1) + 4))),
            f"j={vacuity_j}",
        )

        # Mutation 1: rebuild with a depth-5 block.  Both the depth cap and
        # H2_2 content are falsified at a named predicate.
        depth_mutant = blocks_from_code((0, 1, 0, 1))
        depth_mutant[1] = (5, 1)
        depth_mutant_failed = not bounded_corner_predicate(depth_mutant)
        gate.require("M1:depth-escape-rejected", depth_mutant_failed, f"mutant={depth_mutant}")

        # Mutation 2: rebuild with a widened gap after a depth-2 run.  The
        # per-block >=9/8 growth certificate must fail.
        band_mutant = blocks_from_code((0, 1, 0, 1))
        band_mutant[0] = (2, 2)
        band_mutant_failed = not all(uniform_band_atom(block) for block in band_mutant)
        gate.require("M2:band-loss-rejected", band_mutant_failed, f"mutant={band_mutant}")

        # Mutation 3: rebuild the carry after deleting every +1 deposit.
        # It must disagree with the independently stepped plus-map carry.
        sign_mutant = blocks_from_code((0, 1, 1, 0))
        sign_mutant_failed = not transfer_matches_plus_carry(
            sign_mutant, delete_plus_deposit=True
        )
        gate.require("M3:plus-deletion-rejected", sign_mutant_failed, f"mutant={sign_mutant}")

        report.update(
            {
                "status": "PASS",
                "checks": gate.checks,
                "counts": {
                    "exhaustive_words": word_count,
                    "exhaustive_block_prefixes": prefix_count,
                    "exit_determining_checks": len(gate.checks),
                    "mutation_controls_rejected": 3,
                },
                "uniform_vacuity_sufficient_block_index": vacuity_j,
                "lex_prefix_summary": lex_summary,
                "lex_full_schedule_summary": lex_full_summary,
                "mutations": {
                    "depth_escape": "bounded_corner_predicate=False",
                    "band_loss": "uniform_band_atom=False",
                    "delete_plus_deposit": "transfer_matches_plus_carry=False",
                },
            }
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(
            "BAND DEFICIT DRIVER PASS: "
            f"{word_count} words, {prefix_count} block-prefixes, "
            f"{len(gate.checks)} checks, 3/3 mutations rejected"
        )
        print(f"REPORT {output}")
        return 0
    except GateFailure as exc:
        report.update(
            {
                "status": "FAIL",
                "failed_check": exc.name,
                "failure_detail": exc.detail,
                "checks_before_failure": gate.checks,
            }
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(f"BAND DEFICIT DRIVER FAIL: {exc.name}: {exc.detail}", file=sys.stderr)
        print(f"REPORT {output}", file=sys.stderr)
        return 1


def main(argv: Sequence[str]) -> int:
    default = Path(__file__).with_name("band_deficit_report.json")
    output = Path(argv[1]) if len(argv) >= 2 else default
    if len(argv) > 2:
        print(f"usage: {argv[0]} [OUTPUT_JSON]", file=sys.stderr)
        return 2
    return run(output)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
