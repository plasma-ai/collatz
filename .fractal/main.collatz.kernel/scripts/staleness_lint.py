#!/usr/bin/env python3
"""Find temporal-custody hazards in a node's staged correspondence surface.

The four rules implement the taxonomy in memory/conventions.md:

* mutable_generated_digest: a digest is attached to a regenerating view;
* stale_negative: an absence assertion lacks an authoring-time frame;
* generated_line_anchor: a generated view is cited by a line number;
* unretitled_procedure / mutable_expected_count: an executed procedure or
  absolute expected claim total is still written as a live instruction.

Exit status is 0 for no findings, 1 for findings, and 2 for an execution or
usage error.  JSON, TSV, and Markdown reports are always written on a normal
run.  Findings are review candidates: prose semantics still require a human.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path


GENERATED_VIEW = r"(?:lean/)?Manifest\.json|math/lemmas\.md"
DIGEST = r"(?:[0-9a-fA-F]{32,64}|[0-9a-fA-F]{8,64}(?:…|\.\.\.))"
ABSENCE = re.compile(r"\b(?:there\s+is\s+no|does\s+not\s+exist|not\s+yet)\b", re.I)
AUTHORING_FRAME = re.compile(
    r"\b(?:as\s+authored|when\s+(?:this\s+)?(?:note|surface|package|draft)\s+was\s+authored|"
    r"at\s+authoring\s+time|authoring[- ]time|before\s+(?:the\s+)?landing|"
    r"historical(?:ly)?|original\s+staging|at\s+that\s+time)\b",
    re.I,
)
LINE_ANCHOR = re.compile(rf"\b(?:{GENERATED_VIEW}):[0-9]+(?:-[0-9]+)?\b", re.I)
MUTABLE_DIGEST = re.compile(rf"(?:{GENERATED_VIEW}).{{0,100}}{DIGEST}|{DIGEST}.{{0,100}}(?:{GENERATED_VIEW})", re.I)
PROCEDURE_HEADING = re.compile(r"^\s{0,3}#{1,6}\s+.*\b(?:procedure|expected\s+(?:output|count|audit))\b", re.I)
EXECUTED_FRAME = re.compile(
    r"\b(?:executed|completed|historical|authoring[- ]time|as\s+authored|retained\s+for\s+audit|landed)\b",
    re.I,
)
EXPECTED_TOTAL = re.compile(
    r"\b(?:"
    r"claims?\s+(?:must\s+)?(?:stay|stays|remain|remains)(?:\s+at)?\s+[0-9]+|"
    r"claim\s+count\s+(?:must\s+)?(?:stay|stays|remain|remains)(?:\s+at)?\s+[0-9]+|"
    r"expected\s*:[^\n]{0,100}\b[0-9]+\s+claims?\b"
    r")",
    re.I,
)
TEXT_SUFFIXES = {".md", ".txt", ".sha256", ".lean", ".json", ".tsv", ".yaml", ".yml"}


@dataclass(frozen=True, order=True)
class Finding:
    rule: str
    path: str
    line: int
    message: str
    excerpt: str


def find_default_root(script: Path) -> Path:
    """Find the nearest node-owned staged/ directory from either home or scratch."""
    for parent in (script.parent, *script.parents):
        candidate = parent / "staged"
        if candidate.is_dir():
            return candidate
    raise FileNotFoundError("could not infer staged root; pass ROOT explicitly")


def paragraph(lines: list[str], index: int) -> str:
    """Return the blank-line-delimited paragraph containing lines[index]."""
    lo = index
    while lo > 0 and lines[lo - 1].strip():
        lo -= 1
    hi = index + 1
    while hi < len(lines) and lines[hi].strip():
        hi += 1
    return "\n".join(lines[lo:hi])


def display_path(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def scan_file(path: Path, root: Path) -> list[Finding]:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return []
    lines = text.splitlines()
    rel = display_path(path, root)
    findings: list[Finding] = []
    in_unretitled_procedure = False

    for index, line in enumerate(lines):
        line_no = index + 1
        stripped = line.strip()

        if stripped.startswith("#"):
            in_unretitled_procedure = False
            if PROCEDURE_HEADING.search(line) and not EXECUTED_FRAME.search(line):
                in_unretitled_procedure = True
                findings.append(
                    Finding(
                        "unretitled_procedure",
                        rel,
                        line_no,
                        "procedure/expected-output heading lacks an executed or authoring-time frame",
                        stripped,
                    )
                )

        if LINE_ANCHOR.search(line):
            findings.append(
                Finding(
                    "generated_line_anchor",
                    rel,
                    line_no,
                    "generated view is cited by a decaying path:line anchor; cite the named row/object",
                    stripped,
                )
            )

        if MUTABLE_DIGEST.search(line):
            findings.append(
                Finding(
                    "mutable_generated_digest",
                    rel,
                    line_no,
                    "digest appears to pin a regenerating global view; pin claim-local bytes instead",
                    stripped,
                )
            )

        if ABSENCE.search(line):
            context = paragraph(lines, index)
            if not AUTHORING_FRAME.search(context):
                findings.append(
                    Finding(
                        "stale_negative",
                        rel,
                        line_no,
                        "absence assertion lacks an authoring-time frame and may be consumed by a later landing",
                        stripped,
                    )
                )

        if EXPECTED_TOTAL.search(line) and not AUTHORING_FRAME.search(paragraph(lines, index)):
            detail = "absolute expected claim total is mutable; record the claim-count delta or authoring-time measurement"
            if in_unretitled_procedure:
                detail += " (inside an unretitled procedure)"
            findings.append(Finding("mutable_expected_count", rel, line_no, detail, stripped))

    return findings


def scan(root: Path) -> tuple[list[Finding], int]:
    files = sorted(
        path
        for path in root.rglob("*")
        if path.is_file() and (path.suffix.lower() in TEXT_SUFFIXES or path.name == "SHA256SUMS")
    )
    findings: list[Finding] = []
    for path in files:
        findings.extend(scan_file(path, root))
    return sorted(set(findings)), len(files)


def write_reports(root: Path, output: Path, findings: list[Finding], files_scanned: int) -> None:
    output.mkdir(parents=True, exist_ok=True)
    counts = Counter(item.rule for item in findings)
    payload = {
        "root": str(root.resolve()),
        "files_scanned": files_scanned,
        "finding_count": len(findings),
        "counts_by_rule": dict(sorted(counts.items())),
        "findings": [asdict(item) for item in findings],
    }
    (output / "findings.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    with (output / "findings.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["rule", "path", "line", "message", "excerpt"])
        for item in findings:
            writer.writerow([item.rule, item.path, item.line, item.message, item.excerpt])

    report = [
        "# Staged-surface staleness report",
        "",
        f"Root: `{root}`",
        f"Files scanned: {files_scanned}",
        f"Findings: {len(findings)}",
        "",
    ]
    if findings:
        report.extend(["## Candidate findings", ""])
        for item in findings:
            report.append(f"- `{item.rule}` — `{item.path}:{item.line}` — {item.message}")
            report.append(f"  - `{item.excerpt}`")
    else:
        report.append("No temporal-custody hazards matched.")
    (output / "REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, help="staged/ root (auto-detected if omitted)")
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        help="report directory (default: staleness_lint_output beside this script)",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    try:
        args = parse_args(argv)
        script = Path(__file__).resolve()
        root = (args.root or find_default_root(script)).resolve()
        output = (args.output or script.with_name("staleness_lint_output")).resolve()
        if not root.is_dir():
            raise NotADirectoryError(f"staged root is not a directory: {root}")
        findings, files_scanned = scan(root)
        write_reports(root, output, findings, files_scanned)
        counts = Counter(item.rule for item in findings)
        print(f"staleness-lint: scanned {files_scanned} files; {len(findings)} finding(s)")
        for rule, count in sorted(counts.items()):
            print(f"  {rule}: {count}")
        print(f"reports: {output}")
        return 1 if findings else 0
    except (OSError, ValueError) as exc:
        print(f"staleness-lint: ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
