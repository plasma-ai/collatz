"""Check the retained inputs and scope of a focused source comparison, not mathematical truth.

Run from the repository root with the shared tools installed:
    uv run --no-sync python <this source directory>/evidence/main.py
No PDF rendering, source-proof check or claim-tier decision is performed.
"""
from __future__ import annotations

import json
from pathlib import Path

from tools import Checker


def main() -> int:
    checker = Checker(quiet=True)
    shelf = Path(__file__).resolve().parent.parent
    assets = shelf / "evidence/verify/source_fidelity/assets"
    identities = json.loads((assets / "INPUT_IDENTITIES.json").read_text())
    read_record = json.loads((assets / "PRIMARY_READ_RECORD.json").read_text())
    dm = "source_objects" in identities
    subdir = "inputs" if dm else "subject"
    source_rows = identities["source_objects"] if dm else identities["source_accounts"] + [identities["primary_holding"]]
    for row in source_rows:
        if row["path"].endswith(".pdf"):
            p = shelf / Path(row["path"]).name
            checker.check("held primary: " + row["path"], p.is_file() and not p.is_symlink())
            continue
        p = assets / "artifacts" / subdir / row["path"]
        safe = p.resolve().is_relative_to(assets) and p.is_file() and not p.is_symlink()
        checker.check("retained snapshot: " + row["path"], safe)
    consumer = identities["consumer"]
    excerpt = (assets / "artifacts" / subdir / "consumer_excerpt.txt").read_bytes()
    checker.check("exact consumer slice", len(excerpt) == consumer["slice_end_byte_exclusive"] - consumer["slice_start_byte_inclusive"])
    assessed = consumer["assessed_relative_bytes_half_open" if dm else "assessed_relative_bytes"]
    checker.check("limited assessed slice", assessed == ([0, 447] if dm else [0, 779]))
    pages = [1, 2, 5, 6, 7, 8] if dm else [1, 2, 3, 4, 5, 10, 11]
    checker.check("exact admitted pages", identities["admitted_pdf_pages_1_based"] == pages == read_record["allowed_file_pages_1_based"])
    checker.check("exact examined revision across records", identities["subject_commit"] == read_record["subject_commit"] == "6655b1716df715c0c7e36b51b1c4d3f763bec682" and identities["subject_tree"] == read_record["subject_tree"] == "d171f031f7c235b7330dc8dcd179c8854989bbb9")
    for row in read_record["own_primary_artifacts"]:
        p = assets / row["path"]
        checker.check("reviewer's primary view: " + row["path"], p.is_file() and not p.is_symlink())
    print("Retained inputs and scope only; no mathematical verification or tier warrant.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
