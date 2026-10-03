#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Independent exact-arithmetic audit of the frozen L582 verification record.

This script audits the *adoption record*, not the truth of L582.  It combines
three primitives that are independent of the batch verifier's generator:

* committed-object reference resolution through ``git cat-file``;
* reverse branch inversion from the certified power-of-two endpoint; and
* direct integer replay of every committed completion-table certificate.

It also checks that the card's claimed author/verifier algorithmic
disjointness is an accurate description of the two committed programs.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path


PIN = "2026-07-30T15:35:37Z"  # not rerun; the text of that date is not retained
CLAIM = Path(
    "math/g2_divergence/div/L582_finite_word_convergent_completion"
)
# Provenance: at PIN the subject-5 batch products were tracked in the
# verifier's working directory, not beside the claim.  --root is a git
# archive of PIN and holds exactly one such directory; main() locates it by
# the pattern below (its repository-relative path at that revision) and
# reads the batch report, harness README, keeper harness and completion
# table at their paths inside it.  The keeper harness and
# completion table also live beside this script as durable copies,
# compared byte for byte with the pinned files; the harness README beside
# this script is the in-repo rerun recipe rather than a copy, and the
# batch report's durable copy sits at L565's verification home.
HARNESS_TREE_PATTERN = ".fractal/*/harness/l582"
DURABLE = Path(__file__).resolve().parent
EXPECTED_FINDINGS = {
    "missing_corpus_local_adoption_bundle",
    "unnamed_second_grader",
    "unreproducible_literal_recipe",
}


class AuditFailure(RuntimeError):
    """A load-bearing audit check failed."""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--repo-root",
        type=Path,
        required=True,
        help="Git worktree containing the pinned commit",
    )
    parser.add_argument(
        "--root",
        type=Path,
        required=True,
        help="fresh git-archive extraction of the pinned commit",
    )
    parser.add_argument("--commit", default=PIN)
    parser.add_argument(
        "--tooth",
        choices=(
            "corrupt_first_E",
            "ignore_adoption_gap",
            "ignore_recipe_gap",
            "ignore_grader_gap",
        ),
        help="mutation tooth; every choice must make the audit exit nonzero",
    )
    return parser.parse_args()


def git_object_exists(repo_root: Path, commit: str, path: Path) -> bool:
    completed = subprocess.run(
        [
            "git",
            "-C",
            str(repo_root),
            "cat-file",
            "-e",
            f"{commit}:{path.as_posix()}",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return completed.returncode == 0


def wiki_targets(text: str) -> set[Path]:
    """Map math-wiki links to repository paths."""
    targets: set[Path] = set()
    for raw in re.findall(r"\[\[([^|\]#]+)", text):
        target = raw.strip()
        if not target:
            continue
        path = Path("math") / target
        if not path.suffix:
            path = Path(f"{path.as_posix()}.md")
        targets.add(path)
    return targets


def v2_positive(n: int) -> int:
    if n <= 0:
        raise AuditFailure(f"v2 received nonpositive input {n}")
    return (n & -n).bit_length() - 1


def carry_from_statement(word: tuple[int, ...]) -> int:
    positions = [j for j, bit in enumerate(word) if bit]
    return sum(
        3 ** (len(positions) - rank - 1) * 2**position
        for rank, position in enumerate(positions)
    )


def t_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def reverse_from_endpoint(
    word: tuple[int, ...], endpoint: int
) -> int:
    """Invert the prescribed branches, last letter first."""
    x = endpoint
    for reverse_index, bit in enumerate(reversed(word)):
        if bit == 0:
            x *= 2
        else:
            numerator = 2 * x - 1
            if numerator <= 0 or numerator % 3:
                raise AuditFailure(
                    "odd inverse is not a positive integer at reverse index "
                    f"{reverse_index}: numerator={numerator}"
                )
            x = numerator // 3
            if x % 2 != 1:
                raise AuditFailure(
                    f"odd inverse produced even predecessor {x}"
                )
    return x


def validate_row(row: dict[str, object], row_number: int) -> tuple[int, str]:
    try:
        length = int(row["N"])
        word_string = str(row["word"])
        odd_count = int(row["O"])
        carry = int(row["carry"])
        exponent = int(row["E"])
        order = int(row["order"])
    except (KeyError, TypeError, ValueError) as exc:
        raise AuditFailure(f"row {row_number}: malformed core fields: {exc}")

    if len(word_string) != length or set(word_string) - {"0", "1"}:
        raise AuditFailure(
            f"row {row_number}: invalid word/length {word_string!r}/{length}"
        )
    word = tuple(int(bit) for bit in word_string)
    if not any(word):
        raise AuditFailure(f"row {row_number}: all-zero word is out of scope")
    if odd_count != sum(word):
        raise AuditFailure(f"row {row_number}: O does not count the ones")

    recomputed_carry = carry_from_statement(word)
    if carry != recomputed_carry:
        raise AuditFailure(
            f"row {row_number}: carry {carry} != {recomputed_carry}"
        )
    if math.gcd(carry, 3) != 1:
        raise AuditFailure(f"row {row_number}: carry is not a 3-adic unit")
    if order != 2 * 3 ** (odd_count - 1):
        raise AuditFailure(f"row {row_number}: wrong order field")
    if exponent < length + 2 or 2**exponent <= carry:
        raise AuditFailure(f"row {row_number}: E violates the size fence")

    modulus = 3**odd_count
    numerator = 2**exponent - carry
    if numerator % modulus:
        raise AuditFailure(
            f"row {row_number}: completion numerator is nonintegral"
        )
    if pow(2, exponent, modulus) != carry % modulus:
        raise AuditFailure(f"row {row_number}: congruence certificate fails")
    seed = numerator // modulus
    if seed <= 0:
        raise AuditFailure(f"row {row_number}: nonpositive seed")

    endpoint = 2 ** (exponent - length)
    reversed_seed = reverse_from_endpoint(word, endpoint)
    if reversed_seed != seed:
        raise AuditFailure(
            f"row {row_number}: reverse reconstruction {reversed_seed} "
            f"!= formula seed {seed}"
        )

    orbit = [seed]
    observed: list[int] = []
    for _ in range(length):
        observed.append(orbit[-1] & 1)
        orbit.append(t_step(orbit[-1]))
    if tuple(observed) != word:
        raise AuditFailure(f"row {row_number}: direct parity replay fails")
    if orbit[-1] != endpoint:
        raise AuditFailure(f"row {row_number}: direct endpoint replay fails")

    if int(row["endpoint_exponent"]) != exponent - length:
        raise AuditFailure(f"row {row_number}: endpoint exponent field fails")
    if int(row["seed_bit_length"]) != seed.bit_length():
        raise AuditFailure(f"row {row_number}: seed bit length field fails")
    if int(row["seed_mod_2N"]) != seed % 2**length:
        raise AuditFailure(f"row {row_number}: seed residue field fails")

    prefix_d3: list[int] = []
    pd_positions: list[int] = []
    largest_tail = -10**30
    for s in range(length):
        displayed = max(
            3 * v2_positive(orbit[t] + 1) - 2 * (t - s)
            for t in range(s, length)
        )
        prefix_d3.append(displayed)
        if displayed == 3 * v2_positive(orbit[s] + 1):
            pd_positions.append(s)
        # Values at times N,...,E-1 are powers of two and contribute
        # -2(t-s); time E is the first odd tail value 1.  Later odd
        # returns occur two steps apart and strictly decrease the score.
        tail = max(-2 * (length - s), 3 - 2 * (exponent - s))
        largest_tail = max(largest_tail, tail)
        if tail >= 0:
            raise AuditFailure(f"row {row_number}: nonnegative tail score")

    if row["prefix_D3"] != prefix_d3:
        raise AuditFailure(f"row {row_number}: prefix_D3 field fails")
    if row["pd_positions"] != pd_positions:
        raise AuditFailure(f"row {row_number}: pd_positions field fails")
    if int(row["largest_post_cutoff_score"]) != largest_tail:
        raise AuditFailure(f"row {row_number}: tail-score field fails")

    return length, word_string


def main() -> int:
    args = parse_args()
    repo_root = args.repo_root.resolve()
    root = args.root.resolve()
    if not (repo_root / ".git").exists():
        # Worktrees use a .git file; this check only rejects archive roots.
        if not (repo_root / ".git").is_file():
            print("[FAIL] --repo-root is not a Git worktree")
            return 1

    batch_trees = sorted(root.glob(HARNESS_TREE_PATTERN))
    if len(batch_trees) != 1:
        print(
            "[FAIL] expected exactly one batch verification tree matching "
            f"{HARNESS_TREE_PATTERN} in --root, found {len(batch_trees)}"
        )
        return 1
    batch = batch_trees[0].relative_to(root)
    batch_report_path = batch.parents[1] / "REPORT.md"

    card_path = CLAIM / "_index.md"
    proof_path = CLAIM / "_proof.md"
    evidence_index_path = CLAIM / "evidence/_index.md"
    author_main_path = CLAIM / "evidence/main.py"
    batch_readme_path = batch / "README.md"
    batch_harness_path = batch / "verify_l582.py"
    table_path = batch / "completion_table.jsonl"

    try:
        card = (root / card_path).read_text(encoding="utf-8")
        evidence_index = (root / evidence_index_path).read_text(
            encoding="utf-8"
        )
        author_main = (root / author_main_path).read_text(encoding="utf-8")
        batch_report = (root / batch_report_path).read_text(encoding="utf-8")
        batch_readme = (root / batch_readme_path).read_text(encoding="utf-8")
        batch_harness = (root / batch_harness_path).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"[FAIL] required frozen input unreadable: {exc}")
        return 1

    references = {
        card_path,
        proof_path,
        evidence_index_path,
        author_main_path,
        batch_report_path,
        batch_readme_path,
        batch_harness_path,
        table_path,
        Path("wiki/nodes/verify.md"),
        Path("math/wall/wallb/d1/L260_schedule_rigidity/_index.md"),
    }
    references.update(wiki_targets(card))
    references.update(wiki_targets(evidence_index))
    unresolved = sorted(
        path
        for path in references
        if not git_object_exists(repo_root, args.commit, path)
    )
    if unresolved:
        for path in unresolved:
            print(f"[FAIL] unresolved committed reference: {path}")
        return 1
    print(
        f"[PASS] {len(references)} card/evidence/report references resolve "
        f"as committed objects at {args.commit}"
    )

    for name in ("verify_l582.py", "completion_table.jsonl"):
        if (root / batch / name).read_bytes() != (DURABLE / name).read_bytes():
            print(
                f"[FAIL] durable copy {name} differs from "
                f"{args.commit}:{(batch / name).as_posix()}"
            )
            return 1
    print(
        "[PASS] durable keeper harness and completion table are "
        f"byte-identical to the batch files at {args.commit}"
    )

    if not (
        "\ntier: 1\n" in card
        and "**Tier 1.**" in card
        and "- [x] **Verify leg:**" in card
    ):
        print("[FAIL] card frontmatter, standing paragraph, and roadmap disagree")
        return 1
    print("[PASS] tier-1 frontmatter, standing paragraph, and roadmap agree")

    findings: set[str] = set()
    verify_home = CLAIM / "evidence/verify"
    if (
        not git_object_exists(repo_root, args.commit, verify_home)
        and args.tooth != "ignore_adoption_gap"
    ):
        findings.add("missing_corpus_local_adoption_bundle")
        print(
            "[FINDING] missing_corpus_local_adoption_bundle: no committed "
            "evidence/verify tree, hence no adopted keeper leg, graded report, "
            "or commissioning record beside the claim"
        )

    named_second_grader = bool(
        re.search(
            r"(?:commissioning (?:manager|grader)|countersigning parent)"
            r"\s*(?:named|=|:)\s*`[^`]+`",
            card,
            flags=re.IGNORECASE,
        )
    )
    if not named_second_grader and args.tooth != "ignore_grader_gap":
        findings.add("unnamed_second_grader")
        print(
            "[FINDING] unnamed_second_grader: the verifier label is named, "
            "but the card identifies the adopter only by an unnamed "
            "commissioning role"
        )

    tmp_tokens = sorted(
        set(
            re.findall(
                r"\.fractal/[A-Za-z0-9_.-]+/tmp/[A-Za-z0-9_./-]+",
                batch_readme,
            )
        )
    )
    absent_tmp_tokens = [
        token
        for token in tmp_tokens
        if not git_object_exists(repo_root, args.commit, Path(token))
    ]
    has_bootstrap = "git archive" in batch_readme and "venv" in batch_readme
    if (
        absent_tmp_tokens
        and not has_bootstrap
        and args.tooth != "ignore_recipe_gap"
    ):
        findings.add("unreproducible_literal_recipe")
        print(
            "[FINDING] unreproducible_literal_recipe: README's literal command "
            "requires uncommitted tmp paths and gives no extraction/venv "
            f"bootstrap ({', '.join(absent_tmp_tokens)})"
        )

    author_markers = (
        "from itertools import product",
        "for k in range(order):",
        "while x > 1:",
    )
    batch_markers = (
        "class BSGS:",
        "def cylinder_table(",
        "def words_reverse(",
        "def d3_prefix_and_tail(",
    )
    if not all(marker in author_main for marker in author_markers):
        print("[FAIL] author-route markers do not match the record")
        return 1
    if not all(marker in batch_harness for marker in batch_markers):
        print("[FAIL] batch-route markers do not match the record")
        return 1
    print(
        "[PASS] claimed structural disjointness matches source: author "
        "word-first/brute-dlog/descent versus batch residue-first/BSGS/"
        "closed-tail"
    )

    table_file = root / table_path
    try:
        rows = [
            json.loads(line)
            for line in table_file.read_text(encoding="utf-8").splitlines()
        ]
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[FAIL] completion table unreadable: {exc}")
        return 1
    if args.tooth == "corrupt_first_E":
        rows[0]["E"] = int(rows[0]["E"]) + 1

    if len(rows) != 2036:
        print(f"[FAIL] expected 2036 rows, found {len(rows)}")
        return 1
    seen: set[tuple[int, str]] = set()
    try:
        for row_number, row in enumerate(rows, 1):
            key = validate_row(row, row_number)
            if key in seen:
                raise AuditFailure(f"row {row_number}: duplicate {key}")
            seen.add(key)
    except AuditFailure as exc:
        print(f"[FAIL] certificate replay: {exc}")
        return 1

    expected_inventory = {
        (length, "".join(str((mask >> j) & 1) for j in range(length)))
        for length in range(1, 11)
        for mask in range(1, 2**length)
    }
    if seen != expected_inventory:
        missing = len(expected_inventory - seen)
        extra = len(seen - expected_inventory)
        print(f"[FAIL] table inventory mismatch: missing={missing}, extra={extra}")
        return 1
    print(
        "[PASS] 2036/2036 certificates: statement carry, congruence, reverse "
        "branch inversion, direct T replay, endpoint, D3/pd, and table fields"
    )

    if findings != EXPECTED_FINDINGS:
        print(
            "[FAIL] finding-set mismatch: "
            f"expected={sorted(EXPECTED_FINDINGS)}, observed={sorted(findings)}"
        )
        return 1
    for finding in sorted(findings):
        print(f"[PASS] expected record finding present: {finding}")
    print(f"EXPECTED_FINDINGS={len(EXPECTED_FINDINGS)}")
    print("L582_RECORD_AUDIT_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
