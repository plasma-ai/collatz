#!/usr/bin/env python3
"""Exact-rational VW reach chart for the quasi-affine collapse classes."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import isqrt
from pathlib import Path


def log_interval(n: int, terms: int = 110) -> tuple[Fraction, Fraction]:
    x = Fraction(n - 1, n + 1)
    total = Fraction(0)
    power = x
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= x * x
    lo = 2 * total
    hi = lo + 2 * power / ((2 * terms + 1) * (1 - x * x))
    return lo, hi


def sqrt_interval(d: int, digits: int = 50) -> tuple[Fraction, Fraction]:
    scale = 10**digits
    r = isqrt(d * scale * scale)
    lo, hi = Fraction(r, scale), Fraction(r + 1, scale)
    assert lo * lo <= d < hi * hi
    return lo, hi


def dec(x: Fraction, places: int = 14) -> str:
    sign = "-" if x < 0 else ""
    x = abs(x)
    whole, rem = divmod(x.numerator, x.denominator)
    out = []
    for _ in range(places):
        rem *= 10
        q, rem = divmod(rem, x.denominator)
        out.append(str(q))
    return f"{sign}{whole}." + "".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("threshold_chart.txt"))
    ap.add_argument("--max-ell", type=int, default=12)
    ns = ap.parse_args()

    l2lo, l2hi = log_interval(2)
    l3lo, l3hi = log_interval(3)
    lam_lo, lam_hi = l3lo / l2hi, l3hi / l2lo  # log_2(3)
    lines = [
        "VW threshold chart (all verdict arithmetic exact in Q)",
        f"log_2(3) in ({lam_lo},{lam_hi})",
        f"decimal display: ({dec(lam_lo)},{dec(lam_hi)})",
        "Gamma(ell,0)=((2ell+1)-sqrt(4ell^2+1))/(2ell)",
        "theta_ell=log_2(3)*(1-Gamma(ell,0))-1",
        "numerator-dominant class with t=C/A passes iff t>theta_ell",
        "",
    ]
    previous_lo = None
    for ell in range(1, ns.max_ell + 1):
        rtlo, rthi = sqrt_interval(4 * ell * ell + 1)
        caplo = Fraction(2 * ell + 1, 2 * ell) - rthi / (2 * ell)
        caphi = Fraction(2 * ell + 1, 2 * ell) - rtlo / (2 * ell)
        thlo = lam_lo * (1 - caphi) - 1
        thhi = lam_hi * (1 - caplo) - 1
        if previous_lo is not None:
            assert previous_lo < thlo
        previous_lo = thlo
        lines.extend([
            f"ell={ell}",
            f"  Gamma in ({caplo},{caphi}) ~= ({dec(caplo)},{dec(caphi)})",
            f"  theta in ({thlo},{thhi}) ~= ({dec(thlo)},{dec(thhi)})",
        ])

    # Compact exact certificates used by the family verdicts.  The radical
    # comparisons are obtained by squaring positive rational sides.
    certs = [
        ("log2/log3 > 5/8", 2**8 > 3**5),
        ("log2/log3 > 41/65", 2**65 > 3**41),
        ("log2/log3 < 12/19", 2**19 < 3**12),
        ("7/130 < Gamma(4,0)", 557**2 > 65**3),
        ("13/133 > Gamma(6,0)", 1573**2 < 145 * 133**2),
    ]
    assert all(ok for _, ok in certs)
    lines.extend(["", "integer certificates"] + [f"  {name}: true" for name, _ in certs])
    lines.extend([
        "",
        "class verdicts",
        "  ell=1, t=0 (constant gap): pass (existing family)",
        "  ell=2, t=1/2 (affine growing gap flagship): pass (existing family)",
        "  ell=3, t=1/2 (new mixed-gap period-two family): pass; gamma<7/130<Gamma(4,0)<Gamma(3,0)",
        "  ell=4, t=1/2 (new period-two family): pass; gamma<7/130<Gamma(4,0)",
        "  ell=6, t=3/7 (period-three instance): fail; gamma>13/133>Gamma(6,0)",
        "  any ell,t: exact obstruction is t<=theta_ell (strict VW hypothesis fails)",
        "",
        "CHECKS=exact interval and certificate checks passed",
    ])
    text = "\n".join(lines) + "\n"
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
