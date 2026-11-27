"""Author checks: unequal clocks, signed bound, and formal completion matching.

Exact Fractions check the identity; Decimal logs only illustrate separations.
No divergent ordinary source, completion supplier or coverage is asserted.
"""

import json
import random
from decimal import Decimal, localcontext
from fractions import Fraction as F

from .common import OUT, need


def trace(n, length, q=3, sign=1):
    out = [n]
    for _ in range(length):
        n = (q * n + sign) // 2 if n % 2 else n // 2
        out.append(n)
    return out


def product(xs, q, sign):
    ans = F(1)
    for x in xs[:-1]:
        ans *= 1 + F(sign, 2 * (q - 1) * x + sign)
    return ans


def data(word, q=3, sign=1):
    carry = 0
    for i, bit in enumerate(word):
        if bit == "1":
            carry = q * carry + sign * 2**i
    return (len(word), word.count("1"), carry)


def ln(x):
    return (Decimal(x.numerator) / Decimal(x.denominator)).ln()


def main():
    rng = random.Random(46034640)
    out = {"scope": "Finite identity checks, not ordinary infinite realization."}
    checked = {}
    for q, sign in ((3, 1), (3, -1), (5, 1)):
        count = 0
        for _ in range(160):
            e, r = (rng.randrange(1, 70), rng.randrange(1, 70))
            xs = trace(rng.randrange(2**40, 2**50), e, q, sign)
            ys = trace(rng.randrange(2**40, 2**50), r, q, sign)
            a = F(q) ** rng.randrange(-3, 6) / 206
            ap = F(q) ** rng.randrange(-3, 6) / 206
            us = [2 * (q - 1) * x + sign for x in xs]
            vs = [2 * (q - 1) * y + sign for y in ys]
            c = vs[0] - a * us[0]
            cp = vs[-1] - ap * us[-1]
            delta = sum(y % 2 for y in ys[:-1]) - sum(x % 2 for x in xs[:-1])
            left = ap + cp / us[-1]
            right = (
                F(q) ** delta
                * F(2) ** (e - r)
                * (a + c / us[0])
                * product(ys, q, sign)
                / product(xs, q, sign)
            )
            need(left == right, "rigidity.main: left == right")
            bound = abs(c) / min(a * us[0], vs[0]) + abs(cp) / min(ap * us[-1], vs[-1])
            bound += sum(F(1, min(u, u + sign)) for u in us[:-1])
            bound += sum(F(1, min(v, v + sign)) for v in vs[:-1])
            ratio = ap / (a * F(q) ** delta * F(2) ** (e - r))
            elementary_separation = abs(ratio - 1) / max(ratio, 1)
            need(
                elementary_separation <= bound,
                "rigidity.main: elementary_separation <= bound",
            )
            count += 1
        checked[f"{q}x{sign:+}"] = count
    out["exact_unequal_clock_identity_checks"] = checked
    with localcontext() as ctx:
        ctx.prec = 70
        need(
            2 * F(1, 3) > F(1, 2),
            "signed error exceeds claimed bound by rational logarithm lower bound",
        )
        need(
            2000 * F(1, 4) > 256,
            "repeating error exceeds summability bound by rational logarithm lower bound",
        )
        E = 2 * ln(F(3, 2))
        claimed = F(2, 4)
        corrected = F(2, 2)
        need(E > Decimal(1) / 2, "rigidity.main: E > Decimal(1) / 2")
        need(E < 1, "rigidity.main: E < 1")
        out["signed_bound_counterexample"] = {
            "n": 1,
            "m": 1,
            "L": 2,
            "beta": 0,
            "M": 1,
            "E": str(E),
            "claimed": str(claimed),
            "corrected": str(corrected),
        }
        cyclic_E = 2000 * ln(F(4, 3))
        need(cyclic_E > 500, "rigidity.main: cyclic_E > 500 > 256")
        out["repeating_segment_counterexample"] = {
            "map": "3x+1",
            "n": 1,
            "m": 1,
            "periods_per_orbit": 1000,
            "L": 4000,
            "beta": 0,
            "M": 1,
            "E": str(cyclic_E),
            "claimed_summability_bound": 256,
            "valid_length_bound": 1000,
        }
        R0, R1 = (F(9, 10), F(11, 10))
        eps0, eps1 = (F(1, 10), F(1, 10))
        actual = abs(R1 / R0 - 1)
        claimed = eps0 + eps1 + eps0 * eps1
        need(actual > claimed, "rigidity.main: actual > claimed")
        out["relative_error_algebra_counterexample"] = {
            "actual": str(actual),
            "claimed": str(claimed),
            "repaired": str((eps0 + eps1) / (1 - eps0)),
        }
        out["near_coincidences"] = []
        for ell, k in ((84, 53), (485, 306), (1054, 665)):
            rational = F(3**k, 2**ell)
            exact_lower = abs(rational - 1) / max(rational, 1)
            logsep = abs(ln(rational))
            need(
                logsep
                >= Decimal(exact_lower.numerator) / Decimal(exact_lower.denominator),
                "rigidity.main: logsep >= Decimal(exact_lower.numerator) / Decimal(exact_lower.denominator)",
            )
            out["near_coincidences"].append(
                {
                    "l": ell,
                    "k": k,
                    "log_separation": str(logsep),
                    "rational_lower": str(exact_lower),
                }
            )
    B = "111111111111010010101001001110111000"
    U = "11110111000"
    lb, ob, cb = data(B)
    lu, ou, cu = data(U)
    need(cu == 17 * (3**ou - 2**lu), "rigidity.main: cu == 17 * (3 ** ou - 2 ** lu)")
    gamma = F(9, 206) * F(3**ob, 2**lb)
    n = F(10**20)
    xb = F(3**ob * n + cb, 2**lb)
    m = -17 + F(9, 206) * (xb + 17)
    kappa_n = F(xb + 17, F(3**ob, 2**lb))
    kappa_m = m + 17
    need(kappa_m == gamma * kappa_n, "rigidity.main: kappa_m == gamma * kappa_n")
    need(0 < m < n, "rigidity.main: 0 < m < n")
    rational_source = F(-17 * 2**lb - cb, 3**ob)
    need(rational_source == F(-30859, 2187), "unique literal 2-adic original source")
    out["class206_formal_matching"] = {
        "input": "B U^infinity",
        "output": "U^infinity",
        "period": U,
        "multiplier": str(F(3**ou, 2**lu)),
        "gamma": str(gamma),
        "unique_2adic_input": str(rational_source),
        "unique_2adic_output": "-17",
        "conclusion": "Exact formal real matching; no positive ordinary infinite realization.",
    }
    x0 = F(1000)
    a0 = F(3**12, 206)
    y0 = a0 * (x0 + 5) - 17
    kx = x0 + 5
    ky = y0 + 17
    need(ky == a0 * kx, "rigidity.main: ky == a0 * kx")
    rows = []
    for k in range(12):
        x = F(9, 8) ** (11 * k) * (x0 + 5) - 5
        y = F(2187, 2048) ** (3 * k) * (y0 + 17) - 17
        a = F(3) ** (12 - k) / 206
        c = x - (y + 1) / a
        need(
            c == -5 + F(3296, 3**12) * 3**k,
            "rigidity.main: c == -5 + F(3296, 3 ** 12) * 3 ** k",
        )
        rows.append({"k": k, "c": str(c)})
    out["matched_unbounded_pole_formal_countercontrol"] = rows
    target = OUT / "rigidity.json"
    target.write_text(json.dumps(out, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in out.items()
                if k
                not in (
                    "near_coincidences",
                    "matched_unbounded_pole_formal_countercontrol",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
