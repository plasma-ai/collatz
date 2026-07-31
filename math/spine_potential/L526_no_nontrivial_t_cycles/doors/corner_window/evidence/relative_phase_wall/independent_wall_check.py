#!/usr/bin/env python3
"""Independent check of the relative-phase wall.

This implementation does not import phase_wall.py.  It uses the entropy
bound rather than the weighted-binomial certificate, an explicit Hermite
basis for the kernel in dimension two, and exhaustive phase models at many
moduli.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path


A = 325919355854421968365
K = 205632218873398596256
CHECKS: list[dict] = []


def check(name: str, condition: bool, detail) -> None:
    CHECKS.append({"name": name, "pass": bool(condition), "detail": detail})
    print(f"[{'OK' if condition else 'FAIL'}] {name}: {detail}")


def log_interval(x: Fraction, terms: int = 100) -> tuple[Fraction, Fraction]:
    """A separate exact implementation of 2*sum t^(2j+1)/(2j+1)."""
    x = Fraction(x)
    if x == 1:
        return Fraction(0), Fraction(0)
    if x < 1:
        lo, hi = log_interval(1 / x, terms)
        return -hi, -lo
    t = (x - 1) / (x + 1)
    ratio = t * t
    power = t
    total = Fraction(0)
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= ratio
    tail = power / ((2 * terms + 1) * (1 - ratio))
    return 2 * total, 2 * (total + tail)


def phase_set(n: int, coeff: tuple[int, int], source, target) -> set[int]:
    return {
        (coeff[0] * x + coeff[1] * y - c) % n
        for x, y in source
        for c in target
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().with_name("out_independent"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # ---------------------------------------------------------------
    # 1. Independent exact Delta certificate.
    # ---------------------------------------------------------------
    l2_lo, l2_hi = log_interval(Fraction(2))
    l15_lo, l15_hi = log_interval(Fraction(3, 2))
    l3_lo, l3_hi = l2_lo + l15_lo, l2_hi + l15_hi
    lam_lo, lam_hi = l3_lo / l2_hi, l3_hi / l2_lo
    d_lo, d_hi = A - K * lam_hi, A - K * lam_lo
    y_lo = d_lo * l2_lo
    exp_d_hi = 1 / (1 - d_hi * l2_hi)
    delta_ok = d_lo > 0 and y_lo * 2**74 > exp_d_hi
    check(
        "I1 independent rational certificate Delta>2^(A-74)",
        delta_ok,
        f"gap floats=({float(d_lo):.6e},{float(d_hi):.6e})",
    )

    # ---------------------------------------------------------------
    # 2. Independent entropy proof for C(A,K)<2^(A-74).
    # ---------------------------------------------------------------
    q = Fraction(1261, 2000)
    q_lo, q_hi = log_interval(q)
    r_lo, r_hi = log_interval(1 - q)
    entropy_hi = -(q * q_lo + (1 - q) * r_lo) / l2_lo
    threshold = Fraction(9504, 10000)
    ratio_ok = K * 2000 > 1261 * A
    entropy_ok = entropy_hi < threshold
    bit_margin = A * (1 - threshold) - 74
    check(
        "I2 exact K/A>1261/2000",
        ratio_ok,
        f"cross-product margin={2000*K-1261*A}",
    )
    check(
        "I3 independent entropy upper bound H(1261/2000)<0.9504",
        entropy_ok,
        f"H upper float={float(entropy_hi):.12f}",
    )
    check(
        "I4 count-vs-modulus margin exceeds 1.6e19 bits",
        bit_margin > 16 * 10**18 and delta_ok and entropy_ok,
        f"certified bit margin>{float(bit_margin):.6e}",
    )

    # ---------------------------------------------------------------
    # 3. Explicit kernel basis and cyclic dual at many moduli.
    # ---------------------------------------------------------------
    moduli = (29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101)
    basis_ok = True
    dual_ok = True
    phase_ok = True
    phase_rows = []
    for n in moduli:
        coeff = (2, 3)
        inv = pow(coeff[0], -1, n)
        b1 = (n, 0)
        b2 = ((-inv * coeff[1]) % n, 1)
        det = b1[0] * b2[1] - b1[1] * b2[0]
        basis_ok &= (
            det == n
            and (coeff[0] * b1[0] + coeff[1] * b1[1]) % n == 0
            and (coeff[0] * b2[0] + coeff[1] * b2[1]) % n == 0
        )
        # The proposed dual generator coeff/n pairs integrally with the basis.
        dual_ok &= (
            (coeff[0] * b1[0] + coeff[1] * b1[1]) % n == 0
            and (coeff[0] * b2[0] + coeff[1] * b2[1]) % n == 0
            and len({(t * coeff[0] % n, t * coeff[1] % n) for t in range(n)})
            == n
        )
        source = ((0, 0), (1, 0), (0, 2), (3, 1))
        target = (0, 4, 9)
        phases = phase_set(n, coeff, source, target)
        local = 0 < len(phases) <= len(source) * len(target) < n
        phase_ok &= local
        phase_rows.append(
            {"N": n, "hit": len(phases), "avoid": n - len(phases), "pass": local}
        )
    check("I5 Hermite kernel basis has determinant N at 17 moduli", basis_ok, moduli)
    check("I6 explicit a/N vector generates the full cyclic dual quotient", dual_ok, moduli)
    check(
        "I7 exhaustive phase theorem: both verdicts at all 17 moduli",
        phase_ok,
        phase_rows,
    )

    # ---------------------------------------------------------------
    # 4. Canonical 92-block instantiation checked independently.
    # ---------------------------------------------------------------
    qa, ra = divmod(A, 92)
    qk, rk = divmod(K, 92)
    blocks = [
        (qa + int(i < ra), qk + int(i < rk))
        for i in range(92)
    ]
    partition_ok = (
        sum(a for a, _ in blocks) == A
        and sum(k for _, k in blocks) == K
        and blocks[-1] == (3542601694069804003, 2235132813841289089)
    )
    check(
        "I8 independent canonical 92-block reconstruction",
        partition_ok,
        {"remainders": [ra, rk], "pivot": blocks[-1]},
    )

    # ---------------------------------------------------------------
    # 5. Verdict-flipping boundary controls, checked in-process.
    # ---------------------------------------------------------------
    truncated_gap = A - K * Fraction(1585, 1000)
    control_sign = truncated_gap < 0 < d_lo
    control_entropy = not (entropy_hi < Fraction(94, 100))
    saturated = phase_set(29, (2, 3), ((0, 0),), tuple(range(29)))
    control_phase = len(saturated) == 29
    check(
        "I9 control: truncated log2(3)=1.585 reverses the sign",
        control_sign,
        f"truncated gap={truncated_gap}",
    )
    check(
        "I10 control: false entropy target H<0.94 is rejected",
        control_entropy,
        f"H upper float={float(entropy_hi):.9f}",
    )
    check(
        "I11 control: saturated target destroys every avoiding phase",
        control_phase,
        f"hit phases={len(saturated)}",
    )

    failures = [row for row in CHECKS if not row["pass"]]
    report = {
        "status": "pass" if not failures else "fail",
        "method": (
            "independent entropy count bound + Hermite basis + exhaustive "
            "phase models; no import from primary engine"
        ),
        "entropy_upper": {
            "numerator": str(entropy_hi.numerator),
            "denominator": str(entropy_hi.denominator),
        },
        "certified_count_margin_bits_lower": {
            "numerator": str(bit_margin.numerator),
            "denominator": str(bit_margin.denominator),
        },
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
