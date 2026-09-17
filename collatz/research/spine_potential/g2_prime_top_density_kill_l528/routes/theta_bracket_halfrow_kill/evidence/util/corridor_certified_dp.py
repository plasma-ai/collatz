#!/usr/bin/env python3
"""Certified registered-domain corridor count for plan 23.14 / P1.

No numerical approximation is used for a branch.  ``mu=log_2(3)`` is enclosed
by a Stern--Brocot interval whose endpoint orientations are checked by integer
powers.  Algebraic roots are enclosed by dyadic intervals certified by integer
power inequalities.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import sys
import time


HERE = Path(__file__).resolve().parent
SPECS = ((2, 5), (9, 20))
ANCHORS = (10_000, 1_000_000)
LENGTH = 300
WIDE_WIDTHS = (("2.005", Fraction(401, 200)), ("3", Fraction(3)))
MU_LO = Fraction(2_894_197, 1_826_035)
MU_HI = Fraction(301_994, 190_537)
ROOT_BITS = 192
ENTROPY_NUMERATOR = 3
ENTROPY_DENOMINATOR = 4


def hard_guard() -> None:
    if len(sys.argv) != 1:
        raise SystemExit(
            "REGISTERED-DOMAIN GUARD: this probe takes no arguments; "
            "theta, anchors, length, and widths are fixed in PRECOMMIT.md"
        )


def certify_mu_bracket() -> dict[str, object]:
    lower_ok = 3 ** MU_LO.denominator > 2 ** MU_LO.numerator
    upper_ok = 3 ** MU_HI.denominator < 2 ** MU_HI.numerator
    if not (lower_ok and upper_ok and MU_LO < MU_HI):
        raise AssertionError("bad Stern--Brocot bracket")
    return {
        "lo": str(MU_LO),
        "hi": str(MU_HI),
        "lower_integer_power_orientation": lower_ok,
        "upper_integer_power_orientation": upper_ok,
        "width": str(MU_HI - MU_LO),
    }


def iroot(n: int, k: int) -> int:
    """Floor of the positive kth root of n, exactly."""
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // (x ** (k - 1))) // k
        if y >= x:
            break
        x = y
    while (x + 1) ** k <= n:
        x += 1
    while x**k > n:
        x -= 1
    return x


@lru_cache(maxsize=None)
def root_iv(n: int, p: int, d: int, bits: int = ROOT_BITS) -> tuple[Fraction, Fraction]:
    """Certified dyadic enclosure of n^(p/d)."""
    scale = 1 << bits
    target = (n**p) * (scale**d)
    z = iroot(target, d)
    assert z**d <= target < (z + 1) ** d
    return Fraction(z, scale), Fraction(z + 1, scale)


@lru_cache(maxsize=None)
def ramp_iv(theta_num: int, theta_den: int, j0: int, ell: int) -> tuple[Fraction, Fraction]:
    hi0, hi1 = root_iv(j0 + ell - 1, theta_num, theta_den)
    lo0, lo1 = root_iv(j0 - 1, theta_num, theta_den)
    return hi0 - lo1, hi1 - lo0


def affine_iv(
    c_mu: Fraction,
    c_const: Fraction,
    c_ramp: Fraction,
    ramp: tuple[Fraction, Fraction],
    *,
    inflate_ramp: Fraction = Fraction(0),
) -> tuple[Fraction, Fraction]:
    """Interval for c_mu*mu+c_const+c_ramp*ramp."""
    rlo, rhi = ramp
    rlo -= inflate_ramp
    rhi += inflate_ramp
    if c_mu >= 0:
        mlo, mhi = c_mu * MU_LO, c_mu * MU_HI
    else:
        mlo, mhi = c_mu * MU_HI, c_mu * MU_LO
    if c_ramp >= 0:
        qlo, qhi = c_ramp * rlo, c_ramp * rhi
    else:
        qlo, qhi = c_ramp * rhi, c_ramp * rlo
    return mlo + c_const + qlo, mhi + c_const + qhi


def sign_of_positive(iv: tuple[Fraction, Fraction]) -> int:
    """+1 certifies >0; -1 certifies <0; 0 means enclosure straddles zero."""
    lo, hi = iv
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    return 0


@dataclass
class CertStats:
    classifications: int = 0
    unresolved: int = 0
    min_margin: Fraction | None = None

    def add(self, sign: int, iv: tuple[Fraction, Fraction]) -> None:
        self.classifications += 1
        if sign == 0:
            self.unresolved += 1
            return
        margin = iv[0] if sign > 0 else -iv[1]
        if self.min_margin is None or margin < self.min_margin:
            self.min_margin = margin


def inside(
    theta_num: int,
    theta_den: int,
    j0: int,
    ell: int,
    a: int,
    *,
    width_mu: Fraction,
    width_const: Fraction,
    stats: CertStats,
    inflate_ramp: Fraction = Fraction(0),
) -> bool | None:
    """Certify -W/2 < dev < W/2 for W=width_mu*mu+width_const."""
    A = Fraction(a + ell)
    B = Fraction(a + 2 * ell)
    r = ramp_iv(theta_num, theta_den, j0, ell)
    lower = affine_iv(
        A + width_mu / 2,
        -B + width_const / 2,
        Fraction(-1),
        r,
        inflate_ramp=inflate_ramp,
    )
    upper = affine_iv(
        width_mu / 2 - A,
        width_const / 2 + B,
        Fraction(1),
        r,
        inflate_ramp=inflate_ramp,
    )
    sl, su = sign_of_positive(lower), sign_of_positive(upper)
    stats.add(sl, lower)
    stats.add(su, upper)
    if sl < 0 or su < 0:
        return False
    if sl > 0 and su > 0:
        return True
    return None


def corridor_count(
    theta_num: int,
    theta_den: int,
    j0: int,
    *,
    width_mu: Fraction,
    width_const: Fraction,
) -> tuple[int, CertStats, list[set[int]]]:
    stats = CertStats()
    dp: dict[int, int] = {0: 1}
    reachable: list[set[int]] = []
    for ell in range(1, LENGTH + 1):
        ndp: dict[int, int] = {}
        candidates: set[int] = set()
        for a, count in dp.items():
            for da in (0, 1):
                aa = a + da
                candidates.add(aa)
                decision = inside(
                    theta_num,
                    theta_den,
                    j0,
                    ell,
                    aa,
                    width_mu=width_mu,
                    width_const=width_const,
                    stats=stats,
                )
                if decision is None:
                    raise RuntimeError(
                        f"unresolved base comparison theta={theta_num}/{theta_den} "
                        f"j0={j0} ell={ell} a={aa}"
                    )
                if decision:
                    ndp[aa] = ndp.get(aa, 0) + count
        reachable.append(candidates)
        dp = ndp
        if not dp:
            break
    return sum(dp.values()), stats, reachable


def endpoint_inflation_mutation(
    theta_num: int,
    theta_den: int,
    j0: int,
    reachable: list[set[int]],
) -> dict[str, object]:
    """Find a formerly decidable reachable comparison made unresolved by ±1/16."""
    stats = CertStats()
    for ell, candidates in enumerate(reachable, start=1):
        for a in sorted(candidates):
            decision = inside(
                theta_num,
                theta_den,
                j0,
                ell,
                a,
                width_mu=Fraction(0),
                width_const=Fraction(401, 200),
                stats=stats,
                inflate_ramp=Fraction(1, 16),
            )
            if decision is None:
                return {
                    "flipped": True,
                    "theta": [theta_num, theta_den],
                    "j0": j0,
                    "ell": ell,
                    "a": a,
                    "inflation": "1/16",
                    "classifications_examined": stats.classifications,
                    "unresolved_seen": stats.unresolved,
                }
    return {
        "flipped": False,
        "theta": [theta_num, theta_den],
        "j0": j0,
        "inflation": "1/16",
        "classifications_examined": stats.classifications,
        "unresolved_seen": stats.unresolved,
    }


def stat_json(stats: CertStats) -> dict[str, object]:
    return {
        "classifications": stats.classifications,
        "unresolved": stats.unresolved,
        "minimum_certified_margin": str(stats.min_margin),
        "minimum_certified_margin_float_orientation_only": (
            float(stats.min_margin) if stats.min_margin is not None else None
        ),
    }


def main() -> None:
    hard_guard()
    start = time.monotonic()
    mu_cert = certify_mu_bracket()
    rows: list[dict[str, object]] = []
    reach_for_mutation: list[tuple[int, int, int, list[set[int]]]] = []

    for theta_num, theta_den in SPECS:
        for j0 in ANCHORS:
            for width_name, width in WIDE_WIDTHS:
                count, stats, reachable = corridor_count(
                    theta_num,
                    theta_den,
                    j0,
                    width_mu=Fraction(0),
                    width_const=width,
                )
                if width_name == "2.005":
                    reach_for_mutation.append((theta_num, theta_den, j0, reachable))
                row = {
                    "theta": [theta_num, theta_den],
                    "j0": j0,
                    "width": width_name,
                    "length": LENGTH,
                    "count": str(count),
                    "log2_count_over_length_orientation_only": math.log2(count) / LENGTH,
                    "threshold": "2^225",
                    "threshold_pass": count >= 1 << (
                        ENTROPY_NUMERATOR * LENGTH // ENTROPY_DENOMINATOR
                    ),
                    "certification": stat_json(stats),
                }
                rows.append(row)
                print(json.dumps(row, sort_keys=True), flush=True)

            count, stats, _ = corridor_count(
                theta_num,
                theta_den,
                j0,
                width_mu=Fraction(1),
                width_const=Fraction(-1),
            )
            row = {
                "theta": [theta_num, theta_den],
                "j0": j0,
                "width": "lambda",
                "length": LENGTH,
                "count": str(count),
                "exact_one_pass": count == 1,
                "certification": stat_json(stats),
            }
            rows.append(row)
            print(json.dumps(row, sort_keys=True), flush=True)

    # Mutation 1: the first reachable W=2.005 comparison that the deliberately
    # coarse/inflated endpoint enclosure can no longer certify.
    mutation_endpoint = {"flipped": False}
    for theta_num, theta_den, j0, reachable in reach_for_mutation:
        mutation_endpoint = endpoint_inflation_mutation(
            theta_num, theta_den, j0, reachable
        )
        if mutation_endpoint["flipped"]:
            break

    # Mutation 2: make the canonical width strictly smaller by 1/1000.
    narrow_rows: list[dict[str, object]] = []
    for theta_num, theta_den in SPECS:
        for j0 in ANCHORS:
            count, stats, _ = corridor_count(
                theta_num,
                theta_den,
                j0,
                width_mu=Fraction(1),
                width_const=Fraction(-1001, 1000),
            )
            narrow_rows.append(
                {
                    "theta": [theta_num, theta_den],
                    "j0": j0,
                    "width": "lambda-1/1000",
                    "count": str(count),
                    "exact_one": count == 1,
                    "certification": stat_json(stats),
                }
            )
    mutation_narrow = {
        "flipped": any(not row["exact_one"] for row in narrow_rows),
        "rows": narrow_rows,
    }

    wide_ok = all(
        row["threshold_pass"]
        for row in rows
        if row["width"] in {"2.005", "3"}
    )
    lambda_ok = all(
        row["exact_one_pass"] for row in rows if row["width"] == "lambda"
    )
    base_resolved = all(
        row["certification"]["unresolved"] == 0 for row in rows
    )
    registered_pass = (
        wide_ok
        and lambda_ok
        and base_resolved
        and bool(mutation_endpoint["flipped"])
        and bool(mutation_narrow["flipped"])
    )
    result = {
        "probe": "P1_certified_corridor_DP",
        "registered_domain": {
            "theta": [[2, 5], [9, 20]],
            "j0": list(ANCHORS),
            "length": LENGTH,
            "wide_widths": ["2.005", "3"],
            "canonical_width": "lambda=log_2(3)-1",
        },
        "mu_certificate": mu_cert,
        "root_bits": ROOT_BITS,
        "root_cache_entries": root_iv.cache_info().currsize,
        "rows": rows,
        "mutations": {
            "endpoint_interval_inflation": mutation_endpoint,
            "lambda_minus_1_over_1000": mutation_narrow,
        },
        "predicates": {
            "wide_counts_ge_2pow225": wide_ok,
            "lambda_counts_exactly_one": lambda_ok,
            "all_base_classifications_resolved": base_resolved,
            "endpoint_mutation_flips": bool(mutation_endpoint["flipped"]),
            "narrow_width_mutation_flips": bool(mutation_narrow["flipped"]),
        },
        "registered_pass": registered_pass,
        "elapsed_seconds": time.monotonic() - start,
    }
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    OUT = HERE / "output"
    OUT.mkdir(exist_ok=True)
    (OUT / "verdict.json").write_text(payload)
    (OUT / "verdict.sha256").write_text(
        hashlib.sha256(payload.encode()).hexdigest() + "  verdict.json\n"
    )
    print(
        "RESULT "
        + json.dumps(
            {
                "registered_pass": registered_pass,
                "predicates": result["predicates"],
                "elapsed_seconds": result["elapsed_seconds"],
            },
            sort_keys=True,
        )
    )
    raise SystemExit(0 if registered_pass else 1)


if __name__ == "__main__":
    main()

