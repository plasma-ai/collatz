#!/usr/bin/env python3
"""Independent byte-level L683 statement/correspondence checker.

Standard library only.  The frozen tree and permitted author-record directory
must be supplied explicitly; no repository root is inferred from this file.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path


def norm(text: str) -> str:
    return " ".join(text.split())


def require(label: str, needle: str, haystack: str) -> None:
    if norm(needle) not in norm(haystack):
        raise AssertionError(f"{label}: required normalized source fragment absent")
    print(f"PASS {label}")


def strip_lean_comments(text: str) -> str:
    """Remove nested /- -/ and -- comments, preserving newlines."""
    out: list[str] = []
    i = 0
    depth = 0
    while i < len(text):
        if depth == 0 and text.startswith("--", i):
            j = text.find("\n", i)
            if j < 0:
                break
            out.append("\n")
            i = j + 1
        elif text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            if text[i] == "\n":
                out.append("\n")
            i += 1
        else:
            out.append(text[i])
            i += 1
    if depth:
        raise AssertionError("unterminated Lean block comment in input")
    return "".join(out)


def check_surfaces(frozen: Path, statement_override: str | None = None) -> None:
    l683 = frozen / "lean/Collatz/SpinePotential/L683_GarciaTalFloor"
    statement = statement_override
    if statement is None:
        statement = (l683 / "Statement.lean").read_text()
    maps = (frozen / "lean/Collatz/Core/Maps.lean").read_text()
    odd = (frozen / "lean/Collatz/G2Divergence/OddPointExtraction.lean").read_text()
    proof = (l683 / "Proof.lean").read_text()
    fidelity = (l683 / "Fidelity.lean").read_text()

    require(
        "shortcut map branches/constants",
        "def collatzT (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2",
        maps,
    )
    require(
        "divergence actual clock",
        "def TOrbitDiverges (n : ℕ) : Prop := Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop",
        odd,
    )
    require(
        "odd-time full actual subtype",
        "def OddTOrbitTime (n : ℕ) := {k : ℕ // Odd (collatzT^[k] n)}",
        odd,
    )
    require(
        "actual reciprocal",
        "noncomputable def tOrbitReciprocal (n k : ℕ) : ℝ := ((collatzT^[k] n : ℕ) : ℝ)⁻¹",
        odd,
    )
    require(
        "odd conclusion",
        "def oddPointReciprocalSummable (n : ℕ) : Prop := Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1)",
        statement,
    )
    require(
        "full conclusion",
        "def fullOrbitReciprocalSummable (n : ℕ) : Prop := Summable (tOrbitReciprocal n)",
        statement,
    )
    require(
        "positive universal hypotheses and full conjunct",
        "def statement : Prop := ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n → oddPointReciprocalSummable n ∧ fullOrbitReciprocalSummable n",
        statement,
    )
    require(
        "definitional bridge",
        "theorem statement_iff_garciaTalFloor : statement ↔ GarciaTalFloor := Iff.rfl",
        proof,
    )
    require("rigid claim type", "theorem claim : L683.statement := claim_from_census", proof)
    require(
        "odd-time natural reindex",
        "summable_oddTimes_iff_oddPointValues n hn",
        fidelity,
    )


def check_forbidden_code(frozen: Path) -> None:
    targets = [
        frozen / "lean/Collatz/SpinePotential/L683_GarciaTalFloor",
        frozen / "lean/Collatz/Core.lean",
        frozen / "lean/Collatz/Core",
        frozen / "lean/Collatz/G2Divergence/OddPointExtraction.lean",
        frozen / "lean/Collatz/G2Divergence/L393_ExactFactorization",
    ]
    files: set[Path] = set()
    for target in targets:
        if target.is_dir():
            files.update(target.glob("*.lean"))
        else:
            files.add(target)
    banned = re.compile(
        r"(?m)^\s*(?:axiom|opaque|partial|unsafe|macro)\b|"
        r"\b(?:native_decide|sorry|admit)\b|@\[\s*implemented_by\b"
    )
    for file in sorted(files):
        code = strip_lean_comments(file.read_text())
        match = banned.search(code)
        if match:
            line = code.count("\n", 0, match.start()) + 1
            raise AssertionError(f"banned Lean token at {file}:{line}: {match.group(0)!r}")
    print(f"PASS forbidden-token scan ({len(files)} explicit pinned Collatz files)")


def check_digests(frozen: Path, record: Path) -> None:
    digest_file = record / "LANDED_DIGESTS.sha256"
    l683 = frozen / "lean/Collatz/SpinePotential/L683_GarciaTalFloor"
    count = 0
    for line in digest_file.read_text().splitlines():
        expected, rel = line.split(maxsplit=1)
        rel = rel.strip()
        file = frozen / rel if rel.startswith("lean/") else l683 / rel
        actual = hashlib.sha256(file.read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"digest mismatch: {rel}: {actual} != {expected}")
        print(f"PASS sha256 {rel}")
        count += 1
    if count != 9:
        raise AssertionError(f"expected 9 digest rows, found {count}")


def check_correspondence(frozen: Path, record: Path) -> None:
    correspondence = (record / "statement_correspondence.md").read_text()
    lines = (frozen / "math/lemmas.md").read_text().splitlines()
    hits = re.findall(r"`math/lemmas\.md:(\d+)`", correspondence)
    if hits != ["466"]:
        raise AssertionError(f"unexpected author ledger locators: {hits}")
    cited = int(hits[0])
    actual = next(i for i, line in enumerate(lines, 1) if line.startswith("| L683 |"))
    if lines[cited - 1].startswith("| L683 |"):
        raise AssertionError("expected commissioned correspondence locator defect disappeared")
    if actual != 467:
        raise AssertionError(f"unexpected actual L683 row line: {actual}")
    print(
        "FINDING author correspondence line 19 cites math/lemmas.md:466; "
        f"that line is L647, while L683 is line {actual}"
    )

    if "CONVERGE's own row-transcription" not in correspondence:
        raise AssertionError("expected author attribution sentence absent")
    print(
        "FINDING statement_correspondence.md:33 attributes an rfl equality to "
        "CONVERGE's own transcription without a frozen file/line locator; the "
        "equivalent pinned Fidelity/Proof checks are independently reproducible"
    )

    rerun_driver = record / "verify_l683_candidate.sh"
    if rerun_driver.exists():
        raise AssertionError("unexpectedly found a staged rerun driver; update record audit")
    print(
        "FINDING statement_correspondence.md:169-175 gives a placeholder rerun "
        "command for a tmp/attack driver not included among the four permitted "
        "record files; the historical command is not runnable from this record"
    )

    landing = (record / "LANDING.md").read_text()
    if "tmp/review/ReviewProbe706.lean" not in landing:
        raise AssertionError("expected LANDING historical-probe reference absent")
    print(
        "FINDING LANDING.md:15-19 cites a historical ReviewProbe706.lean outside "
        "the frozen subject/permitted record; that transcription attribution is "
        "not independently locatable here"
    )

    l683 = frozen / "lean/Collatz/SpinePotential/L683_GarciaTalFloor"
    fidelity = (l683 / "Fidelity.lean").read_text()
    proof = (l683 / "Proof.lean").read_text()
    dyadic = (l683 / "Dyadic.lean").read_text()
    assembly = (l683 / "CensusAssembly.lean").read_text()
    for label in (
        "MAP PIN",
        "DIVERGENCE PIN",
        "ODD-TIME PIN",
        "RECIPROCAL PIN",
        "REINDEX PIN",
        "WHOLE-STATEMENT PIN",
        "CONSEQUENCE PIN",
    ):
        require(f"correspondence label {label}", label, fidelity)
    require("correspondence claim route", "claim : L683.statement := claim_from_census", proof)
    require("correspondence dyadic route", "claim_from_dyadic : statement", proof)
    require("shared census call in dyadic route", "o3d_dyadic_card_le", dyadic)
    require("shared census call in census route", "o3d_dyadic_card_le", assembly)

    manifest = (frozen / "lean/Manifest.json").read_text()
    require(
        "manifest L683 dependency/axiom corroboration",
        '"id": "L683", "depends": [], "decls": [{"role": "statement", "name": "Collatz.L683.statement"}, {"role": "claim", "name": "Collatz.L683.claim"}], "axioms": ["propext", "Classical.choice", "Quot.sound"]',
        manifest,
    )


def mutation_self_test(frozen: Path) -> None:
    statement_file = frozen / "lean/Collatz/SpinePotential/L683_GarciaTalFloor/Statement.lean"
    original = statement_file.read_text()
    mutated = original.replace(
        "oddPointReciprocalSummable n ∧ fullOrbitReciprocalSummable n",
        "oddPointReciprocalSummable n",
        1,
    )
    if mutated == original:
        raise AssertionError("self-test mutation site not found")
    try:
        check_surfaces(frozen, statement_override=mutated)
    except AssertionError as exc:
        if "positive universal hypotheses and full conjunct" not in str(exc):
            raise AssertionError(f"mutation failed at wrong check: {exc}") from exc
        print("PASS mutation self-test: deleting the full-orbit conjunct is caught")
        return
    raise AssertionError("mutation self-test: weakened statement passed")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    frozen = args.frozen.resolve()
    record = args.record.resolve()
    check_surfaces(frozen)
    check_forbidden_code(frozen)
    check_digests(frozen, record)
    check_correspondence(frozen, record)
    if args.self_test:
        mutation_self_test(frozen)
    print("VERDICT: semantic statement checks pass; author-record locator/rerun defects exhibited")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
