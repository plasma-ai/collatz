#!/usr/bin/env python3
"""Exact, path-scoped booking-fidelity reproduction for L578--L580.

The program reads both frozen trees with ``git archive``. It exits 0 when all
three bookings are countersign-clean and exits 2 when it reproduces at least
one countersign defect. Its JSON is the durable result; stdout is a compact
human-readable rendering of the same findings.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import subprocess
import tarfile


DOCKET = "e6870cdc2986eeecde8f1314de3e7c2674313b85"
FREEZE = "751891a6a4575e086cbe9e7ea2bed24015b5cf2f"
BOOKING = "73184abac139bc17170eb233fae1fc499986b086"
LOTS = {
    "L578": "math/g1_tower/L578_clearance_financing_cap",
    "L579": "math/g1_tower/L579_bounded_recycling_exclusion",
    "L580": "math/g1_tower/L580_bounded_bank_sunit_exclusion",
}
STEWARD_REPORT = ".fractal/main.collatz.g1.verify_repair_wave/REPORT.md"
LEDGER = "math/lemmas.md"


def git(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    ).stdout


def archived(pin: str, paths: list[str]) -> dict[str, bytes]:
    """Read only the named paths from a pin, by git archive."""

    blob = git("archive", "--format=tar", pin, "--", *paths)
    answer: dict[str, bytes] = {}
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:") as archive:
        for member in archive.getmembers():
            if member.isfile():
                handle = archive.extractfile(member)
                assert handle is not None
                answer[member.name] = handle.read()
    return answer


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def statement_block(card: bytes) -> bytes:
    lines = card.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line == b"statement: |\n")
    stop = next(
        i for i in range(start + 1, len(lines)) if lines[i].startswith(b"status: ")
    )
    return b"".join(lines[start:stop])


def evidence_manifest(tree: dict[str, bytes], prefix: str) -> dict[str, str]:
    evidence_prefix = f"{prefix}/evidence/"
    return {
        path.removeprefix(evidence_prefix): sha256(data)
        for path, data in sorted(tree.items())
        if path.startswith(evidence_prefix)
    }


def line_hits(text: str, needles: tuple[str, ...]) -> list[dict[str, object]]:
    return [
        {"line": line_number, "text": line}
        for line_number, line in enumerate(text.splitlines(), 1)
        if any(needle in line for needle in needles)
    ]


def report_lot(report: str, lot: str) -> str:
    start = report.index(f"## {lot} (a) Restatement")
    next_number = str(int(lot[1:]) + 1)
    marker = f"## L{next_number} (a) Restatement"
    stop = report.find(marker, start + 1)
    if stop < 0:
        stop = report.find("## Batch ordering", start + 1)
    return report[start:stop]


def ledger_row(ledger: str, claim: str) -> list[str]:
    for line in ledger.splitlines():
        if line.startswith(f"| {claim} |"):
            return [cell.strip() for cell in line.split("|")[1:-1]]
    raise ValueError(f"missing live ledger row {claim}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    subject_paths: list[str] = []
    for prefix in LOTS.values():
        subject_paths.extend(
            [f"{prefix}/_index.md", f"{prefix}/_proof.md", f"{prefix}/evidence"]
        )
    freeze_tree = archived(FREEZE, subject_paths)
    docket_tree = archived(DOCKET, subject_paths + [STEWARD_REPORT])
    report = docket_tree[STEWARD_REPORT].decode("utf-8")

    booking_paths = [
        line
        for line in git(
            "diff-tree",
            "--no-commit-id",
            "--name-only",
            "-r",
            BOOKING,
            "--",
            LEDGER,
            *LOTS.values(),
        )
        .decode("utf-8")
        .splitlines()
        if line
    ]
    expected_booking_paths = sorted(
        [LEDGER, *(f"{prefix}/_index.md" for prefix in LOTS.values())]
    )

    live_ledger = git("show", "main.collatz:math/lemmas.md").decode("utf-8")
    dependency_claims = [
        "L29",
        "L63",
        "L134",
        "L379",
        "L521",
        "L577",
        "L578",
        "L579",
        "L580",
        "L683",
    ]
    dependencies = {}
    for claim in dependency_claims:
        cells = ledger_row(live_ledger, claim)
        dependencies[claim] = {
            # Statement text can contain escaped Markdown pipes, so the fixed
            # ledger columns must be read from the right edge.
            "status": cells[-4],
            "tier": int(cells[-3]),
            "standing_stale": "stale" in cells[-2].lower(),
        }

    results: dict[str, object] = {
        "pins": {
            "docket": DOCKET,
            "steward_freeze": FREEZE,
            "booking": BOOKING,
        },
        "booking_scoped_paths": booking_paths,
        "booking_scoped_paths_exact": sorted(booking_paths)
        == expected_booking_paths,
        "live_dependencies": dependencies,
        "lots": {},
    }
    any_defect = not results["booking_scoped_paths_exact"]

    for lot, prefix in LOTS.items():
        card_path = f"{prefix}/_index.md"
        proof_path = f"{prefix}/_proof.md"
        freeze_card = freeze_tree[card_path]
        docket_card = docket_tree[card_path]
        freeze_evidence = evidence_manifest(freeze_tree, prefix)
        docket_evidence = evidence_manifest(docket_tree, prefix)
        card_text = docket_card.decode("utf-8")
        roadmap_start = card_text.index("## Roadmap")
        roadmap_end = card_text.find("\n## ", roadmap_start + 1)
        if roadmap_end < 0:
            roadmap_end = len(card_text)
        roadmap = card_text[roadmap_start:roadmap_end]
        stale_roadmap = "[ ] Independent fresh-context verification" in roadmap
        stale_next = "re-verification" in roadmap.lower()
        steward_section = report_lot(report, lot)
        steward_verdict = (
            "refutation-failed"
            if "refutation-failed" in steward_section
            else "refuted-as-stated"
            if "refuted-as-stated" in steward_section
            else "missing"
        )
        source_conflict = (
            "no frozen copy carried" in card_text
            and "IMPORTED THEOREM\n  (source-carried, cited" in card_text
        )
        defects: list[dict[str, object]] = []
        if stale_roadmap or stale_next:
            defects.append(
                {
                    "kind": "incomplete-tier-booking-roadmap",
                    "locations": line_hits(
                        card_text,
                        (
                            "[ ] Independent fresh-context verification",
                            "re-verification pass",
                        ),
                    ),
                }
            )
        if source_conflict:
            defects.append(
                {
                    "kind": "source-carriage-wording-conflict",
                    "locations": line_hits(
                        card_text,
                        ("no frozen copy carried", "(source-carried, cited"),
                    ),
                }
            )
        lot_result = {
            "statement_identical": statement_block(freeze_card)
            == statement_block(docket_card),
            "statement_sha256": sha256(statement_block(docket_card)),
            "proof_identical": freeze_tree[proof_path] == docket_tree[proof_path],
            "proof_sha256": sha256(docket_tree[proof_path]),
            "evidence_manifest_identical": freeze_evidence == docket_evidence,
            "evidence_file_count": len(docket_evidence),
            "steward_verdict": steward_verdict,
            "defects": defects,
            "countersign_verdict": "countersign-defect"
            if defects
            else "countersign-clean",
        }
        stable = (
            lot_result["statement_identical"]
            and lot_result["proof_identical"]
            and lot_result["evidence_manifest_identical"]
        )
        if not stable or steward_verdict != "refutation-failed" or defects:
            any_defect = True
        results["lots"][lot] = lot_result

    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=2, sort_keys=True)
        handle.write("\n")

    print(f"docket={DOCKET}")
    print(f"steward_freeze={FREEZE}")
    print(f"booking={BOOKING}")
    print(
        "booking_scoped_paths_exact="
        f"{str(results['booking_scoped_paths_exact']).lower()}"
    )
    for lot, lot_result in results["lots"].items():
        print(
            f"{lot}: "
            f"statement_identical={str(lot_result['statement_identical']).lower()} "
            f"proof_identical={str(lot_result['proof_identical']).lower()} "
            f"evidence_identical="
            f"{str(lot_result['evidence_manifest_identical']).lower()} "
            f"steward_verdict={lot_result['steward_verdict']} "
            f"verdict={lot_result['countersign_verdict']}"
        )
        for defect in lot_result["defects"]:
            compact = "; ".join(
                f"{entry['line']}:{entry['text'].strip()}"
                for entry in defect["locations"]
            )
            print(f"  DEFECT {defect['kind']}: {compact}")
    return 2 if any_defect else 0


if __name__ == "__main__":
    raise SystemExit(main())
