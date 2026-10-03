#!/usr/bin/env python3
# evidence: entry historical 2026-07-29
"""Independent exact/structural attack harness for frozen claim L566.

Author route (frozen ``L566/evidence/main.py``): check relocation metadata and
decide the displayed log2(3)-3/2 decimal by two giant integer powers.

Verifier route (this file): without importing author code,

1. parses the frozen claim and every load-bearing dependency card;
2. checks that L566's exact four-gap conclusion consumes tier-0 cards which
   themselves explicitly say their relevant warrants are absent, external, or
   still owed;
3. checks the four open doors against the claimed residual inventory;
4. independently encloses log2(3) by exact rational atanh series, a different
   primitive from the author's giant-power comparisons; and
5. re-derives the L544 density comparison by exact integer algebra.

The default exit is 0 exactly when the adverse warrant finding and the
independent arithmetic checks reproduce.  All decisions use Python integers,
``fractions.Fraction``, and exact text/frontmatter parsing; no float occurs.

Inputs that make the leg fail include: removing either "Residual exactly"
claim from L566; changing any named open door; promoting an expected tier-0
dependency without changing this frozen audit; removing a dependency card's
explicit missing-warrant admission; or violating either exact arithmetic
interval.  ``--negative-control`` removes L396's two missing-pass admissions
in memory and exits 0 only if the ordinary checker detects that mutation.

Exact rerun from the repository root, with ``<scratch>`` any writable
directory outside the corpus holding a full ``git archive`` extraction of
commit dc7eab8c759a9aad567565a1301e03056373abae (the leg also reads the
``math/wall/wallb/connector/L402_am3_arrival_lock`` card):

  git archive dc7eab8c759a9aad567565a1301e03056373abae | tar -xf - -C <scratch>
  python3 \
    collatz/theory/g2_divergence/L566_carry_four_gap_reduction/evidence/verify/harness/verify_l566.py \
    --root <scratch>
"""

from __future__ import annotations

import argparse
import re
import sys
from fractions import Fraction
from pathlib import Path


G2 = Path("math/g2_divergence")
TARGET = G2 / "L566_carry_four_gap_reduction"


def read(root: Path, relative: Path) -> str:
    path = root / relative
    if not path.is_file():
        raise AssertionError(f"missing frozen input: {relative}")
    return path.read_text(encoding="utf-8")


def scalar(text: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}: ([^\n]+)$", text)
    if match is None:
        raise AssertionError(f"missing scalar frontmatter key {key!r}")
    return match.group(1).strip()


def dependencies(text: str) -> set[str]:
    match = re.search(
        r"(?ms)^depends_on:\n(?P<body>(?:  - L[0-9]+\n)*)"
        r"(?=created:|updated:|---$)",
        text,
    )
    if match is None:
        raise AssertionError("missing/ill-formed depends_on block")
    return set(re.findall(r"(?m)^  - (L[0-9]+)$", match.group("body")))


def statement(text: str) -> str:
    match = re.search(r"(?ms)^statement: \|\n(?P<body>.*?)^status:", text)
    if match is None:
        raise AssertionError("missing statement block")
    return match.group("body")


def require_all(label: str, text: str, needles: tuple[str, ...]) -> None:
    normalized_text = re.sub(r"\s+", " ", text)
    missing = [
        needle
        for needle in needles
        if re.sub(r"\s+", " ", needle) not in normalized_text
    ]
    if missing:
        raise AssertionError(f"{label}: missing required carriers {missing!r}")


def ln_integer_interval(value: int, terms: int = 48) -> tuple[Fraction, Fraction]:
    """Certified interval for ln(value), via 2*atanh((v-1)/(v+1))."""
    if value <= 1 or terms <= 0:
        raise ValueError("value > 1 and terms > 0 required")
    z = Fraction(value - 1, value + 1)
    partial = sum(
        (2 * z ** (2 * n + 1) / (2 * n + 1) for n in range(terms)),
        Fraction(0),
    )
    # Since 1/(2n+1) <= 1/(2N+1) for n>=N:
    remainder_upper = (
        2
        * z ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - z * z))
    )
    return partial, partial + remainder_upper


def check_log_interval() -> tuple[Fraction, Fraction]:
    ln2_lo, ln2_hi = ln_integer_interval(2)
    ln3_lo, ln3_hi = ln_integer_interval(3)
    ratio_lo = ln3_lo / ln2_hi
    ratio_hi = ln3_hi / ln2_lo
    claimed_lo = Fraction(15_849_625, 10_000_000)
    claimed_hi = Fraction(15_849_626, 10_000_000)
    if not (claimed_lo <= ratio_lo <= ratio_hi < claimed_hi):
        raise AssertionError(
            "rational-series enclosure does not certify "
            "1.5849625 <= log2(3) < 1.5849626"
        )
    return ratio_lo, ratio_hi


def check_density_comparison(scan_max: int = 10_000) -> int:
    # Boundary: the asserted a>=2 comparison reverses at a=1.
    if not Fraction(3, 5) > Fraction(1, 2):
        raise AssertionError("a=1 boundary did not reverse")
    for a in range(2, scan_max + 1):
        if not Fraction(3, 5 * a**3) < Fraction(1, a + 1):
            raise AssertionError(f"density comparison failed at a={a}")
    # Infinite proof certificate:
    # f(a)=5a^3-3a-3, f(2)=31, and
    # f(a+1)-f(a)=15a^2+15a+2 > 0 for every integer a>=0.
    if 5 * 2**3 - 3 * 2 - 3 != 31:
        raise AssertionError("wrong base certificate for density comparison")
    for a in range(0, scan_max + 1):
        if 15 * a * a + 15 * a + 2 <= 0:
            raise AssertionError(f"monotonicity certificate failed at a={a}")
    return scan_max - 1


def check_claim_and_doors(root: Path) -> tuple[str, set[str]]:
    target = read(root, TARGET / "_index.md")
    if scalar(target, "status") != "proved" or scalar(target, "tier") != "0":
        raise AssertionError("frozen L566 is not status proved, tier 0")
    strong_surface = statement(target)
    require_all(
        "L566 theorem surface",
        strong_surface,
        (
            "Residual exactly: G1",
            "residual exactly ONE coset-coherence inequality",
            "kill(CARRY) therefore reduces to exactly four named gaps",
            "every other known instrument class closed",
            "(DESIGN LAW): a SAT-side kill",
        ),
    )
    expected_dependencies = {
        "L325",
        "L343",
        "L396",
        "L402",
        "L540",
        "L541",
        "L542",
        "L543",
        "L544",
        "L545",
        "L548",
        "L567",
        "L568",
    }
    actual_dependencies = dependencies(target)
    if actual_dependencies != expected_dependencies:
        raise AssertionError(
            f"L566 dependency inventory changed: {sorted(actual_dependencies)}"
        )

    expected_doors = {
        "cesaro_positive_density",
        "seam_gap",
        "drs_pricing",
        "coset_coherence_inequality",
    }
    doors_root = root / TARGET / "doors"
    actual_doors = {
        child.name
        for child in doors_root.iterdir()
        if child.is_dir() and (child / "_index.md").is_file()
    }
    if actual_doors != expected_doors:
        raise AssertionError(f"four-door inventory changed: {sorted(actual_doors)}")
    for door in sorted(expected_doors):
        card = read(root, TARGET / "doors" / door / "_index.md")
        if scalar(card, "status") != "open":
            raise AssertionError(f"door {door} is not open")
    return target, actual_dependencies


def dependency_cards(root: Path) -> dict[str, str]:
    paths = {
        "L396": G2 / "L396_carry_deep_sat_reduction" / "_index.md",
        "L402": Path("math/wall/wallb/connector/L402_am3_arrival_lock/_index.md"),
        "L540": G2 / "L540_carry_window_trilemma" / "_index.md",
        "L541": G2 / "L541_saturation_ledger_and_dfa" / "_index.md",
        "L542": G2 / "L542_bounded_depth_occupancy_split" / "_index.md",
        "L543": G2 / "L543_depth_mantissa_factorization" / "_index.md",
        "L544": G2 / "L544_deep_funnel_single_inequality" / "_index.md",
        "L545": G2 / "L545_kernel_exact_aggregate_and_pricing" / "_index.md",
        "L567": G2 / "L567_deep_funnel_identification" / "_index.md",
        "L568": G2 / "L568_coset_minimum_reduction" / "_index.md",
    }
    return {claim_id: read(root, path) for claim_id, path in paths.items()}


def check_admissions(cards: dict[str, str]) -> None:
    for claim_id, card in cards.items():
        if scalar(card, "tier") != "0":
            raise AssertionError(f"{claim_id}: expected frozen tier 0")

    require_all(
        "L396 forced structure",
        cards["L396"],
        (
            "were never given a fresh independent pass",
            "everything (F1)-(F3) assert rides recorded standing",
            "forced_structure_pass",
        ),
    )
    require_all(
        "L402 canonicalization",
        cards["L402"],
        (
            "clauses (ii)-(iv) adopted from the source row",
            "not warranted here",
            "re-derive the canonicalization threshold",
        ),
    )
    require_all(
        "L540 entropy/pin ceiling",
        cards["L540"],
        (
            "claim's warrant lives OUTSIDE the tree",
            "does not reconstruct",
            "does not prove the zero-entropy",
        ),
    )
    require_all(
        "L541 Cesaro/saturation",
        cards["L541"],
        (
            "claim's warrant lives OUTSIDE the tree",
            "evidence does not prove the Cesàro bound",
            "remain external-warrant",
        ),
    )
    require_all(
        "L542 occupancy/DRS",
        cards["L542"],
        (
            "claim's warrant lives OUTSIDE the tree",
            "universal occupancy proof",
            "DRS dichotomy remain",
        ),
    )
    require_all(
        "L544 funnel closures",
        cards["L544"],
        (
            "definitions and the five individual",
            "does not invent",
            "warrant lives\nOUTSIDE the tree",
        ),
    )
    require_all(
        "L545 kernel/pricing",
        cards["L545"],
        (
            "not defined in this corpus",
            "warrant lives OUTSIDE the tree",
            "does not define or reconstruct",
        ),
    )
    require_all(
        "L567 target identity",
        cards["L567"],
        (
            "not as an identity with L568's",
            "neither exists in this corpus",
        ),
    )
    require_all(
        "L568 missing bound",
        cards["L568"],
        (
            "(MISSING): the bound itself",
            "no row here or",
            "lower-bounds any windowed coset minimum",
        ),
    )


def check_author_scope(root: Path) -> None:
    author_leg = read(root, TARGET / "evidence" / "main.py")
    require_all(
        "L566 author evidence scope",
        author_leg,
        (
            "no machine leg can add content",
            "NAMED HYPOTHESES",
            "not re-derived",
            "3 ** 5000000 < 2 ** 7924813",
        ),
    )


def ordinary_run(root: Path) -> int:
    _, dependencies_seen = check_claim_and_doors(root)
    cards = dependency_cards(root)
    check_admissions(cards)
    check_author_scope(root)
    ratio_lo, ratio_hi = check_log_interval()
    density_points = check_density_comparison()
    tier0_consumed = sorted(set(cards) & dependencies_seen)
    print(
        "PASS four-gap/door surface: 4 open doors and exact residual "
        "language reproduced"
    )
    print(
        "PASS adverse warrant inventory: "
        f"{len(tier0_consumed)} declared tier-0 cards = "
        + ",".join(tier0_consumed)
    )
    print(
        "PASS missing-warrant admissions: L396/L402/L540/L541/L542/"
        "L544/L545 plus failed L567 weld and L568 missing bound"
    )
    print(
        "PASS independent rational-series enclosure: "
        f"{ratio_lo.numerator}/{ratio_lo.denominator} <= log2(3) <= "
        f"{ratio_hi.numerator}/{ratio_hi.denominator}"
    )
    print(
        "PASS exact density comparison: a=1 reversal, monotone integer "
        f"certificate, {density_points} scanned points for 2<=a<=10000"
    )
    print(
        "FINDING CONFIRMED: L566's proved/exact reduction consumes "
        "substantive clauses whose frozen cards explicitly leave their "
        "warrants outside the tree or owed"
    )
    return 0


def negative_control(root: Path) -> int:
    cards = dependency_cards(root)
    cards["L396"] = cards["L396"].replace(
        "were never given a fresh independent pass",
        "survived a fresh independent pass",
    ).replace(
        "everything (F1)-(F3) assert rides recorded standing",
        "everything (F1)-(F3) is independently verified",
    )
    try:
        check_admissions(cards)
    except AssertionError as exc:
        print(f"PASS negative control detected removed L396 admission: {exc}")
        return 0
    print("FAIL negative control was not detected")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    if args.negative_control:
        return negative_control(args.root)
    return ordinary_run(args.root)


if __name__ == "__main__":
    sys.exit(main())
