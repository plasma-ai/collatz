#!/usr/bin/env python3
"""Independent byte-level L683 statement/correspondence checker.

Standard library only.  The frozen tree and permitted author-record directory
must be supplied explicitly; no repository root is inferred from this file.
"""

from __future__ import annotations

import argparse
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


def check_correspondence(frozen: Path, record: Path) -> None:
    correspondence = (record / "statement_correspondence.md").read_text()
    landing = (record / "LANDING.md").read_text()
    rows = [
        line
        for line in (frozen / "math/lemmas.md").read_text().splitlines()
        if line.startswith("| L683 |")
    ]
    if len(rows) != 1:
        raise AssertionError(f"expected one L683 ledger row, found {len(rows)}")
    if re.search(r"`math/lemmas\.md:\d+`", correspondence):
        raise AssertionError("author correspondence cites the generated ledger by line number")
    require(
        "author ledger locator names the row",
        "`math/lemmas.md`, the `| L683 |` row",
        correspondence,
    )
    for label, phrase in (
        ("map convention", "Map convention T(x) = (3x+1)/2 for odd x, x/2 for even x, on Z_{>=1}."),
        (
            "odd-point conclusion",
            "Every divergent positive T-orbit has convergent reciprocal sum over its odd points: sum_p 1/x_p < infinity",
        ),
        ("full-orbit conclusion", "and in fact the full actual-orbit reciprocal sum converges."),
    ):
        require(f"frozen ledger row {label}", phrase, rows[0])

    cited = re.findall(
        r"`lean/Collatz/Core/Maps\.lean:(\d+)` \(the frozen shortcut map\)", correspondence
    )
    if len(cited) != 1:
        raise AssertionError(f"unexpected author shortcut-map locators: {cited}")
    maps_lines = (frozen / "lean/Collatz/Core/Maps.lean").read_text().splitlines()
    require("author shortcut-map locator", "def collatzT (n :", maps_lines[int(cited[0]) - 1])

    require(
        "author transcription attribution names the committed pin",
        "the WHOLE-STATEMENT PIN `example` in `Fidelity.lean` states the row in primitive vocabulary and is inhabited by `claim`",
        correspondence,
    )
    l683 = frozen / "lean/Collatz/SpinePotential/L683_GarciaTalFloor"
    fidelity = (l683 / "Fidelity.lean").read_text()
    pin_start = fidelity.index("WHOLE-STATEMENT PIN")
    pin = fidelity[pin_start : fidelity.index("/--", pin_start)]
    for label, fragment in (
        ("divergence hypothesis", "Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop →"),
        ("odd-time subtype", "// Odd (collatzT^[i] n)} =>"),
        ("both conjuncts", ")⁻¹) ∧ Summable (fun k :"),
        ("inhabited by claim", ")⁻¹) := claim"),
    ):
        require(f"whole-statement pin {label}", fragment, pin)

    require(
        "landing names the adopted probe",
        "`ReviewProbe706.lean`, adopted into this record beside this note",
        landing,
    )
    probe = (record / "ReviewProbe706.lean").read_text()
    for label, fragment in (
        ("divergence hypothesis", "Collatz.collatzT^[k] n) Filter.atTop Filter.atTop →"),
        ("odd-time subtype", "// Odd (Collatz.collatzT^[k] n)} =>"),
        ("both conjuncts", ")⁻¹) ∧ Summable (fun k :"),
        ("inhabited by claim", ")⁻¹) := Collatz.L683.claim"),
        ("statement equality", "example : Collatz.L683.statement = (∀ n :"),
        ("kernel rfl", ")⁻¹)) := rfl"),
    ):
        require(f"review probe {label}", fragment, probe)

    require(
        "rerun command from committed bytes",
        "cd lean && lake exe cache get && lake build && lake exe audit --check",
        correspondence,
    )
    scratch = re.findall(r"\btmp/\S+", correspondence + landing)
    if scratch:
        raise AssertionError(f"author record points at scratch paths: {scratch}")
    print("PASS author record cites no scratch path")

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
    check_correspondence(frozen, record)
    if args.self_test:
        mutation_self_test(frozen)
    print("VERDICT: semantic statement checks pass; author-record locators resolve")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
