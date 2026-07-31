#!/usr/bin/env python3
"""Reconstruct L588's full envelope using an independent logarithm series."""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F


J_STAR = 137_528_045_312
X_WORD = 8_320_000_000_000_000_000_000
X_SHARP = 4_400_000_000_000_000_000_000
K_CORNER = 205_632_218_873_398_596_256
A_CORNER = 325_919_355_854_421_968_365
T_ODD = 11_235_001_691_093_021_257_303
M = F(1) + F(6, 10**12)


def sci(value: F) -> str:
    with localcontext() as context:
        context.prec = 18
        return f"{Decimal(value.numerator) / Decimal(value.denominator):.12E}"


def atanh_log_bounds(x: F, terms: int = 120) -> tuple[F, F]:
    """Bounds for log((1+x)/(1-x)) from its odd-power atanh series."""
    total = F(0)
    power = x
    square = x * x
    for n in range(terms):
        total += power / (2 * n + 1)
        power *= square
    tail = power / (2 * terms + 1) / (1 - square)
    return 2 * total, 2 * (total + tail)


def alpha_bounds() -> tuple[tuple[F, F], tuple[F, F]]:
    # log 2 = 2 atanh(1/3), log(3/2) = 2 atanh(1/5).
    ln2 = atanh_log_bounds(F(1, 3))
    ln15 = atanh_log_bounds(F(1, 5))
    alpha = (F(1) + ln15[0] / ln2[1], F(1) + ln15[1] / ln2[0])
    return ln2, alpha


def interval_cf(interval: tuple[F, F], count: int) -> tuple[list[int], list[int], list[int]]:
    lo, hi = interval
    terms: list[int] = []
    ps: list[int] = []
    qs: list[int] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for index in range(count):
        a_lo = lo.numerator // lo.denominator
        a_hi = hi.numerator // hi.denominator
        if a_lo != a_hi:
            raise ArithmeticError(f"continued-fraction interval straddles at {index}")
        a = a_lo
        p, q = a * pm1 + pm2, a * qm1 + qm2
        terms.append(a)
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        lo, hi = lo - a, hi - a
        if not 0 < lo <= hi:
            raise ArithmeticError(f"nonpositive CF remainder at {index}")
        lo, hi = 1 / hi, 1 / lo
    return terms, ps, qs


def ladder_rows(
    terms: list[int],
    ps: list[int],
    qs: list[int],
    alpha: tuple[F, F],
    ln2_lo: F,
) -> list[tuple[int, int, int, int, F, F]]:
    """Return (q,p,next_q,lower_q,error_lower,envelope_upper)."""
    rows: list[tuple[int, int, int, int, F, F]] = []
    n = 1
    while True:
        lower_q, lower_p = qs[n + 1], ps[n + 1]
        if lower_q * alpha[0] - lower_p <= 0:
            raise ArithmeticError(f"lower sign failed at q={lower_q}")
        for k in range(terms[n + 2]):
            q = qs[n] + k * lower_q
            p = ps[n] + k * lower_p
            next_q = q + lower_q
            next_p = p + lower_p
            if q >= J_STAR:
                return rows
            if next_q > J_STAR:
                raise ArithmeticError("horizon falls inside a semiconvergent stretch")
            if abs(p * lower_q - lower_p * q) != 1:
                raise ArithmeticError(f"non-unimodular row q={q}")
            d_lo = p - q * alpha[1]
            next_d_lo = next_p - next_q * alpha[1]
            if not (d_lo > 0 and next_d_lo > 0):
                raise ArithmeticError(f"upper sign failed at q={q}")
            envelope = F(next_q - 1, 3) * M / (d_lo * ln2_lo)
            rows.append((q, p, next_q, lower_q, d_lo, envelope))
            if next_q == J_STAR:
                return rows
        n += 2


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=["include-horizon"],
        help="incorrectly include j=J in the proper-prefix envelope",
    )
    args = parser.parse_args()
    failures: list[str] = []

    ln2, alpha = alpha_bounds()
    terms, ps, qs = interval_cf(alpha, 50)
    rows = ladder_rows(terms, ps, qs, alpha, ln2[0])

    checks = {
        "log_width": alpha[1] - alpha[0] < F(1, 10**100),
        "q23": qs[23] == J_STAR and ps[23] == 217_976_794_617,
        "q43_p43": qs[43] == K_CORNER and ps[43] == A_CORNER,
        "row_count": len(rows) == 44,
        "partition": rows[0][0] == 1
        and all(rows[i][2] == rows[i + 1][0] for i in range(len(rows) - 1))
        and rows[-1][2] == J_STAR,
    }

    worst = max(rows, key=lambda row: row[5])
    carry_word = 1 / (1 - F(J_STAR - 2, 3 * X_WORD))
    carry_sharp = 1 / (1 - F(J_STAR - 2, 3 * X_SHARP))
    refined = max(
        F(q, 3) * carry_sharp / (d_lo * ln2[0])
        for q, _p, _next_q, _lower_q, d_lo, _envelope in rows
    )
    horizon_error = ps[23] - J_STAR * alpha[1]
    horizon_envelope = F(J_STAR, 3) * M / (horizon_error * ln2[0])
    claimed_max = (
        max(worst[5], horizon_envelope)
        if args.control == "include-horizon"
        else worst[5]
    )

    checks.update(
        {
            "worst_row": (worst[0], worst[2]) == (72_057_431_991, J_STAR),
            "carry_word": carry_word < M,
            "carry_sharp": carry_sharp < F(1) + F(11, 10**12),
            "theta_display_bound": worst[5] < 83_185_621_513 * 10**11,
            "proper_prefix_below_floor": claimed_max < X_WORD,
            "margin": X_WORD - worst[5] > 14_378 * 10**14,
            "refined_bound": refined < 43_585 * 10**17,
            "improvement": worst[5] / refined > F(19_085_893, 10_000_000),
            "horizon_obstruction": horizon_envelope > T_ODD,
            "horizon_scale": 51_012 * 10**18 < horizon_envelope < 51_013 * 10**18,
        }
    )
    for name, result in checks.items():
        if not result:
            failures.append(name)

    print(f"CONTROL={args.control or 'none'}")
    print(f"CF_Q23_P23={qs[23]},{ps[23]}")
    print(f"CF_Q43_P43={qs[43]},{ps[43]}")
    print(f"LADDER_ROWS={len(rows)}")
    print(f"THETA_STAR_UPPER={sci(worst[5])} ROW=[{worst[0]},{worst[2]})")
    print(f"THETA_REFINED_UPPER={sci(refined)}")
    print(f"HORIZON_ENVELOPE={sci(horizon_envelope)}")
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    for failure in failures:
        print(f"FAIL={failure}")
    print(f"VERDICT={'PASS' if not failures else 'FAIL'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
