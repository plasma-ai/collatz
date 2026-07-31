#!/usr/bin/env python3
"""Independent exact audit of the pinned repetition-rigidity lead.

The lot's law script scans prefixes of terminating integer orbits.  This
keeper instead enumerates *all binary blocks* in a bounded box, obtains the
unique parity-cylinder residue by modular inversion, and then iterates the
shortcut map.  The post-adjudication construction is rebuilt from its closed
formula; no lot module or output is imported.

Most importantly, the verdict-carrying refutation is structurally disjoint
from the lot's XOR/bit-eroded parity scans: it works at the code-defect level
and exhibits two distinct consecutive-gap intervals with the same sum.  All
decisions use exact integers or exact strings.
"""

from __future__ import annotations

import argparse
from itertools import product
import sys


FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    tag = "PASS" if condition else "FAIL"
    suffix = f" [{detail}]" if detail else ""
    print(f"{tag} {name}{suffix}")
    if not condition:
        FAILURES.append(name)


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_prefix(x: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut_t(x)
    return tuple(out)


def affine_coefficients(bits: tuple[int, ...]) -> tuple[int, int, int]:
    """Return A,B,Q with T^n(x)=(A*x+B)/Q on this parity cylinder."""

    a, b, q = 1, 0, 1
    for bit in bits:
        if bit:
            a, b = 3 * a, 3 * b + q
        q *= 2
    return a, b, q


def cylinder_representative(bits: tuple[int, ...]) -> int:
    a, b, modulus = affine_coefficients(bits)
    residue = (-b * pow(a, -1, modulus)) % modulus
    return residue or modulus


def exhaustive_law(max_length: int, max_copies: int, inject: str) -> None:
    cases = 0
    for length in range(1, max_length + 1):
        for word in product((0, 1), repeat=length):
            for copies in range(1, max_copies + 1):
                bits = tuple(word) * copies
                x = cylinder_representative(bits)
                observed = parity_prefix(x, len(bits))
                y = x
                for _ in range(length):
                    y = shortcut_t(y)
                exponent = length * (copies - 1)
                if inject == "law" and word == (1, 1, 0) and copies == 2:
                    exponent += 1
                ok = observed == bits and (y - x) % (1 << exponent) == 0
                if not ok:
                    check(
                        "all-word cylinder law",
                        False,
                        f"x={x} w={''.join(map(str, word))} j={copies} "
                        f"L={length} exponent={exponent}",
                    )
                    return
                cases += 1
    check(
        "all-word cylinder law",
        cases > 0,
        f"cases={cases} L<= {max_length} j<= {max_copies}",
    )

    # The positive shortcut cycle 1 -> 2 -> 1 is the zero-difference branch.
    x = 1
    y = shortcut_t(shortcut_t(x))
    check(
        "cycle alternative is retained",
        y == x and parity_prefix(x, 8) == (1, 0) * 4,
        "x=1 w=10 j=4 x_{k+L}-x_k=0",
    )


def shifted_residue_biconditionals(max_copies: int) -> None:
    cases_110 = 0
    cases_10 = 0
    for copies in range(1, max_copies + 1):
        modulus = 8**copies
        target = (1, 1, 0) * copies
        for residue in range(modulus):
            x = residue or modulus
            word_side = parity_prefix(x, 3 * copies) == target
            divisibility_side = (x + 5) % modulus == 0
            if word_side != divisibility_side:
                check(
                    "110 shifted-residue biconditional",
                    False,
                    f"x={x} j={copies} modulus={modulus}",
                )
                return
            cases_110 += 1

        modulus_10 = 4**copies
        target_10 = (1, 0) * copies
        for residue in range(modulus_10):
            x = residue or modulus_10
            word_side = parity_prefix(x, 2 * copies) == target_10
            divisibility_side = (x - 1) % modulus_10 == 0
            if word_side != divisibility_side:
                check(
                    "10 shifted-residue biconditional",
                    False,
                    f"x={x} j={copies} modulus={modulus_10}",
                )
                return
            cases_10 += 1
    check(
        "110 shifted-residue biconditional",
        True,
        f"residue_cases={cases_110} j<= {max_copies}",
    )
    check(
        "10 shifted-residue biconditional",
        True,
        f"residue_cases={cases_10} j<= {max_copies}",
    )


def block(m: int) -> str:
    return "10" + "110" * m


B3 = block(3)
B4 = block(4)
P = B3 + B4
Q = B4 + B3
START = "PQQQPQPPPPPP"


def arithmetic_tail(run_stop: int) -> str:
    return "".join("P" * run + "Q" for run in range(3, run_stop + 1))


def expand(code: str) -> str:
    return "".join(P if symbol == "P" else Q for symbol in code)


def construction_and_marker() -> None:
    differing = tuple(i for i, (a, b) in enumerate(zip(P, Q)) if a != b)
    check(
        "P/Q macro geometry",
        len(P) == len(Q) == 25 and differing == (12, 13),
        f"|P|={len(P)} |Q|={len(Q)} differing_zero_based={differing}",
    )

    # In every short S3/S4 segment word, 010 starts one place before an
    # internal segment boundary, and nowhere else.
    marker_cases = 0
    for types in product((3, 4), repeat=6):
        segments = [block(m) for m in types]
        word = "".join(segments)
        boundaries = []
        cursor = 0
        for segment in segments[:-1]:
            cursor += len(segment)
            boundaries.append(cursor - 1)
        occurrences = [
            i for i in range(len(word) - 2) if word[i : i + 3] == "010"
        ]
        if occurrences != boundaries:
            check(
                "010 marker lemma finite local exhaust",
                False,
                f"types={types} occurrences={occurrences} boundaries={boundaries}",
            )
            return
        marker_cases += 1
    check(
        "010 marker lemma finite local exhaust",
        True,
        f"segment_type_words={marker_cases}",
    )

    # Parse one macroletter directly into d-depths: each 1-run followed by a
    # zero contributes one depth.
    depths: list[int] = []
    i = 0
    while i < len(P):
        run = 0
        while i < len(P) and P[i] == "1":
            run += 1
            i += 1
        if i < len(P) and P[i] == "0":
            depths.append(run)
            i += 1
    density_numerator = sum(depth == 1 for depth in depths)
    check(
        "macro family density",
        len(depths) == 9
        and set(depths) == {1, 2}
        and density_numerator == 2
        and P.count("1") == Q.count("1") == 16,
        f"d-profile={depths} 1-density={density_numerator}/{len(depths)}",
    )
    check(
        "NT rate certificate",
        2**84 < 3**53 and 16 * 31 - 9 * 53 == 19,
        f"2^84={2**84} 3^53={3**53} gain=19/53",
    )


def gap_sum_refutation(inject: str) -> None:
    tail = arithmetic_tail(25)
    q_positions = [i for i, symbol in enumerate(tail) if symbol == "Q"]
    gaps = [b - a for a, b in zip(q_positions, q_positions[1:])]
    if inject == "gap":
        gaps[13] += 1

    left_sum = sum(gaps[0:3])
    later_sum = gaps[13]
    distinct_intervals = (q_positions[0], q_positions[3]) != (
        q_positions[13],
        q_positions[14],
    )
    check(
        "page's gap-sum nonrepetition sentence is false",
        gaps[:14] == list(range(5, 19))
        and left_sum == later_sum == 18
        and distinct_intervals,
        "gaps[0:3]=(5,6,7), gap[13]=18; "
        f"intervals=({q_positions[0]},{q_positions[3]}) and "
        f"({q_positions[13]},{q_positions[14]})",
    )


def selected_affordability_certificate(inject: str) -> None:
    code = START + arithmetic_tail(100)
    word = expand(code)
    t, period, copies = 60_514, 1_775, 2
    if inject == "affordability":
        t += 1
    is_square = (
        word[t : t + period] == word[t + period : t + 2 * period]
    )
    odd_prefix = word[:t].count("1")
    demand = period * (copies - 1)
    cert_906 = (1 << (demand + t)) <= (1 << 906) * 3**odd_prefix
    cert_904 = (1 << (demand + t)) <= (1 << 904) * 3**odd_prefix
    minimum_s = 0
    while (1 << (demand + t)) > (1 << minimum_s) * 3**odd_prefix:
        minimum_s += 1
    check(
        "independent direct-string worst-stretch reproduction",
        is_square
        and odd_prefix == 38_729
        and cert_906
        and not cert_904
        and minimum_s == 905,
        f"(t,L,j,O_t)=({t},{period},{copies},{odd_prefix}) "
        f"minimum_integer_S={minimum_s}",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=7)
    parser.add_argument("--max-copies", type=int, default=5)
    parser.add_argument(
        "--inject",
        choices=("none", "law", "gap", "affordability"),
        default="none",
    )
    args = parser.parse_args()

    exhaustive_law(args.max_length, args.max_copies, args.inject)
    shifted_residue_biconditionals(args.max_copies)
    construction_and_marker()
    gap_sum_refutation(args.inject)
    selected_affordability_certificate(args.inject)

    print(
        "FAIL INPUTS "
        "law=(advertised parity cylinder with divisibility failure); "
        "sharp=(x,j with shifted residue/parity disagreement); "
        "marker=(segment types with 010 off-boundary); "
        "density=(P or Q with d-profile not 2/9); "
        "gap_sum=(actual tail lacking 5+6+7=18); "
        "affordability=(60514,1775,2,38729) not square/certified"
    )
    if FAILURES:
        print(
            "REPETITION_RIGIDITY_AUDIT FAIL "
            f"count={len(FAILURES)} failures={FAILURES}"
        )
        return 1
    print(
        "REPETITION_RIGIDITY_AUDIT PASS "
        "reproduced=law+sharp_shifts+marker+density+selected_S0 "
        "refuted=gap_sum_nonrepetition"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
