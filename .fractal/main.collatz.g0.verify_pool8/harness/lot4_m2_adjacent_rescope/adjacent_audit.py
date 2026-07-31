#!/usr/bin/env python3
"""Mechanical-word/direct-carry audit of the width-three re-scope."""

from __future__ import annotations

import argparse
from pathlib import Path


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]


def matmul(a: tuple[tuple[int, int], tuple[int, int]],
           b: tuple[tuple[int, int], tuple[int, int]]
           ) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (
            a[0][0] * b[0][0] + a[0][1] * b[1][0],
            a[0][0] * b[0][1] + a[0][1] * b[1][1],
        ),
        (
            a[1][0] * b[0][0] + a[1][1] * b[1][0],
            a[1][0] * b[0][1] + a[1][1] * b[1][1],
        ),
    )


def convergents() -> list[tuple[int, int]]:
    product = ((1, 0), (0, 1))
    answer = []
    for digit in CF:
        product = matmul(product, ((digit, 1), (1, 0)))
        answer.append((product[0][0], product[1][0]))
    return answer


def mechanical_word(p: int, q: int, j: int) -> list[int]:
    """Upper/lower rational mechanical word, phased to the frozen s_j."""
    if j & 1:
        raw = [
            ((n + 1) * p + q - 1) // q - (n * p + q - 1) // q
            for n in range(q)
        ]
    else:
        raw = [((n + 1) * p) // q - (n * p) // q for n in range(q)]
    return raw[1:] + raw[:1]


def rho(word: list[int]) -> int:
    total = 0
    height = 0
    q = len(word)
    for i, letter in enumerate(word):
        total += 3 ** (q - 1 - i) * 2**height
        height += letter
    return total


def valuation(n: int, prime: int) -> int:
    assert n
    n = abs(n)
    value = 0
    while n % prime == 0:
        n //= prime
        value += 1
    return value


def move_seams(word: list[int], r: int, signs: list[int]) -> list[int]:
    changed = list(word)
    for offset, sign in enumerate(signs):
        seam = r + offset
        changed[seam - 1] += sign
        changed[seam] -= sign
    return changed


def fixture(j: int, r: int, signs: list[int], conv: list[tuple[int, int]]) -> dict[str, int]:
    p, q = conv[j]
    pp, _ = conv[j - 1]
    word = mechanical_word(p, q, j)
    changed = move_seams(word, r, signs)
    assert min(changed) >= 1
    difference = rho(changed) - rho(word)
    V = valuation(difference, 2)
    B = valuation(difference, 3)
    cprime = difference // (2**V * 3**B)
    return {
        "cprime": cprime,
        "V": V,
        "B": B,
        "q_minus_B": q - B,
        "A_minus_V": p + pp - 2 - V,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", required=True, type=Path)
    parser.add_argument("--source", required=True, type=Path)
    args = parser.parse_args()
    page = args.page.read_text(encoding="utf-8")
    source = args.source.read_text(encoding="utf-8")
    failures: list[str] = []

    for needle in (
        "with **k = 2**",
        "at j = 8,\nr = 315",
        "A − V = 484",
        "3^{q−B} = 3^{56} > 3^{55} = 3^{r+3}",
        "budget 401 < 5·665/4",
    ):
        if needle not in page:
            failures.append(f"missing expected page surface: {needle!r}")
    for needle in (
        "any letter-valid defect cluster on CONSECUTIVE heights",
        "then applies **verbatim**",
        "Any defect cluster\nsupported on CONSECUTIVE heights",
    ):
        haystack = page if "**" in needle or "letter-valid" in needle else source
        if needle not in haystack:
            failures.append(f"missing residual arbitrary-width surface: {needle!r}")

    conv = convergents()
    if conv[7] != (485, 306) or conv[8] != (1054, 665) or conv[9][1] != 15601:
        failures.append(f"convergent reconstruction mismatch: {conv[7:10]}")

    # Direct full-carry differences on synthetic valid words reconstruct all
    # 32 width-three coefficient cells without the target coefficient formula.
    cells: list[tuple[int, int]] = []
    for mask in range(8):
        signs = [1 if (mask >> bit) & 1 else -1 for bit in range(3)]
        for er in (1, 2):
            for er1 in (1, 2):
                word = [10, er, er1, 10]
                changed = move_seams(word, 1, signs)
                difference = rho(changed) - rho(word)
                base = 2 ** (word[0] - 1)
                if difference % base:
                    failures.append("synthetic full-carry factor did not divide")
                    continue
                c = difference // base
                cprime = c // (2 ** valuation(c, 2) * 3 ** valuation(c, 3))
                cells.append((c, cprime))
    if not (
        len(cells) == 32
        and all(c for c, _ in cells)
        and max(abs(c) for c, _ in cells) == 74
        and max(abs(cp) for _, cp in cells) == 47
    ):
        failures.append("width-three 32-cell table mismatch")

    old = fixture(7, 52, [1, 1, 1, 1], conv)
    current = fixture(8, 315, [1, 1, 1, 1], conv)
    nine = fixture(8, 317, [-1] * 6 + [1] * 3, conv)
    if old != {"cprime": 85, "V": 83, "B": 250, "q_minus_B": 56, "A_minus_V": 484}:
        failures.append(f"pool5 four-seam fixture mismatch: {old}")
    if current != {
        "cprime": 143,
        "V": 499,
        "B": 346,
        "q_minus_B": 319,
        "A_minus_V": 1038,
    }:
        failures.append(f"page-coordinate four-seam fixture mismatch: {current}")
    if nine != {
        "cprime": 401,
        "V": 502,
        "B": 339,
        "q_minus_B": 326,
        "A_minus_V": 1035,
    }:
        failures.append(f"nine-seam fixture mismatch: {nine}")
    if not (
        4 * abs(current["cprime"]) < 5 * 665
        and current["q_minus_B"] == 315 + 4
        and 4 * abs(nine["cprime"]) < 5 * 665
        and 3**10 > 15601
    ):
        failures.append("wider-witness hypotheses did not reproduce")

    # Recompute the seven envelope truth rows with exact integers.
    envelope_rows = []
    for j in range(7, 14):
        p, q = conv[j]
        pp, qp = conv[j - 1]
        qn = conv[j + 1][1]
        M = abs(2**p - 3**q)
        U = abs(2**pp - 3**qp)
        row = (
            47 * U < 3**qp,
            2 * 3 ** (q - 3) < M * qn,
            2 * 3 ** (qp + 10) * qn < M,
            (q - qp >= 12) and 3 ** (5 * (q - qp - 12)) >= qn**16,
        )
        envelope_rows.append(row)
    if not all(all(row) for row in envelope_rows):
        failures.append(f"exact envelope row failed: {envelope_rows}")

    print(
        "WIDTH3_TABLE "
        f"cells={len(cells)} max_c={max(abs(c) for c, _ in cells)} "
        f"max_cprime={max(abs(cp) for _, cp in cells)}"
    )
    print(f"FOUR_SEAM_POOL5 j=7 r=52 {old}")
    print(f"FOUR_SEAM_PAGE_COORDINATES j=8 r=315 {current}")
    print(f"NINE_SEAM j=8 r=317 {nine}")
    print("PAGE_WITNESS FALSE j=8,r=315 does not have A-V=484 or q-B=56")
    print(f"ENVELOPE_ROWS exact_true={sum(all(row) for row in envelope_rows)}/7")
    print(
        "SCOPE_SURFACE FALSE residual arbitrary-width 'verbatim transport' "
        "survives beside the k=2 statement"
    )
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        print("ADJACENT_AUDIT FAIL")
        return 1
    print("ADJACENT_AUDIT PASS (width-three core survived; page surfaces refuted)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
