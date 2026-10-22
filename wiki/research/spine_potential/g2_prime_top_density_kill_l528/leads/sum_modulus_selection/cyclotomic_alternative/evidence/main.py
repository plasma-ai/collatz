#!/usr/bin/env python3
"""Replay the cyclotomic alternative and one qualifying seven-period test.

Input: assets/seven_periods.json retains seven literal sign periods, their
prefix at r=1336, G,H,R,P, and certificates recomputed here. The unchanged
sibling primitive_order_basis/evidence/util/primitive.py supplies the signed
scan, complexity profile, and prime-field ranks. tools.Checker reports failures.

Coverage: actual jump with separate recurrence minimality ranks; direct full
and untrapped ranks; complete signed score; cyclotomic factorization and the
general estimate's rational constants; six-binomial degree obstruction;
seven-binomial multiple; primitive complementary escape; and the coprime
denominators of a proper bounded-degree evaluation hyperplane. Deliberate
corruptions and a constant-source control are included. The hyperplane's
large second vector is not a short-vector counterexample.

Arithmetic is exact, using python-flint on one thread and standard Python.
No file is written. --quick has the same finite coverage as the full run.
No inverse selection theorem or unbounded family is checked.
From repository root: uv run --no-sync python <this file> [--quick]
"""

from __future__ import annotations

import importlib.util
import json
from collections.abc import Callable
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
HELPER = HERE.parents[1] / "primitive_order_basis/evidence/util/primitive.py"
ALPHA = Fraction(128, 243)


def require(condition: bool, message: str) -> None:
    """Keep every mathematical guard active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_helper() -> ModuleType:
    """Load the declared unchanged finite-window helper."""
    spec = importlib.util.spec_from_file_location("cyclotomic_windows", HELPER)
    if spec is None or spec.loader is None:
        raise ArithmeticError("finite-window helper is unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficients(poly: fmpz_poly) -> list[int]:
    """Return exact integer coefficients."""
    return [int(value) for value in poly.coeffs()]


def at_alpha(poly: fmpz_poly) -> Fraction:
    """Evaluate at the rational comparison point without rounding."""
    value = Fraction(0)
    for coefficient in reversed(poly.coeffs()):
        value = ALPHA * value + int(coefficient)
    return value


def height(poly: fmpz_poly) -> int:
    """Return the coefficient height, including the zero polynomial."""
    return max(map(abs, coefficients(poly)), default=0)


def weight(poly: fmpz_poly) -> int:
    """Return the coefficient one-norm."""
    return sum(map(abs, coefficients(poly)))


def require_order(
    q: fmpz_poly, series: fmpz_poly, degree: int, stop: int,
) -> None:
    """Check the full prescribed convolution interval."""
    product = q * series
    require(
        (product - product.truncate(degree + 1)).truncate(stop + 1).is_zero(),
        "convolution interval does not vanish",
    )


def require_evaluation(q: fmpz_poly, p: fmpz_poly, b: Fraction) -> None:
    """Check the exact rational evaluation functional."""
    require(at_alpha(p) == b * at_alpha(q), "evaluation functional is nonzero")


def rejects(operation: Callable[[], None]) -> bool:
    """Confirm that a corrupt mathematical certificate is rejected."""
    try:
        operation()
    except ArithmeticError:
        return True
    return False


def cyclotomics(stop: int) -> dict[int, fmpz_poly]:
    """Construct cyclotomic polynomials by exact divisor recursion."""
    x = fmpz_poly([0, 1])
    result = {}
    for n in range(1, stop + 1):
        q = x**n - 1
        for divisor in range(1, n):
            if n % divisor == 0:
                q, remainder = divmod(q, result[divisor])
                require(remainder.is_zero(), "cyclotomic division remainder")
        phi = sum(gcd(n, j) == 1 for j in range(1, n + 1))
        require(q.degree() == phi, "cyclotomic degree versus totient")
        require(2 * phi**2 >= n, "totient lower bound on checked indices")
        result[n] = q
    return result


def require_cover_obstruction(orders: list[int], cap: int, budget: int) -> None:
    """Check the hypotheses of the distinct odd-root cover argument."""
    require(all(order > 1 and order % 2 == 1 for order in orders),
            "plus-binomial exclusion needs odd root orders")
    require(
        all(lcm(first, second) > cap
            for j, first in enumerate(orders) for second in orders[j + 1:]),
        "one binomial could cover two specified orders",
    )
    require(len(orders) > budget, "specified orders do not exceed factor budget")


def verify(record: dict[str, Any], checker: Checker) -> None:
    """Recompute the full finite mathematical certificate."""
    helper = load_helper()
    a, periods, words = record["a"], record["periods"], record["words"]
    r, prime, jump = record["r"], record["prime"], record["jump"]
    require((r, prime, jump) == (1336, 5, 2670), "certificate domain")
    require(periods == [17, 19, 23, 29, 31, 37, 41], "period lengths")
    require([len(word) for word in words] == periods, "literal period lengths")
    require(len(a) == 3 * r + 1 and a[0] == 1, "prefix length and origin")
    require(all(value in (-1, 1) for word in words for value in word),
            "literal period alphabet")
    t = len(periods)
    regenerated = [1] + [
        words[(j - 1) % t][((j - 1) // t) % periods[(j - 1) % t]]
        for j in range(1, 3 * r + 1)
    ]
    require(a == regenerated, "literal prefix regeneration")
    checker.check("literal seven-period prefix", True)

    require(243**250 > 2**1981, "strict logarithm enclosure")
    low = helper.signed_runs(a, r)
    require(low == record["low"], "complete signed-scan data")
    require(low["runs"] == 4016127, "complete maximal-run count")
    require(low["maximum"] == {
        "bound": 11690, "i": 6, "k": 4, "R": 8, "sign": -1,
    }, "displayed maximum")
    require(low["eligible"] and low["maximum"]["bound"] < 25 * r,
            "signed score below r/10")
    checker.check("complete signed low-collision scan", True)

    differences = [a[j] - a[j - 1] for j in range(2, len(a))]
    profile = helper.complexity_profile(differences, prime)
    require((jump + 2) // 2 == r, "jump-to-level indexing")
    require([profile[jump], profile[jump + 1]]
            == record["complexities"] == [1335, 1336], "actual jump")
    certificates = []
    for length in (jump, jump + 1):
        degree = profile[length]
        at = helper.recurrence_ranks(differences[:length], degree, prime)
        below = helper.recurrence_ranks(differences[:length], degree - 1, prime)
        require(at[0] == at[1], "claimed recurrence absent")
        require(below[0] < below[1], "smaller recurrence exists")
        certificates.append({"N": length, "L": degree, "at": at, "below": below})
    require(certificates == record["complexity_certificates"],
            "independent complexity certificates")
    checker.check("actual jump with independent recurrence minimality ranks", True)
    require(helper.window_ranks(a, r, prime) == record["ranks"] == [r, r + 1],
            "direct full and untrapped ranks")
    checker.check("full and untrapped F_5 window", True)

    x, series = fmpz_poly([0, 1]), fmpz_poly(a)
    g = 1 - x**t
    for period in periods:
        g *= fmpz_poly([
            int(j % t == 0) for j in range(t * (period - 1) + 1)
        ])
    require(coefficients(g) == record["G"] and g.degree() == r + 1,
            "literal recurrence and degree")
    require(height(g) == 4600333 and weight(g) == 350097666,
            "recurrence norms")
    require(g(1) == 0, "nonescaping recurrence")
    require_order(g, series, g.degree(), 3 * r)
    h = (g * series).truncate(g.degree() + 1)
    require(coefficients(h) == record["H"] and g.gcd(h).degree() == 0,
            "literal coprime numerator")
    phi = cyclotomics(t * max(periods))
    factored = -phi[1] * phi[7]
    for period in periods:
        factored *= phi[period] * phi[7 * period]
    require(g == factored and 4 <= r, "squarefree cyclotomic alternative")
    require(g.gcd(g.derivative()).degree() == 0, "squarefree recurrence")
    checker.check("exact cyclotomic recurrence, numerator, norms and order", True)

    lower_product = (1 - ALPHA**2) * (1 - ALPHA - ALPHA**3)
    require(lower_product > Fraction(1, 5), "infinite-product lower bound")
    require(5**4 < 2**10, "degree-at-least-ten cyclotomic estimate")
    small = [
        (n, phi[n].degree()) for n in range(2, 129) if phi[n].degree() <= 8
    ]
    require(small == [
        (2, 1), (3, 2), (4, 2), (5, 4), (6, 2), (7, 6), (8, 4), (9, 6),
        (10, 4), (12, 4), (14, 6), (15, 8), (16, 8), (18, 6),
        (20, 8), (24, 8), (30, 8),
    ], "small-degree cyclotomic cases")
    for n, degree in small:
        require(at_alpha(phi[n])**4 * 2**degree > 1,
                "small-degree cyclotomic lower bound")
    require(Fraction(243, 115)**8 < 2**9, "multiplicity-at-one cost")
    margin = 3 * Fraction(231, 250) - Fraction(5, 2) - Fraction(7, 32)
    require(margin == Fraction(213, 4000) > Fraction(1, 20),
            "uniform real-separation exponent")
    require(abs(at_alpha(g)) > weight(g) * ALPHA**(3 * r + 1),
            "finite recurrence real separation")
    checker.check("rational constants and all small-degree cases of the general bound", True)

    cap = g.degree() + r // 2
    orders = [t * period for period in periods]
    require(cap == 2005 and min(lcm(u, v) for j, u in enumerate(orders)
                              for v in orders[j + 1:]) == 2261,
            "six-binomial degree comparison")
    require_cover_obstruction(orders, cap, 6)
    sparse = fmpz_poly([1])
    for order in orders:
        sparse *= 1 - x**order
    multiplier, remainder = divmod(sparse, g)
    require(remainder.is_zero() and sparse.degree() == 1379
            and multiplier.degree() == 42 and weight(sparse) == 128,
            "seven-binomial integral multiple")
    require_order(sparse, series, 2 * r + multiplier.degree(), 3 * r)
    checker.check("six-binomial degree obstruction and exact seven-binomial multiple", True)

    rr, pp = fmpz_poly(record["R"]), fmpz_poly(record["P"])
    require(rr.degree() == r and rr.content() == 1 and rr[rr.degree()] > 0,
            "primitive complementary vector")
    require_order(rr, series, 2 * r, 3 * r)
    require(pp == (rr * series).truncate(2 * r + 1), "complementary numerator")
    require(height(rr).bit_length() == 457 and height(rr) < 2**(5 * r),
            "finite escape height")
    require(int(rr(1)) % 5 == record["sum_R_mod_5"] == 4, "integral modular escape")
    cross = g * pp - h * rr
    require(cross == fmpz_poly([record["cross_scalar"]]).left_shift(3 * r + 1)
            and record["cross_scalar"] != 0, "order-module determinant")
    require(g.gcd(rr).degree() == 0, "coprime original denominators")
    checker.check("primitive complementary escape and exact module determinant", True)

    test = record["evaluation_kernel_test"]
    require(test["z"] == 4, "fixed evaluation test")
    b = -Fraction(27, 2) * (4 + Fraction(154, 115))
    vg = at_alpha(h) - b * at_alpha(g)
    vr = at_alpha(pp) - b * at_alpha(rr)
    require(vg != 0, "first evaluation value is zero")
    common = vg.denominator * vr.denominator
    first = ((243 * x - 128) * g, (243 * x - 128) * h)
    second = (
        int(vr * common) * g - int(vg * common) * rr,
        int(vr * common) * h - int(vg * common) * pp,
    )
    content = second[0].content().gcd(second[1].content())
    second = (second[0] / content, second[1] / content)
    pairs = (first, second)
    degrees = [[q.degree(), p.degree()] for q, p in pairs]
    bits = [max(height(q), height(p)).bit_length() for q, p in pairs]
    require(degrees == test["degrees"] == [[1338, 1337], [1337, 2672]],
            "bounded-degree evaluation pairs")
    require(bits == test["pair_height_bits"] == [35, 21645],
            "evaluation-pair height disclosure")
    for q, p in pairs:
        require((q * series - p).truncate(3 * r + 1).is_zero(),
                "evaluation-pair order")
        require_evaluation(q, p, b)
    require(first[0].gcd(second[0]).degree()
            == test["denominator_gcd_degree"] == 0, "evaluation denominator gcd")
    require((first[0] * second[1] - first[1] * second[0]) != 0,
            "evaluation pairs are dependent")
    require(2 * r - max(degrees[0]) + 1 == 1335,
            "independent first-column shifts")
    require(1335 + 1 == r < (2 * r + 1) - r,
            "proper hyperplane dimension")
    checker.check("proper evaluation hyperplane with coprime denominators and disclosed heights", True)

    require(rejects(lambda: require_order(g + 1, series, g.degree(), 3 * r)),
            "corrupt recurrence accepted")
    require(rejects(lambda: require_order(rr + 1, series, 2 * r, 3 * r)),
            "corrupt complementary vector accepted")
    require(rejects(lambda: require_cover_obstruction(orders, cap, 7)),
            "invalid factor-budget obstruction accepted")
    require(rejects(lambda: require_evaluation(second[0] + 1, second[1], b)),
            "corrupt evaluation pair accepted")
    checker.check("recurrence, complement, factor-budget and evaluation corruptions rejected", True)

    constant = fmpz_poly([1] * 13)
    require_order(1 - x, constant, 8, 12)
    require(at_alpha(fmpz_poly([1])) / at_alpha(1 - x) == Fraction(243, 115),
            "constant-source rational value")
    require(Fraction(243, 115) > 0 > b, "positive-realizer distinction")
    checker.check("constant-source rationality control", True)


def main() -> int:
    """Run the full declared replay and propagate failures."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        record = json.loads((HERE / "assets/seven_periods.json").read_text())
        verify(record, checker)
    except Exception as error:
        checker.check("certificate replay", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
