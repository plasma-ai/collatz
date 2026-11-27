"""Recompute the complete-return phase and mass certificates for L3732.

Run: uv run --no-sync python
wiki/theory/g1_tower/L3732_complete_return_phase_reversal/evidence/main.py
Dependencies: repository tools, standard library and python-flint (Arb).
Integer convolutions are exact; every grid value and analytic error uses
96-bit Arb intervals. Default coverage includes both negative payments,
the source-9 positive mass difference, first colored moments, and periodic
controls. Allow two minutes, one thread and less than 1 GiB. --quick runs
only the exact algebraic checks and explicitly omits the Haar certificates.
No files are written. The mathematical grid-to-Haar reduction is in the
owning proof; this finite evidence establishes no cofinal H1 estimate.
"""

import json
from collections import Counter, defaultdict
from pathlib import Path

from flint import acb, arb, ctx

from tools import Checker, evidence_parser

CHECKER = Checker()


def require(label, condition):
    CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def orbit(n, length, a=3, c=1):
    result = []
    for _ in range(length):
        if n <= 0:
            raise ValueError("positive orbit required")
        result.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return result


def colored_differences(xs, cut, order):
    coefficients = {(0, 0, 0): 1}
    differences = []
    for _ in range(order):
        new = defaultdict(int)
        for (time, space, color), count in coefficients.items():
            for t, x in enumerate(xs):
                new[time + t, space + x, color + (t >= cut)] += count
        coefficients = new
        ordinary = defaultdict(int)
        for (time, space, _), count in coefficients.items():
            ordinary[time, space] += count
        differences.append(sum(v * v for v in ordinary.values())
                           - sum(v * v for v in coefficients.values()))
    return differences


def periodic_energy(xs, period):
    product = Counter()
    for t, x in enumerate(xs):
        product[t, x] += 1
        product[t + period, x] -= 1
    return 2 + sum(v * v for v in product.values())


def exact_checks():
    require("source 7 first charged order and coefficient",
            colored_differences(orbit(7, 5), 3, 8) == [0] * 7 + [9408])
    require("source 10 first charged order and coefficient",
            colored_differences(orbit(10, 6), 1, 3) == [0, 0, 72])
    require("line control first colored moment",
            colored_differences([1, 2, 3, 4], 2, 2) == [0, 8])
    require("source 9 phase symmetry through order eight",
            colored_differences(orbit(9, 3), 1, 8) == [0] * 8)
    primitive = (5, -6, -2, 2, 1)
    require("source 7 exact cardinality, time and spatial relation",
            sum(primitive) == 0
            and sum(t * z for t, z in enumerate(primitive)) == 0
            and sum(x * z for x, z in zip(orbit(7, 5), primitive)) == 0)
    cylinder_ok = True
    for k in range(21):
        n = 7 + 32 * k
        xs = orbit(n, 5)
        cylinder_ok &= ([x % 2 for x in xs] == [1, 1, 1, 0, 1]
                        and 6 * xs[1] + 2 * xs[2]
                        - (5 * xs[0] + 2 * xs[3] + xs[4]) == (n - 7) // 16)
    require("fixed-source circuit on the tested parity cylinder", cylinder_ok)
    for n, a, c, transient, period in ((10, 3, 1, 4, 2),
                                      (5, 3, -1, 0, 3), (13, 5, 1, 0, 7)):
        bound = 2 + 2 * transient + 2 * period
        require(f"complete periodic energy {bound} at source {n}",
                all(periodic_energy(orbit(n, length, a, c), period) == bound
                    for length in range(transient + period, transient + period + 40)))


def roots(order):
    return [acb(0, 2 * arb.pi() * j / order).exp() for j in range(order)]


def polynomial(coefficients, s):
    value = acb(0)
    for coefficient in reversed(coefficients):
        value = value * s + coefficient
    return value


def square_modulus(z):
    # Multiplication also encloses real balls containing zero.
    return z.real * z.real + z.imag * z.imag


def log_polynomial_error(rows, degree):
    upper = 1 + arb(rows) * rows
    q = (upper.sqrt() - 1) / (upper.sqrt() + 1)
    return 2 * q ** (degree + 1) / ((degree + 1) * (1 - q))


def phase_certificate(case):
    n, cut, length = case["source"], case["N"], case["M"]
    xs = orbit(n, length)
    degree, ms, mu, phase_order = (case[key] for key in
                                  ("J", "time_grid", "space_grid", "phase_grid"))
    require(f"source {n} actual complete-return states", xs == case["states"])
    require(f"source {n} all strict frequency bounds",
            ms > degree * (length - 1)
            and mu > degree * (max(xs) - min(xs)) and phase_order > degree)
    s_values = roots(ms)
    total = arb(0)
    for j in range(mu):
        coefficients = [acb(0, 2 * arb.pi() * ((j * x) % mu) / mu).exp() for x in xs]
        for s in s_values:
            f = polynomial(coefficients[:cut], s)
            b = polynomial(coefficients[cut:], s) * s ** cut
            aa, bb = square_modulus(f), square_modulus(b)
            a_value = 1 + aa + bb
            d_value = (a_value + (a_value * a_value - 4 * aa * bb).sqrt()) / 2
            value = d_value.log() - (1 + square_modulus(f + b)).log()
            if not value.is_finite():
                raise ArithmeticError("nonfinite phase certificate interval")
            total += value
    grid = total / (ms * mu)
    m = arb(min(cut, length - cut))
    rho = m / ((1 + m * m).sqrt() + 1)
    phase_error = 2 * rho ** phase_order / (phase_order * (1 - rho ** phase_order))
    error = 4 * log_polynomial_error(length, degree) + phase_error
    require(f"source {n} certified lower Haar bound", grid - error > arb(case["lower"]))
    required_upper = "-0.02" if n == 10 else "-0.000002"
    require(f"source {n} certified upper Haar bound",
            grid + error < arb(case["upper"]) and grid + error < arb(required_upper))
    print(f"source {n}: grid={grid}; total Haar error={error}", flush=True)


def mass_certificate(case):
    cuts = case["cuts"]
    xs = orbit(case["source"], max(cuts))
    degree, ms, mu = (case[key] for key in ("J", "time_grid", "space_grid"))
    require("source 9 complete prefix",
            case["source"] == 9 and xs == case["states"] and cuts == [11, 14])
    require("source 9 strict frequency bounds",
            ms > degree * (max(cuts) - 1) and mu > degree * (max(xs) - min(xs)))
    s_values = roots(ms)
    totals = {cut: arb(0) for cut in cuts}
    for j in range(mu):
        coefficients = [acb(0, 2 * arb.pi() * ((j * x) % mu) / mu).exp() for x in xs]
        for s in s_values:
            for cut in cuts:
                value = (1 + square_modulus(polynomial(coefficients[:cut], s))).log()
                if not value.is_finite():
                    raise ArithmeticError("nonfinite mass certificate interval")
                totals[cut] += value
    difference = (totals[cuts[1]] - totals[cuts[0]]) / (ms * mu)
    error = sum(2 * log_polynomial_error(cut, degree) for cut in cuts)
    require("source 9 certified full return mass increase",
            difference - error > arb(case["lower_difference"])
            and difference - error > arb("0.08"))
    print(f"source 9: grid difference={difference}; total Haar error={error}", flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    exact_checks()
    if args.quick:
        print("Reduced coverage: all interval Haar certificates omitted.")
    else:
        ctx.prec = 96
        cases = json.loads((Path(__file__).resolve().parent / "assets/returns.json").read_text())
        require("required phase-certificate domain",
                [(c["source"], c["N"], c["M"]) for c in cases["phase_cases"]]
                == [(10, 1, 6), (7, 3, 5)])
        for case in cases["phase_cases"]:
            phase_certificate(case)
        mass_certificate(cases["mass_case"])
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
