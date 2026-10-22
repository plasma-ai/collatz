#!/usr/bin/env python3
"""Check a bounded cyclic chart and an exact prime-escaping minimum.

Domain: the unchanged literal r=613 input owned by restricted_minima.
The complete sibling replay checks its actual jump, signed score, ranks,
primitive recurrence quotient and all-witness lower bound. This driver
then checks the exact bounded pivot, all free residues, the integral
prime character, a ten-coordinate optimal free vector and its original
kernel lift. Integer comparisons support the all-pivot consequence.

Input closure and limitations are in evidence/_index.md. Arithmetic is
exact, using python-flint with one thread. No files are written. Default
and --quick have the same finite coverage. Expected runtime: about ten
seconds. From the repository root: uv run --no-sync python -O <this file>.
No infinite estimate or source theorem is verified.
"""

from __future__ import annotations

import importlib.util
import json
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
OWNER = HERE.parents[1]
BASE = OWNER / "restricted_minima/evidence"


def require(condition: bool, message: str) -> None:
    """Keep mathematical guards active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_base() -> ModuleType:
    """Read the unchanged owner of the qualifying literal input."""
    spec = importlib.util.spec_from_file_location("restricted_input_replay", BASE / "main.py")
    if spec is None or spec.loader is None:
        raise ArithmeticError("missing restricted-minimum verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rejects(operation: Callable[[], None]) -> bool:
    """Require a mathematical guard to reject a corrupted input."""
    try:
        operation()
    except ArithmeticError:
        return True
    return False


def verify(record: dict[str, Any], checker: Checker) -> None:
    """Reconstruct the chart and the minimum's finite proof data."""
    r = record["eligibility"]["r"]
    require(r == 613, "finite input level")
    series = fmpz_poly(record["a"])
    g = fmpz_poly(record["quotient"]["G"])
    generator = fmpz_poly(record["quotient"]["R"])
    vector = [int(generator[j]) for j in range(r + 1)]
    require(g.degree() == r + 1 and abs(int(g[r + 1])) == 1 and g(1) == 0,
            "unit-leading zero-sum recurrence")
    require(generator.content() == 1 and generator.degree() <= r,
            "primitive restricted generator")
    t = max(range(r + 1), key=lambda j: abs(vector[j]))
    require(t == 274, "omitted maximal generator coordinate")
    signed_delta, delta = vector[t], abs(vector[t])
    require(delta.bit_length() == 708 and delta % 5 == 3,
            "cyclic quotient order and residue")
    require(int(generator(1)) % 5 == 4, "prime character nonzero")
    free = [t, *range(r + 1, 2 * r + 1)]
    remainders: dict[int, list[int]] = {}
    residues: dict[int, int] = {}
    max_numerator = 0
    for j in free:
        monomial = fmpz_poly([1]).left_shift(j)
        quotient, remainder = divmod(monomial, g)
        require(monomial == g * quotient + remainder and remainder.degree() <= r,
                "integer polynomial remainder identity")
        require(remainder(1) == 1, "remainder preserves evaluation at one")
        values = [int(remainder[ell]) for ell in range(r + 1)]
        remainders[j], residues[j] = values, values[t]
        for ell in range(r + 1):
            if ell != t:
                numerator = signed_delta * values[ell] - values[t] * vector[ell]
                max_numerator = max(max_numerator, abs(numerator))
    require(5 * max_numerator < 8 * delta, "strict reconstruction bound 8/5")
    checker.check("cyclic chart and every exact pivot reconstruction coefficient", True)

    support = [(j, residues[j]) for j in free if residues[j]]
    expected = [(274, 1), (614, 1), (890, -1), (916, 1), (928, 1),
                (1192, -1), (1204, -1), (1218, 1)]

    def require_support(candidate: list[tuple[int, int]]) -> None:
        require(candidate == expected, "complete residue support mismatch")

    require_support(support)
    weight = sum(abs(value) for value in residues.values())
    require(weight == 8 and len(free) == 614, "whole free-coordinate residue weight")
    block = [j for j, _ in support] + [615, 616]
    require(len(set(block)) == 10 and 2**9 < r <= 2**10,
            "ten-coordinate logarithmic block")
    require(all(residues[j] == 0 for j in (615, 616)), "two extra zero residues")
    checker.check("complete signed-unit residue support and ten-coordinate block", True)

    def lift(coordinates: dict[int, int]) -> tuple[fmpz_poly, int]:
        require(set(coordinates) <= set(free), "nonfree coordinate in the lift")
        h = sum(residues[j] * value for j, value in coordinates.items())
        require(h % signed_delta == 0, "nonintegral congruence lift")
        multiple = h // signed_delta
        result = [0] * (2 * r + 1)
        for ell in range(r + 1):
            if ell != t:
                result[ell] = multiple * vector[ell] - sum(
                    value * remainders[j][ell] for j, value in coordinates.items()
                )
        for j, value in coordinates.items():
            result[j] = value
        return fmpz_poly(result), multiple

    def require_kernel(candidate: fmpz_poly) -> None:
        product = candidate * series
        require(all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
                "original convolution equation fails")

    whole, extra = divmod(delta, weight)
    sign = 1 if signed_delta > 0 else -1
    coordinates = dict.fromkeys(block, 0)
    for index, (j, residue) in enumerate(support):
        coordinates[j] = sign * residue * (whole + int(index < extra))
    q, multiple = lift(coordinates)
    require(multiple == 1, "balanced lift has the wrong integer quotient")
    require_kernel(q)
    require(q % g == generator and q(1) == generator(1),
            "quotient and prime functional preserved")
    free_height = max(map(abs, coordinates.values()))
    require(free_height == (delta + weight - 1) // weight,
            "attainment of the exact free minimum")
    require(2**704 < free_height < 2**705, "free minimum binary bounds")
    require(free_height**10 > 2**6330 * delta, "ten-dimensional volume gap")
    height = max(abs(int(value)) for value in q.coeffs())
    require(2**707 <= height < 2**708 < 2**(3 * r),
            "actual lift height and unrefuted exponential allowance")
    zero_residue_lift, multiple_zero = lift({615: 1})
    require_kernel(zero_residue_lift)
    require(multiple_zero == 0 and zero_residue_lift(1) == 0,
            "free-coordinate sum is not the prime character")
    checker.check("optimal free vector, integral lift, original kernel and exact sum", True)

    require(r**r < 2**(2 * (2230 + r - 1)), "parity/Hadamard index upper bound")
    require(20 * 2**699 < 2**704 and 699 - 223 == 476,
            "all-pivot avoidance comparison")
    checker.check("integer bounds used by the every-pivot ten-coordinate conclusion", True)

    corrupted_support = support[:]
    corrupted_support[0] = (t, 2)
    require(rejects(lambda: require_support(corrupted_support)),
            "corrupted residue was accepted")
    require(rejects(lambda: require_kernel(q + fmpz_poly([1]).left_shift(t))),
            "corrupted kernel vector was accepted")
    require(rejects(lambda: lift({t: 1})), "nonintegral free vector was accepted")
    checker.check("residue, original-kernel and nonintegral-lift controls rejected", True)


def main() -> int:
    """Replay the entire finite subject and propagate all failures."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        record = json.loads((BASE / "assets/interleaved.json").read_text())
        load_base().verify(record, checker)
        verify(record, checker)
    except Exception as error:
        checker.check("bounded-pivot replay", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
