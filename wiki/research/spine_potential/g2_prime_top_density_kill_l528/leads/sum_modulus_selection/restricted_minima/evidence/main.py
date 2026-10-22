#!/usr/bin/env python3
"""Verify one qualifying integral quotient and all-witness height bounds.

Input: assets/interleaved.json, containing a literal sign prefix at r=613,
its two interleaved periods, a monic recurrence G, a primitive generator R
of the degree-below-614 kernel, and one row of polynomial reduction modulo G.

Checks: the complete signed score; an actual F_5 complexity jump with
independent recurrence-system ranks; full and untrapped window ranks;
the exact integer recurrence and restricted kernel; primitivity and escape;
the full remainder map's row norms; and 2^704 < h_5(613) < 2^708 using the
owning page's rank-one quotient proof. Corruptions of G, R and the retained
row must fail. No asymptotic bound or source theorem is verified.

Arithmetic: exact integers and prime fields, python-flint with one thread.
The unchanged sibling primitive_order_basis helper supplies signed scans,
complexity profiles and modular rank routines. All paths are script-relative.
No files are written. --quick has the same finite coverage as the default.
From repository root: uv run --no-sync python <this file> [--quick]
Expected runtime: a few seconds.
"""

from __future__ import annotations

import importlib.util
import json
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
HELPER = HERE.parents[1] / "primitive_order_basis/evidence/util/primitive.py"


def require(condition: bool, message: str) -> None:
    """Keep every certificate obligation active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_helper() -> ModuleType:
    """Load the explicitly declared, unchanged finite-window helper."""
    spec = importlib.util.spec_from_file_location("qualifying_window_checks", HELPER)
    if spec is None or spec.loader is None:
        raise ArithmeticError("helper is unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficient_list(poly: fmpz_poly) -> list[int]:
    """Serialize an exact polynomial's coefficient vector."""
    return [int(value) for value in poly.coeffs()]


def require_order(
    polynomial: fmpz_poly, series: fmpz_poly, degree: int, stop: int,
) -> None:
    """Check the whole required high-coefficient interval."""
    product = polynomial * series
    require(
        (product - product.truncate(degree + 1)).truncate(stop + 1).is_zero(),
        "required convolution coefficients do not vanish",
    )


def require_row(actual: list[int], retained: list[int]) -> None:
    """Compare a retained quotient row with its exact reconstruction."""
    require(actual == retained, "polynomial remainder row mismatch")


def rejects(operation: Callable[[], None]) -> bool:
    """Check that a perturbed certificate fails its mathematical guard."""
    try:
        operation()
    except ArithmeticError:
        return True
    return False


def verify(record: dict[str, Any], checker: Checker) -> None:
    """Verify every finite hypothesis of the quotient height certificate."""
    helper = load_helper()
    a, b, c = record["a"], record["b"], record["c"]
    cert, quotient = record["eligibility"], record["quotient"]
    r, prime, jump = cert["r"], cert["prime"], cert["jump"]
    require((r, prime, jump) == (613, 5, 1224), "finite certificate domain")
    require(record["periods"] == [151, 157], "period lengths")
    require(len(b) == 151 and len(c) == 157 and len(a) == 3 * r + 1,
            "literal input lengths")
    require(all(value in (-1, 1) for value in a + b + c), "sign alphabet")
    regenerated = [1] + [
        b[((j - 1) // 2) % 151] if j % 2 else c[((j - 2) // 2) % 157]
        for j in range(1, 3 * r + 1)
    ]
    require(a == regenerated, "literal interleaving")
    checker.check("literal prefix and interleaved construction", True)

    require(243**250 > 2**1981, "strict logarithm enclosure")
    low = helper.signed_runs(a, r)
    require(low == cert["low"], "complete signed-scan certificate")
    require(low["runs"] == 846230, "complete run count")
    require(low["maximum"] == {
        "bound": 12355, "i": 17, "k": 28, "R": 13, "sign": 1,
    }, "displayed maximizing run")
    require(low["eligible"] and low["maximum"]["bound"] < 25 * r,
            "E_r below r/10")
    checker.check("complete signed low-collision scan", True)

    differences = [a[j] - a[j - 1] for j in range(2, len(a))]
    profile = helper.complexity_profile(differences, prime)
    require((jump + 2) // 2 == r, "jump-to-level indexing")
    require((profile[jump], profile[jump + 1]) == (612, 613), "actual jump")
    ranks = []
    for length in (jump, jump + 1):
        degree = profile[length]
        at = helper.recurrence_ranks(differences[:length], degree, prime)
        below = helper.recurrence_ranks(differences[:length], degree - 1, prime)
        require(at[0] == at[1], "recurrence exists at claimed order")
        require(below[0] < below[1], "smaller recurrence order is inconsistent")
        ranks.append({"N": length, "L": degree, "at": at, "below": below})
    require(ranks == cert["complexity_certificates"], "independent complexity ranks")
    checker.check("actual jump and separate recurrence minimality certificates", True)

    require(helper.window_ranks(a, r, prime) == cert["ranks"] == [r, r + 1],
            "full and untrapped window")
    checker.check("direct full and untrapped F_5 ranks", True)

    x, series = fmpz_poly([0, 1]), fmpz_poly(a)
    sparse_q = (1 - x**302) * (1 - x**314)
    require(cert["Q_sparse"] == [[0, 1], [302, -1], [314, -1], [616, 1]],
            "four-term recurrence input")
    require_order(sparse_q, series, 616, 3 * r)
    require(cert["D"] == 616 and cert["shifted_count"] == 611
            and cert["quotient_rank"] == 3, "four-term shift counts")
    geometric = fmpz_poly([int(j % 2 == 0) for j in range(313)])
    g = (1 - x**302) * geometric
    require((1 - x**2) * g == sparse_q, "exact recurrence quotient")
    require(coefficient_list(g) == quotient["G"], "literal G")
    e = g.degree()
    require(e == quotient["degree_G"] == r + 1 and g[e] == -1,
            "unit leading coefficient and degree")
    require(g(1) == 0 and max(abs(value) for value in g.coeffs()) == 1,
            "height-one nonescaping recurrence")
    require(2 * r - e + 1 == quotient["shifted_count_G"] == r,
            "r independent unit-height shifts")
    require_order(g, series, e, 3 * r)
    h = (g * series).truncate(e + 1)
    require(coefficient_list(h) == quotient["H"], "literal rational numerator")
    require(g.gcd(h).degree() == 0, "rational numerator is invertible modulo G")
    checker.check("monic recurrence, order and all r short shift directions", True)

    reduced_rows = [
        [a[2 * r + 1 + i - k] % prime for k in range(e)]
        for i in range(r)
    ]
    require(nmod_mat(reduced_rows, prime).rank() == r, "restricted kernel rank")
    require(nmod_mat([*reduced_rows, [1] * e], prime).rank() == e,
            "restricted kernel nontrapping")
    generator = fmpz_poly(quotient["R"])
    require(generator.degree() < e and generator.content() == 1,
            "primitive rank-one generator")
    require(generator[generator.degree()] > 0, "generator orientation")
    require_order(generator, series, 2 * r, 3 * r)
    require(int(generator(1)) % prime == quotient["sum_R_mod_p"] == 4,
            "actual integral escape")
    p = (generator * series).truncate(2 * r + 1)
    cross = h * generator - g * p
    require(cross == fmpz_poly([quotient["cross_scalar"]]).left_shift(3 * r + 1)
            and quotient["cross_scalar"] != 0, "exact cross-polynomial certificate")
    checker.check("primitive integral quotient generator and modular escape", True)

    selected = quotient["remainder_row_index"]
    require(selected == 298 and 0 <= selected < e, "selected remainder coordinate")
    row_norms = [0] * e
    selected_row = []
    for k in range(2 * r + 1):
        monomial = x**k
        division, remainder = divmod(monomial, g)
        require(monomial == g * division + remainder and remainder.degree() < e,
                "integral polynomial division identity")
        selected_row.append(int(remainder[selected]))
        for j, value in enumerate(remainder.coeffs()):
            row_norms[j] += abs(int(value))
    require_row(selected_row, quotient["remainder_row"])
    require(sum(map(abs, selected_row)) == quotient["remainder_row_norm"] == 7,
            "selected row 1-norm")
    require(max(row_norms) == quotient["max_remainder_row_norm"] == 11,
            "maximum row 1-norm")
    checker.check("complete integer remainder map and retained row", True)

    norm = sum(map(abs, selected_row))
    lower = (abs(int(generator[selected])) + norm - 1) // norm
    upper = max(abs(int(value)) for value in generator.coeffs())
    require(lower == quotient["height_lower"] and upper == quotient["height_upper"],
            "exact lower and upper certificate values")
    require(2**704 < lower <= upper < 2**708, "all-witness height sandwich")
    require(upper < 2**(5 * r), "finite witness lies within the SM height budget")
    require(2 * r + 1 > 32**2, "first-minimum sufficient hypothesis fails")
    checker.check("all-witness lower bound and constructive upper bound", True)

    require(rejects(lambda: require_order(g + 1, series, e, 3 * r)),
            "corrupt recurrence was accepted")
    require(rejects(lambda: require_order(generator + 1, series, 2 * r, 3 * r)),
            "corrupt quotient generator was accepted")
    corrupt_row = selected_row[:]
    corrupt_row[0] += 1
    require(rejects(lambda: require_row(selected_row, corrupt_row)),
            "corrupt remainder row was accepted")
    checker.check("recurrence, generator and remainder-row corruptions rejected", True)


def main() -> int:
    """Run the complete finite replay and propagate any failed obligation."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        record = json.loads((HERE / "assets/interleaved.json").read_text())
        verify(record, checker)
    except Exception as error:
        checker.check("certificate replay", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
