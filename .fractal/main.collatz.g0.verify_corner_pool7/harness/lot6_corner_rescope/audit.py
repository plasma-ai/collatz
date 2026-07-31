#!/usr/bin/env python3
"""Independent license-match audit for the frozen 2.11 corner re-scope batch.

The checker reads only the supplied archive extraction and ledger snapshot.
It treats the pool-4 report as the license, verifies every named repaired
surface, and dynamically attacks the replacement M21-X exit gate.  A zero
exit means that the audit reproduced the stated survivors and the two exact
refutations; it does not mean that the frozen corpus surfaces are all true.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path


POOL4 = Path(".fractal/main.collatz.g0.verify_corner_pool4/report/report.md")
L575 = Path("math/g0_cycles/L575_corner_deviation_gap_fence")
L573 = Path("math/g0_cycles/L573_m92_sparse_comb_conductor_sieve")
L574 = Path("math/g0_cycles/L574_corner_unit_interval_certificate")
L618 = Path("math/g0_cycles/L618_depth_m_collapse_identity")
AREA = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)
PER_SITE = AREA / "evidence/mixed_rung/per_site_certificate.py"
MIXED = AREA / "mixed_rung.md"
L575_STATEMENT_SHA256 = (
    "0cb6d0806d3c933a968cdfb873e8e7cf3c08d0f9c88cd02bd17f890c299c9cc1"
)


class AuditFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditFailure(message)


def text(root: Path, rel: Path) -> str:
    path = root / rel
    require(path.is_file(), f"missing frozen file: {rel}")
    return path.read_text(encoding="utf-8")


def exactly_once(haystack: str, needle: str, label: str) -> None:
    count = haystack.count(needle)
    require(count == 1, f"{label}: expected one occurrence, found {count}")


def statement_block(card: str) -> str:
    require("statement: |\n" in card and "\nstatus:" in card, "statement block")
    return card.split("statement: |\n", 1)[1].split("\nstatus:", 1)[0]


def report_lines(report: str, first: int, last: int) -> str:
    lines = report.splitlines()
    require(len(lines) >= last, f"pool4 report ends before line {last}")
    return "\n".join(lines[first - 1 : last])


def license_leg(root: Path) -> str:
    report = text(root, POOL4)
    require(
        "it changes \\(x+1\\) to \\(x-1\\) and residue" in report_lines(report, 490, 500),
        "pool4 L575 transport license missing",
    )
    require(
        "15 in `gap_bound.py` and 13 in" in report_lines(report, 515, 540),
        "pool4 L575 count license missing",
    )
    require(
        "The candidate-relevance clause is additional and conditional."
        in report_lines(report, 638, 643),
        "pool4 L573 conditional-scope license missing",
    )
    require(
        "Adding \\(J=91\\), or replacing 89 by a"
        in report_lines(report, 1016, 1019),
        "pool4 L574 staircase repair license missing",
    )
    require(
        "Only the first two implement all four L618 clauses."
        in report_lines(report, 1356, 1365),
        "pool4 L618 implementation-count license missing",
    )
    require(
        "conditional acceptance gate requiring the dossier's"
        in report_lines(report, 2270, 2275),
        "pool4 M21-X conditional-gate license missing",
    )
    require(
        "exact advertised totals (including exactly the five documented base-level"
        in report_lines(report, 2270, 2275),
        "pool4 M21-X exact-total license missing",
    )
    return "pool4 line-anchored repair license recovered"


def l575_leg(root: Path) -> str:
    card = text(root, L575 / "_index.md")
    main = text(root, L575 / "evidence/main.py")
    evidence_card = text(root, L575 / "evidence/_index.md")
    digest = hashlib.sha256(statement_block(card).encode()).hexdigest()
    require(digest == L575_STATEMENT_SHA256, "L575 frontmatter proposition moved")
    for needle in (
        "transport to the 3x-1 twin in the\nmirrored coordinate, NOT verbatim",
        "a_i = 1 iff\nx_i == 1 (mod 4)",
        "v_2(x-1) in place of\nv_2(x+1)",
        "cycle 5 ->(a=1) 7 ->(a=2) 5",
    ):
        exactly_once(card, needle, "L575 mirrored transport")
    require("(13 checks)." in main, "L575 entry-point count not 13")
    require("(12 checks)." not in main, "L575 stale entry-point count remains")
    require("(13 checks)." in evidence_card, "L575 evidence-card count not 13")
    return "frontmatter unchanged; mirrored twin transport and 15+13=28 counts exact"


def l573_leg(root: Path) -> str:
    card = text(root, L573 / "_index.md")
    for needle in (
        "CANDIDATE RELEVANCE (conditional on L575 at tier >= 1; L575",
        "currently holds tier 0, so this clause carries L575's stated",
        "hypotheses and its provisional standing, never more)",
        "The fixed-cell nonintegrality theorem itself consumes",
        "none of those W92 hypotheses.",
    ):
        exactly_once(card, needle, "L573 conditionality")

    report = text(root, POOL4)
    invented = (
        "if the commissioner\n  classifies L575's false utility sentence outside "
        "the row being\n  graded, the conditional batch reading would clear"
    )
    require(invented in card, "expected frozen L573 attribution witness absent")
    require(
        "if the commissioner" not in report,
        "attribution witness unexpectedly exists in the license",
    )
    require(
        "Hence the only contract-compliant\nwhole-row verdict is "
        "`refuted-as-stated`." in report,
        "pool4's actual whole-row ruling not found",
    )
    return (
        "conditional statement scope present; REFUTATION: roadmap attributes a "
        "nonexistent conditional-clear to pool4 and reverses its explicit whole-row ruling"
    )


def l574_leg(root: Path) -> str:
    card = text(root, L574 / "_index.md")
    proof = text(root, L574 / "_proof.md")
    utility = text(root, L574 / "evidence/util/theorem_g.py")
    archived_report = text(root, L574 / "evidence/verify/report.md")
    for needle in (
        "FOR 92-BLOCK\n  MINIMAL-EXCESS WORDS (J = 91)",
        "for general J the 89 must be replaced by a\n  budget depending on J-2",
    ):
        exactly_once(card, needle, "L574 statement fence")
    require(
        "false: J=1,335,003, s_1=5, s_2=119" in statement_block(card),
        "L574 statement witness missing",
    )
    require(
        "under the hypothesis J = 91" in proof
        and "term count 89 must be replaced by a\nbudget depending on J-2" in proof,
        "L574 proof fence missing",
    )
    require(
        "2,014,585\n     positive-Delta words of the full 2,015,538-word cube"
        in utility,
        "L574 utility sign-domain correction missing",
    )
    require(
        "all 34 pass rows [corrected by pool4:\n44 PASS rows"
        in archived_report,
        "L574 bracketed frozen-report correction missing",
    )
    return "J=91 fence, general-J warning, sign domain, and bracketed 44-row correction exact"


def l618_leg(root: Path) -> str:
    proof = text(root, L618 / "_proof.md")
    require(
        "Clauses verified by the two preserved independent\nimplementations"
        in proof,
        "L618 two-implementation sentence missing",
    )
    require(
        "the author evidence (`evidence/main.py`) and the\npool-3 verifier "
        "(`evidence/verify/`)" in proof,
        "L618 carriers not named exactly",
    )
    require(
        "methodologically\ndistinct cross-check (exact rational elimination"
        in proof,
        "L618 retained cross-check not named",
    )
    require(
        "Clauses verified by three independent implementations" not in proof,
        "L618 stale three-implementation claim remains",
    )
    return "exactly two preserved implementations; rational-elimination cross-check retained"


def static_m21_leg(root: Path) -> str:
    source = text(root, PER_SITE)
    prose = text(root, MIXED)
    for needle in (
        "EXPECTED_FAILS = {",
        '(3, "P", -1, "H", "size")',
        '(3, "N", 5, "H", "size")',
        '(4, "P", 9, "H", "size")',
        '(4, "N", 10, "H", "size")',
        '(6, "P", 50, "H", "size")',
        "if ALL_FAILS == EXPECTED_FAILS",
        "sys.exit(1)",
    ):
        require(needle in source, f"M21-X source missing {needle!r}")
    require(
        "exits 0 iff its failure set\nequals EXACTLY the certified baseline"
        in prose,
        "mixed_rung exit-contract sentence missing",
    )
    require(
        "any analytic-level\nfailure, any witness failure, and any deviation "
        "at the base levels\nflips it to exit 1" in prose,
        "mixed_rung repaired boundary sentence missing",
    )
    return "five-site baseline and prose exit contract present"


def run_script(path: Path, timeout: int = 600) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", "-u", str(path)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        check=False,
    )


def write_mutant(source: str, old: str, new: str, path: Path) -> None:
    require(source.count(old) == 1, f"mutation anchor count for {old!r}")
    path.write_text(source.replace(old, new), encoding="utf-8")


def dynamic_m21_leg(root: Path, scratch: Path) -> str:
    scratch.mkdir(parents=True, exist_ok=True)
    source_path = root / PER_SITE
    source = source_path.read_text(encoding="utf-8")

    pristine = run_script(source_path)
    (scratch / "pristine.out").write_text(pristine.stdout, encoding="utf-8")
    require(pristine.returncode == 0, "pristine per-site gate nonzero")
    require(
        "TOTAL letter-valid sites certified: 146008 (T=64711, H=81297)"
        in pristine.stdout,
        "pristine per-site totals mismatch",
    )
    require(
        "size failures: 5   witness failures: 0" in pristine.stdout,
        "pristine failure totals mismatch",
    )

    analytic = scratch / "analytic_failure.py"
    write_mutant(
        source,
        "    M = abs(D)\n",
        "    M = 1 if j == 7 else abs(D)\n",
        analytic,
    )
    analytic_run = run_script(analytic)
    (scratch / "analytic_failure.out").write_text(
        analytic_run.stdout, encoding="utf-8"
    )
    require(analytic_run.returncode == 1, "new analytic failures were accepted")
    require(
        "size failures: 109" in analytic_run.stdout,
        "analytic mutation did not create the report's 104 new failures",
    )

    truncated = scratch / "drop_j13.py"
    write_mutant(
        source,
        "for j in range(3, 14):\n",
        "for j in range(3, 13):\n",
        truncated,
    )
    truncated_run = run_script(truncated)
    (scratch / "drop_j13.out").write_text(truncated_run.stdout, encoding="utf-8")
    require(
        "TOTAL letter-valid sites certified: 81254 (T=37756, H=43498)"
        in truncated_run.stdout,
        "coverage mutation did not drop the expected j=13 inventory",
    )
    require(
        truncated_run.returncode == 0,
        "coverage mutation was rejected; verdict-bearing witness disappeared",
    )
    require(
        "FAILURE SET == CERTIFIED BASELINE" in truncated_run.stdout,
        "coverage mutation did not expose the failure-set-only gate",
    )
    return (
        "REFUTATION: exact five-site gate catches 104 analytic failures but "
        "accepts deletion of 64,754 j=13 checks and false 81,254-site total"
    )


def dependency_leg(ledger_path: Path) -> str:
    ledger = ledger_path.read_text(encoding="utf-8")
    expected = {
        "L372": ("proved", "1"),
        "L573": ("proved", "0"),
        "L574": ("proved", "0"),
        "L575": ("proved", "0"),
        "L618": ("proved", "0"),
    }
    for claim, (status, tier) in expected.items():
        rows = [line for line in ledger.splitlines() if line.startswith(f"| {claim} |")]
        require(len(rows) == 1, f"ledger row count for {claim}: {len(rows)}")
        cols = [field.strip() for field in rows[0].split("|")]
        require(status in cols, f"{claim} status {status} absent")
        require(tier in cols, f"{claim} tier {tier} absent")
        require("stale" not in rows[0].lower(), f"{claim} is stale")
    return "L372 is tier 1; re-scoped L573/L574/L575/L618 remain unstaled tier 0"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    parser.add_argument("--skip-dynamic", action="store_true")
    args = parser.parse_args()

    legs: list[tuple[str, str]] = []
    try:
        legs.append(("license", license_leg(args.root)))
        legs.append(("L575", l575_leg(args.root)))
        legs.append(("L573", l573_leg(args.root)))
        legs.append(("L574", l574_leg(args.root)))
        legs.append(("L618", l618_leg(args.root)))
        legs.append(("M21_static", static_m21_leg(args.root)))
        if not args.skip_dynamic:
            legs.append(("M21_dynamic", dynamic_m21_leg(args.root, args.scratch)))
        legs.append(("dependencies", dependency_leg(args.ledger)))
    except (AuditFailure, OSError, subprocess.SubprocessError) as exc:
        print(f"LOT6 AUDIT FAIL: {exc}")
        return 1

    for name, result in legs:
        print(f"PASS {name}: {result}")
    print("LOT6 VERDICT: refuted-as-stated")
    print(
        "REPAIR SHAPES: remove the false pool4 conditional-clear attribution; "
        "pin the per-site level inventory and exact site/T/H/failure totals "
        "in addition to the expected failure set"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
