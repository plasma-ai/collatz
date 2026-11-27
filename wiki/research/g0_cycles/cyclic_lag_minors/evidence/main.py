"""Exact evidence for the cyclic-lag-minor constructions and their limits.

Default coverage includes all retained finite searches. --quick retains every
named witness, clearing, native control, local-lift certificate and elementary
identity check, but omits the larger row censuses. Integer/Fraction arithmetic
decides the obligations; decimal output is descriptive only. No external data,
cached success, private path, numerical library, or independent review is used.
"""

from __future__ import annotations

import contextlib
import io
import json
import runpy
import sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

from arithmetic import N, contexts, cycle, det, tri, v
from canonical_cuts import all_cuts, checks as cut_checks, run as cut_windows
from certificates import certificate, slope_elimination
from context_cofactors import block_data, primitive_cofactor, run as cofactor_search
from cut_triangles import run as cut_triangle_search
from directional_series import census_one, coeffs, detailed, future, past, shared_past
from fixed_divisors import run as fixed_windows
from identity_checks import (
    local_minimum_selection,
    normalization_checks,
    residual_counterexample,
)
from minor_windows import FAMILIES, L2171, run as raw_windows
from shared_blocks import run as shared_search
from unequal_cofactors import run as unequal_search


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def captured(function, *args, **kwargs):
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        function(*args, **kwargs)
    return stream.getvalue()


def records(text):
    return [json.loads(line) for line in text.splitlines() if line.startswith("{")]


def calibrations():
    for word, divisor, scaled_span in (([1, 1, 3], 3, 30), ([1, 3], 1, 6)):
        _, _, labels = cycle(word)
        q = labels[0].denominator
        divisors = []
        for i, j in combinations(range(len(word)), 2):
            length, _, weight = contexts(word, i, j)
            factor = 3**length * 2**weight
            require(
                int(q * (labels[i] - labels[j])) % factor == 0,
                "every rational phase-pair divisor",
            )
            divisors.append(factor)
        require(
            max(divisors) == divisor and q * (max(labels) - min(labels)) == scaled_span,
            "calibrated divisor and scaled span",
        )
    d, s, x = cycle([1, 1, 3])
    theta = tri(x, [0, 1, 2], 1)
    require(
        (d, s, theta, N(theta), N(25 * theta)) == (5, 19, F(-684, 25), F(19, 25), 19),
        "19/5 calibration",
    )
    d, s, y = cycle([1, 3])
    require(
        (d, s, N(y[1] - y[0]), N(7 * (y[1] - y[0]))) == (7, 5, F(1, 7), 1),
        "5/7 calibration",
    )
    g, ds = all_cuts([1, 1, 3], [0, 1, 2], [(), (0,), (1,)], check=True)
    require(g == 19 and ds == {0: 19, 1: 1, 2: 1}, "canonical cut calibration")
    for n, q in enumerate((101, 2021, 8388581, 576460752303423461), 1):
        word = [1, 1, 3 + 2 * 3 ** (n - 1)]
        d, s, y = cycle(word)
        require(d == q and s == 19 and y[0].denominator == q, "perturbed denominator")
        require(
            all(v((a - b).numerator, 3) >= n for a, b in zip(x, y)), "local agreement"
        )
        g, _ = all_cuts(word, [0, 1, 2], [(), (0,), (1,)], check=True)
        gq, _ = all_cuts(word, [0, 1, 2], [(), (0,), (1,)], offset=q, check=True)
        theta = tri(y, [0, 1, 2], 1)
        require(g == gq == 19, "perturbation fixed divisor")
        require(
            N(q * q * theta / gq) == q * q * F(g, gq) * N(theta / g) >= 1,
            "forcing charge",
        )
    lift = [695]
    for a in (1, 1, 3):
        value = 3 * lift[-1] + 1
        require(v(value, 2) == a, "exact lift exponent")
        lift.append(value >> a)
    require(lift == [695, 1043, 1565, 587] and lift[-1] - lift[0] == -108, "open lift")


NATIVE = (
    ("minus5", [1, 2], 3, -1),
    ("minus17", [1, 1, 1, 2, 1, 1, 4], 3, -1),
    ("negative5", [1, 2], 3, 1),
    ("negative17", [1, 1, 1, 2, 1, 1, 4], 3, 1),
    ("five13", [1, 1, 5], 5, 1),
    ("five17", [1, 3, 3], 5, 1),
    ("offset5", [1, 1, 3], 3, 5),
    ("offset7", [1, 3], 3, 7),
    ("offset59", [1, 2, 1, 2, 1, 3], 3, 59),
)


def native_controls():
    for name, word, mult, offset in NATIVE:
        _, _, x = cycle(word, mult, offset)
        require(all(y.denominator == 1 for y in x), "ordinary native cycle")
        for i, j in combinations(range(len(word)), 2):
            length, _, weight = contexts(word, i, j)
            require(
                int(x[i] - x[j]) % (mult**length * 2**weight) == 0,
                "native pair divisor",
            )
        for i in range(len(word)):
            for length in range(1, 25):
                p, t = past(word, i, length, mult, offset)
                require(x[i] == p + t * x[(i - length) % len(word)], "native past")
                p, t = future(word, i, length, mult, offset)
                require(x[i] == p + t * x[(i + length) % len(word)], "native future")
        data = records(captured(cut_windows, word, name, mult, offset, ("cyc",)))
        require(all(row["success"] == 0 for row in data), "native all-cut floors")
    # The short native cycles need not supply nonzero four-row cofactors.
    # Ten longer ordinary offset cycles supply a substantive nonzero test.
    tested = nonzero = 0
    for offset, seed, length in (
        (61, 235, 41),
        (29, 7055, 41),
        (29, 3811, 41),
        (23, 41, 26),
        (49, 25, 22),
        (17, 23, 18),
        (53, 103, 17),
        (5, 347, 17),
        (5, 187, 17),
        (55, 41, 16),
    ):
        orbit, word, current = [], [], seed
        while current not in orbit and len(orbit) < 10000:
            orbit.append(current)
            e = v(3 * current + offset, 2)
            word.append(e)
            current = (3 * current + offset) >> e
        require(
            current == seed and len(word) == length and min(orbit) == seed,
            "long control",
        )
        report = records(captured(cofactor_search, word, str(offset), 3, offset, 8))[-1]
        require(report["stats"].get("subunit", 0) == 0, "ordinary cofactor floor")
        tested += report["stats"]["tested"]
        nonzero += report["stats"].get("nonzero", 0)
    require((tested, nonzero) == (5618, 151), "long control coverage")


def selected_certificates():
    rows, coeff = [25, 259, 265, 271], [-57, 20, -8, 45]
    _, _, x = cycle(L2171)
    q = x[0].denominator
    require(
        len(L2171) == 306
        and sum(L2171) == 485
        and q == 2**485 - 3**306
        and len(set(x)) == 306
        and min(x) > 1
        and min(range(306), key=lambda i: x[i]) == 252,
        "literal closed control and designated minimum",
    )
    past_data = [block_data(L2171, i - 9, 9) for i in (252, 253, 255, 259)]
    future_data = [block_data(L2171, i, 9) for i in (252, 253, 255, 259)]
    common_power = max(e for _, e in past_data)
    unequal_a, _ = primitive_cofactor(
        [
            [1, b << (common_power - f), c]
            for (b, f), (c, _) in zip(past_data, future_data)
        ]
    )
    require(
        unequal_a == [-483985422, 598815343, -109667682, -5162239],
        "unequal-weight primitive coefficients",
    )
    for forcing in (1, q, -1):
        _, _, y = cycle(L2171, 3, forcing)
        b = [block_data(L2171, i - 3, 3)[0] for i in rows]
        c = [block_data(L2171, i, 8)[0] for i in rows]
        a, g = primitive_cofactor([[1, bb, cc] for bb, cc in zip(b, c)])
        require(a == coeff and g == 160, "primitive cofactor")
        aa, gg = primitive_cofactor(
            [[1, forcing * bb, forcing * cc] for bb, cc in zip(b, c)]
        )
        require(aa == coeff and gg == forcing**2 * g, "changed forcing gcd")
        j = det([[1, y[(i - 3) % 306], y[i], y[(i + 8) % 306]] for i in rows])
        value = sum(a * y[i] for a, i in zip(coeff, rows))
        require(value == -F(3**3 * 2**9, forcing**2 * g) * j, "selected minor identity")
        if forcing == q:
            require(N(value) >= 1 and N(j) >= 1, "homogeneous clearing floors")
    a = records(captured(certificate, rows, coeff, 12, 17, 3000, "equal", 3, 8))[0]
    b = records(
        captured(
            certificate,
            [252, 253, 255, 259],
            [-483985422, 598815343, -109667682, -5162239],
            11,
            9,
            5000,
            "unequal",
            9,
            9,
            future_parity=True,
        )
    )[0]
    require(F(a["affine_upper"]) < 1 and F(a["span_upper"]) < 1, "equal height")
    require(F(b["affine_upper"]) == F(3219891617, 3439853568) < 1, "unequal height")
    require(
        a["local_minimum"] == 3639550989010292687592927908168966960575,
        "equal ordinary local lift",
    )
    require(
        b["local_minimum"] == 1787131327 and b["local_lift_norm"] == "61471",
        "unequal ordinary local lift",
    )
    # The literal short certificate is independent of a claimed cyclic closure.
    require(
        b["local_word"]
        == [2, 2, 2, 4, 3, 2, 1, 5, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1],
        "short finite word",
    )


def signature_witness():
    _, _, x = cycle(L2171)
    actual, floors = [], []
    for rows in ((256, 262, 266), (261, 262, 266)):
        c, e = coeffs(L2171, rows, 5)
        require(
            c == (130, -76, -54) and e == 6 and shared_past(L2171, rows) == 3,
            "same local signature",
        )
        z = sum(a * x[i] for a, i in zip(c, rows))
        floor = max(
            min(
                v(c[j], 3) + v((x[rows[j]] - x[rows[k]]).numerator, 3)
                for j in range(3)
                if j != k
            )
            for k in range(3)
        )
        floors.append(floor)
        actual.append(v(z.numerator, 3))
    require(
        actual == [9, 3] and floors == [6, 3], "extra digits not forced by signature"
    )


def full_censuses():
    # Finite counts are checked from freshly computed records, never logs.
    data = records(
        captured(
            runpy.run_path, str(HERE / "util/all_triangles.py"), run_name="__main__"
        )
    )
    data = [r for r in data if r["scope"] == "all"]
    require(
        [(r["count"], r["count"] - r["zero"], r["success"]) for r in data]
        == [(4728720, 3464669, 0), (4728720, 4413354, 0), (4728720, 4646623, 0)],
        "all raw triangles",
    )
    print("  raw triangle census complete", flush=True)
    data = records(
        captured(
            runpy.run_path,
            str(HERE / "util/all_fixed_triangles.py"),
            run_name="__main__",
        )
    )
    data = [r for r in data if r.get("complete") and r["name"] == "L2171"]
    require(
        [(r["count"], r["improved"], r["success"]) for r in data]
        == [(4728720, 583116, 0), (4728720, 457670, 0), (4728720, 356360, 0)],
        "all one-cut triangles",
    )
    require(
        [r["largest_divisor"] for r in data] == [49170061, 16347695, 5428069],
        "largest one-cut divisors",
    )
    print("  one-cut triangle census complete", flush=True)
    data = records(captured(cut_triangle_search))
    data = [r for r in data if "lag" in r]
    require(
        [(r["count"], r["nonzero"], r["success"]) for r in data]
        == [(34222, 24111, 0), (34222, 30084, 0), (34222, 32150, 0), (34222, 33784, 1)],
        "all-cut subset",
    )
    require(
        [r["improved"] for r in data] == [9149, 8192, 8207, 8738],
        "all-cut improvements",
    )
    print("  all-cut subset complete", flush=True)
    data = records(captured(cut_windows, L2171, "L2171"))
    require(
        (
            sum(r["count"] for r in data),
            sum(r["nonzero"] for r in data),
            sum(r["improved_over_open"] for r in data),
            sum(r["success"] for r in data),
        )
        == (8951, 5896, 1574, 0),
        "canonical degree-one/two windows",
    )
    data = records(captured(cofactor_search, L2171, "L2171"))[-1]["stats"]
    require(
        (
            data["tested"],
            data["context_rank_low"],
            data["zero"],
            data["nonzero"],
            data["subunit"],
            data["structural_cert"],
            data["actual_digit_cert"],
        )
        == (300108, 124956, 15138, 160014, 16, 0, 11),
        "equal-weight row census",
    )
    print("  equal-weight census complete", flush=True)
    data = records(captured(unequal_search))[-1]["stats"]
    require(
        (
            data["tested"],
            data["context_rank_low"],
            data["zero"],
            data["nonzero"],
            data["subunit"],
            data["structural_cert"],
            data["affine_height_cert"],
        )
        == (232656, 2821, 3593, 226242, 166, 0, 6),
        "unequal-weight row census",
    )
    print("  unequal-weight census complete", flush=True)
    data = records(captured(slope_elimination))[-1]
    require(
        data["slope_elimination"]
        == {"tested": 3168, "nonzero": 2788, "zero": 378, "rank_low": 2}
        and data["best"]["norm"] == "1",
        "slope-elimination census",
    )
    data = records(captured(census_one, L2171, "L2171", range(3, 9)))
    require(
        [r["count"] for r in data] == [51678, 76562, 83857, 85739, 67927, 60781]
        and [r["zero"] for r in data] == [20, 54, 81, 107, 126, 150]
        and [r["raw_success"] for r in data] == [0, 0, 1, 2, 2, 2]
        and [r["normalized_success"] for r in data] == [0, 0, 1, 2, 2, 2],
        "rotation census",
    )
    data = records(captured(shared_search, L2171, "L2171", range(1, 33)))
    require(
        all(r["small_residuals"] == 0 for r in data), "shared-block residual census"
    )
    fams = {k: c for k, c in FAMILIES.items() if k.startswith(("T", "B", "V", "C"))}
    data = records(captured(fixed_windows, L2171, "L2171", fams=fams))
    require(all(r["success"] == 0 for r in data), "open fixed-divisor windows")
    with contextlib.redirect_stdout(io.StringIO()):
        raw = raw_windows("L2171", L2171)
    require(all(r[3] == 0 for r in raw.values()), "raw declared windows")
    captured(detailed)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ("calibrations, perturbations and open lift", calibrations),
        ("canonical cuts and cyclic evaluation", cut_checks),
        ("quadratic content versus Newton values", normalization_checks),
        ("minimum-anchored local windows", local_minimum_selection),
        ("multiple-switch counterexample", residual_counterexample),
        ("rotation-signature counterexample", signature_witness),
        ("selected minors, prefix bounds and ordinary lifts", selected_certificates),
        ("native and long ordinary controls", native_controls),
    ]
    if not args.quick:
        checks.append(("complete declared finite censuses", full_censuses))
    else:
        print(
            "QUICK: larger row censuses omitted; all named certificates and controls retained.",
            flush=True,
        )
    for name, function in checks:
        print("Checking " + name + " ...", flush=True)
        try:
            function()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
