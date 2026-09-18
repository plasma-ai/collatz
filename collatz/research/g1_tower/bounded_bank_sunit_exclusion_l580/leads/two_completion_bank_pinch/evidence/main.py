#!/usr/bin/env python3
"""Exact W=1 same-bank height cutoff for anchor hops.

The object.  L580's anchor coordinates: an anchor is a maximal-odd-run start
x with x + 1 = 2^d * m, d = v_2(x+1) >= 1, m odd.  THEOREM U sends it to the
next anchor x' = 2^d' * m' - 1 by

    m' * 2^(d'+g) = 3^d * m + (2^g - 1),      g = v_2(3^d * m - 1) >= 1.

A SAME-BANK hop is one with m' = m.

The pinch.  For a same-bank hop, putting A = d' + g, the identity reads
m*2^A - m*3^d = 2^g - 1 > 0, so

    Lambda := A log 2 - d log 3 = log(1 + (2^g - 1)/(m 3^d)) in (0, 2^g/(m 3^d)].

Two completions squeeze Lambda from opposite sides:

  * ARCHIMEDEAN (below).  L328 (tier 1, read live) gives
    |log2(3) - p/q| > 1/(360 q^14.3) for all integers p and all q >= 1.
    With p = A, q = d,
        Lambda = log2 * d * (A/d - log2 3) > log 2 / (360 d^13.3).
  * 2-ADIC (above).  g = v_2(3^d m - 1) is capped: by LTE when m is a power
    of 3, and otherwise by Bugeaud--Laurent (1996) Theorem 3 specialized at
    (p,D,f,g) = (2,1,1,1), alpha_1 = 3, alpha_2 = 1/m, b_1 = d, b_2 = 1,
    A_1 = 3, A_2 = m.  Both caps are polylogarithmic in d.

A same-bank hop therefore forces

    g log 2 + log 360 + 13.3 log d  >  log m + d log 3 + log log 2,

while the 2-adic ceiling forces g <= Gbar(d, m) with Gbar polylogarithmic.
The exclusion margin

    Margin(d, m) = d log 3 + log m + log log 2 - log 360 - 13.3 log d
                   - log 2 * Gbar(d, m)

is therefore positive only where no same-bank hop exists, and it is
eventually increasing, so its first positive value past the certified
monotonicity threshold is an explicit height cutoff.

Everything below is exact: Python integers and Fraction intervals, logs
enclosed by rational atanh series.  Every quantity that enters an inequality
is replaced by the rational bound that makes the conclusion conservative.
No floats anywhere.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


# --------------------------------------------------------------- exact logs


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("reversed interval")


def _pow2(e: int) -> Fraction:
    return Fraction(1 << e, 1) if e >= 0 else Fraction(1, 1 << (-e))


def _ln_unit(x: Fraction, terms: int) -> Interval:
    """Certified enclosure of log(x) for 1 <= x <= 2 via the atanh series."""
    if not (1 <= x <= 2):
        raise ValueError(f"unit-range log input {x}")
    if x == 1:
        return Interval(Fraction(0), Fraction(0))
    z = (x - 1) / (x + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms):
        partial += power / (2 * k + 1)
        power *= z2
    lower = 2 * partial
    remainder = 2 * power / ((2 * terms + 1) * (1 - z2))
    return Interval(lower, lower + remainder)


_LN_CACHE: dict[tuple[Fraction, int], Interval] = {}


def ln(x: Fraction | int, terms: int = 48) -> Interval:
    """Certified enclosure of log(x) for a positive rational x."""
    x = Fraction(x)
    key = (x, terms)
    hit = _LN_CACHE.get(key)
    if hit is not None:
        return hit
    if x <= 0:
        raise ValueError("log input must be positive")
    if x == 1:
        out = Interval(Fraction(0), Fraction(0))
        _LN_CACHE[key] = out
        return out
    if x < 1:
        inv = ln(1 / x, terms)
        out = Interval(-inv.hi, -inv.lo)
        _LN_CACHE[key] = out
        return out
    e = x.numerator.bit_length() - x.denominator.bit_length()
    while x < _pow2(e):
        e -= 1
    while x >= _pow2(e + 1):
        e += 1
    unit = _ln_unit(x / _pow2(e), terms)
    l2 = _ln_unit(Fraction(2), terms)
    if e >= 0:
        out = Interval(unit.lo + e * l2.lo, unit.hi + e * l2.hi)
    else:
        out = Interval(unit.lo + e * l2.hi, unit.hi + e * l2.lo)
    _LN_CACHE[key] = out
    return out


LN2 = ln(2)
LN3 = ln(3)
LN360 = ln(360)
LNLN2 = Interval(ln(LN2.lo).lo, ln(LN2.hi).hi)  # log log 2 < 0


# ------------------------------------------------------- the 2-adic ceiling


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def three_power_exponent(m: int) -> int | None:
    """Return s with m = 3^s, else None."""
    if m < 1:
        return None
    s = 0
    while m % 3 == 0:
        m //= 3
        s += 1
    return s if m == 1 else None


def log2_gbar(d: int, m: int) -> tuple[Fraction, str]:
    """Rational UPPER bound for log 2 * Gbar(d, m), Gbar a monotone majorant
    of the proven ceiling on g = v_2(3^d m - 1).

    * m = 3^s:  LTE gives g <= 2 + v_2(d+s) <= 2 + log_2(d+s), so
      log 2 * Gbar = 2 log 2 + log(d + s).
    * otherwise: BL96 Theorem 3 with b' = d/log m + 1/log 3 <= d + 1
      (log m >= log 3 > 1 and 1/log 3 < 1), so
      log 2 * Gbar = log 2 * 48/(log2)^4 * log3 * log m
                     * max(log(d+1) + 1/25, 10)^2,
      whose bracket is nondecreasing in d.
    """
    s = three_power_exponent(m)
    if s is not None:
        return 2 * LN2.hi + ln(Fraction(d + s)).hi, "LTE majorant"
    c_m = Fraction(48) / (LN2.lo**4) * LN3.hi * ln(m).hi
    arg_hi = max(ln(Fraction(d + 1)).hi + Fraction(1, 25), Fraction(10))
    return LN2.hi * c_m * arg_hi**2, "BL96 Thm 3 majorant"


def margin_lo(d: int, m: int, k: int = 0) -> Fraction:
    """Certified rational LOWER bound for the exclusion margin at (d, m).

    `k` is the 3-power ratio exponent of the target bank, m' = 3^k m.  The
    Archimedean form is then A log2 - (d-k) log3, and L328 is applied at
    q = d - k.  For q <= 0 the form exceeds 2 log 2 outright, which the
    caller handles; here q >= 1 is assumed and log q <= log(d + |k|) is
    used, which only makes the margin smaller.
    """
    if d < 1:
        raise ValueError("d >= 1")
    gbar_term, _ = log2_gbar(d, m)
    return (
        d * LN3.lo
        + ln(m).lo
        + LNLN2.lo
        - LN360.hi
        - Fraction(133, 10) * ln(Fraction(d + abs(k))).hi
        - gbar_term
    )


def excluded(d: int, m: int, k: int = 0) -> bool:
    """True if the certified margin proves no hop (d, m) -> 3^k m."""
    return margin_lo(d, m, k) > 0


def monotone_from(m: int) -> int:
    """Explicit d0 beyond which Margin is nondecreasing.

    Margin'(d) = log 3 - 13.3/d - (log 2 * Gbar)'(d).

    * m = 3^s: (log2*Gbar)' = 1/(d+s) <= 1/d, so Margin' >= log3 - 14.3/d,
      positive for d >= 14.
    * otherwise: while log(d+1) + 1/25 <= 10 the bracket is the constant 10
      and (log2*Gbar)' = 0, so Margin' >= log3 - 13.3/d > 0 for d >= 13.
      Past that point (log2*Gbar)'(d) = 2 c_m log2 (log(d+1)+1/25)/(d+1) is
      DECREASING in d while log3 - 13.3/d is increasing, so a single
      certified positive slope propagates to all larger d.
    """
    if three_power_exponent(m) is not None:
        return 14
    c_m = Fraction(48) / (LN2.lo**4) * LN3.hi * ln(m).hi
    d = 14
    while ln(Fraction(d + 1)).hi + Fraction(1, 25) <= 10:
        d *= 2
    while True:
        slope_lo = (
            LN3.lo
            - Fraction(133, 10) / Fraction(d)
            - 2 * c_m * LN2.hi
            * (ln(Fraction(d + 1)).hi + Fraction(1, 25))
            / Fraction(d + 1)
        )
        if slope_lo > 0:
            return d
        d *= 2


def cutoff(m: int, k: int = 0, hard_cap: int = 4_000_000) -> dict[str, object]:
    """Least D >= monotone_from(m) with Margin(D) > 0.

    By the monotonicity certificate, Margin(d) > 0 for every d >= D, so no
    hop (d, m) -> 3^k m has depth d >= D.
    """
    d0 = monotone_from(m)
    d = d0
    while d <= hard_cap:
        if excluded(d, m, k):
            return {
                "mantissa": m,
                "ratio_exponent_k": k,
                "target_mantissa": m * 3**k if k >= 0 else m // 3 ** (-k),
                "cutoff_D": d,
                "monotone_from": d0,
                "gap_majorant_source": log2_gbar(d, m)[1],
                "margin_at_D_is_positive": True,
            }
        d += 1
    raise RuntimeError(f"no cutoff below {hard_cap} for m={m}")


# ------------------------------------------------------ exhaustive search


def bank_solutions(m: int, target: int, limit: int) -> list[dict[str, int]]:
    """Every d in [1, limit] whose THEOREM-U hop out of mantissa m lands on
    mantissa `target`.  Each (d, m) determines exactly one hop."""
    out: list[dict[str, int]] = []
    power = m
    for d in range(1, limit + 1):
        power *= 3
        g = v2(power - 1)
        s = power + (1 << g) - 1
        dp = v2(s)
        mp = s >> dp
        if mp == target:
            out.append({"d": d, "g": g, "d_prime": dp - g, "m_prime": mp})
    return out


def orbit_tail(x: int, steps: int = 4000) -> list[int]:
    xs = [x]
    for _ in range(steps):
        y = xs[-1]
        xs.append(y // 2 if y % 2 == 0 else (3 * y + 1) // 2)
        if xs[-1] == 1:
            break
    return xs


# ------------------------------------------------------------------- main


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    parser.add_argument("--max-mantissa", type=int, default=15)
    args = parser.parse_args()
    out_dir = args.output_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    mantissas = [m for m in range(1, args.max_mantissa + 1, 2)]
    # every ordered (source, target) bank cell whose ratio is a power of 3
    cells: list[tuple[int, int, int]] = []
    for m in mantissas:
        for mp in mantissas:
            k = 0
            a, b = m, mp
            while b % 3 == 0 and b > a:
                b //= 3
                k += 1
            while a % 3 == 0 and a > b:
                a //= 3
                k -= 1
            if a == b:
                cells.append((m, mp, k))
    rows: list[dict[str, object]] = []
    for m, target, k in cells:
        info = cutoff(m, k)
        d_limit = int(info["cutoff_D"])  # type: ignore[arg-type]
        sols = bank_solutions(m, target, d_limit)
        # The monotonicity certificate is an argument, not a measurement;
        # spot-certify the boundary and a decade above it anyway.
        spot = []
        for probe in (d_limit, d_limit + 1, d_limit + 10, 10 * d_limit):
            ok = excluded(probe, m, k)
            spot.append({"d": probe, "excluded": ok})
            if not ok:
                raise AssertionError(f"exclusion failed at d={probe}, m={m}")
        # Every solution's source anchor: does its orbit reach 1?  A value
        # that reaches 1 cannot sit on a divergent orbit (L29(i)).
        for s in sols:
            x = (1 << s["d"]) * m - 1
            tail = orbit_tail(x)
            s["source_anchor"] = x
            s["source_reaches_one"] = tail[-1] == 1
            lhs = s["m_prime"] * (1 << (s["d_prime"] + s["g"]))
            rhs = pow(3, s["d"]) * m + (1 << s["g"]) - 1
            if lhs != rhs:
                raise AssertionError(f"THEOREM U identity failed at {s}")
        info["solutions_below_cutoff"] = sols
        info["all_solutions_reach_one"] = all(
            s["source_reaches_one"] for s in sols
        )
        info["boundary_spot_checks"] = spot
        rows.append(info)
        print(
            f"({m:>3} -> {target:>3})  k={k:>2}  D={d_limit:>8}"
            f"  solutions={len(sols)}  depths={[s['d'] for s in sols]}"
        )

    head = next(
        r for r in rows if r["mantissa"] == 1 and r["ratio_exponent_k"] == 0
    )
    head_sols: list[dict[str, int]] = head["solutions_below_cutoff"]  # type: ignore[assignment]
    realized = []
    for s in head_sols:
        x = (1 << s["d"]) - 1
        tail = orbit_tail(x)
        lhs = s["m_prime"] * (1 << (s["d_prime"] + s["g"]))
        rhs = pow(3, s["d"]) + (1 << s["g"]) - 1
        if lhs != rhs:
            raise AssertionError("THEOREM U identity failed")
        realized.append(
            {
                "d": s["d"],
                "g": s["g"],
                "d_prime": s["d_prime"],
                "source_anchor": x,
                "target_anchor": (1 << s["d_prime"]) * s["m_prime"] - 1,
                "theorem_u_identity_exact": True,
                "reaches_one": tail[-1] == 1,
                "orbit_prefix": tail[:8],
            }
        )

    # Mutation: inflate the 2-adic ceiling and the pinch must collapse.
    if not excluded(1000, 1):
        raise AssertionError("true ceiling should exclude d=1000, m=1")
    inflated = (
        1000 * LN3.lo
        + LNLN2.lo
        - LN360.hi
        - Fraction(133, 10) * ln(Fraction(1000)).hi
        - LN2.lo * 10_000
    )
    if inflated > 0:
        raise AssertionError(
            "mutation survived: an inflated 2-adic ceiling still excludes"
        )

    all_sols = [
        {"source": r["mantissa"], "target": r["target_mantissa"], **s}
        for r in rows
        for s in r["solutions_below_cutoff"]  # type: ignore[union-attr]
    ]
    payload = {
        "arithmetic": "Python integers + Fraction intervals; no floats",
        "bank_cells_settled": len(rows),
        "all_solutions": all_sols,
        "every_solution_reaches_one": all(
            s["source_reaches_one"] for s in all_sols
        ),
        "python": platform.python_version(),
        "archimedean_input": "L328 (tier 1, read live): |log2(3)-p/q| > 1/(360 q^14.3)",
        "two_adic_input": "LTE (3-power mantissa) / BL96 Thm 3 (otherwise)",
        "rows": rows,
        "headline_m_equals_one": {
            "cutoff_D": head["cutoff_D"],
            "complete_solution_set": head_sols,
            "realizations": realized,
        },
        "mutation": {
            "inflated_ceiling": 10_000,
            "inflated_margin_is_negative": bool(inflated <= 0),
        },
    }
    (out_dir / "results.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    print(
        f"HEADLINE m=1: cutoff D={head['cutoff_D']}, complete solution set "
        f"{[(s['d'], s['g'], s['d_prime']) for s in head_sols]}"
    )
    for r in realized:
        print(
            f"  d={r['d']}: anchor {r['source_anchor']} -> "
            f"{r['target_anchor']}, reaches 1: {r['reaches_one']}, "
            f"orbit {r['orbit_prefix']}"
        )
    print(f"MUTATION: inflated ceiling breaks exclusion = {bool(inflated <= 0)}")
    print(
        f"ALL CELLS: {len(rows)} settled, {len(all_sols)} hops total, "
        f"every source reaches 1: "
        f"{all(s['source_reaches_one'] for s in all_sols)}"
    )
    print(f"W1_THREE_POWER_RATIO_CUTOFF_PASS cells={len(rows)}")
    print(f"wrote {out_dir / 'results.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
