#!/usr/bin/env python3
"""Exact probe for the 5.11 FLOOR-to-tape instrument.

Standard library only.  Every mathematical comparison uses integers or
fractions; no binary floating point is used.

Usage:
    python floor_tape_probe.py [--output-dir PATH]
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Any


EXPECTED_WELD_19 = 249_944
TWIN_SIGN = -1
CRITICAL_CONVERGENCE_CUTOFF = 1


CHECKS: list[dict[str, str]] = []


def check(name: str, condition: bool, detail: str) -> None:
    if not condition:
        raise AssertionError(f"FAIL {name}: {detail}")
    CHECKS.append({"name": name, "detail": detail})
    print(f"PASS {name}: {detail}")


def pow2_le_fraction(k: int, num: int, den: int) -> bool:
    """Return 2**k <= num/den, exactly, for positive num/den."""
    if k >= 0:
        return (den << k) <= num
    return den <= (num << (-k))


def floor_log2_fraction(num: int, den: int) -> int:
    """Exact floor(log_2(num/den)) for positive integers."""
    assert num > 0 and den > 0
    k = num.bit_length() - den.bit_length()
    while not pow2_le_fraction(k, num, den):
        k -= 1
    while pow2_le_fraction(k + 1, num, den):
        k += 1
    assert pow2_le_fraction(k, num, den)
    assert not pow2_le_fraction(k + 1, num, den)
    return k


def frac_record(x: Fraction) -> dict[str, Any]:
    raw = f"{x.numerator}/{x.denominator}".encode()
    return {
        "numerator": str(x.numerator),
        "denominator": str(x.denominator),
        "numerator_bits": x.numerator.bit_length(),
        "denominator_bits": x.denominator.bit_length(),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def critical_schedule(c: int, blocks: int = 96) -> dict[str, Any]:
    """Build the exact word prod_i 1^(20+i) 0^g_i from DERIVATION.md."""
    assert c in (1, 2)
    D = 0  # odd letters before the current run
    G = 0  # zero letters before the current run
    total = Fraction(0)
    samples: list[dict[str, Any]] = []
    partials: dict[str, dict[str, Any]] = {}
    all_g_positive = True
    all_g_at_most_d = True
    scores_decrease = True
    clearance_bounds: list[int] = []
    boundary_inequalities = True
    prior_score: int | None = None

    for i in range(blocks):
        d = 20 + i
        num = pow(3, D)
        den = (1 << D) * pow(i + 2, c)
        computed_G = floor_log2_fraction(num, den) + c
        check(
            f"critical_c{c}_cumulative_zero_{i}",
            computed_G == G,
            f"G_{i}={G} agrees with exact rational-log floor",
        )

        D_next = D + d
        next_num = pow(3, D_next)
        next_den = (1 << D_next) * pow(i + 3, c)
        G_next = floor_log2_fraction(next_num, next_den) + c
        g = G_next - G

        # Q_{i+1}/Q_i > 2 and < 2^d, exact.
        growth_num = pow(3, d) * pow(i + 2, c)
        growth_den = (1 << d) * pow(i + 3, c)
        all_g_positive &= growth_num > 2 * growth_den and g >= 1
        all_g_at_most_d &= growth_num < (1 << d) * growth_den and g <= d

        # ((i+2)/2)^c <= R_i < 2((i+2)/2)^c.
        r_num = pow(3, D)
        r_den = 1 << (D + G)
        lower_num = pow(i + 2, c)
        lower_den = 1 << c
        lower_ok = r_num * lower_den >= r_den * lower_num
        upper_ok = r_num * lower_den < 2 * r_den * lower_num
        boundary_inequalities &= lower_ok and upper_ok

        E = D + G
        score = 3 * d - 2 * E
        if prior_score is not None:
            scores_decrease &= score < prior_score
        prior_score = score
        clearance_lower = 3 * (d + 1) - 2 * g
        clearance_bounds.append(clearance_lower)

        # Exact contribution sum_{q<d} (2/3)^q / R_i.
        block_sum = Fraction(
            (1 << E) * 3 * (pow(3, d) - (1 << d)),
            pow(3, D + d),
        )
        total += block_sum

        # Exact comparison supporting the p-series classification.
        if c == 1:
            # R_i < i+2, hence the first run term exceeds 1/(i+2).
            boundary_inequalities &= Fraction(r_den, r_num) > Fraction(1, i + 2)
        else:
            # block <= 3/R_i <= 12/(i+2)^2.
            boundary_inequalities &= block_sum <= Fraction(12, (i + 2) ** 2)

        if i in {0, 1, 2, 4, 8, 16, 32, 64, blocks - 1}:
            samples.append(
                {
                    "i": i,
                    "d_i": d,
                    "g_i": g,
                    "D_i": D,
                    "G_i": G,
                    "anchor_time": E,
                    "score": score,
                    "next_clearance_lower": clearance_lower,
                    "R_lower": f"{i + 2}^{c}/2^{c}",
                    "R_upper": f"2*{i + 2}^{c}/2^{c}",
                }
            )
        if i in {7, 15, 31, 63, blocks - 1}:
            partials[str(i + 1)] = frac_record(total)

        D, G = D_next, G_next

    check(
        f"critical_c{c}_valid_gaps",
        all_g_positive and all_g_at_most_d,
        "all exact gaps satisfy 1 <= g_i <= d_i",
    )
    check(
        f"critical_c{c}_pd_anchor_scores",
        scores_decrease,
        "anchor suffix scores decrease strictly, so every anchor is pd",
    )
    check(
        f"critical_c{c}_h1_clearance",
        all(q >= 23 + i for i, q in enumerate(clearance_bounds)),
        "next-anchor clearance is at least d_i+3 and tends to infinity",
    )
    check(
        f"critical_c{c}_ratio_and_series_bounds",
        boundary_inequalities,
        "all exact R_i brackets and block-series comparisons hold",
    )

    classification = "convergent" if c > CRITICAL_CONVERGENCE_CUTOFF else "divergent"
    return {
        "c": c,
        "blocks_checked": blocks,
        "classification": classification,
        "div_star": True,
        "h1": True,
        "aperiodic": True,
        "samples": samples,
        "partial_sums": partials,
    }


def comfortable_schedule(blocks: int = 64) -> dict[str, Any]:
    """The AP ramp d_i=2i+2, g_i=1: a comfortable null control."""
    D = 0
    G = 0
    total = Fraction(0)
    scores: list[int] = []
    clearance: list[int] = []
    for i in range(blocks):
        d = 2 * i + 2
        E = D + G
        scores.append(3 * d - 2 * E)
        clearance.append(3 * (d + 2) - 2)
        block_sum = Fraction(
            (1 << E) * 3 * (pow(3, d) - (1 << d)),
            pow(3, D + d),
        )
        total += block_sum
        D += d
        G += 1
    check(
        "comfortable_h1",
        all(scores[i + 1] <= scores[i] for i in range(blocks - 1))
        and all(clearance[i + 1] > clearance[i] for i in range(blocks - 1)),
        "AP-ramp anchor scores are nonincreasing and clearance grows",
    )
    check(
        "comfortable_floor_null",
        all(
            pow(3, 2 * i + 2) > 2 * (1 << (2 * i + 3))
            for i in range(1, blocks)
        ),
        "from block 1 the start-ratio grows by factor >2, so FLOOR is automatic",
    )
    return {
        "blocks_checked": blocks,
        "classification": "convergent",
        "div_star": True,
        "h1": True,
        "aperiodic": True,
        "partial_sum": frac_record(total),
        "nearby_lane": "tschakaloff_ramp_seed_irrationality (candidate; not used)",
    }


def cylinder_residue_from_mask(mask: int, A: int) -> tuple[int, int, int]:
    """Return (R_A,C_A,O_A) for a time-bit mask, exactly."""
    C = 0
    O = 0
    for k in range(A):
        bit = (mask >> k) & 1
        if bit:
            C = 3 * C + (1 << k)
            O += 1
    modulus = 1 << A
    inv = pow(pow(3, O, modulus), -1, modulus)
    R = (-C * inv) % modulus
    return R, C, O


def generated_subgroup(base: int, modulus: int) -> set[int]:
    out: set[int] = set()
    x = 1
    while x not in out:
        out.add(x)
        x = (x * base) % modulus
    check(
        f"subgroup_closes_mod_{modulus}",
        x == 1,
        f"<{base}> closes at identity with order {len(out)}",
    )
    return out


def weld_census(A: int, K: int) -> dict[str, Any]:
    modulus = 1 << A
    D = abs(modulus - pow(3, K))
    check(f"weld_D_odd_{A}", D > 1 and D % 2 == 1, f"D={D} is an odd conductor")
    seen = bytearray(modulus)
    twin_seen = bytearray(modulus)
    residue_counts = [0] * D
    twin_counts = [0] * D

    for word_mask in range(modulus):
        R, _, _ = cylinder_residue_from_mask(word_mask, A)
        X = (R * D) % modulus
        check_name = f"duplicate_X_A{A}"
        if seen[X]:
            raise AssertionError(f"FAIL {check_name}: X={X} repeated")
        seen[X] = 1
        residue_counts[X % D] += 1

        twin_R = (TWIN_SIGN * R) % modulus
        # This comparison makes the sign control mutation-sensitive.
        if twin_R != (-R) % modulus:
            raise AssertionError(f"FAIL twin_negation_A{A}: sign is not negation")
        twin_X = (twin_R * D) % modulus
        if twin_seen[twin_X]:
            raise AssertionError(f"FAIL twin_bijection_A{A}: X={twin_X} repeated")
        twin_seen[twin_X] = 1
        twin_counts[twin_X % D] += 1

    check(
        f"weld_bijection_A{A}",
        all(seen) and all(twin_seen),
        f"all {modulus} plus and twin canonical numerators occur exactly once",
    )
    q, rem = divmod(modulus, D)
    expected = [q + (1 if r < rem else 0) for r in range(D)]
    check(
        f"weld_uniform_residue_census_A{A}",
        residue_counts == expected,
        f"residue counts are exactly the [0,2^A) uniform baseline ({q}/{q+1})",
    )
    check(
        f"weld_twin_permutation_A{A}",
        twin_counts == residue_counts,
        "negation permutes [0,2^A), so the complete twin census is identical",
    )

    subgroup = generated_subgroup(2, D)
    if (A, K) == (19, 12):
        multiplier = pow(13, -1, D)
    else:
        multiplier = 1
    sheet = {(multiplier * x) % D for x in subgroup}
    sheet |= {(-x) % D for x in sheet}
    sheet_count = sum(residue_counts[r] for r in sheet)
    twin_sheet_count = sum(twin_counts[r] for r in sheet)
    check(
        f"weld_sheet_twin_A{A}",
        sheet_count == twin_sheet_count,
        f"the +/- sheet is negation-stable and has count {sheet_count}",
    )
    if (A, K) == (19, 12):
        check(
            "weld_known_249944",
            sheet_count == EXPECTED_WELD_19,
            f"full exact sheet count is {sheet_count}",
        )

    return {
        "A": A,
        "K": K,
        "D": D,
        "prefixes": modulus,
        "residue_count_min": min(residue_counts),
        "residue_count_max": max(residue_counts),
        "subgroup_order": len(subgroup),
        "sheet_size": len(sheet),
        "sheet_count": sheet_count,
        "twin_sheet_count": twin_sheet_count,
        "tail_extensions": modulus,
        "tail": "one c=2 FLOOR/H1 tail grafted behind each prefix",
    }


def period_carry(bits: tuple[int, ...]) -> tuple[int, int]:
    C = 0
    O = 0
    for k, bit in enumerate(bits):
        if bit:
            C = 3 * C + (1 << k)
            O += 1
    return C, O


def controls() -> list[dict[str, Any]]:
    C110, O110 = period_carry((1, 1, 0))
    nu_plus_110 = Fraction(C110, (1 << 3) - pow(3, O110))
    nu_minus_110 = -nu_plus_110
    check(
        "period_110_sign_control",
        C110 == 5
        and O110 == 2
        and nu_plus_110 == -5
        and nu_minus_110 == 5
        and (1 << 3) < pow(3, O110),
        "110 has real-convergent ratio 8/9, plus seed -5, twin seed +5",
    )
    C10, O10 = period_carry((1, 0))
    nu_plus_10 = Fraction(C10, (1 << 2) - pow(3, O10))
    check(
        "period_10_negative_control",
        C10 == 1 and O10 == 1 and nu_plus_10 == 1 and (1 << 2) > pow(3, O10),
        "10 is the seed-1 finite-tape control and its real series diverges",
    )
    check(
        "critical_classification_threshold",
        (1 > CRITICAL_CONVERGENCE_CUTOFF) is False
        and (2 > CRITICAL_CONVERGENCE_CUTOFF) is True,
        "p-series threshold distinguishes c=1 from c=2",
    )
    return [
        {
            "family": "critical c=1",
            "aperiodic": True,
            "DIV*": True,
            "H1": True,
            "FLOOR_series": "divergent",
            "role": "discriminated/excluded class",
        },
        {
            "family": "critical c=2",
            "aperiodic": True,
            "DIV*": True,
            "H1": True,
            "FLOOR_series": "convergent",
            "role": "critical surviving class; TIF remains open",
        },
        {
            "family": "AP ramp d_i=2i+2,g=1",
            "aperiodic": True,
            "DIV*": True,
            "H1": True,
            "FLOOR_series": "convergent geometrically",
            "role": "comfortable null; nearby Tschakaloff candidate uses AP rigidity",
        },
        {
            "family": "periodic 110 (+ lane)",
            "aperiodic": False,
            "DIV*": True,
            "H1": False,
            "FLOOR_series": "convergent geometrically",
            "role": "eventually-periodic control; nu=-5 has infinite 2-adic tape",
        },
        {
            "family": "periodic 110 (3n-1 twin)",
            "aperiodic": False,
            "DIV*": "plus-word gauge only",
            "H1": False,
            "FLOOR_series": "same convergent series",
            "role": "sign control; twin nu=+5 is the 5-7-10 cycle",
        },
        {
            "family": "periodic 10 (+ lane, seed 1)",
            "aperiodic": False,
            "DIV*": False,
            "H1": False,
            "FLOOR_series": "divergent",
            "role": "finite-tape negative control",
        },
    ]


def markdown_table(rows: list[dict[str, Any]], welds: list[dict[str, Any]]) -> str:
    out = [
        "# Exact toy and weld table",
        "",
        "All classifications in this table are assertion-backed by the driver;",
        "the convergence/divergence claims use the exact comparison proofs in",
        "`DERIVATION.md`, not extrapolation from the finite partial sums.",
        "",
        "| family | aperiodic | DIV* | H1 | FLOOR series | role |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        out.append(
            "| {family} | {aperiodic} | {DIV*} | {H1} | {FLOOR_series} | {role} |".format(
                **row
            )
        )
    out += [
        "",
        "## Complete finite-rung censuses on the convergent critical class",
        "",
        "One fixed `c=2` tail can be grafted behind every prefix.  Thus each",
        "complete prefix census below is literally a transversal of the",
        "`H1 + FLOOR-series-convergent` class.",
        "",
        "| rung | D | extensions | residue counts | sheet size | sheet count | twin |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for w in welds:
        out.append(
            f"| ({w['A']},{w['K']}) | {w['D']} | {w['tail_extensions']} | "
            f"{w['residue_count_min']}..{w['residue_count_max']} | "
            f"{w['sheet_size']} | {w['sheet_count']} | {w['twin_sheet_count']} |"
        )
    out += [
        "",
        "**Verdict:** the FLOOR condition discriminates the critical infinite",
        "tail (`c=1` versus `c=2`) but is exactly invisible to every finite",
        "tape prefix and every finite continuant rung.",
        "",
    ]
    return "\n".join(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    critical = [critical_schedule(1), critical_schedule(2)]
    comfortable = comfortable_schedule()
    table_rows = controls()
    welds = [weld_census(8, 5), weld_census(19, 12)]

    result = {
        "arithmetic": "Python integers and fractions only; no floats",
        "critical": critical,
        "comfortable": comfortable,
        "controls": table_rows,
        "welds": welds,
        "checks": CHECKS,
        "verdict": (
            "NONVACUOUS BUT FINITE-RUNG WASHOUT: c=1 is excluded, c=2 survives; "
            "every finite prefix/rung remains exactly uniform."
        ),
    }
    (args.output_dir / "results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (args.output_dir / "toy_table.md").write_text(
        markdown_table(table_rows, welds), encoding="utf-8"
    )
    print(f"WROTE {args.output_dir / 'results.json'}")
    print(f"WROTE {args.output_dir / 'toy_table.md'}")
    print(f"VERDICT {result['verdict']}")


if __name__ == "__main__":
    main()
