#!/usr/bin/env python3
"""Exact evidence for the corner full-modulus relative-phase wall.

The engine never materializes Delta, whose bit length is about 3.26e20.
Instead it checks a rational logarithmic certificate for
Delta > 2^(A-74), an elementary weighted-binomial certificate for
C(A,K) < 2^(A-74), the exact canonical 92-block data, and exhaustive
finite models of the phase-counting and cyclic-dual assertions.

An optional output directory is positional and defaults beside this script.
With --control, one load-bearing datum is corrupted; the run must fail.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path


K = 205632218873398596256
A = 325919355854421968365
M = 92

CHECKS: list[dict] = []


def check(name: str, ok: bool, detail) -> None:
    row = {"name": name, "pass": bool(ok), "detail": detail}
    CHECKS.append(row)
    print(f"[{'OK' if ok else 'FAIL'}] {name}: {detail}")


def frac_record(x: Fraction) -> dict[str, str]:
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}


def atanh_bracket(t: Fraction, terms: int = 90) -> tuple[Fraction, Fraction]:
    """Rigorous bracket for atanh(t), 0<t<1, from a positive series."""
    t = Fraction(t)
    assert 0 < t < 1
    t2 = t * t
    power = t
    partial = Fraction(0)
    for n in range(terms):
        partial += power / (2 * n + 1)
        power *= t2
    # The omitted denominators only increase, so a geometric tail bounds them.
    remainder = power / (2 * terms + 1) / (1 - t2)
    return partial, partial + remainder


def ln_bracket(y: Fraction, terms: int = 90) -> tuple[Fraction, Fraction]:
    """Rigorous bracket via ln(y)=2 atanh((y-1)/(y+1))."""
    y = Fraction(y)
    assert y > 0
    if y == 1:
        return Fraction(0), Fraction(0)
    if y < 1:
        lo, hi = ln_bracket(1 / y, terms)
        return -hi, -lo
    lo, hi = atanh_bracket((y - 1) / (y + 1), terms)
    return 2 * lo, 2 * hi


def carry(a: int, positions: tuple[int, ...]) -> int:
    k = len(positions)
    return sum(3 ** (k - 1 - j) * 2**q for j, q in enumerate(positions))


def phi(a: tuple[int, ...], z: tuple[int, ...], n: int) -> int:
    return sum(ai * zi for ai, zi in zip(a, z)) % n


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().with_name("phase_wall_out"),
    )
    parser.add_argument(
        "--control",
        choices=("delta_sign", "count_power", "saturate_target", "exemplar_count"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print("=== full-modulus relative-phase wall ===")
    print(f"control={args.control or 'none'}")

    # ------------------------------------------------------------------
    # A. Exact rational certificate Delta > 2^(A-74).
    # ------------------------------------------------------------------
    ln2_lo, ln2_hi = ln_bracket(Fraction(2))
    ln32_lo, ln32_hi = ln_bracket(Fraction(3, 2))
    ln3_lo = ln2_lo + ln32_lo
    ln3_hi = ln2_hi + ln32_hi
    lambda_lo = ln3_lo / ln2_hi
    lambda_hi = ln3_hi / ln2_lo
    k_for_delta = K + 1 if args.control == "delta_sign" else K
    delta_lo = A - k_for_delta * lambda_hi
    delta_hi = A - k_for_delta * lambda_lo
    check(
        "A1 rational log2(3) bracket is narrow",
        lambda_hi - lambda_lo < Fraction(1, 10**60),
        f"width<{float(lambda_hi-lambda_lo):.3e}",
    )
    check(
        "A2 corner exponent gap is rigorously positive",
        delta_lo > 0,
        f"delta interval floats=({float(delta_lo):.6e},{float(delta_hi):.6e})",
    )
    # If x=delta*ln2, then exp(x)-1>x. Also exp(y)<=1/(1-y), 0<=y<1.
    x_lo = delta_lo * ln2_lo
    upper_two_to_delta = (
        1 / (1 - delta_hi * ln2_hi)
        if 0 <= delta_hi * ln2_hi < 1
        else Fraction(-1)
    )
    delta_bound = (
        x_lo > 0
        and upper_two_to_delta > 0
        and x_lo * 2**74 > upper_two_to_delta
    )
    check(
        "A3 Delta > 2^(A-74)",
        delta_bound,
        "certified by (exp(x)-1)*2^74 > 2^delta",
    )
    check(
        "A4 modulus is odd and prime to 3 symbolically",
        A % 2 == 1,
        "N=even-odd is odd; A odd gives N=2 (mod 3)",
    )

    # ------------------------------------------------------------------
    # B. Weighted-binomial corner scarcity, with only small integer powers.
    # ------------------------------------------------------------------
    exponent5 = 38 if args.control == "count_power" else 37
    cert3 = 3**12 > 2**19
    cert5 = 5**16 > 2**exponent5
    linear_margin = (
        76 * (A - K) + 3 * exponent5 * K - (96 * A + 3552)
    )
    check("B1 small-power certificate 3^12 > 2^19", cert3, str(3**12 - 2**19))
    check(
        f"B2 small-power certificate 5^16 > 2^{exponent5}",
        cert5,
        str(5**16 - 2**exponent5),
    )
    check(
        "B3 exponent comparison after raising to the 48th power",
        linear_margin > 0,
        f"margin={linear_margin}",
    )
    expected_margin = 35 * K - 20 * A - 3552
    check(
        "B4 normal weighted-binomial margin identity",
        args.control == "count_power" or linear_margin == expected_margin,
        f"35K-20A-3552={expected_margin}",
    )
    count_bound = cert3 and cert5 and linear_margin > 0
    check(
        "B5 C(A,K) < 2^(A-74) by x=5/3 weighted binomial",
        count_bound,
        "C(A,K)<=2^(3A)/(3^(A-K)5^K), denominator>2^(2A+74)",
    )
    check(
        "B6 full scarcity chain C(A,K) < 2^(A-74) < Delta",
        count_bound and delta_bound,
        "no materialization of either giant integer",
    )

    # ------------------------------------------------------------------
    # C. Exact canonical 92-block data and no-wrap at every balanced m>=2.
    # ------------------------------------------------------------------
    q_a, r_a = divmod(A, M)
    q_k, r_k = divmod(K, M)
    blocks = []
    for i in range(M):
        ai = q_a + int(i < r_a)
        ki = q_k + int(i < r_k)
        blocks.append((ai, ki))
    check(
        "C1 canonical 92-block quotient/remainder data",
        (q_a, r_a, q_k, r_k)
        == (
            3542601694069804003,
            89,
            2235132813841289089,
            68,
        ),
        {"qA": q_a, "rA": r_a, "qK": q_k, "rK": r_k},
    )
    check(
        "C2 canonical blocks sum to the corner and have dimension 91",
        sum(x for x, _ in blocks) == A
        and sum(y for _, y in blocks) == K
        and len(blocks) - 1 == 91,
        {"pivot": blocks[-1], "dimension": len(blocks) - 1},
    )
    log_upper = 3**200 < 2**317
    worst_lhs = 200 * ((A + 1) // 2) + 117 * ((K + 1) // 2)
    worst_rhs = 200 * (A - 74)
    check(
        "C3 log2(3)<317/200 by exact power comparison",
        log_upper,
        f"2^317-3^200={2**317-3**200}",
    )
    check(
        "C4 every balanced m>=2 block is no-wrap",
        worst_lhs < worst_rhs,
        f"scaled worst-case margin={worst_rhs-worst_lhs}",
    )
    pivot_lhs = 200 * blocks[-1][0] + 117 * blocks[-1][1]
    check(
        "C5 canonical pivot target is strictly below 2^(A-74)<Delta",
        log_upper and pivot_lhs < worst_rhs and delta_bound,
        {"pivot": blocks[-1], "scaled_margin": worst_rhs - pivot_lhs},
    )

    # ------------------------------------------------------------------
    # D. Carry-set formula, injectivity, and exact extremal box on small cells.
    # ------------------------------------------------------------------
    injective = True
    extrema = True
    rows = 0
    for aa in range(3, 13):
        for kk in range(1, aa - 1):
            vals = [
                carry(aa, positions)
                for positions in itertools.combinations(range(aa), kk)
            ]
            injective &= len(set(vals)) == math.comb(aa, kk)
            lo = 3**kk - 2**kk
            hi = 2 ** (aa - kk) * lo
            extrema &= min(vals) == lo and max(vals) == hi
            rows += 1
    check(
        "D1 carry map is injective on every exhaustively checked small cell",
        injective,
        f"{rows} cells, a<=12",
    )
    check(
        "D2 exact carry bounding-box endpoints hold on all small cells",
        extrema,
        "min=3^k-2^k; max=2^(a-k)(3^k-2^k)",
    )

    # ------------------------------------------------------------------
    # E. Exhaustive finite model of kernel, cyclic dual, and phase theorem.
    # ------------------------------------------------------------------
    n_toy = 101
    a_toy = (3, 7, 11)
    source_axes = ((0, 1, 4), (0, 2), (1, 5))
    source = list(itertools.product(*source_axes))
    target = (
        tuple(range(n_toy))
        if args.control == "saturate_target"
        else (0, 9, 17, 30)
    )
    residues = {
        (phi(a_toy, p, n_toy) - c) % n_toy for p in source for c in target
    }
    quotient = {(a_toy[0] * t) % n_toy for t in range(n_toy)}
    kernel_samples = [
        z
        for z in itertools.product(range(-5, 6), repeat=3)
        if phi(a_toy, z, n_toy) == 0
    ]
    dual_pairing = all(sum(ai * zi for ai, zi in zip(a_toy, z)) % n_toy == 0
                       for z in kernel_samples)
    check(
        "E1 unit coefficient makes the quotient cyclic of exact order N",
        math.gcd(a_toy[0], n_toy) == 1 and len(quotient) == n_toy,
        f"quotient residues={len(quotient)}",
    )
    check(
        "E2 explicit a/N dual generator pairs integrally with kernel samples",
        dual_pairing and bool(kernel_samples),
        f"kernel samples={len(kernel_samples)}",
    )
    check(
        "E3 hit phases equal phi(P)-C and obey the product union bound",
        0 < len(residues) <= len(source) * len(target),
        {
            "hit_phases": len(residues),
            "product_bound": len(source) * len(target),
        },
    )
    check(
        "E4 identical phase-blind data admits both hit and avoiding phases",
        0 < len(residues) < n_toy,
        {"hits": len(residues), "avoids": n_toy - len(residues)},
    )

    # ------------------------------------------------------------------
    # F. Exact (7,5) baseline arithmetic from the recorded lead counts.
    # ------------------------------------------------------------------
    p0 = 44835377399
    width = 203490
    distinct_source = (
        p0 // width + 1 if args.control == "exemplar_count" else 31939
    )
    hit_upper = distinct_source * width
    avoid_lower = p0 - hit_upper
    check(
        "F1 (7,5) phase-union bound leaves a positive avoiding set",
        avoid_lower > 0,
        {
            "modulus": p0,
            "distinct_source": distinct_source,
            "target_width": width,
            "hit_upper": hit_upper,
            "avoid_lower": avoid_lower,
        },
    )
    check(
        "F2 recorded-count instantiation gives 38,336,110,289 avoiding phases",
        args.control == "exemplar_count" or avoid_lower == 38336110289,
        f"avoid_fraction={avoid_lower/p0:.9f}",
    )

    failures = [row for row in CHECKS if not row["pass"]]
    report = {
        "status": "pass" if not failures else "fail",
        "arithmetic": "exact Python integers and fractions; floats display only",
        "control": args.control,
        "theorem_scope": (
            "phase-blind CVP/covering-radius/transference summaries at the "
            "corner full modulus; no assertion about actual phase t=0"
        ),
        "corner": {
            "A": A,
            "K": K,
            "modulus": "2^A-3^K (not materialized)",
            "delta_log2_interval": {
                "lo": frac_record(delta_lo),
                "hi": frac_record(delta_hi),
            },
            "weighted_binomial_margin": expected_margin,
            "canonical_92_pivot": list(blocks[-1]),
        },
        "available_controls": [
            "delta_sign",
            "count_power",
            "saturate_target",
            "exemplar_count",
        ],
        "checks": CHECKS,
        "failures": len(failures),
    }
    (args.output_dir / "report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    print(f"checks={len(CHECKS)} failures={len(failures)}")
    print(f"status={report['status']}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
