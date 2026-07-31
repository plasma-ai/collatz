#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on the pinned MINGAP package.

The author's U_2 checker uses forward signature refinement and all-pairs
greatest-fixed-point deletion.  This leg instead reads the frozen table directly
from ``git archive`` and minimizes the labelled transition system by queued
reverse-preimage splitters.  The remaining checks rederive the repaired
modulus-axis algebra, the six-phase DEC invariant, the five-observation floor,
the valuation threshold, and Corollary G with integers and ``Fraction`` only.
One final type probe deliberately evaluates the author's ``/`` expression to
exhibit that it returns ``float``; it is not used in a mathematical check.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import io
import itertools
import json
import re
import subprocess
import tarfile
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path


PIN = "225143173acd75c6a26938345b88c5fa1f6f7bd4"
TABLE_PATH = (
    "math/models_computation/L19_immortal_tag_configurations/"
    "leads/minimal_gap_object/evidence/data/u2_machine.json"
)
TABLE_SHA256 = "349bf830b9d27b89800f1f9b680c0078c6d2a5ccdddca7b1b0cd301f015dada2"
EVIDENCE_ROOT = (
    "math/models_computation/L19_immortal_tag_configurations/"
    "leads/minimal_gap_object/evidence"
)
EVIDENCE_INDEX_PATH = f"{EVIDENCE_ROOT}/_index.md"
MICROCODE_CHECK_PATH = f"{EVIDENCE_ROOT}/checks/bounded_microcode_repair_check.py"
FIVE_CLASS_FLOOR_PATH = f"{EVIDENCE_ROOT}/checks/five_class_floor_check.py"
FIVE_CLASS_DECIDABLE_PATH = (
    f"{EVIDENCE_ROOT}/checks/five_class_decidable_check.py"
)


def poly_add(*terms: dict[tuple[int, int, int], int]) -> dict[tuple[int, int, int], int]:
    result: dict[tuple[int, int, int], int] = defaultdict(int)
    for term in terms:
        for monomial, coefficient in term.items():
            result[monomial] += coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def poly_scale(
    scalar: int, term: dict[tuple[int, int, int], int]
) -> dict[tuple[int, int, int], int]:
    return {monomial: scalar * coefficient for monomial, coefficient in term.items()}


def poly_multiply(
    left: dict[tuple[int, int, int], int],
    right: dict[tuple[int, int, int], int],
) -> dict[tuple[int, int, int], int]:
    terms: dict[tuple[int, int, int], int] = defaultdict(int)
    for lm, lc in left.items():
        for rm, rc in right.items():
            terms[tuple(x + y for x, y in zip(lm, rm))] += lc * rc
    return {monomial: coefficient for monomial, coefficient in terms.items() if coefficient}


def frozen_member_bytes(member_path: str) -> bytes:
    # git archive resolves its pathspec relative to the process CWD;
    # pin it to the repository root so the harness runs from anywhere.
    root = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=Path(__file__).resolve().parent,
        text=True,
    ).stdout.strip()
    proc = subprocess.run(
        ["git", "archive", PIN, member_path],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=root,
    )
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        member = archive.getmember(member_path)
        stream = archive.extractfile(member)
        if stream is None:
            raise RuntimeError(f"{member_path} is not a regular archive member")
        return stream.read()


def frozen_table_bytes(path: Path | None) -> bytes:
    return path.read_bytes() if path is not None else frozen_member_bytes(TABLE_PATH)


def machine(rows: list[dict[str, int | str]]) -> dict[int, tuple]:
    result: dict[int, tuple] = {}
    for row in rows:
        state = int(row["state"])
        op = row["op"]
        if op == "H":
            result[state] = ("H",)
        elif op == "I":
            result[state] = ("I", int(row["counter"]), int(row["target"]))
        elif op == "D":
            result[state] = (
                "D",
                int(row["counter"]),
                int(row["nonzero"]),
                int(row["zero"]),
            )
        else:
            raise ValueError(f"unknown operation {op!r}")
    return result


def parse_ivanov_u2(text: str) -> list[dict[str, int | str]]:
    """Parse only the U2 appendix block of Ivanov's pdftotext output."""
    start_marker = (
        "The following is the program of the weakly universal 2-register machine U2 sim-"
    )
    end_marker = (
        "The following is the program of the strongly universal 3-register machine U3"
    )
    start = text.index(start_marker)
    end = text.index(end_marker, start)
    block = text[start:end]
    pattern = re.compile(
        r"\(q(\d+)\s*,\s*([AS])\((\d+)\)\s*,\s*q(\d+)"
        r"(?:\s*,\s*q(\d+))?\s*\)|\(q(\d+)\s*,\s*Stop\)"
    )
    parsed: list[dict[str, int | str]] = []
    for match in pattern.finditer(block):
        if match.group(6):
            parsed.append({"state": int(match.group(6)), "op": "H"})
            continue
        state, operation, counter, first, second = match.groups()[:5]
        row: dict[str, int | str] = {
            "state": int(state),
            "counter": int(counter),
            "op": "D" if operation == "S" else "I",
        }
        if operation == "S":
            if second is None:
                raise ValueError(f"decrement q{state} has no zero target")
            row.update(nonzero=int(first), zero=int(second))
        else:
            row["target"] = int(first)
        parsed.append(row)
    return parsed


def observation(row: tuple) -> tuple:
    return (row[0],) if row[0] == "H" else row[:2]


def successors(row: tuple) -> tuple[int, ...]:
    return () if row[0] == "H" else tuple(row[2:])


def reverse_splitter_minimization(mach: dict[int, tuple]) -> tuple[list[list[int]], int]:
    """Coarsest stable partition via reverse-preimage splitter propagation."""
    by_observation: dict[tuple, set[int]] = defaultdict(set)
    for state, row in mach.items():
        by_observation[observation(row)].add(state)
    partition = [block for block in by_observation.values()]

    reverse: list[dict[int, set[int]]] = [defaultdict(set), defaultdict(set)]
    for source, row in mach.items():
        for position, target in enumerate(successors(row)):
            reverse[position][target].add(source)

    queue: deque[frozenset[int]] = deque(frozenset(block) for block in partition)
    split_count = 0
    while queue:
        splitter = queue.popleft()
        for position in (0, 1):
            preimage: set[int] = set()
            for target in splitter:
                preimage.update(reverse[position].get(target, ()))
            if not preimage:
                continue
            updated: list[set[int]] = []
            for block in partition:
                inside = block & preimage
                outside = block - preimage
                if inside and outside:
                    split_count += 1
                    updated.extend((inside, outside))
                    queue.append(frozenset(inside))
                    queue.append(frozenset(outside))
                else:
                    updated.append(block)
            partition = updated

    blocks = sorted((sorted(block) for block in partition), key=lambda b: b[0])
    block_of = {state: index for index, block in enumerate(blocks) for state in block}
    for block in blocks:
        signatures = {
            (
                observation(mach[state]),
                tuple(block_of[target] for target in successors(mach[state])),
            )
            for state in block
        }
        if len(signatures) != 1:
            raise AssertionError(f"unstable output block {block}")
    return blocks, split_count


def semantic_product(kind: str, x: int, y: int) -> int:
    z = 2**x * 3**y
    if kind == "H":
        return z
    if kind == "I0":
        return 2 * z
    if kind == "I1":
        return 3 * z
    if kind == "D0":
        return z // 2 if x else z
    if kind == "D1":
        return z // 3 if y else z
    raise ValueError(kind)


def independently_derived_slopes() -> dict[str, dict[int, Fraction]]:
    """Derive slopes from pairs of exponent products, not a stored table."""
    points: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for x in range(1, 10):
        for y in range(1, 10):
            points[(2**x * 3**y) % 6].append((x, y))
    for x in range(1, 14):
        points[(2**x) % 6].append((x, 0))
    for y in range(1, 14):
        points[(3**y) % 6].append((0, y))

    result: dict[str, dict[int, Fraction]] = {}
    for kind in ("H", "I0", "I1", "D0", "D1"):
        result[kind] = {}
        for residue in (0, 2, 3, 4):
            candidates = points[residue]
            first = candidates[0]
            z1 = 2 ** first[0] * 3 ** first[1]
            second = next(
                pair
                for pair in candidates[1:]
                if 2 ** pair[0] * 3 ** pair[1] != z1
            )
            z2 = 2 ** second[0] * 3 ** second[1]
            result[kind][residue] = Fraction(
                semantic_product(kind, *second) - semantic_product(kind, *first),
                z2 - z1,
            )
    return result


def phase_compatibility(
    slopes: dict[str, dict[int, Fraction]],
) -> dict[int, tuple[tuple[str, str], ...]]:
    rich = (0, 2, 3, 4)
    answer: dict[int, tuple[tuple[str, str], ...]] = {}
    for phase in range(6):
        surviving: list[tuple[str, str]] = []
        overlap = [p for p in rich if (p - phase) % 6 in rich]
        for left in slopes:
            for right in slopes:
                if all(
                    slopes[left][p] == slopes[right][(p - phase) % 6]
                    for p in overlap
                ):
                    surviving.append((left, right))
        answer[phase] = tuple(surviving)
    return answer


def valuation(number: int, prime: int) -> int:
    value = 0
    while number % prime == 0:
        number //= prime
        value += 1
    return value


def prime_factors(number: int) -> tuple[int, ...]:
    factors: list[int] = []
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            factors.append(divisor)
            while number % divisor == 0:
                number //= divisor
        divisor += 1
    if number > 1:
        factors.append(number)
    return tuple(factors)


def divisibility_height(u: int, base: int) -> int:
    heights = []
    for prime in prime_factors(u):
        exponent = valuation(base, prime)
        if exponent == 0:
            raise ValueError("u has a prime outside the base support")
        heights.append((valuation(u, prime) + exponent - 1) // exponent)
    return max(heights, default=0)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent / "output")
    parser.add_argument("--u2-table", type=Path)
    parser.add_argument(
        "--ivanov-text",
        type=Path,
        help="optional pdftotext -layout output of Ivanov's thesis",
    )
    parser.add_argument("--expect-b-u2", type=int, default=270)
    parser.add_argument("--expect-height", type=int, default=100)
    args = parser.parse_args()

    failures: list[str] = []

    def check(label: str, condition: bool, detail: str) -> None:
        print(("PASS " if condition else "FAIL ") + label + " :: " + detail)
        if not condition:
            failures.append(label)

    # Fence 2: coefficient-level identity, not the author's bounded grid.
    one = {(0, 0, 0): 1}
    a = {(1, 0, 0): 1}
    n = {(0, 1, 0): 1}
    b = {(0, 0, 1): 1}
    left_polynomial = poly_add(poly_multiply(a, n), poly_scale(-1, n), b)
    right_polynomial = poly_add(
        poly_multiply(poly_add(a, poly_scale(-1, one)), poly_add(n, poly_scale(-1, one))),
        a,
        b,
        poly_scale(-1, one),
    )
    actual = 2 * 2 - 2
    omitted_term_rhs = (2 - 1) * (2 - 1)
    check(
        "C1 repaired modulus-1 polynomial identity",
        left_polynomial == right_polynomial and (actual, omitted_term_rhs) == (2, 1),
        f"expanded={left_polynomial}; g(n)=2n,n=2 gives 2 versus old 1",
    )
    even_slope = Fraction(5 - 2, 10 - 4)
    odd_interpolation = Fraction(2) + even_slope * (7 - 4)
    check(
        "C2 modulus-3 noncontainment and guarded least index",
        even_slope == Fraction(1, 2)
        and odd_interpolation == Fraction(7, 2)
        and odd_interpolation != 22,
        f"m=2 contains its own class; at m=3 the exact-map values are 2,22,5 "
        f"and the even interpolation is {odd_interpolation}",
    )

    # Fence 3: derive slopes from exponent points, then the DEC divisibility.
    slopes = independently_derived_slopes()
    expected_slopes = {
        "H": (1, 1, 1, 1),
        "I0": (2, 2, 2, 2),
        "I1": (3, 3, 3, 3),
        "D0": (Fraction(1, 2), Fraction(1, 2), 1, Fraction(1, 2)),
        "D1": (Fraction(1, 3), 1, Fraction(1, 3), 1),
    }
    observed_slopes = {
        kind: tuple(table[r] for r in (0, 2, 3, 4))
        for kind, table in slopes.items()
    }
    phases = phase_compatibility(slopes)
    expected_phase_kinds = {
        0: ("H", "I0", "I1", "D0", "D1"),
        1: ("H", "I0", "I1"),
        2: ("H", "I0", "I1", "D0"),
        3: ("H", "I0", "I1", "D1"),
        4: ("H", "I0", "I1", "D0"),
        5: ("H", "I0", "I1"),
    }
    expected_phases = {
        phase: tuple((kind, kind) for kind in kinds)
        for phase, kinds in expected_phase_kinds.items()
    }
    check(
        "C3 exponent-generated six-phase slope table",
        observed_slopes == expected_slopes and phases == expected_phases,
        f"phases={phases}",
    )
    check(
        "C4 mod-Q DEC target invariant",
        all(height % 2 == 0 for height in (6, 2, 4))
        and all(height % 3 == 0 for height in (6, 3))
        and {
            phase
            for phase, pairs in phases.items()
            if ("D0", "D0") in pairs
        }
        == {0, 2, 4}
        and {
            phase
            for phase, pairs in phases.items()
            if ("D1", "D1") in pairs
        }
        == {0, 3},
        "D0 phases divide h by 2; D1 phases divide h by 3, preserving a Q factor",
    )

    # U_2: pinned input bytes plus a third minimization primitive.
    raw = frozen_table_bytes(args.u2_table)
    digest = hashlib.sha256(raw).hexdigest()
    rows = json.loads(raw)
    mach = machine(rows)
    blocks, splits = reverse_splitter_minimization(mach)
    nonsingletons = [block for block in blocks if len(block) > 1]
    check(
        "C5 frozen U_2 input integrity",
        digest == TABLE_SHA256
        and sorted(mach) == list(range(1, 279))
        and all(target in mach for row in mach.values() for target in successors(row)),
        f"sha256={digest}, states={len(mach)}",
    )
    check(
        "C6 reverse-splitter U_2 minimization",
        len(blocks) == args.expect_b_u2
        and nonsingletons
        == [
            [45, 150, 270],
            [46, 151, 271],
            [200, 230, 256],
            [201, 231, 257],
        ],
        f"observed_b={len(blocks)}, expected_b={args.expect_b_u2}, "
        f"splits={splits}, nonsingletons={nonsingletons}",
    )
    check(
        "C7 qualified U_2 route arithmetic",
        6 * len(blocks) == 1620 and 1620 > 396 and 6 * 65 < 396 == 6 * 66,
        f"6*b(U_2)={6 * len(blocks)}; 6*65=390; 6*66=396",
    )
    if args.ivanov_text is not None:
        primary_rows = parse_ivanov_u2(args.ivanov_text.read_text())
        stripped_rows = [
            {key: value for key, value in row.items() if key != "block"}
            for row in rows
        ]
        check(
            "C7P Ivanov primary-table transcription",
            primary_rows == stripped_rows
            and sum(row["op"] == "D" for row in primary_rows) == 112
            and sum(row["op"] == "I" for row in primary_rows) == 165
            and sum(row["op"] == "H" for row in primary_rows) == 1,
            f"parsed={len(primary_rows)}, exact_table_match="
            f"{primary_rows == stripped_rows}",
        )

    # The five-class floor's finite structural leg, by direct target inventory.
    shapes = list(itertools.product(range(5), repeat=6))
    halt_free = sum(4 not in shape for shape in shapes)
    check(
        "C8 five-observation quotient inventory",
        len(shapes) == 5**6 == 15_625 and halt_free == 4**6 == 4_096,
        f"shapes={len(shapes)}, HALT-free={halt_free}, HALT-containing={len(shapes)-halt_free}",
    )

    # T-prime and Corollary G, entirely with integers/Fraction.
    old_height = 0
    while 6**old_height < 2**100:
        old_height += 1
    repaired_height = divisibility_height(2**100, 6)
    check(
        "C9 valuation-height countermodel",
        old_height == 39
        and valuation(6**old_height, 2) == 39
        and repaired_height == args.expect_height
        and (6**old_height) % (2**100) != 0
        and (6**repaired_height) % (2**100) == 0,
        f"old={old_height}, v2(6^old)={valuation(6**old_height, 2)}, "
        f"repaired={repaired_height}, expected={args.expect_height}",
    )

    sublevels_ok = True
    for cutoff in range(1, 101):
        ordinary = set(range(cutoff))
        sparse = {4**index for index in range(1, cutoff + 1)}
        observed = len(ordinary | sparse)
        bound = cutoff * (cutoff + 1) // 2 + cutoff
        sublevels_ok &= observed <= bound
    sparse_ratios = [Fraction(index, 2**index) for index in range(1, 81)]
    check(
        "C10 exact sparse countermodel to a pointwise sqrt bound",
        sublevels_ok
        and all(
            sparse_ratios[index + 1] < sparse_ratios[index]
            for index in range(1, len(sparse_ratios) - 1)
        )
        and sparse_ratios[-1] < Fraction(1, 10**20),
        f"80th ratio={sparse_ratios[-1]}; all 100 sublevels obey the e=1 count",
    )

    # The package's reproducibility prose is itself a claim surface.  Read the
    # exact frozen bytes and exhibit its two stale statements independently of
    # running the author scripts.
    evidence_index = frozen_member_bytes(EVIDENCE_INDEX_PATH).decode()
    microcode_source = frozen_member_bytes(MICROCODE_CHECK_PATH).decode()
    microcode_tree = ast.parse(microcode_source, filename=MICROCODE_CHECK_PATH)
    true_division_lines = sorted(
        node.lineno
        for node in ast.walk(microcode_tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    )
    check(
        "C11 false all-exact-arithmetic reproducibility note",
        "exact integers and `Fraction` throughout" in evidence_index
        and 119 in true_division_lines
        and isinstance(20 / (2**20), float),
        f"note claims Fraction throughout; AST true-division lines="
        f"{true_division_lines}; type(20/2**20)={type(20 / (2**20)).__name__}",
    )

    five_class_floor_source = frozen_member_bytes(FIVE_CLASS_FLOOR_PATH).decode()
    five_class_decidable_source = frozen_member_bytes(
        FIVE_CLASS_DECIDABLE_PATH
    ).decode()
    check(
        "C12 stale five-class helper endpoint",
        "B_MIN, KASCAK = 5, 396" in five_class_floor_source
        and "hence b(P) >= 6" in five_class_decidable_source
        and "=> b(P) >= 6 => m = 6*b(P) >= 36" in five_class_decidable_source,
        "legacy helper still emits b(P) >= 5 although the current independent "
        "decidability checker and lead establish b(P) >= 6",
    )

    check_count = 12 + int(args.ivanov_text is not None)
    summary = (f"CHECKS={check_count} FAILURES={len(failures)}\n"
               + "RESULT " + ("PASS" if not failures else "FAIL") + "\n")
    print(summary, end="")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "result.txt"
    target.write_text(summary)
    if target.read_text() != summary:
        print("FAIL output read-back")
        return 1
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
