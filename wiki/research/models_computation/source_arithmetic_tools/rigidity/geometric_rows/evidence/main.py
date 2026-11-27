"""Exact evidence for finite geometric consumers, sparse lifts and their limits.

Run from the repository root with uv run --no-sync python -O followed by this
path. Uses rational/integer arithmetic, python-flint and z3-solver from the
repository environment. Default coverage includes the 9180-polynomial binary
census, the 8710 sign-selected extension, bounded rational-source census,
all retained witnesses, 63 prior native rows and the three interleaved rows.
Expected runtime is several minutes. --quick omits only the two recurrence
censuses, the bounded rational census and the selected cheap-class grid.
No finite run proves an unbounded rigidity or acquisition statement. The
general results rest on the linked mathematical proofs. All failure checks
remain active under -O. Output is disposable and never read as evidence.
"""

from fractions import Fraction as F
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "util"))

from common import content_and_cycles, require, checker as details
from cones import census, fractional_and_empty
from finite import (
    obstruction,
    native_checks,
    exactness_tests,
    alphabet_control,
    inhabited_exactness,
    nonunit_exactness,
    ge,
    alpha_gamma,
)
from rational_sources import rational_scan
from sparse import (
    polynomial_tests,
    circuit_tests,
    circuit_bound,
    constants,
    convolution_rank_tests,
    acquisition_counterexample,
)


def coherent_rows():
    data = json.loads((BASE / "assets/coherent_rows.json").read_text())
    require(len(data) == 4, "four coherent finite word sequences")
    for block in data:
        p, q, lower = (block[key] for key in ("p", "q", "lower"))
        previous = ""
        for record in block["records"]:
            w = record["word"]
            R, k = record["R"], record["k"]
            require(w.startswith(previous), "extensions keep the preceding prefix")
            previous = w
            cert = record["certificate"]
            if cert is None:
                require(
                    (p, q, lower, k) == (2187, 2048, 1, 9),
                    "only the separately proved all-kernel obstruction has no row",
                )
                continue
            v = cert["row"]
            require(len(w) == R + k and len(v) == R + 1, "complete contact window")
            require(
                all(
                    sum(v[j] * int(w[j + i]) for j in range(R + 1)) == 0
                    for i in range(k)
                ),
                "coherent row exact contacts",
            )
            require(ge(v, p, q, k, lower), "coherent row geometric guard")
            require(sum(map(abs, v)) == cert["mass"], "coherent row exact norm")
        require(block["records"][-1]["k"] == 60, "each sequence reaches k60")


def prices_and_controls():
    controls = content_and_cycles()
    for p, q in ((9, 8), (243, 128), (2187, 2048)):
        require(q**3 > p**2 and q**6 > 32 * p**4, "native positive price margins")
    require(2**3 < 3**2, "infinite q2 control fails half-order sparse margin")
    # Full original-price identity, at nonzero shifts of finite native paths.
    from common import NATIVE, realized, full_pair
    from math import gcd

    w = [1, 0, 1] + [0] * 8
    for p, q, chart in NATIVE:
        states = realized(p, q, w, chart)
        a, b, h = chart
        original = (h * states[0] - b) // a
        m, R, k = 3, 2, 3
        row = [0, 0, 1]
        alpha, _ = alpha_gamma(row, w[m:], p, q)
        gamma = sum(
            row[j]
            * (q ** (m + j) * states[m + j] - p ** (m + j) * states[0])
            * q ** (R - j)
            for j in range(R + 1)
        )
        A, B = a * p**m * alpha, b * p**m * alpha + h * gamma
        g = gcd(A, B)
        phi = states[m + R]
        require(
            A * original + B == h * q ** (m + R) * phi, "shifted full original identity"
        )
        require(phi % q**k == 0, "shifted full endpoint divisibility")
        v2 = lambda x: (abs(x) & -abs(x)).bit_length() - 1
        odd = lambda x: abs(x) // 2 ** v2(x)
        K = (m + R + k) * v2(q) + v2(h) - v2(g)
        price = F(h * q ** (m + R) * phi, g)
        require(
            price / F(2) ** K == F(odd(h) * phi, odd(g) * q**k),
            "complete odd-content price identity",
        )
    y0, p, q = 391, 9, 8
    states = [y0]
    for e in [1, 0, 1]:
        states.append((p * states[-1] + e) // q)
    require(states == [391, 440, 495, 557], "nonunit growing-sum path")
    require(8**3 * 557 - 9**3 * 391 == 145 == 5 * 29, "nonunit growing sum retained")
    return controls


def main():
    args = evidence_parser(__doc__).parse_args()
    output = BASE / "output"
    output.mkdir(exist_ok=True)
    checker = Checker()
    results = {}
    legs = [
        ("whole-kernel geometric obstruction and native repair", obstruction),
        ("retained native and interleaved rows", native_checks),
        ("full alphabet correction", alphabet_control),
        ("inhabited binary source reading", inhabited_exactness),
        ("lost-conductor fixture", nonunit_exactness),
        ("sparse polynomial counterchecks", polynomial_tests),
        ("integral circuit lift counterchecks", circuit_tests),
        ("convolution ranks", convolution_rank_tests),
        ("dense useful finite fixture", acquisition_counterexample),
        ("fractional and empty binary cones", fractional_and_empty),
        ("coherent finite row witnesses", coherent_rows),
        ("full original prices and signed cycle controls", prices_and_controls),
    ]
    if not args.quick:
        legs.extend(
            [
                ("selected cheap-class grid", exactness_tests),
                ("bounded odd-denominator source census", rational_scan),
                ("complete occupied recurrence census", census),
                ("sign-selected recurrence extension", lambda: census(extended=True)),
            ]
        )
    for name, run in legs:
        print("Checking", name, flush=True)
        try:
            results[name] = run()
        except Exception as error:
            checker.check(name, False, repr(error))
            raise
        checker.check(name, True)
    for p, q, expected in (
        (9, 8, 4401952),
        (243, 128, 44286),
        (2187, 2048, 11145486507),
    ):
        require(circuit_bound(5) == 20, "five-support circuit height")
        require(constants(p, q, 5, 20)[-1] == expected, "exact sparse threshold")
    require(
        sum(x["nonzero"] for x in results["sparse polynomial counterchecks"].values())
        == 3752,
        "complete sparse polynomial countercheck domain",
    )
    require(
        len(results["integral circuit lift counterchecks"]) == 33,
        "complete circuit countercheck domain",
    )
    if not args.quick:
        rational = results["bounded odd-denominator source census"]
        observed = [
            (x["initial_depth"], x["survivors_at_initial_depth"], x["maximum_length"])
            for x in rational
        ]
        require(
            observed == [(10, 3811, 15), (4, 210, 5), (3, 3, 3)],
            "exact bounded rational-source census totals and lifetimes",
        )
    (output / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    checker.check("all explicit mathematical checks", details.passed)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
