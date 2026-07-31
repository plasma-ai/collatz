#!/usr/bin/env python3
"""Independent exact reconstruction of the adjacent-cluster finite claims.

This route does not import either frozen checker.  Convergents are obtained by
matrix products, and standard words are generated as phased upper mechanical
words.  The recursive standard-word law is checked only after generation.
Carry differences are evaluated as direct sums of changed monomials.
"""

from __future__ import annotations

import argparse
import itertools
import re
import sys
from dataclasses import dataclass
from pathlib import Path


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]


@dataclass(frozen=True)
class Level:
    p: int
    q: int
    p_prev: int
    q_prev: int


def matmul(
    left: tuple[tuple[int, int], tuple[int, int]],
    right: tuple[tuple[int, int], tuple[int, int]],
) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def levels() -> list[Level]:
    matrix = ((1, 0), (0, 1))
    result: list[Level] = []
    for digit in CF:
        matrix = matmul(matrix, ((digit, 1), (1, 0)))
        result.append(
            Level(
                p=matrix[0][0],
                q=matrix[1][0],
                p_prev=matrix[0][1],
                q_prev=matrix[1][1],
            )
        )
    return result


LEVELS = levels()


def ceil_div(numerator: int, denominator: int) -> int:
    return -((-numerator) // denominator)


def standard_word(j: int) -> list[int]:
    """Generate s_j from its rational upper-mechanical representation."""

    level = LEVELS[j]
    upper = [
        ceil_div((i + 1) * level.p, level.q)
        - ceil_div(i * level.p, level.q)
        for i in range(level.q)
    ]
    if level.q == 1:
        phase = 0
    elif j % 2:
        phase = 1
    else:
        phase = (level.q - level.q_prev + 1) % level.q
    word = upper[phase:] + upper[:phase]
    if len(word) != level.q or sum(word) != level.p:
        raise AssertionError(f"mechanical word has wrong endpoint at j={j}")
    return word


def certify_word_generation(through: int) -> None:
    words = [standard_word(j) for j in range(through + 1)]
    if words[0] != [1] or words[1] != [2]:
        raise AssertionError("mechanical base words do not match s_0,s_1")
    for j in range(2, through + 1):
        expected = words[j - 1] * CF[j] + words[j - 2]
        if words[j] != expected:
            raise AssertionError(f"mechanical word violates recursion at j={j}")
    print(f"mechanical_word_recurrence_checks={through - 1}/{through - 1}")


def heights(word: list[int]) -> list[int]:
    result = [0]
    for letter in word:
        result.append(result[-1] + letter)
    return result


def rho_sum(word: list[int]) -> int:
    path = heights(word)
    q = len(word)
    return sum(3 ** (q - 1 - i) * 2 ** path[i] for i in range(q))


def apply_seams(word: list[int], r: int, signs: tuple[int, ...]) -> list[int]:
    changed = list(word)
    for offset, sign in enumerate(signs):
        seam = r + offset
        changed[seam - 1] += sign
        changed[seam] -= sign
    return changed


def strip_2_3(value: int) -> tuple[int, int, int]:
    if value == 0:
        raise AssertionError("zero cannot be stripped")
    v2 = 0
    v3 = 0
    while value % 2 == 0:
        value //= 2
        v2 += 1
    while value % 3 == 0:
        value //= 3
        v3 += 1
    return value, v2, v3


def direct_table() -> dict[tuple[int, int, int, int, int], tuple[int, int]]:
    """Build the 32 cells by direct carry sums on a generic local word."""

    result: dict[tuple[int, int, int, int, int], tuple[int, int]] = {}
    r = 2
    q = 8
    for signs in itertools.product((1, -1), repeat=3):
        for e_r, e_r1 in itertools.product((1, 2), repeat=2):
            base = [4, 4, e_r, e_r1, 4, 4, 4, 4]
            changed = apply_seams(base, r, signs)
            delta = rho_sum(changed) - rho_sum(base)
            base_path = heights(base)
            common = 2 ** (base_path[r] - 1) * 3 ** (q - r - 3)
            if delta % common:
                raise AssertionError(("generic carry did not factor", signs, e_r, e_r1))
            coefficient = delta // common
            stripped, _, _ = strip_2_3(coefficient)
            result[(*signs, e_r, e_r1)] = (coefficient, stripped)
    return result


TABLE_ROW = re.compile(
    r"signs=([+-]1)([+-]1)([+-]1).*"
    r"\(e_r,e_r1\)=\(([12]),([12])\).*"
    r"c=\s*(-?\d+)\s*-> stripped\s*([+-]?\d+)"
)


def parse_frozen_table(frozen_root: Path) -> dict[
    tuple[int, int, int, int, int], tuple[int, int]
]:
    path = frozen_root / (
        "math/g0_cycles/L372_area1_shell/doors/"
        "area_r_usable_depth_collapse/leads/adjacent_cluster_transport/"
        "evidence/log_new_cluster.txt"
    )
    result: dict[tuple[int, int, int, int, int], tuple[int, int]] = {}
    for line in path.read_text().splitlines():
        match = TABLE_ROW.search(line)
        if not match:
            continue
        s0, s1, s2, e0, e1, coefficient, stripped = map(
            int, match.groups()
        )
        result[(s0, s1, s2, e0, e1)] = (coefficient, stripped)
    if len(result) != 32:
        raise AssertionError(f"parsed {len(result)} frozen table rows, expected 32")
    return result


def changed_carry_delta(
    path: list[int], q: int, r: int, signs: tuple[int, int, int]
) -> int:
    total = 0
    for offset, sign in enumerate(signs):
        exponent = path[r + offset]
        if sign == 1:
            power_change = 2 ** exponent
        else:
            power_change = -(2 ** (exponent - 1))
        total += power_change * 3 ** (q - 1 - r - offset)
    return total


def local_coefficient(
    path: list[int],
    r: int,
    signs: tuple[int, int, int],
    *,
    drop_last: bool,
) -> int:
    terms = range(2) if drop_last else range(3)
    return sum(
        (2 if signs[i] == 1 else -1)
        * 2 ** (path[r + i] - path[r])
        * 3 ** (2 - i)
        for i in terms
    )


def rho_modulus(word: list[int], modulus: int) -> int:
    path = heights(word)
    q = len(word)
    return sum(
        pow(3, q - 1 - i, modulus) * pow(2, path[i], modulus)
        for i in range(q)
    ) % modulus


def finite_sites(*, drop_last: bool) -> None:
    expected_counts = {3: 2, 4: 16, 5: 68, 6: 92, 7: 558, 8: 1224}
    expected_frames = {7: (444, 114), 8: (636, 588)}
    for j in range(3, 9):
        level = LEVELS[j]
        previous = LEVELS[j - 1]
        q_next = LEVELS[j + 1].q
        word = standard_word(j)
        path = heights(word)
        modulus = abs(2 ** level.p - 3 ** level.q)
        u_value = 2 ** previous.p - 3 ** previous.q
        base_mod = rho_modulus(word, modulus)
        A = level.p + previous.p - 2
        valid = 0
        frame_t = 0
        frame_h = 0
        identity_failures: list[tuple[object, ...]] = []
        scope_failures: list[tuple[object, ...]] = []
        for r in range(1, level.q - 2):
            for signs in itertools.product((1, -1), repeat=3):
                changed = apply_seams(word, r, signs)
                if min(changed) < 1:
                    continue
                valid += 1
                delta = changed_carry_delta(path, level.q, r, signs)
                coefficient = local_coefficient(
                    path, r, signs, drop_last=drop_last
                )
                common = 2 ** (path[r] - 1) * 3 ** (level.q - r - 3)
                if delta != coefficient * common:
                    identity_failures.append((j, r, signs, delta, coefficient))
                    continue
                stripped, v2, v3 = strip_2_3(coefficient)
                V = path[r] - 1 + v2
                B = level.q - r - 3 + v3
                direct_mod = (base_mod + delta) % modulus
                T = (
                    r >= previous.q + 4
                    and 3 ** (r - previous.q - 4) >= q_next
                )
                if T:
                    frame_t += 1
                    normalized = (
                        (-1) ** j * 2 ** (A - V)
                        + stripped * u_value * 3 ** B
                    )
                    bound = (
                        2 ** (A - V)
                        + abs(stripped) * abs(u_value) * 3 ** B
                    )
                else:
                    frame_h += 1
                    lam = min(A, V + level.p)
                    normalized = (
                        (-1) ** j
                        * 2 ** (A - lam)
                        * 3 ** (level.q - B)
                        + stripped
                        * u_value
                        * 2 ** (V + level.p - lam)
                    )
                    bound = (
                        2 ** (A - lam) * 3 ** (level.q - B)
                        + abs(stripped)
                        * abs(u_value)
                        * 2 ** (V + level.p - lam)
                    )
                budget = abs(stripped) * abs(u_value) < 3 ** previous.q
                closed = (
                    A - V >= 1
                    and normalized != 0
                    and bound < modulus
                    and direct_mod != 0
                )
                if j in (5, 7, 8) and not (budget and closed):
                    scope_failures.append(
                        (j, r, signs, budget, A - V, normalized, bound < modulus)
                    )
        print(
            f"j={j} q={level.q} interior_valid={valid} "
            f"T={frame_t} H={frame_h}"
        )
        if valid != expected_counts[j]:
            raise AssertionError(
                f"j={j}: independent count {valid} != {expected_counts[j]}"
            )
        if j in expected_frames and (frame_t, frame_h) != expected_frames[j]:
            raise AssertionError(
                f"j={j}: independent frames {(frame_t, frame_h)} "
                f"!= {expected_frames[j]}"
            )
        if identity_failures:
            raise AssertionError(f"first coalescence failure: {identity_failures[0]}")
        if scope_failures:
            raise AssertionError(f"first claimed-scope failure: {scope_failures[0]}")
    print("finite_identity_rows=1960/1960")
    print("claimed_scope_certificate_failures=0")


def envelope(*, coefficient_cap: int) -> None:
    failures: list[tuple[int, bool, bool, bool, bool]] = []
    for j in range(7, 14):
        level = LEVELS[j]
        previous = LEVELS[j - 1]
        q_next = LEVELS[j + 1].q
        modulus = abs(2 ** level.p - 3 ** level.q)
        previous_modulus = abs(2 ** previous.p - 3 ** previous.q)
        budget = coefficient_cap * previous_modulus < 3 ** previous.q
        t_envelope = 2 * 3 ** (level.q - 3) < modulus * q_next
        h_envelope = 2 * 3 ** (previous.q + 10) * q_next < modulus
        gap = level.q - previous.q
        cond_plus = (
            gap >= 12 and 3 ** (5 * (gap - 12)) >= q_next ** 16
        )
        print(
            f"j={j} budget={budget} T={t_envelope} "
            f"H={h_envelope} Cond+={cond_plus}"
        )
        if not (budget and t_envelope and h_envelope and cond_plus):
            failures.append((j, budget, t_envelope, h_envelope, cond_plus))
    if failures:
        raise AssertionError(f"first envelope failure: {failures[0]}")
    print(f"envelope_rows=7/7 coefficient_cap={coefficient_cap}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control",
        choices=("table_max_73", "drop_last_term", "coefficient_cap_500"),
    )
    args = parser.parse_args()
    frozen_root = Path(args.frozen_root).resolve()
    try:
        certify_word_generation(13)
        table = direct_table()
        frozen_table = parse_frozen_table(frozen_root)
        if table != frozen_table:
            differing = sorted(
                key for key in set(table) | set(frozen_table)
                if table.get(key) != frozen_table.get(key)
            )
            raise AssertionError(
                f"cell-by-cell table mismatch at {differing[0]}: "
                f"{table.get(differing[0])} vs {frozen_table.get(differing[0])}"
            )
        maximum = max(abs(row[0]) for row in table.values())
        stripped_maximum = max(abs(row[1]) for row in table.values())
        asserted_maximum = 73 if args.control == "table_max_73" else 74
        if maximum != asserted_maximum:
            raise AssertionError(
                f"table maximum is {maximum}, not asserted {asserted_maximum}"
            )
        if stripped_maximum != 47 or any(row[0] == 0 for row in table.values()):
            raise AssertionError(
                f"table boundary failed: stripped_max={stripped_maximum}"
            )
        print(
            f"table_cells=32/32 max_abs={maximum} "
            f"stripped_max_abs={stripped_maximum}"
        )
        finite_sites(drop_last=args.control == "drop_last_term")
        envelope(
            coefficient_cap=500
            if args.control == "coefficient_cap_500"
            else 47
        )
    except (AssertionError, OSError, ValueError) as exc:
        print(f"LOT5 CLUSTER EXACT FAILED: {exc}")
        return 1
    print("LOT5 CLUSTER EXACT PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
