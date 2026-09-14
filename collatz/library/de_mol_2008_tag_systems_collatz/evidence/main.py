"""Check custody and scope of a focused source comparison, not mathematical truth.

Run from the repository root with the shared tools installed:
    uv run --no-sync python <this source directory>/evidence/main.py
No PDF rendering, source-proof check or claim-tier decision is performed.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from tools import Checker


def main() -> int:
    checker = Checker(quiet=True)
    shelf = Path(__file__).resolve().parent.parent
    assets = shelf / "evidence/verify/source_fidelity/assets"
    manifest = json.loads((assets / "RETENTION.json").read_text())
    identities = json.loads((assets / "INPUT_IDENTITIES.json").read_text())
    read_record = json.loads((assets / "PRIMARY_READ_RECORD.json").read_text())
    files = manifest["files"]
    checker.check("nonempty unique retained file set", bool(files) and len({r["path"] for r in files}) == len(files))
    for row in files:
        p = assets / row["path"]
        safe = p.resolve().is_relative_to(assets) and p.is_file() and not p.is_symlink()
        if not checker.check("retained file: " + row["path"], safe):
            continue
        data = p.read_bytes()
        checker.check("exact bytes: " + row["path"], len(data) == row["bytes"] and hashlib.sha256(data).hexdigest() == row["sha256"])
    dm = "source_objects" in identities
    subdir = "inputs" if dm else "subject"
    source_rows = identities["source_objects"] if dm else identities["source_accounts"] + [identities["primary_holding"]]
    for row in source_rows:
        p = assets / "artifacts" / subdir / row["path"]
        data = p.read_bytes()
        checker.check("examined source identity: " + row["path"], len(data) == row["bytes"] and hashlib.sha256(data).hexdigest() == row["sha256"])
        if p.suffix == ".pdf":
            checker.check("same primary as current holding", data == (shelf / p.name).read_bytes())
    consumer = identities["consumer"]
    excerpt = (assets / "artifacts" / subdir / "consumer_excerpt.txt").read_bytes()
    checker.check("exact consumer slice", len(excerpt) == consumer["bytes"] == consumer["slice_end_byte_exclusive"] - consumer["slice_start_byte_inclusive"] and hashlib.sha256(excerpt).hexdigest() == consumer["sha256"])
    assessed = consumer["assessed_relative_bytes_half_open" if dm else "assessed_relative_bytes"]
    checker.check("limited assessed slice", assessed == ([0, 447] if dm else [0, 779]))
    pages = [1, 2, 5, 6, 7, 8] if dm else [1, 2, 3, 4, 5, 10, 11]
    checker.check("exact admitted pages", manifest["allowed_pdf_pages_1_based"] == pages == read_record["allowed_file_pages_1_based"])
    checker.check("exact examined revision across records", manifest["subject_commit"] == identities["subject_commit"] == read_record["subject_commit"] == "6655b1716df715c0c7e36b51b1c4d3f763bec682" and manifest["subject_tree"] == identities["subject_tree"] == read_record["subject_tree"] == "d171f031f7c235b7330dc8dcd179c8854989bbb9")
    for row in read_record["own_primary_artifacts"]:
        p = assets / row["path"]
        data = p.read_bytes()
        checker.check("reviewer's primary view: " + row["path"], len(data) == row["bytes"] and hashlib.sha256(data).hexdigest() == row["sha256"])
    print("Custody and scope only; no mathematical verification or tier warrant.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
