#!/usr/bin/env python3
"""Independent finite checks of the literal dyadic witness.

Run with Python 3.11+:
    python -I independent_check.py
    python -I -O independent_check.py

Exact inputs are in inputs.json beside this file. This program uses only the
standard library, writes no files and performs no repository-package imports.
It checks finite data, never irrationality or infinite DIV*/H1 membership.
Every --control choice deliberately corrupts a checked datum and must exit 1,
also with -O. The default full calculation should finish in a few seconds.

Routes: inequality-generated blocks and breadth-first automaton evaluation;
forward run segmentation and a forward monotone stack; backward affine maps
over maximal runs; series terms obtained from observed block endpoints and
prefix counts rather than the author's closed exponent lists.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from itertools import groupby
from pathlib import Path


CONTROLS = (
    "word", "pd", "counts", "height", "completion", "zero_error",
    "block_sum", "series", "equation1", "equation2", "equation3", "equation4",
)


class CheckFailure(Exception):
    """A checked mathematical obligation failed."""


def require(condition: bool, label: str) -> None:
    if not condition:
        raise CheckFailure(label)


def valuation(value: int) -> int:
    require(value != 0, "zero error has no finite valuation")
    value = abs(value)
    exponent = 0
    while value % 2 == 0:
        exponent += 1
        value //= 2
    return exponent


def build_word(limit: int) -> list[int]:
    """Enumerate each block by a rational inequality, with no ceil/floor."""
    require(limit > 1 and limit & (limit - 1) == 0, "dyadic word limit")
    word = [0]
    size = 1
    while size < limit:
        word.extend(int(3 * offset < 2 * size) for offset in range(size))
        size *= 2
    return word


def machine_tree(limit: int, machine: dict) -> list[int]:
    """Compute child states from parent states, never read bin(n) strings."""
    transitions = machine["transitions"]
    outputs = machine["outputs"]
    states = [transitions[0][0]] * limit
    states[1] = transitions[0][1]
    for n in range(2, limit):
        states[n] = transitions[states[n // 2]][n % 2]
    return [outputs[state] for state in states]


def runs(word: list[int]) -> list[tuple[int, int, int]]:
    """Maximal segments (inclusive start, exclusive end, bit)."""
    result = []
    start = 0
    for bit, group in groupby(word):
        end = start + sum(1 for _ in group)
        result.append((start, end, bit))
        start = end
    return result


def prefix_runs(
    segments: list[tuple[int, int, int]], length: int
) -> list[tuple[int, int, int]]:
    return [(start, min(end, length), bit)
            for start, end, bit in segments if start < length]


def backward_fraction(
    segments: list[tuple[int, int, int]], length: int, terminal: int
) -> Fraction:
    """Invert shortcut steps from the specified rational terminal value."""
    value = Fraction(terminal)
    for start, end, bit in reversed(prefix_runs(segments, length)):
        count = end - start
        if bit:
            value = Fraction(2 ** count, 3 ** count) * (value + 1) - 1
        else:
            value *= 2 ** count
    return value


def backward_residue(
    segments: list[tuple[int, int, int]], precision: int
) -> int:
    """Invert maximal runs from terminal zero, modulo 2**precision."""
    modulus = 2 ** precision
    value = 0
    for start, end, bit in reversed(prefix_runs(segments, precision)):
        count = end - start
        if bit:
            value = (2 ** count * (value + 1) *
                     pow(3, -count, modulus) - 1) % modulus
        else:
            value = (2 ** count * value) % modulus
    return value


def prefix_counts(word: list[int]) -> list[int]:
    counts = [0]
    for bit in word:
        counts.append(counts[-1] + bit)
    return counts


def check_word_and_pd(data: dict, control: str | None) -> tuple[list, list, list, dict]:
    limit = data["word_limit"]
    word = build_word(limit)
    if control == "word":
        word[3] = 0
    machine = machine_tree(limit, data["machine"])
    disagreement = next((n for n in range(limit) if word[n] != machine[n]), None)
    require(disagreement is None, f"word/machine disagreement at {disagreement}")
    floor_depth_at_two = divmod(4, 3)[0]
    require(word[3] == 1 and not (3 < 2 + floor_depth_at_two),
            "floor mutation at index 3 was not detected")

    segments = runs(word)
    depths = [0] * limit
    for start, end, bit in segments:
        if bit:
            for n in range(start, end):
                depths[n] = end - n
    require(word[-1] == 0, "finite run segmentation needs a complete last run")
    scores = [3 * depth - 2 * n for n, depth in enumerate(depths)]
    if control == "pd":
        scores[8] = 1
    candidates: list[tuple[int, int]] = []
    for n, score in enumerate(scores):
        while candidates and candidates[-1][1] < score:
            candidates.pop()
        candidates.append((n, score))
    inspected = data["pd_inspected"]
    pd = [n for n, _ in candidates if n < inspected]
    expected = [1, 2, 3]
    anchor = 8
    while anchor < inspected:
        expected.append(anchor)
        anchor *= 4
    require(pd == expected, f"forward pd records: {pd}, expected {expected}")
    require(scores[data["later_anchor"]] == 2, "complete later odd anchor")
    require(scores[:8] == [0, 16, 11, 6, 1, -4, -9, -14],
            "initial score table")
    require(all(scores[n + 1] == scores[n] - 5
                for n in range(limit - 1) if word[n] and word[n + 1]),
            "in-run score slope")
    require(all(scores[2 ** m] == (1 if m % 2 == 0 else 2)
                for m in range(2, limit.bit_length() - 1)),
            "finite dyadic start scores")

    counts = prefix_counts(word)
    endpoints = []
    for m in range(limit.bit_length()):
        boundary = 2 ** m
        j = m // 2
        predicted = ((2 * boundary - 2) // 3 + j if m % 2 == 0
                     else (2 * boundary - 1) // 3 + j)
        observed = counts[boundary]
        if control == "counts" and boundary == 64:
            observed += 1
        require(observed == predicted, f"boundary count at {boundary}")
        endpoints.append((boundary, observed))
    require(all(3 ** (right_o - left_o) > 2 ** (right_n - left_n)
                for (left_n, left_o), (right_n, right_o)
                in zip(endpoints, endpoints[1:])),
            "exact dyadic endpoint growth")
    return word, segments, counts, {
        "word_range": limit, "pd_range": inspected, "pd": pd,
        "initial_scores": scores[:8], "boundary_count": len(endpoints),
    }


def check_approximants(data: dict, control: str | None, word: list,
                       segments: list, counts: list) -> list[dict]:
    precision = data["approximant_precision"]
    modulus = 2 ** precision
    seed = backward_residue(segments, precision)
    records = []
    for j in data["approximant_indices"]:
        start = 4 ** j
        ones = counts[start]
        predicted = (2 * start - 2) // 3 + j
        require(ones == predicted, f"J={j}: observed prefix count")
        depth = (2 * start + 1) // 3
        end = start + depth
        require(end < 2 * start and end < precision, f"J={j}: precision coverage")
        require(all(word[start:end]) and not any(word[end:2 * start]),
                f"J={j}: one-run and zero-run")
        denominator = 3 ** ones
        completion = backward_fraction(segments, start, -1)
        numerator_fraction = completion * denominator
        require(numerator_fraction.denominator == 1, f"J={j}: integral numerator")
        numerator = int(numerator_fraction)
        if control == "height" and j == 1:
            numerator = -9 * denominator
        require(abs(numerator) < 8 * denominator, f"J={j}: numerator height")

        if control == "completion" and j == data["numerator_mutation"]["index"]:
            numerator += 2 ** data["numerator_mutation"]["power_of_two"]
        residue = (seed - numerator * pow(denominator, -1, modulus)) % modulus
        if control == "zero_error" and j == 1:
            residue = 0
        error_valuation = valuation(residue)
        require(error_valuation == end,
                f"J={j}: error valuation {error_valuation}, expected {end}")
        require(end - 2 * ones == (start + 5) // 3 - 2 * j, f"J={j}: exponent gap")

        finite_sum = -backward_fraction(segments, start, 0)
        carry = finite_sum * denominator
        require(carry.denominator == 1, f"J={j}: integral prefix carry")
        require(completion == -finite_sum - Fraction(2 ** start, denominator),
                f"J={j}: completion from distinct terminal values")
        require(numerator == -int(carry) - 2 ** start,
                f"J={j}: unreduced numerator formula")

        # Partition by dyadic blocks, unlike the maximal-run inverse above.
        block_sum = Fraction(0)
        block_start = 1
        while block_start < start:
            block_end = block_start
            while block_end < 2 * block_start and word[block_end]:
                block_end += 1
            block_sum += Fraction(2 ** block_start, 3 ** counts[block_start])
            block_sum -= Fraction(2 ** block_end, 3 ** counts[block_end])
            block_start *= 2
        if control == "block_sum" and j == 1:
            block_sum += 1
        require(block_sum == finite_sum, f"J={j}: finite run-sum identity")

        mutation_valuation = None
        if j == data["numerator_mutation"]["index"]:
            delta = 2 ** data["numerator_mutation"]["power_of_two"]
            changed = (seed - (numerator + delta) *
                       pow(denominator, -1, modulus)) % modulus
            mutation_valuation = valuation(changed)
            require(mutation_valuation == 17 and end == 107,
                    "specified numerator mutation 107 to 17")
        records.append({
            "J": j, "r": start, "D": ones, "d": depth, "e": end,
            "valuation": error_valuation, "gap": end - 2 * ones,
            "height_less_than_8q": True, "mutation_valuation": mutation_valuation,
        })
    return records


def check_series(data: dict, control: str | None, word: list,
                 segments: list, counts: list) -> dict:
    precision = data["series_precision"]
    modulus = 2 ** precision
    # (power of two, total power of three, unspecialized j or j+1)
    families: list[list[tuple[int, int, int]]] = [[], [], [], []]
    block_start = 1
    m = 0
    while block_start < precision:
        block_end = block_start
        while block_end < 2 * block_start and word[block_end]:
            block_end += 1
        j = m // 2
        if m % 2 == 0:
            families[0].append((block_start, counts[block_start], j))
            families[2].append((block_end, counts[block_end], j))
        else:
            families[1].append((block_start, counts[block_start], j))
            families[3].append((block_end, counts[block_end], j + 1))
        block_start *= 2
        m += 1

    # Bind observed endpoints/counts to the four series that were actually
    # claimed, before testing their sums and functional equations.
    for index, family in enumerate(families):
        for j, (a, total, c) in enumerate(family):
            power = 4 ** j
            expected = (
                (power, (2 * power - 2) // 3 + j, j),
                (2 * power, (4 * power - 1) // 3 + j, j),
                ((5 * power + 1) // 3, (4 * power - 1) // 3 + j, j),
                ((10 * power + 2) // 3, (8 * power - 2) // 3 + j + 1, j + 1),
            )[index]
            require((a, total, c) == expected,
                    f"family {index + 1}, j={j}: observed endpoint exponents")

    values, shifts = [], []
    residues = []
    for family in families:
        terms = [(2 ** a * pow(3, -total, modulus)) % modulus
                 for a, total, _ in family if a < precision]
        residues.append(terms)
        values.append(sum(terms) % modulus)
        shifts.append(sum(
            pow(term, 4, modulus) * pow(3, 3 * c, modulus)
            for term, (_, _, c) in zip(terms, family)
        ) % modulus)
    if control == "series":
        values[2] = (values[2] - residues[2][0]) % modulus
    direct = backward_residue(segments, precision)
    discrepancy = (direct - values[2] - values[3] + values[0] + values[1]) % modulus
    require(discrepancy == 0,
            f"four-series decomposition: nonzero discrepancy {discrepancy != 0}")

    inv3 = pow(3, -1, modulus)
    equations = [
        (values[0], 2 + inv3 ** 3 * shifts[0]),
        (values[1], 4 * inv3 + inv3 ** 2 * shifts[1]),
        (2 * values[2], 8 * inv3 + inv3 ** 2 * shifts[2]),
        (4 * values[3], 64 * inv3 ** 3 + inv3 ** 3 * shifts[3]),
    ]
    for number, (left, right) in enumerate(equations, 1):
        if control == f"equation{number}":
            right += 1
        require((left - right) % modulus == 0,
                f"family {number}: cleared functional equation")
    return {
        "precision": precision, "nonzero_terms": [len(row) for row in residues],
        "decomposition": True, "cleared_equations": 4,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path,
                        default=Path(__file__).resolve().with_name("inputs.json"))
    parser.add_argument("--control", choices=CONTROLS)
    args = parser.parse_args()
    data = json.loads(args.inputs.read_text())
    try:
        word, segments, counts, word_result = check_word_and_pd(data, args.control)
        approximants = check_approximants(data, args.control, word, segments, counts)
        series = check_series(data, args.control, word, segments, counts)
    except CheckFailure as error:
        print(json.dumps({"result": "failed", "control": args.control,
                          "obligation": str(error)}, sort_keys=True))
        return 1
    print(json.dumps({
        "result": "passed", "control": args.control, "scope": "finite exact checks only",
        "word": word_result, "approximants": approximants, "series": series,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
