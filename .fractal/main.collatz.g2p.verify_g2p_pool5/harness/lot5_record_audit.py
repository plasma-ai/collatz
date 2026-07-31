#!/usr/bin/env python3
"""Independent audit of the frozen L571 Tier-1 adoption record.

This checker reads every judged byte with ``git show`` at its named commit.  It
does not import or execute either the L571 evidence or the pool3 harness.  The
numeric reproduction constructs residue classes algebraically at a descending
common modulus; it never scans starts or valuation predicates in ascending
order.  All arithmetic is Python arbitrary-precision integer/Fraction
arithmetic, with no floating point or third-party dependency.

The checker is deliberately finding-aware: success means that the exact
contract facts and the two record defects reported by this verifier are
reproduced, not that the frozen adoption record is accepted.
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


ADOPTED = "8ee55f1541b24c237907c71b685b8a01ad9d845a"
JUDGED = "bfee10d38d829b5326df0e757213070aea9bde8d"
POOL3 = "50226448"

CARD = "math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md"
AUTHOR = "math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py"
REPORT = ".fractal/main.collatz.g2p.verify_g2p_pool3/REPORT.md"
PREDICATE = (
    ".fractal/main.collatz.g2p.verify_g2p_pool3/harness/"
    "lot1_l571/predicate_census.py"
)
REVERSE = (
    ".fractal/main.collatz.g2p.verify_g2p_pool3/harness/"
    "lot1_l571/reverse_word_affine.py"
)
FARKAS = (
    ".fractal/main.collatz.g2p.verify_g2p_pool3/harness/"
    "lot1_l571/farkas_survival.py"
)

SHA256 = {
    (ADOPTED, CARD): "8cd4304a85f857503be7b72de0021df5ec49bf930c4cd6a399f6498c2a553dcb",
    (JUDGED, CARD): "9fc944b2ce91b205352957ece0f5216a08582a67c8945d3b5eef4862383df9e2",
    (ADOPTED, AUTHOR): "c428510fbc166c7f0a687533cf7648c3c6f86162383c5e124fc9b9ac7a5a58a7",
    (POOL3, REPORT): "d92ff49d51e31ab0b8a6d55fe1ec37f6182e3f25671105fbd40be97388d69cb6",
    (POOL3, PREDICATE): "06582928a84136e24c3a2f55e8a54aa599f949a595b757322f92d7ed10cc33e5",
    (POOL3, REVERSE): "966341def78332c2925a6dddfe98a8f5bb1959e17ddb6259019bbfc3b7fb1113",
    (POOL3, FARKAS): "356493da99991adfc2d444bb5dcadc0430803e0926e48b3d41c3a4c698167263",
}

LOT_HEADINGS = (
    "## Lot 1 (L571) — restatement",
    "## Lot 1 (L571) — checklist",
    "## Lot 1 (L571) — weakest steps",
    "## Lot 1 (L571) — strongest attack",
    "## Lot 1 (L571) — dependency check",
    "## Lot 1 (L571) — verdict",
)

CHECKLIST_MARKERS = (
    "“Almost all” upgraded to “all”",
    "Induction presupposes termination",
    "Probabilistic/averaging heuristic as proof",
    "Circular use of a Collatz-equivalent statement",
    "Exceptional sets dropped",
    "2-adic conjugacy misuse",
    "Finite verification overreach",
    "Relaxed/averaged convergence substituted for the orbit",
    "Model-class transport instead of entailment",
    "Infinite-family uniformity from finite instances",
    "Consequence sentences as separate surfaces",
    "Sequence quantifier missing an inventory bound",
    "Reproducibility notes as claims",
    "Verdict words abbreviated",
    "Certified-bracket cap artifact",
    "Harness leg with no failing input",
)

FENCE = (
    "limited to the pinned statement's witnessed inventory and does not enlarge "
    "its explicit reader, multiplier, density, or finite-window fences"
)


def git_bytes(root: Path, commit: str, path: str) -> bytes:
    proc = subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    data = proc.stdout
    got = hashlib.sha256(data).hexdigest()
    want = SHA256[(commit, path)]
    if got != want:
        raise AssertionError(f"frozen byte mismatch for {commit}:{path}: {got} != {want}")
    return data


def statement_block(card: str) -> str:
    start = card.index("statement: |\n") + len("statement: |\n")
    end = card.index("status: proved\n", start)
    return card[start:end]


def contract_defects(report: str) -> list[str]:
    defects: list[str] = []
    flat = " ".join(report.split())
    for heading in LOT_HEADINGS:
        if heading not in report:
            defects.append(f"missing heading: {heading}")
    for marker in CHECKLIST_MARKERS:
        if marker not in report:
            defects.append(f"missing checklist row: {marker}")
    for marker in (
        "- **Vehicle:** `main.collatz.g2p.verify_g2p_pool3`",
        "- **Pinned commit:** `bfee10d38d829b5326df0e757213070aea9bde8d`",
        "## Independence",
        "**Subscription independence.**",
        "**Inbox UUID log.**",
        "## Harness index",
        "git merge-base HEAD main.collatz.g2p",
        "git cat-file -t",
        "git archive bfee10d38d829b5326df0e757213070aea9bde8d",
        "id=L167 area=g0_cycles status=proved tier=1",
        "**refutation-failed**",
        FENCE,
    ):
        if marker not in report and " ".join(marker.split()) not in flat:
            defects.append(f"missing contract carrier: {marker}")
    return defects


def source_overlap(author: str, predicate: str) -> bool:
    """Detect the shared ascending predicate-census primitive.

    This is intentionally a conservative source-level certificate, not a
    similarity score: every listed operation occurs in both frozen legs.
    """
    shared_author = (
        "for x in range(period)",
        "(x + 1) % (1 << T) == 0",
        "x % (1 << T) == 0",
        "x % (1 << K) == 0",
        "(3 * (x >> (K - 1)) + 1) % (1 << (T + 1)) == 0",
        "x % 2 == 0 and (3 * (x // 2) + 1) % (1 << (T + 1)) == 0",
        "if a & b:",
        "Fraction(len(climb | desc | jump_x1 | jump_x | compound), period)",
    )
    shared_pool = (
        "for x in range(period):",
        "if (x + 1) % two_t == 0:",
        "if x % two_t == 0:",
        "if x % two_k == 0:",
        "if (3 * z + 1) % two_tp1 == 0:",
        "if k == 1 and x % 2 == 0:",
        "overlap = compound & values",
        "Fraction(len(standard_union | compound), period)",
    )
    return all(x in author for x in shared_author) and all(
        x in predicate for x in shared_pool
    )


def residue_lifts(residue: int, modulus: int, common: int) -> set[int]:
    if common % modulus:
        raise AssertionError("non-nested dyadic modulus")
    return {(residue + j * modulus) % common for j in range(common // modulus)}


def descending_residue_construction(
    t: int, k: int, compound_residue: int | None = None
) -> tuple[dict[str, set[int]], Fraction, Fraction]:
    """Construct the five union classes directly at their common modulus."""
    if t < 3 or k != 1:
        raise AssertionError("this record anchor is the K=1 cell with T>=3")
    common = 1 << (t + 2)
    climb = residue_lifts(-1, 1 << t, common)
    desc = residue_lifts(0, 1 << t, common)
    jump_x1 = residue_lifts(-2, 1 << (k + t), common)
    jump_x = residue_lifts(-pow(3, -1, 1 << (t + 1)), 1 << (t + 1), common)
    derived_compound = (-2 * pow(3, -1, 1 << (t + 1))) % common
    if compound_residue is not None:
        derived_compound = compound_residue
    compound = {derived_compound}
    families = {
        "climb": climb,
        "desc": desc,
        "jump_x1": jump_x1,
        "jump_x": jump_x,
        "compound": compound,
    }
    values = tuple(families.values())
    for i, left in enumerate(values):
        for right in values[i + 1 :]:
            if left & right:
                raise AssertionError(f"residue families overlap at {left & right}")
    four = Fraction(len(climb | desc | jump_x1 | jump_x), common)
    five = Fraction(len(set().union(*values)), common)
    expected_four = Fraction(1, 1 << (t - 1)) + Fraction(1, 1 << (k + t - 1))
    expected_five = Fraction(3, 1 << t) + Fraction(1, 1 << (t + 2))
    if four != expected_four:
        raise AssertionError(f"four-family price {four} != {expected_four}")
    if five != expected_five:
        raise AssertionError(f"five-family price {five} != {expected_five}")
    if t == 7 and derived_compound != 170:
        raise AssertionError(f"compound anchor {derived_compound} != 170")
    return families, four, five


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()

    adopted = git_bytes(root, ADOPTED, CARD).decode()
    judged = git_bytes(root, JUDGED, CARD).decode()
    author = git_bytes(root, ADOPTED, AUTHOR).decode()
    report = git_bytes(root, POOL3, REPORT).decode()
    predicate = git_bytes(root, POOL3, PREDICATE).decode()
    reverse = git_bytes(root, POOL3, REVERSE).decode()
    farkas = git_bytes(root, POOL3, FARKAS).decode()

    defects = contract_defects(report)
    if defects:
        raise AssertionError(f"pool3 Lot 1 report contract defects: {defects}")
    if statement_block(adopted) != statement_block(judged):
        raise AssertionError("adopted statement differs from judged statement")
    if " ".join(FENCE.split()) not in " ".join(adopted.split()):
        raise AssertionError("adopted card dropped the verdict fence")
    if "commissioning node's review seat graded that non-author record" not in adopted:
        raise AssertionError("adopted card dropped non-author adjudication")

    # Contract mutation: deletion of a required heading must be caught.
    mutated_report = report.replace(LOT_HEADINGS[4], "", 1)
    if not contract_defects(mutated_report):
        raise AssertionError("missing-heading mutation was not detected")
    # Statement-fidelity mutation: one changed quantified bound must be caught.
    mutated_statement = statement_block(judged).replace(
        "q odd >= 3", "q odd >= 5", 1
    )
    if mutated_statement == statement_block(adopted):
        raise AssertionError("statement mutation was not detected")

    families, four, five = descending_residue_construction(7, 1)
    if families["compound"] != {170} or five != Fraction(13, 512):
        raise AssertionError("exact residue anchor failed")
    try:
        descending_residue_construction(7, 1, compound_residue=171)
    except AssertionError:
        pass
    else:
        raise AssertionError("wrong-residue mutation was not detected")

    # Record-defect finding 1: no keeper leg was adopted into the claim's
    # evidence/verify legal home at the adoption pin.
    verify_tree = subprocess.run(
        [
            "git",
            "ls-tree",
            "-r",
            "--name-only",
            ADOPTED,
            "--",
            "math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify",
        ],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if verify_tree:
        raise AssertionError(f"unexpected adopted keeper path(s): {verify_tree}")

    # Record-defect finding 2: pool3 Leg 1 shares the author's ascending
    # complete-period predicate-census primitive, contrary to the report's
    # author-route characterization.  The other two legs remain independently
    # recognizable as reverse generation and formal-polynomial cancellation.
    if not source_overlap(author, predicate):
        raise AssertionError("shared author/pool3 census primitive not reproduced")
    if source_overlap(author, predicate.replace("for x in range(period):", "", 1)):
        raise AssertionError("source-overlap mutation was not detected")
    if "def reverse_class(" not in reverse or "for bit in reversed(word):" not in reverse:
        raise AssertionError("reverse-generation leg missing")
    if "Poly = tuple[int, ...]" not in farkas or "compound_certificate" not in farkas:
        raise AssertionError("formal-polynomial leg missing")

    print(
        "contract carriers PASS: header, six Lot-1 sections, 16 checklist rows, "
        "four isolation facts, full verdict, L167 dependency, fence"
    )
    print("statement fidelity PASS: judged and adopted statement blocks byte-identical")
    print(
        f"descending residue construction PASS: four={four}, five={five}, "
        f"compound={sorted(families['compound'])} mod 512"
    )
    print(
        "mutation sensitivity PASS: missing heading, changed statement bound, "
        "wrong compound residue, and removed census primitive all detected"
    )
    print(
        "RECORD DEFECT CONFIRMED: adoption pin has no "
        "L571/evidence/verify keeper leg"
    )
    print(
        "RECORD DEFECT CONFIRMED: pool3 predicate_census and author "
        "five_family_census share the ascending complete-period predicate primitive; "
        "reverse/Farkas legs remain disjoint"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
