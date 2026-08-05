#!/usr/bin/env python3
"""Exact (H)-coordinate probes on three word families.

Usage:
    python3 probe_families.py [OUTPUT_DIRECTORY]

The output destination defaults beside this script.  For W-star and the coded
word, K <= 16 is globally certified by the local-template exhaustion: every
run and gap segment has length > K, so no factor crosses two boundaries.
For the plateau family, the inserted de Bruijn word proves p(K)=2^K globally.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

from word_tools import (
    factor_first_occurrences,
    greedy_word,
    local_template_language,
    max_window_excess,
    plateau_word,
    ratio_interval,
)


def row_for_global_language(
    name: str, word: bytes, k: int, language: set[bytes]
) -> dict[str, object]:
    first = factor_first_occurrences(word, k)
    if set(first) != language:
        missing = len(language - set(first))
        extra = len(set(first) - language)
        raise AssertionError((name, k, missing, extra))
    r = 1 + max(first.values())
    h = r + k
    excess = max_window_excess(word, h)
    p = len(language)
    return {
        "family": name,
        "K": k,
        "p": p,
        "R": r,
        "h": h,
        "max_window_excess": excess.json(),
        "cap_ratios_E_times_K_pow_over_p": {
            str(a): ratio_interval(excess, k**a, p) for a in (0, 1, 2, 3)
        },
        "global_exactness": "local-template exhaustion (K <= 16)",
    }


def main() -> int:
    root = Path(__file__).resolve().parent
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "output" / "probe_families"
    outdir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    checks = 0

    wstar, _ = greedy_word(80_000, coded=False)
    coded, _ = greedy_word(80_000, coded=True)
    for k in (4, 6, 8, 10, 12, 14, 16):
        for name, word, is_coded in (
            ("W_star_rotation_coded", wstar, False),
            ("W_dB_candidate", coded, True),
        ):
            language = local_template_language(k, is_coded)
            row = row_for_global_language(name, word, k, language)
            rows.append(row)
            checks += 1
            print(
                f"PASS {name} K={k} p={row['p']} R={row['R']} "
                f"E={row['max_window_excess']['exact_form']}"
            )

    for k in (4, 6, 8, 10, 12):
        q = k * (1 << k)
        word, rich_end = plateau_word(k, q)
        first = factor_first_occurrences(word, k)
        if len(first) != 1 << k:
            raise AssertionError(("plateau not rich", k, len(first)))
        r = 1 + max(first.values())
        h = r + k
        if h > len(word):
            raise AssertionError(("short plateau generation", k, h, len(word)))
        excess = max_window_excess(word, h)
        p = 1 << k
        row = {
            "family": "presentation_delay_plateau",
            "K": k,
            "q": q,
            "rich_block_end": rich_end,
            "p": p,
            "R": r,
            "h": h,
            "max_window_excess": excess.json(),
            "cap_ratios_E_times_K_pow_over_p": {
                str(a): ratio_interval(excess, k**a, p) for a in (0, 1, 2, 3)
            },
            "global_exactness": "p=2^K is the binary maximum, so all first occurrences and R are final",
        }
        rows.append(row)
        checks += 1
        print(
            f"PASS presentation_delay_plateau K={k} q={q} p={p} R={r} "
            f"E={excess.ones}*log2(3)-{excess.length}"
        )

    theory_rows = []
    for q in (1, 2, 4, 8, 12, 16, 20, 24, 32):
        k = 4 * q * q + 89 * q
        p_lower = 1 << q
        log_h_upper = Fraction(32 * k + 222, 5)
        e_upper = Fraction(32 * k + 227, 5)
        theory_rows.append(
            {
                "q": q,
                "K_q": k,
                "p_lower": p_lower,
                "R_upper_exact": f"(12*{k}+121)*2^(3*{k}+10)",
                "log2_Hstar_upper": f"{log_h_upper.numerator}/{log_h_upper.denominator}",
                "E_upper": f"{e_upper.numerator}/{e_upper.denominator}",
                "ratio_uppers_K_pow_A_logH_over_p": {
                    str(a): (
                        f"{(log_h_upper * (k ** a) / p_lower).numerator}/"
                        f"{(log_h_upper * (k ** a) / p_lower).denominator}"
                    )
                    for a in (0, 1, 2, 3)
                },
            }
        )
    checks += len(theory_rows)

    report = {
        "stamp": "equal_composition_debruijn_class",
        "outcome": "Computational evidence",
        "arithmetic": (
            "Factors, first starts, p, R, and maximizing (ones,length) pairs are exact. "
            "All log2(3) comparisons and ratio intervals use rigorous Fraction enclosures; "
            "decimal endpoints are reading aids."
        ),
        "rows": rows,
        "candidate_theorem_bound_rows": theory_rows,
        "checks": checks,
        "failures": 0,
    }
    (outdir / "h_probe_results.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(f"CHECKS={checks} FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
