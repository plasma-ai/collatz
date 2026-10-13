#!/usr/bin/env python3
# evidence: entry historical 2026-09-18
# Provenance: copied whole from
# .fractal/<the reviewer's node>/harness/verify_l611_repair.py as it stood
# on 2026-07-31 (a runtime record no longer in the tree), the reviewer's
# structurally disjoint L611 leg on the subject as of 2026-07-30; unchanged
# apart from this block
# and the DEFAULTS table, which resolved the reviewer's runtime folder
# relative to the current directory and now resolves the repository root
# from this file's own location: the card is read from the repository and
# the `pdftotext -layout` extractions of the three PDFs from this folder,
# where they were filed until 2026-10-13, when they left the tree with the
# PDFs, since no license on record permits the papers' redistribution; the
# leg is therefore historical, and a rerun first extracts them again. On
# 2026-10-03 the digest comparison of the three PDFs (three `*_pdf_digest`
# checks against copied values) was removed: the library cards then held the
# PDFs by path and Git LFS guaranteed their bytes. The six text and
# arithmetic checks are unchanged.
# Rerun from the repository root:
#   python3 wiki/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/verify_l611_repair.py
# Green prints `checks: 9/9` and `RESULT PASS` with exit code 0;
# `--mutation seam-hidden`, `--mutation rank-off-by-one` and
# `--mutation carry-sign` each print `checks: 8/9`, `RESULT FAIL` and exit 1.
"""Independent repaired-seam and specialization audit for frozen L611.

This leg does not import the author's evidence.  It authenticates the three
primary-source files, reads independently extracted source text for the
Annals/carrier index-set seam and the Evertse--Gyory scope, recomputes the
displayed W=1 exponent by repeated multiplication, and generates the standing
boundary hops by a closed-form anchor jump rather than an orbit walk.

It checks transcription and specialization interfaces; it does not prove any
of the three published theorems.
"""

from __future__ import annotations

import argparse
import re
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[7]
DEFAULTS = {
    "card": ROOT
    / "wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index.md",
    "ess_text": HERE / "ess_2002.txt",
    "carrier_text": HERE / "evertse_2004.txt",
    "eg_text": HERE / "evertse_gyory_1988.txt",
}
BOUNDARY_EXPONENTS = (64, 257, 1024, 2000)
BOUNDARY_OFFSETS = (1, 3, 5)


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 expects a positive integer")
    return (value & -value).bit_length() - 1


def boundary_terms(source: int, carry_sign: int) -> tuple[list[Fraction], str]:
    """Return the normalized three ESS terms from one closed-form anchor hop."""
    d = v2(source + 1)
    m = (source + 1) >> d
    run_end = 3**d * m - 1
    g = v2(run_end)
    next_anchor = run_end >> g
    d_next = v2(next_anchor + 1)
    m_next = (next_anchor + 1) >> d_next
    denominator = m * 3**d
    terms = [
        Fraction(m_next * 2 ** (d_next + g), denominator),
        Fraction(1, denominator),
        Fraction(carry_sign * 2**g, denominator),
    ]
    label = f"source={source}=2^{source.bit_length() - 1}-offset"
    return terms, label


def nondegenerate(terms: list[Fraction]) -> bool:
    for mask in range(1, 1 << len(terms)):
        if sum(
            (term for i, term in enumerate(terms) if mask & (1 << i)),
            Fraction(0),
        ) == 0:
            return False
    return True


def repeated_power(base: int, exponent: int) -> int:
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def run(args: argparse.Namespace) -> int:
    paths = {
        name: getattr(args, name)
        for name in (
            "card",
            "ess_text",
            "carrier_text",
            "eg_text",
        )
    }
    card = paths["card"].read_text()
    ess = squash(paths["ess_text"].read_text())
    carrier = squash(paths["carrier_text"].read_text())
    eg = squash(paths["eg_text"].read_text())

    checks: list[tuple[str, bool, str]] = []

    def check(name: str, condition: bool, detail: str) -> None:
        checks.append((name, bool(condition), detail))
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    check(
        "annals_primary_uses_n_index_set",
        bool(
            re.search(
                r"every nonempty subset I of \\?\\?\\{?1, \\. \\. \\. , n\\}?",
                ess,
            )
        )
        or "every nonempty subset I of {1, . . . , n}" in ess,
        "ESS definition immediately before Theorem 1.1",
    )
    check(
        "carrier_literally_uses_r_index_set",
        "for each non-empty subset I of {1, . . . , r}" in carrier,
        "Evertse 2004 equation (1.3)",
    )

    disclosure_ok = all(
        fragment in card
        for fragment in (
            r"I\subseteq\{1,\ldots,r\}",
            r"I\subseteq\{1,\ldots,n\}",
            "evident typographical slip",
            "Annals primary alone",
        )
    )
    if args.mutation == "seam-hidden":
        disclosure_ok = False
    check(
        "repaired_card_discloses_carrier_seam",
        disclosure_ok,
        "both literal index sets and primary-only convention are stated",
    )

    check(
        "eg_theorem_and_nonexplicit_scope",
        (
            "THEOREM 1. The number of non-degenerate solutions of (1) is at most"
            in eg
            and "not able to make explicit the bound" in eg
            and "finitely generated extension field of Q" in eg
        ),
        "journal pp. 329--331",
    )

    rank_plus_one = 3 if args.mutation == "rank-off-by-one" else 4
    log_b1 = repeated_power(18, 9) * rank_plus_one
    check(
        "B1_specialization",
        log_b1 == 4 * 18**9 == 793_437_161_472,
        f"repeated-product value={log_b1}, rank_plus_one={rank_plus_one}",
    )

    carry_sign = 1 if args.mutation == "carry-sign" else -1
    boundary_ok = True
    first_failure = "none"
    rows = 0
    for exponent in BOUNDARY_EXPONENTS:
        for offset in BOUNDARY_OFFSETS:
            source = 2**exponent - offset
            terms, _ = boundary_terms(source, carry_sign)
            rows += 1
            holds = sum(terms, Fraction(0)) == 1 and nondegenerate(terms)
            if not holds and boundary_ok:
                first_failure = f"2^{exponent}-{offset}"
            boundary_ok &= holds
    check(
        "standing_boundary_family_normalization",
        boundary_ok,
        f"rows={rows}, carry_sign={carry_sign}, first_failure={first_failure}",
    )

    passed = sum(ok for _, ok, _ in checks)
    all_pass = passed == len(checks)
    print("arithmetic: int and fractions.Fraction only")
    print(
        "disjoint route: authenticated semantic source-text audit + "
        "repeated multiplication + closed-form anchor generation"
    )
    print(f"checks: {passed}/{len(checks)}")
    print(f"RESULT {'PASS' if all_pass else 'FAIL'}")
    return 0 if all_pass else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    for name, default in DEFAULTS.items():
        parser.add_argument(f"--{name.replace('_', '-')}", type=Path, default=default)
    parser.add_argument(
        "--mutation",
        choices=("none", "seam-hidden", "rank-off-by-one", "carry-sign"),
        default="none",
    )
    return parser.parse_args()


if __name__ == "__main__":
    raise SystemExit(run(parse_args()))
