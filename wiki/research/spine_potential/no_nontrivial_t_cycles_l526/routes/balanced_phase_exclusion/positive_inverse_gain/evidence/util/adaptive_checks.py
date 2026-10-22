"""Exact witnesses for adaptive stopping and source reweighting.

The unbounded conclusions are analytic proofs on the owning pages.
No partial Green value or sampled residue is treated as a certificate.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


def odd_step(n: int) -> tuple[int, int]:
    """Return the literal odd Collatz step and its exponent."""
    if n < 1 or n % 2 != 1:
        raise ValueError("Expected a positive odd integer")
    value = 3 * n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def inverse_word(n: int, word: tuple[int, ...]) -> int | None:
    """Replay an inverse word, rejecting a nonintegral or nonpositive step."""
    for exponent in word:
        child, remainder = divmod((n << exponent) - 1, 3)
        if remainder or child < 1 or child % 2 != 1:
            return None
        if odd_step(child) != (n, exponent):
            return None
        n = child
    return n


def adaptive_checks() -> dict[str, bool]:
    """Replay fixed-horizon paths, height exits, and source transports."""
    asset = Path(__file__).resolve().parents[1] / "assets" / "adaptive_windows.json"
    rows = json.loads(asset.read_text())
    checks: dict[str, bool] = {}
    factors = []
    for row in rows:
        n = row["source"]
        actual = []
        for _ in row["forward_exponents"]:
            n, exponent = odd_step(n)
            actual.append(exponent)
        root, depth = row["root"], row["depth"]
        height, total = row["ternary_height"], row["exponent_sum"]
        factor = row["factor"]
        factors.append(factor)
        checks[f"literal expanding path defeats logarithmic horizon factor {factor}"] = (
            n == root > 199999
            and actual == row["forward_exponents"]
            and len(actual) == depth == factor * height
            and sum(actual) == total
            and 3 ** (height - 1) < root + 1 <= 3**height
            and 3**depth > 2**total
        )
    checks["all four prescribed horizon factors have retained words"] = sorted(factors) == [1, 2, 4, 8]

    price = Fraction(200001, 200000)
    checks["the exact price exceeds the cycle threshold and allows the early stop"] = (
        Fraction(1, 200001) > Fraction(1, 400000)
        and 211729 % 3 == 1
        and 27 * price**2 < 49
    )
    # sqrt(3)<26/15, sqrt(8)>14/5 imply gamma_(3/2)<26/27.
    checks["the complete Haar mean has a strict rational upper certificate"] = (
        Fraction(26, 15) ** 2 > 3
        and Fraction(14, 5) ** 2 < 8
        and price * Fraction(26, 27) < 1
    )

    # The different 3x-1 map retains its actual cycle when only one is killed.
    g5, g7 = price * Fraction(9, 16), price * Fraction(9, 4)
    v5 = v7 = Fraction(1)
    twin_ok = (3 * 5 - 1 == 2 * 7 and 3 * 7 - 1 == 4 * 5 and g5 < 1 < g5 * g7)
    for _ in range(32):
        v5, v7 = min(1, g5 * v7), min(1, g7 * v5)
        twin_ok = twin_ok and v7 == 1 and v5 >= g5
    checks["the same stopping operation preserves the literal 3x-1 cycle obstruction"] = twin_ok

    # The proof covers every C. This is one exact off-F spine and all its exits.
    length, factor = 512, 4
    root = 2 * 3**length - 1
    height = factor * root
    x = root
    exits = set()
    height_ok = True
    for index in range(length):
        child = (2 * x - 1) // 3
        exponent = 1
        while ((x << exponent) - 1) // 3 <= height:
            exponent += 2
        exit_value = ((x << exponent) - 1) // 3
        multiplier = Fraction(3 ** (index + 1), 2 ** (index + exponent))
        height_ok = height_ok and (
            x == 2 ** (index + 1) * 3 ** (length - index) - 1
            and child > 199999
            and odd_step(child) == (x, 1)
            and odd_step(exit_value) == (x, exponent)
            and exponent >= 3
            and ((x << (exponent - 2)) - 1) // 3 <= height < exit_value
            and (x << exponent) <= 4 * (3 * height + 1)
            and multiplier >= Fraction(3, 32 * factor)
        )
        exits.add(exit_value)
        x = child
    checks["the length-512 positive spine and every distinct height-4n exit are literal"] = (
        height_ok and len(exits) == length and x == 2 ** (length + 1) - 1
    )
    checks["the complete selected height-exit mass exceeds one at s=3/2"] = (
        length**2 * Fraction(3, 32 * factor) ** 3 > 1
    )

    # Copy actual words. The congruence obstruction is tested separately from replay.
    root, top = 200009, 1
    child = ((root << top) - 1) // 3
    cursor = child
    word: tuple[int, ...] = ()
    copies_ok = True
    for depth in range(1, 7):
        exponent = 2 if cursor % 3 == 1 else 1
        candidate = ((cursor << exponent) - 1) // 3
        while candidate % 3 == 0:
            exponent += 2
            candidate = ((cursor << exponent) - 1) // 3
        word += (exponent,)
        cursor = candidate
        shift = 3**depth
        copied = ((root << (top + 2 * shift)) - 1) // 3
        preceding = ((root << (top + 2 * (shift - 1))) - 1) // 3
        copied_end = inverse_word(copied, word)
        copies_ok = copies_ok and (
            inverse_word(child, word) == cursor
            and copied_end is not None
            and (copied - child) % 3**depth == 0
            and (preceding - child) % 3**depth != 0
            and inverse_word(preceding, word) is None
            and copied_end - cursor == (copied - child) * 2 ** sum(word) // 3**depth
        )
    checks["same-word sibling copies require the tested 3^m exponent shifts"] = copies_ok

    # Every modularly chosen top branch is replayed through its entire short spine.
    root = 200003
    exponential_ok = True
    for depth in range(1, 9):
        modulus = 3 ** (depth + 1)
        exponent = next(
            a for a in range(1, 2 * 3**depth + 1)
            if (pow(2, a, modulus) * root + 2) % modulus == 0
        )
        child = ((root << exponent) - 1) // 3
        endpoint = inverse_word(child, (1,) * depth)
        exponential_ok = exponential_ok and (
            odd_step(child) == (root, exponent)
            and (child + 1) % 3**depth == 0
            and endpoint == 2**depth * (child + 1) // 3**depth - 1
            and endpoint is not None and endpoint > 0
        )
    checks["large top exponents enter the literal positive chains used for row divergence"] = exponential_ok
    checks["the s=3/2, gamma=2 Green reward outruns the exponent cost"] = (
        Fraction(27, 8) > 3 and Fraction(9, 8) ** 16 > 6
    )

    # Direct finite-arm counts and their exact infinite tails, independent of depth recursion.
    forest_ok = True
    for depth in (1, 2, 7, 31):
        cutoff = 100
        finite = sum(
            (Fraction(1, arm * (arm + 1) * (arm + 2))
             for arm in range(depth, cutoff + 1)), Fraction(0)
        )
        tail = Fraction(1, 2 * (cutoff + 1) * (cutoff + 2))
        forest_ok = forest_ok and finite + tail == Fraction(1, 2 * depth * (depth + 1))
    checks["finite-arm source sums retain their exact polynomial time tail"] = forest_ok
    return checks
