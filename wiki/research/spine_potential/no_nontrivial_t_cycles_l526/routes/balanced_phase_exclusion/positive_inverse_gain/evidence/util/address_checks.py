"""Exact integer-address witnesses; all infinite conclusions are on the page.

Reconstruct one fixed root from a rational template and a ternary precision.
Replay every step, including forward valuation checks and the real endpoints.
No omitted Green/time tail is estimated by this helper.
"""

from __future__ import annotations

import json
from pathlib import Path

from util.exact_price_checks import fence_word, rational_cycle


def signed_path(root: int, word: tuple[int, ...]) -> list[int] | None:
    """Replay literal inverse branches of 3x+1 on signed odd integers."""
    if root == 0 or root % 2 != 1:
        return None
    vertices = [root]
    for exponent in word:
        if exponent < 1:
            return None
        child, remainder = divmod((vertices[-1] << exponent) - 1, 3)
        if remainder or child == 0 or child % 2 != 1:
            return None
        forward = 3 * child + 1
        actual = (abs(forward) & -abs(forward)).bit_length() - 1
        if actual != exponent or forward >> actual != vertices[-1]:
            return None
        vertices.append(child)
    return vertices


def valuation_three(n: int) -> int | None:
    """Return v_3(n), with None at zero so cycles are not assigned a finite cap."""
    if n == 0:
        return None
    result = 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def greedy_word(root: int, length: int) -> tuple[int, ...]:
    """Choose the smallest exponent retaining a unit child at each step."""
    exponents = []
    for _ in range(length):
        if root % 3 == 0:
            raise ValueError("A unit row was required")
        exponent = 2 if root % 3 == 1 else 1
        child = ((root << exponent) - 1) // 3
        while child % 3 == 0:
            exponent += 2
            child = ((root << exponent) - 1) // 3
        exponents.append(exponent)
        root = child
    return tuple(exponents)


def address_checks() -> dict[str, bool]:
    """Check the zero-tail failure and the distinct repairs it defeats."""
    path = Path(__file__).resolve().parents[1] / "assets" / "integer_address.json"
    data = json.loads(path.read_text())
    checks: dict[str, bool] = {}
    k, total = data["template_length"], data["template_exponent_sum"]
    word = fence_word(k, total)
    d, numerators, exponents = rational_cycle(word)
    phase, depth = data["phase"], data["shadow_depth"]
    rho = numerators[phase]
    checks["the address template is the stated nonintegral positive 971-step cycle"] = (
        (k, total, phase) == (971, 1539, 0)
        and exponents[:-1] == word and exponents[-1]
        and rho == max(numerators) and rho % d != 0
        and all(238670 * d < value < 477001 * d for value in numerators)
    )
    modulus = 3**depth
    root = rho * pow(d, -1, modulus) % modulus
    prefix = tuple(word[(phase - j - 1) % k] for j in range(depth))
    vertices = signed_path(root, prefix)
    if vertices is None:
        raise ValueError("The retained root does not carry its stated prefix")
    cut = vertices[-1]
    q, remainder = divmod(d * root - rho, modulus)
    prefix_sum = sum(prefix)
    checks["the fixed positive root has 2639 ternary digits and exactly that matching precision"] = (
        depth == 2639 and 3 ** (depth - 1) <= root < modulus
        and root % 2 == 1 and d * root > rho and remainder == 0
        and 3 * q > d > q > 0 and q % 3 == 2
        and valuation_three(d * root - rho) == depth
    )
    checks["all 2639 inverse steps are literal and lie outside the killed set"] = (
        len(vertices) == depth + 1 and min(vertices) > 199999
        and prefix_sum == data["shadow_exponent_sum"] == 4182
        and d * cut - numerators[(phase - depth) % k] == 2**prefix_sum * q
    )
    checks["the first zero-tail mismatch permits exponent one in place of two"] = (
        cut % data["cut_residue_modulus"] == data["cut_residue"] == 269
        and data["cut_residue_modulus"] == 729
        and word[(phase - depth - 1) % k] == 2
        and cut % 3 == 2 and signed_path(cut, (2,)) is None
        and signed_path(cut, (1,)) is not None
        and numerators[(phase - depth) % k] * pow(d, -1, 3) % 3 == 1
    )

    greedy = tuple(data["greedy_word"])
    better = tuple(data["better_word"])
    greedy_vertices = signed_path(cut, greedy)
    better_vertices = signed_path(cut, better)
    checks["a literal six-step competitor beats the least-exponent viable greedy path"] = (
        greedy == greedy_word(cut, 6)
        and greedy_vertices is not None and better_vertices is not None
        and len(greedy) == len(better) == 6
        and sum(greedy) == 15 and sum(better) == 10
        and min(greedy_vertices + better_vertices) > 199999
        and all(x % 3 for x in greedy_vertices + better_vertices)
        and better_vertices[-1] < greedy_vertices[-1]
    )

    continuation = tuple(data["continuation"])
    continued = signed_path(cut, continuation)
    if continued is None:
        raise ValueError("The retained continuation is not a literal path")
    template = tuple(word[(phase - depth - j - 1) % k] for j in range(len(continuation)))
    checks["the post-tail twelve-step path has weight above 4^u and endpoint below one quarter"] = (
        len(continuation) == 12 and sum(continuation) == 17 and sum(template) == 19
        and 3**12 > 4 * 2**17 and 4 * continued[-1] < cut
        and min(continued) > 199999 and all(x % 3 for x in continued)
    )
    defects = [
        d * value - numerators[(phase - depth - j) % k]
        for j, value in enumerate(continued)
    ]
    valuations = [valuation_three(value) for value in defects]
    checks["the affine defect update retains every mismatch term"] = all(
        3 * defects[j + 1] == 2**actual * defects[j]
        + (2**actual - 2**template[j]) * numerators[(phase - depth - j) % k]
        for j, actual in enumerate(continuation)
    )
    checks["matching precision is renewed twice by a cheaper exponent after the zero tail"] = (
        valuations == data["defect_valuations"]
        and valuations[5:7] == valuations[9:11] == [0, 3]
        and continuation[5] == continuation[9] == 1
        and template[5] == template[9] == 2
    )
    checks["sixteen ternary digits retain all incidences and exact valuation controls"] = all(
        value is not None and value < 16 - j for j, value in enumerate(valuations)
    )

    # The word itself determines the only possible rational fixed point.
    # Integral controls keep residual zero even beyond any finite digit cutoff.
    controls_ok = True
    for row in data["cycle_controls"]:
        control, control_word = row["root"], tuple(row["inverse_word"])
        literal = signed_path(control, control_word * 20)
        numerator = 0
        for index, exponent in enumerate(control_word):
            numerator = (numerator << exponent) + 3**index
        denominator = 2 ** sum(control_word) - 3 ** len(control_word)
        controls_ok = controls_ok and (
            literal is not None and literal[-1] == control
            and denominator * control == numerator
            and valuation_three(denominator * control - numerator) is None
        )
    checks["the trivial positive and three literal negative cycles retain zero residual"] = (
        [row["root"] for row in data["cycle_controls"]] == [1, -1, -5, -17]
        and controls_ok
    )
    checks["changing the root residue or deleting its zero-tail condition is detected"] = (
        signed_path(root + 2, prefix) is None
        and root + 2 * modulus >= modulus
        and signed_path(root + 2 * modulus, prefix) is not None
    )
    return checks
