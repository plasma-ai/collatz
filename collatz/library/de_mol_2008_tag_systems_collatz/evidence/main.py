"""Check the retained files and scope of a focused source comparison, not mathematical truth.

Run from the repository root with the shared tools installed:
    uv run --no-sync python <this source directory>/evidence/main.py
No PDF rendering, source-proof check or claim-tier decision is performed.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker

SUBJECT_COMMIT = '6655b1716df715c0c7e36b51b1c4d3f763bec682'
SUBJECT_TREE = 'd171f031f7c235b7330dc8dcd179c8854989bbb9'
ADMITTED_PAGES = [1, 2, 5, 6, 7, 8]
ASSESSED_SLICE = [0, 447]


def main() -> int:
    """Run the retained-file and scope checks; return the process exit code."""
    checker = Checker(quiet=True)
    shelf = Path(__file__).resolve().parent.parent
    assets = shelf / 'evidence/verify/source_fidelity/assets'
    manifest = json.loads((assets / 'RETENTION.json').read_text())
    identities = json.loads((assets / 'INPUT_IDENTITIES.json').read_text())
    read_record = json.loads((assets / 'PRIMARY_READ_RECORD.json').read_text())
    files = manifest['files']
    checker.check(
        'nonempty unique retained file set',
        bool(files) and len({r['path'] for r in files}) == len(files),
    )
    for row in files:
        p = assets / row['path']
        checker.check(
            'retained file: ' + row['path'],
            p.resolve().is_relative_to(assets) and p.is_file() and not p.is_symlink(),
        )
    for row in identities['snapshots']:
        p = assets / row['path']
        checker.check('examined snapshot present: ' + row['path'], p.is_file())
    checker.check(
        'held primary present',
        (shelf / 'de_mol_2008_tag_systems_collatz.pdf').is_file(),
    )
    consumer = identities['consumer']
    excerpt = (assets / 'artifacts/inputs/consumer_excerpt.txt').read_bytes()
    checker.check(
        'exact consumer slice length',
        len(excerpt)
        == consumer['slice_end_byte_exclusive']
        - consumer['slice_start_byte_inclusive'],
    )
    checker.check(
        'limited assessed slice',
        consumer['assessed_relative_bytes_half_open'] == ASSESSED_SLICE,
    )
    checker.check(
        'exact admitted pages',
        manifest['allowed_pdf_pages_1_based']
        == ADMITTED_PAGES
        == read_record['allowed_file_pages_1_based']
        == identities['selected_pdf_pages_1_based'],
    )
    checker.check(
        'exact examined revision across records',
        manifest['subject_commit']
        == identities['subject_commit']
        == read_record['subject_commit']
        == SUBJECT_COMMIT
        and manifest['subject_tree']
        == identities['subject_tree']
        == read_record['subject_tree']
        == SUBJECT_TREE,
    )
    for row in read_record['own_primary_artifacts']:
        checker.check(
            "reviewer's primary view present: " + row['path'],
            (assets / row['path']).is_file(),
        )
    print(
        'Retained files and scope only; no mathematical verification or tier warrant.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
