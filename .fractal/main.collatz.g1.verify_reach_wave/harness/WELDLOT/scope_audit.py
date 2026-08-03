#!/usr/bin/env python3
"""Static evidence-scope and proof-surface audit for WELDLOT."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def div_lines(path: Path) -> list[int]:
    tree = ast.parse(path.read_text())
    return sorted(
        {node.lineno for node in ast.walk(tree) if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)}
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("subject_root", type=Path)
    parser.add_argument("--require-clean-scope", action="store_true")
    args = parser.parse_args()
    weld = args.subject_root / "weld_deficit_certificate"
    rooted = args.subject_root / "rooted_growth_certificate"
    require(weld.is_dir() and rooted.is_dir(), "subject directories missing")

    fpt = weld / "evidence" / "fpt" / "main.py"
    divisions = div_lines(fpt)
    require(divisions, "expected verdict-bearing true divisions were not found")
    fpt_text = fpt.read_text()
    require("(2 * beta + 3) / 3" in fpt_text, "FACT B float site moved")
    require("(k * sxy - sx * sy) / (k * sxx - sx * sx)" in fpt_text, "slope float site moved")

    full = (weld / "evidence" / "full_frontier.sh").read_text()
    frontier = (weld / "evidence" / "frontier_audit.py").read_text()
    page = (weld / "_index.md").read_text()
    require("200000000000" in full and "232000000000" not in full, "frontier endpoint inventory moved")
    require("dry below 200000000000" in frontier, "audit endpoint moved")
    require("2.32\\cdot10^{11}" in page, "page's 2.32e11 claim moved")
    require("set -euo pipefail" in full, "full frontier no longer propagates failures")
    for gate in (
        'hashlib.sha256(args.source.read_bytes()).hexdigest()',
        'data["source_sha256"] == source_hash',
        'data["odd_checked"] == odd_count(start, end)',
        'shards[i]["end"] == shards[i + 1]["start"]',
        'data["skipped_bound"] == 0',
        'len(row["hits"]) < 256',
        'got["post_tape_compliant"] >= 2',
    ):
        require(gate in frontier, f"frontier computed gate moved: {gate}")

    evidence_text = "\n".join(
        p.read_text(errors="replace")
        for p in sorted((weld / "evidence").rglob("*"))
        if p.is_file() and p.suffix in {".py", ".c", ".sh", ".md"}
    )
    require("0.1560" not in evidence_text and "0.153" not in evidence_text, "density evidence unexpectedly present")

    certs = json.loads((rooted / "evidence" / "certificates.json").read_text())
    cert_count = len(certs["certificates"])
    rooted_index = (rooted / "evidence" / "_index.md").read_text()
    require(cert_count == 7, f"certificate count moved: {cert_count}")
    require("six exact witness certificates" in rooted_index, "six-certificate statement moved")

    freeze = (rooted / "evidence" / "freeze.py").read_text()
    require("width_cap = 33_220" in freeze, "hardcoded width cap moved")
    require("default=120" in freeze, "default freeze depth moved")
    rooted_page = " ".join((rooted / "_index.md").read_text().split())
    require("from depth \\(44\\) it is increasing" in rooted_page, "all-depth argument moved")

    findings = [
        f"fpt_exact_integer_scope_false: true-division AST lines={divisions}",
        "dry_boundary_coverage_gap: page=232000000000 driver/audit=200000000000",
        "density_tables_have_no_committed_reproducer: constants absent from evidence sources",
        f"rooted_certificate_inventory_mismatch: index=6 json={cert_count}",
        "pigeonhole_all-depth_surface_uses_hardcoded_width_cap=33220 while default enumeration stops at 120",
    ]
    for finding in findings:
        print(f"FINDING {finding}")
    print("CHECK frontier_audit computed gates present and full_frontier uses pipefail (filed non-optimized Python command)")
    if args.require_clean_scope:
        raise SystemExit("clean-scope control fired: pinned row has scope findings")
    print("RESULT PASS: scope findings reproduced")


if __name__ == "__main__":
    main()
