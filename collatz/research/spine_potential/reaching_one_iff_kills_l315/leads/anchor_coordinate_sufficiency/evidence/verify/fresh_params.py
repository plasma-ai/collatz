#!/usr/bin/env python3
"""Independent fresh-parameter checks for K_A / K_C mechanisms.

No filed evidence code is imported.  All displayed identities are implemented
from their definitions with exact integers/Fractions.  The optional output
directory defaults beside this script.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def step(x: int, sign: int = 1) -> int:
    return (3 * x + sign) // 2 if x & 1 else x // 2


def word_carry(bits: tuple[int, ...]) -> int:
    c = 0
    for t, bit in enumerate(bits):
        if bit:
            c = 3 * c + (1 << t)
    return c


def cycle_carry(bits: tuple[int, ...]) -> int:
    # Same finite affine carry, named separately at the cycle face.
    return word_carry(bits)


def block_prefix(blocks: tuple[tuple[int, int], ...]) -> tuple[tuple[int, ...], int, int, int]:
    bits: list[int] = []
    d_total = 0
    c = 0
    n_total = 0
    for d, g in blocks:
        assert d >= 1 and g >= 1
        c = pow(3, d) * c + (1 << n_total) * (pow(3, d) - (1 << d))
        bits.extend([1] * d)
        bits.extend([0] * g)
        d_total += d
        n_total += d + g
        assert c == word_carry(tuple(bits))
    return tuple(bits), d_total, n_total, c


def parse_blocks(seed: int, count: int) -> tuple[tuple[tuple[int, int], ...], tuple[int, ...]]:
    x = seed
    while x % 2 == 0:
        x = step(x)
    anchor = x
    anchors = [anchor]
    blocks: list[tuple[int, int]] = []
    for _ in range(count):
        d = 0
        while x & 1:
            d += 1
            x = step(x)
        g = 0
        while not (x & 1):
            g += 1
            x = step(x)
        blocks.append((d, g))
        anchors.append(x)
    return tuple(blocks), tuple(anchors)


def coordinate(blocks: tuple[tuple[int, int], ...]) -> dict[str, object]:
    bits, d_total, n_total, c = block_prefix(blocks)
    q = pow(3, d_total)
    inv = pow(1 << n_total, -1, q)
    residue = (c * inv) % q
    m = residue if residue else q
    numerator = (1 << n_total) * m - c
    assert numerator % q == 0
    nu = numerator // q
    gamma = Fraction(c, q)
    r = Fraction(q, 1 << n_total)
    phi = Fraction(m, 1) / r
    assert phi == nu + gamma
    assert nu >= 1
    x = nu
    actual: list[int] = []
    for _ in bits:
        actual.append(x & 1)
        x = step(x)
    assert tuple(actual) == bits
    assert x == m
    return {
        "D": d_total,
        "N": n_total,
        "carry": c,
        "m": m,
        "nu": nu,
        "gamma_num": gamma.numerator,
        "gamma_den": gamma.denominator,
        "phi_num": phi.numerator,
        "phi_den": phi.denominator,
    }


def check_abstract_split() -> dict[str, object]:
    # A deterministic fresh 28-block word (well beyond the small displayed examples).
    blocks = tuple(
        (1 + ((7 * j + 3) % 6), 1 + ((11 * j + 5) % 8)) for j in range(1, 29)
    )
    rows: list[dict[str, object]] = []
    previous_n = 0
    previous_nu = 0
    previous_gamma = Fraction(0)
    increment_checks = 0
    for j in range(1, len(blocks) + 1):
        row = coordinate(blocks[:j])
        nu = int(row["nu"])
        n_total = int(row["N"])
        gamma = Fraction(int(row["gamma_num"]), int(row["gamma_den"]))
        if j > 1:
            assert nu % (1 << previous_n) == previous_nu
            d, _g = blocks[j - 1]
            _, d_prev, n_prev, _ = block_prefix(blocks[: j - 1])
            expected = Fraction(1 << n_prev, pow(3, d_prev)) * (
                1 - Fraction(1 << d, pow(3, d))
            )
            assert gamma - previous_gamma == expected
            assert 0 < expected < Fraction(1 << n_prev, pow(3, d_prev))
            increment_checks += 1
        previous_n = n_total
        previous_nu = nu
        previous_gamma = gamma
        if j in (1, 2, 3, 7, 14, 21, 28):
            rows.append(row)
    return {
        "blocks": len(blocks),
        "increment_checks": increment_checks,
        "selected_rows": rows,
    }


def exact_even_bank(seed: int, steps: int) -> tuple[Fraction, int, tuple[int, ...]]:
    x = seed
    bank = Fraction(1)
    bits: list[int] = []
    for _ in range(steps):
        bits.append(x & 1)
        if not (x & 1):
            bank *= Fraction(x + 2, x + 1)
        x = step(x)
    return bank, x, tuple(bits)


def check_realized_b1(seed: int, block_count: int = 18) -> dict[str, object]:
    assert seed & 1
    blocks, anchors = parse_blocks(seed, block_count)
    selected: list[dict[str, object]] = []
    stabilized_at: int | None = None
    for j in range(1, block_count + 1):
        bits, d_total, n_total, c = block_prefix(blocks[:j])
        bank, endpoint, actual = exact_even_bank(seed, n_total)
        assert actual == bits
        assert endpoint == anchors[j]
        r = Fraction(pow(3, d_total), 1 << n_total)
        assert endpoint + 1 == Fraction(seed + 1) * r * bank
        assert (1 << n_total) * endpoint == pow(3, d_total) * seed + c
        coord = coordinate(blocks[:j])
        nu = int(coord["nu"])
        if (1 << n_total) > seed:
            assert nu == seed
            if stabilized_at is None:
                stabilized_at = j
        q = pow(3, d_total)
        if 0 < endpoint < q:
            phi = Fraction(int(coord["phi_num"]), int(coord["phi_den"]))
            assert phi == Fraction(seed + 1) * bank - 1 / r
        if j in (1, 2, 4, 8, 12, 18):
            selected.append(
                {
                    "j": j,
                    "block": blocks[j - 1],
                    "anchor": endpoint,
                    "N": n_total,
                    "D": d_total,
                    "nu": nu,
                    "bank_num": bank.numerator,
                    "bank_den": bank.denominator,
                }
            )
    assert stabilized_at is not None
    return {
        "seed": seed,
        "blocks": block_count,
        "stabilized_at": stabilized_at,
        "rows": selected,
    }


def is_trivial_cycle_word(bits: tuple[int, ...]) -> bool:
    p = len(bits)
    if p % 2:
        return False
    alternating = tuple(i % 2 for i in range(p))
    other = tuple(1 - b for b in alternating)
    return bits == alternating or bits == other


def check_kc_fresh() -> dict[str, object]:
    # Filed truth census ends at p=12.  Exhaust p=14 independently.
    p = 14
    subcritical = 0
    divisible: list[dict[str, object]] = []
    for mask in range(1 << p):
        bits = tuple((mask >> i) & 1 for i in range(p))
        k = sum(bits)
        if k == 0:
            continue
        delta = (1 << p) - pow(3, k)
        if delta <= 0:
            continue
        subcritical += 1
        c = cycle_carry(bits)
        if c % delta == 0:
            x = c // delta
            y = x
            actual: list[int] = []
            for _ in range(p):
                actual.append(y & 1)
                y = step(y)
            assert tuple(actual) == bits and y == x
            divisible.append(
                {
                    "word": "".join(map(str, bits)),
                    "k": k,
                    "delta": delta,
                    "realizer": x,
                    "trivial": is_trivial_cycle_word(bits),
                }
            )
    assert len(divisible) == 2
    assert all(row["trivial"] for row in divisible)
    assert {int(row["realizer"]) for row in divisible} == {1, 2}
    return {"period": p, "subcritical": subcritical, "divisible": divisible}


def check_h2v_gap() -> dict[str, object]:
    # The abstract word (d_j,g_j)=(j,1) has a convergent inverse-scale ledger
    # but eventually violates H2_V for each fixed V.  Check a fresh V exactly.
    v = 23
    d_total = 0
    n_total = 0
    inv_scales: list[Fraction] = []
    violations: list[int] = []
    ratio_checks = 0
    for j in range(1, 71):
        d_total += j
        n_total += j + 1
        inv_scales.append(Fraction(1 << n_total, pow(3, d_total)))
        if 3 * j > 2 + 5 * v:
            violations.append(j)
        if j >= 2:
            ratio = inv_scales[-1] / inv_scales[-2]
            assert ratio == Fraction(1 << (j + 1), pow(3, j))
            assert ratio <= Fraction(8, 9)
            ratio_checks += 1
    assert violations and violations[0] == 40
    # A geometric majorant certifies convergence of the full positive series.
    tail_majorant = inv_scales[0] / (1 - Fraction(8, 9))
    assert sum(inv_scales) < tail_majorant
    return {
        "V": v,
        "blocks": 70,
        "first_H2V_failure": violations[0],
        "ratio_checks": ratio_checks,
        "partial_sum_num": sum(inv_scales).numerator,
        "partial_sum_den": sum(inv_scales).denominator,
    }


def check_sign_site() -> dict[str, object]:
    plus = [5]
    x = 5
    for _ in range(3):
        x = step(x, sign=-1)
        plus.append(x)
    assert plus == [5, 7, 10, 5]
    # The same word 110 has carries +5/-5 and fixed points -5/+5.
    bits = (1, 1, 0)
    c = cycle_carry(bits)
    assert c == 5
    denom = (1 << 3) - pow(3, 2)
    assert Fraction(c, denom) == -5
    assert Fraction(-c, denom) == 5
    return {"word": "110", "carry": c, "plus_fixed": -5, "twin_fixed": 5, "twin_cycle": plus}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "ka_fresh",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "abstract_split": check_abstract_split(),
        "realized_b1": [
            check_realized_b1(z) for z in (1_000_003, 1_048_575, 1_234_567, 3_141_593)
        ],
        "kc_period14": check_kc_fresh(),
        "h2v_gap": check_h2v_gap(),
        "sign_site": check_sign_site(),
    }
    path = args.output_dir / "report.json"
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("K_ANCHOR FRESH-PARAMETER CHECKS PASS")
    print(json.dumps(report, indent=2, sort_keys=True))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
