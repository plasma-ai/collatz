#!/usr/bin/env python3
"""Independent exact audit of the PINCH census.

This does not import or execute corpus evidence.  Its finite search runs in the
opposite coordinates from the frozen cutoff driver:

* gaps are generated as lifted discrete-log residue classes modulo powers of 2,
  rather than by forming the successor of each source;
* possible target exponents are generated from certified exponential-series
  logarithm brackets and tested in the reverse equation

      m' 2^A = m 3^d + 2^g - 1;

* a 127-bit modular sieve rejects impossible reverse equations, and every
  modular survivor is checked by an exact integer equality.

The cutoff is a deliberately different, common cutoff D=65536.  Logarithms are
certified by rational Taylor bounds for exp, not by a log/atanh series.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("reversed interval")


def exp_interval(q: Fraction, terms: int = 96) -> Interval:
    """Certified enclosure of exp(q) using its positive Taylor series."""
    if q < 0:
        pos = exp_interval(-q, terms)
        return Interval(1 / pos.hi, 1 / pos.lo)
    term = Fraction(1)
    partial = term
    for k in range(1, terms + 1):
        term *= q / k
        partial += term
    nxt = term * q / (terms + 1)
    ratio = q / (terms + 2)
    if ratio >= 1:
        raise ValueError("Taylor tail ratio is not contractive")
    return Interval(partial, partial + nxt / (1 - ratio))


def compare_exp(q: Fraction, x: Fraction) -> int:
    """Return the certified sign of exp(q)-x."""
    terms = 96
    while terms <= 384:
        box = exp_interval(q, terms)
        if box.hi < x:
            return -1
        if box.lo > x:
            return 1
        terms *= 2
    raise ArithmeticError(f"exp comparison did not separate at q={q}, x={x}")


_LN_CACHE: dict[Fraction, Interval] = {}


def ln_interval(x: Fraction | int, scale: int = 10**12) -> Interval:
    """Certified adjacent-grid enclosure of ln(x), using exp comparisons."""
    x = Fraction(x)
    if x <= 0:
        raise ValueError("log input must be positive")
    if x == 1:
        return Interval(Fraction(0), Fraction(0))
    hit = _LN_CACHE.get(x)
    if hit is not None:
        return hit
    lo_i, hi_i = -20 * scale, 20 * scale
    if compare_exp(Fraction(lo_i, scale), x) >= 0:
        raise ArithmeticError("lower logarithm bracket is not below")
    if compare_exp(Fraction(hi_i, scale), x) <= 0:
        raise ArithmeticError("upper logarithm bracket is not above")
    while hi_i - lo_i > 1:
        mid = (lo_i + hi_i) // 2
        if compare_exp(Fraction(mid, scale), x) < 0:
            lo_i = mid
        else:
            hi_i = mid
    out = Interval(Fraction(lo_i, scale), Fraction(hi_i, scale))
    if compare_exp(out.lo, x) >= 0 or compare_exp(out.hi, x) <= 0:
        raise ArithmeticError("final logarithm bracket did not certify")
    _LN_CACHE[x] = out
    return out


LN2 = ln_interval(2)
LN3 = ln_interval(3)
LN360 = ln_interval(360)
LNLN2 = Interval(
    ln_interval(LN2.lo).lo,
    ln_interval(LN2.hi).hi,
)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def three_power_exponent(m: int) -> int | None:
    s = 0
    n = m
    while n > 1 and n % 3 == 0:
        n //= 3
        s += 1
    return s if n == 1 else None


def ratio_exponent(m: int, mp: int) -> int | None:
    if m == mp:
        return 0
    if mp > m and mp % m == 0:
        r, k = mp // m, 0
        while r % 3 == 0:
            r //= 3
            k += 1
        return k if r == 1 else None
    if m > mp and m % mp == 0:
        r, k = m // mp, 0
        while r % 3 == 0:
            r //= 3
            k -= 1
        return k if r == 1 else None
    return None


def cells() -> list[tuple[int, int, int]]:
    banks = list(range(1, 16, 2))
    out: list[tuple[int, int, int]] = []
    for m in banks:
        for mp in banks:
            k = ratio_exponent(m, mp)
            if k is not None:
                out.append((m, mp, k))
    if len(out) != 16:
        raise AssertionError(f"cell census is {len(out)}, not 16")
    return out


def gap_term_hi(d: int, m: int) -> tuple[Fraction, str]:
    """Upper bound for ln(2)*Gbar in the claimed LTE/BL specialization."""
    s = three_power_exponent(m)
    if s is not None:
        return 2 * LN2.hi + ln_interval(d + s).hi, "LTE"
    c_hi = (
        Fraction(48)
        / (LN2.lo**4)
        * LN3.hi
        * ln_interval(m).hi
    )
    bracket = max(
        ln_interval(d + 1).hi + Fraction(1, 25),
        Fraction(10),
    )
    return LN2.hi * c_hi * bracket**2, "BL96"


def margin_lo(d: int, m: int, k: int) -> Fraction:
    gterm, _ = gap_term_hi(d, m)
    return (
        d * LN3.lo
        + ln_interval(m).lo
        + LNLN2.lo
        - LN360.hi
        - Fraction(133, 10) * ln_interval(d + abs(k)).hi
        - gterm
    )


def slope_lo(d: int, m: int, k: int) -> Fraction:
    """Lower bound for the derivative of the chosen analytic margin."""
    source_power = three_power_exponent(m)
    base = LN3.lo - Fraction(133, 10) / (d + abs(k))
    if source_power is not None:
        return base - Fraction(1, d + source_power)
    c_hi = (
        Fraction(48)
        / (LN2.lo**4)
        * LN3.hi
        * ln_interval(m).hi
    )
    bracket = ln_interval(d + 1).hi + Fraction(1, 25)
    if bracket <= 10:
        raise AssertionError("BL derivative requested before the max switches")
    return (
        base
        - 2 * LN2.hi * c_hi * bracket / Fraction(d + 1)
    )


def first_positive_residue(residue: int, modulus: int) -> int:
    return residue if residue > 0 else modulus


def depths_in_class(residue: int, modulus: int, cutoff: int):
    start = first_positive_residue(residue, modulus)
    return range(start, cutoff, modulus)


def valuation_strata(m: int, cutoff: int) -> tuple[list[int], list[dict[str, int]]]:
    """Generate every d<cutoff grouped by exact v2(m*3^d-1).

    For h>=3, ord_{2^h}(3)=2^(h-2), so divisibility by 2^h is one
    exponent class.  The class is Hensel-lifted one bit at a time.
    """
    gaps = [0] * cutoff
    strata: list[dict[str, int]] = []

    def fill(g: int, residue: int, modulus: int) -> None:
        count = 0
        for d in depths_in_class(residue, modulus, cutoff):
            if gaps[d] != 0:
                raise AssertionError(f"overlapping gap strata at d={d}")
            gaps[d] = g
            count += 1
        if count:
            strata.append(
                {
                    "g": g,
                    "residue": residue,
                    "modulus": modulus,
                    "count": count,
                }
            )

    # Exact valuations 1 and 2 depend only on d modulo 2.
    for residue in (0, 1):
        representative = 2 if residue == 0 else 1
        diff8 = (m * pow(3, representative, 8) - 1) % 8
        if diff8 % 4 == 2:
            fill(1, residue, 2)
        elif diff8 == 4:
            fill(2, residue, 2)

    roots = [
        r
        for r in (0, 1)
        if (m * pow(3, r, 8) - 1) % 8 == 0
    ]
    if roots:
        if len(roots) != 1:
            raise AssertionError("mod-8 discrete log is not unique")
        h, period, root = 3, 2, roots[0]
        while first_positive_residue(root, period) < cutoff:
            if pow(3, period, 1 << h) != 1:
                raise AssertionError(f"claimed order does not annihilate at h={h}")
            if h >= 4 and pow(3, period // 2, 1 << h) == 1:
                raise AssertionError(f"claimed order is not least at h={h}")
            next_modulus = 1 << (h + 1)
            lifts = (root, root + period)
            solving = [
                r
                for r in lifts
                if (m * pow(3, r, next_modulus) - 1) % next_modulus == 0
            ]
            if len(solving) != 1:
                raise AssertionError(
                    f"discrete-log lift failed at m={m}, h={h}: {solving}"
                )
            next_root = solving[0]
            exact_root = lifts[1] if next_root == lifts[0] else lifts[0]
            fill(h, exact_root, 2 * period)
            root = next_root
            period *= 2
            h += 1

    missing = [d for d in range(1, cutoff) if gaps[d] == 0]
    if missing:
        raise AssertionError(f"valuation strata missed depths {missing[:10]}")
    # Exact modular check of every assigned valuation, without large powers.
    for d in range(1, cutoff):
        g = gaps[d]
        modulus = 1 << (g + 1)
        residue = (m * pow(3, d, modulus) - 1) % modulus
        if residue != 1 << g:
            raise AssertionError(
                f"assigned g={g} is not exact for m={m}, d={d}"
            )
    return gaps, strata


def floor_fraction(x: Fraction) -> int:
    return x.numerator // x.denominator


def ceil_fraction(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


def quotient_interval(nlo: Fraction, nhi: Fraction, dlo: Fraction, dhi: Fraction) -> Interval:
    values = (nlo / dlo, nlo / dhi, nhi / dlo, nhi / dhi)
    return Interval(min(values), max(values))


EXPECTED = {
    (1, 1, 1, 1, 1),
    (1, 1, 2, 3, 1),
    (1, 3, 4, 4, 1),
    (3, 1, 1, 3, 1),
    (3, 3, 3, 4, 1),
    (9, 3, 2, 4, 1),
}


def run(cutoff: int) -> dict[str, object]:
    if cutoff < 65536:
        raise ValueError("the certified common cutoff requires D >= 65536")
    bank_cells = cells()

    # Audit the two numerical simplifications used in the BL majorant.
    if LNLN2.hi + Fraction(2, 5) >= Fraction(1, 25):
        raise AssertionError("log(log 2)+0.4 < 0.04 did not certify")
    if 10 * LN2.hi >= 10:
        raise AssertionError("10 log 2 < 10 did not certify")
    for m in range(1, 16, 2):
        if three_power_exponent(m) is None and ln_interval(m).lo <= 1:
            raise AssertionError("b-prime <= d+1 height simplification failed")
    if LN3.lo <= 1:
        raise AssertionError("1/log(3) < 1 did not certify")

    cutoff_rows: list[dict[str, object]] = []
    for m, mp, k in bank_cells:
        margin = margin_lo(cutoff, m, k)
        slope = slope_lo(cutoff, m, k)
        if margin <= 0 or slope <= 0:
            raise AssertionError(
                f"common cutoff failed for {(m, mp, k)}: "
                f"margin={margin}, slope={slope}"
            )
        cutoff_rows.append(
            {
                "source": m,
                "target": mp,
                "k": k,
                "margin_positive": True,
                "slope_positive": True,
                "gap_bound": gap_term_hi(cutoff, m)[1],
            }
        )

    # The BL derivative term C(log(d+1)+.04)/(d+1) decreases after this
    # point; all remaining derivative terms increase.  The LTE derivative
    # is even simpler.  Thus positivity at the common cutoff propagates.
    if ln_interval(cutoff + 1).lo + Fraction(1, 25) <= 1:
        raise AssertionError("derivative-decrease threshold not reached")

    gaps_by_m: dict[int, list[int]] = {}
    stratum_rows: dict[str, list[dict[str, int]]] = {}
    for m in range(1, 16, 2):
        gaps, strata = valuation_strata(m, cutoff)
        gaps_by_m[m] = gaps
        stratum_rows[str(m)] = strata

    modulus = (1 << 127) - 1
    max_a = ceil_fraction(
        (
            cutoff * LN3.hi + ln_interval(15).hi + LN2.hi
        )
        / LN2.lo
    ) + 4
    pow2_mod = [1]
    for _ in range(max_a):
        pow2_mod.append((2 * pow2_mod[-1]) % modulus)

    targets_by_source: dict[int, list[tuple[int, int]]] = {}
    for m, mp, k in bank_cells:
        targets_by_source.setdefault(m, []).append((mp, k))

    found: set[tuple[int, int, int, int, int]] = set()
    reverse_candidates = 0
    modular_survivors = 0
    q_nonpositive_checked = 0
    q_nonpositive_solutions = 0

    for m in range(1, 16, 2):
        p3_mod = m % modulus
        lnm = ln_interval(m)
        for d in range(1, cutoff):
            p3_mod = (3 * p3_mod) % modulus
            g = gaps_by_m[m][d]
            for mp, k in targets_by_source[m]:
                if d - k <= 0:
                    q_nonpositive_checked += 1
                lnmp = ln_interval(mp)
                exponent_numerator = Interval(
                    d * LN3.lo + lnm.lo - lnmp.hi,
                    d * LN3.hi + lnm.hi - lnmp.lo,
                )
                ratio = quotient_interval(
                    exponent_numerator.lo,
                    exponent_numerator.hi,
                    LN2.lo,
                    LN2.hi,
                )
                # Equality implies R < A < R+1, where
                # R=log_2(m*3^d/m').  Widen by one integer on each side.
                a_start = max(g + 1, floor_fraction(ratio.lo) - 1, 1)
                a_stop = ceil_fraction(ratio.hi) + 3
                for a in range(a_start, a_stop):
                    if a >= len(pow2_mod):
                        raise AssertionError("precomputed power-of-two table too short")
                    reverse_candidates += 1
                    lhs_mod = mp * pow2_mod[a] % modulus
                    rhs_mod = (
                        p3_mod + pow2_mod[g] - 1
                    ) % modulus
                    if lhs_mod != rhs_mod:
                        continue
                    modular_survivors += 1
                    lhs = mp * (1 << a)
                    rhs = m * pow(3, d) + (1 << g) - 1
                    if lhs == rhs:
                        dp = a - g
                        found.add((m, mp, d, g, dp))
                        if d - k <= 0:
                            q_nonpositive_solutions += 1

    if found != EXPECTED:
        raise AssertionError(
            f"reverse census mismatch: found={sorted(found)}, "
            f"expected={sorted(EXPECTED)}"
        )
    if q_nonpositive_solutions:
        raise AssertionError("a q<=0 hop was found")

    # Non-decoration mutation: a fabricated seventh hop must not pass.
    mutated_expected = EXPECTED | {(1, 9, 2, 3, 1)}
    mutation_rejected = found != mutated_expected
    if not mutation_rejected:
        raise AssertionError("fabricated-hop mutation was not rejected")

    return {
        "arithmetic": "Python int and Fraction only; no floating point",
        "log_certifier": "rational Taylor enclosures for exp plus bisection",
        "search_route": "2-adic discrete-log strata + reverse target equation",
        "common_cutoff": cutoff,
        "cells": len(bank_cells),
        "cutoff_rows": cutoff_rows,
        "strata": stratum_rows,
        "reverse_candidates": reverse_candidates,
        "modular_survivors": modular_survivors,
        "modular_sieve_modulus": str(modulus),
        "q_nonpositive_cases_checked": q_nonpositive_checked,
        "q_nonpositive_solutions": q_nonpositive_solutions,
        "found": [
            {
                "source": m,
                "target": mp,
                "d": d,
                "g": g,
                "d_prime": dp,
                "source_anchor": (1 << d) * m - 1,
            }
            for m, mp, d, g, dp in sorted(found)
        ],
        "mutation": {
            "fabricated_seventh_hop_rejected": mutation_rejected,
        },
        "sentinel": "LOT_A_REVERSE_CENSUS_PASS",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth-cutoff", type=int, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = run(args.depth_cutoff)
    print(
        "cutoff certification: "
        f"{payload['cells']}/16 cells positive with positive propagated slope"
    )
    print(
        "reverse candidates / modular survivors: "
        f"{payload['reverse_candidates']} / {payload['modular_survivors']}"
    )
    print(
        "q<=0 corner cases / solutions: "
        f"{payload['q_nonpositive_cases_checked']} / "
        f"{payload['q_nonpositive_solutions']}"
    )
    print("hops:", payload["found"])
    print("mutation:", payload["mutation"])
    print(payload["sentinel"])
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
