"""Matched-power first tests: matched powers and positive physical folds.

Integer cycle and domination checks are exact. Law folds for p=5/4 are
binary64 diagnostics with analytic tail formulas, not interval certificates.
"""

from fractions import Fraction as F
from pathlib import Path
import json
import math

import numpy as np

from stopped_law import exact_law


HERE = Path(__file__).resolve().parent / "output"
HERE.mkdir(exist_ok=True)


def fold(law, p, factor, periods=64):
    q = len(law)
    r = np.arange(q, dtype=np.int64)
    a = r + (r % 2 == 0) * q
    subtotal = 0.0
    for j in range(periods):
        subtotal += factor * float(np.dot(law, (a + 2 * q * j).astype(float) ** -p))
    first_omitted = (a + 2 * q * periods).astype(float)
    integral = factor * float(np.dot(law, first_omitted ** (1 - p))) / (2 * q * (p - 1))
    gap = factor * float(np.dot(law, first_omitted ** -p))
    return subtotal + integral, subtotal + integral + gap


def initial(p, count=4096):
    vals = 2 * np.arange(count, dtype=float) + 1
    subtotal = float(np.sum(vals ** -p))
    a = 2 * count + 1
    low = subtotal + a ** (1 - p) / (2 * (p - 1))
    return low, low + a ** -p


def run_law(p, depth=11):
    base = 2 ** p
    Z = 3 ** (p - 1) / (base - 1)
    law = np.ones(1)
    rows = []
    initial_bounds = initial(p)
    for k in range(1, depth + 1):
        q = 3 ** k
        nxt = np.zeros(q)
        shifted = 3 * np.arange(q // 3, dtype=np.int64) + 1
        inv = 1
        for a in range(1, 121):
            inv = (inv * pow(2, -1, q)) % q
            nxt[(shifted * inv) % q] += law * (base - 1) * base ** -a
        if abs(float(nxt.sum()) - 1) > 1e-12:
            raise AssertionError("law normalization")
        factor = q * Z ** k
        low, high = fold(nxt, p, factor)
        residues = np.arange(q, dtype=np.int64)
        reps = residues + (residues % 2 == 0) * q
        cutoff = math.ceil((k * factor) ** (1 / p))
        head = factor * float(np.dot(nxt[reps <= cutoff], reps[reps <= cutoff].astype(float) ** -p))
        if cutoff >= 2 * q:
            raise AssertionError("head needs more physical periods")
        odd = 2 * np.arange(q, dtype=np.int64) + 1
        cdf_excess = np.cumsum(nxt[odd % q]) - np.arange(1, q + 1) / q
        cdf_max_index = int(np.argmax(cdf_excess))
        row = {"k": k, "trace_low_float": low, "trace_high_float": high,
               "normalized_trace_low": low / Z ** k,
               "normalized_trace_high": high / Z ** k,
               "initial_normalized_upper": initial_bounds[1],
               "max_positive_cdf_excess_float": float(cdf_excess[cdf_max_index]),
               "cdf_excess_at": int(odd[cdf_max_index]),
               "cutoff": cutoff, "head_float": head,
               "head_remainder_upper_float": 1 / k +
               Z ** k * q ** (1 - p) * (1 + 1 / (p - 1)) / 2 ** p,
               "negative_fixed_atom_density_lower": (3 * (1 - 1 / base)) ** k}
        rows.append(row)
        law = nxt
    return {"p": p, "Z": Z, "initial_bounds_float": initial_bounds,
            "omitted_exponent_probability_per_step": base ** -120,
            "rows": rows}


def exact_checks():
    # Matched-power domination to the fourth power is rational for p=5/4.
    checks = 0
    for source in range(1, 4096, 2):
        x, Q, A = source, 1, 1
        old_completion = F(source)
        for _ in range(30):
            z = 3 * x + 1
            a = (z & -z).bit_length() - 1
            x, Q, A = z >> a, Q * 2 ** a, A * 3
            completion = F(Q * x, A)
            if not completion >= old_completion >= source:
                raise AssertionError("positive carry")
            if not completion ** -8 <= completion ** -5:
                raise AssertionError("matched-power domination")
            old_completion = completion
            checks += 1
    # Negative fixed point and the cited ordinary control cycles.
    controls = []
    for coefficient, sign, odds in ((3, -1, (1,)), (3, -1, (5, 7)),
                                    (5, 1, (1, 3))):
        c = F(1)
        for j, x in enumerate(odds):
            z = coefficient * x + sign
            a = (z & -z).bit_length() - 1
            y = z >> a
            if y != odds[(j + 1) % len(odds)]:
                raise AssertionError("accelerated control cycle")
            c *= F(coefficient, 2 ** a)
        controls.append({"coefficient": coefficient, "sign": sign,
                         "odd_cycle": odds, "clock": str(c)})
    # Exact integer certificates: Z_(5/4)<1, full L^r strategy impossible
    # for every r>1 (3/2)^(5r/4) > 3 whenever r >= 4.
    if not F(13161, 10000) ** 4 > 3 or not F(23784, 10000) ** 4 < 32:
        raise AssertionError("root enclosures")
    if not F(13161, 13784) < 1:
        raise AssertionError("subcritical mean")
    if not F(3, 2) ** 5 > 3:
        raise AssertionError("negative-cycle r=4 obstruction")
    # Rational geometric base b=5/2: p*=log_2(b) lies between 5/4 and 4/3.
    if not F(5, 2) ** 4 > 32 or not F(5, 2) ** 3 < 16:
        raise AssertionError("p-star interval")
    # Its input entropy exceeds log 3 exactly when 3125>2916.
    if not 3125 > 2916:
        raise AssertionError("p-star entropy certificate")
    if not 5 ** 7 > 2 ** 16 or not 25 * 2 ** 7 > 3 ** 7:
        raise AssertionError("five-map supercritical mean certificate")
    law = exact_law(F(5, 2), 3)
    cdf = sum(law[x % 27] for x in range(1, 18, 2))
    if cdf != F(142297925104, 423855222609) or cdf <= F(1, 3):
        raise AssertionError("positive cumulative-domination counterexample")
    critical = exact_law(4, 6)
    critical_cdf = sum(critical[x % 729] for x in range(1, 162, 2))
    if not critical_cdf > F(1, 9):
        raise AssertionError("critical cumulative-domination counterexample")
    # Scalar weighted-kernel sublevel set is not invariant: q=3^7,
    # a1=101, a2=2q-1. These certificates prove the mixture construction.
    if not 101 ** 4 < 729 ** 3:
        raise AssertionError("first atom above scalar threshold")
    if not F(29, 20) ** 3 > 3:
        raise AssertionError("Z-star below 29/30")
    if not F(303, 304) ** 2 > F(29, 30):
        raise AssertionError("all mixture loss ratios exceed Z-star")
    return {"matched_power_source_steps": checks, "controls": controls,
            "p_star_cdf_counterexample": {"base": "5/2", "k": 3,
                "last_positive_odd": 17, "cdf": str(cdf),
                "uniform_cdf": "1/3", "excess": str(cdf-F(1, 3))},
            "critical_cdf_counterexample": {"base": 4, "k": 6,
                "last_positive_odd": 161, "cdf": str(critical_cdf),
                "uniform_cdf": "1/9", "excess": str(critical_cdf-F(1, 9))},
            "scalar_invariant_counterexample": {"q": 2187, "a1": 101,
                "a2": 4373, "Z_upper": "29/30",
                "loss_ratio_lower": str(F(303, 304)**2)},
            "large_endpoint_carry_ratios": [str(F(3*x, 3*x+1))
                                            for x in (1, 101, 10001, 1000001)]}


if __name__ == "__main__":
    result = {"exact": exact_checks(),
              "laws": [run_law(p) for p in (1.25, math.log2(2.5), 2.0)]}
    (HERE / "press_positive.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
