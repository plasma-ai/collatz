# evidence: entry
"""Replay the complete finite joint-history, pivot and signed-refinement checks."""

from __future__ import annotations

import json
from pathlib import Path

from util.history_checks import run

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    try:
        results = run(checker)
        output = Path(__file__).resolve().parent / 'output'
        output.mkdir(exist_ok=True)
        (output / 'history.json').write_text(json.dumps(results, indent=2) + '\n')
    except Exception as exc:
        checker.check('joint-history evidence completed', False, str(exc))
        print(f'ERROR: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
