"""Check formal H1 prefixes, finite ordinary controls and burst diagnostics."""

from __future__ import annotations

import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run every finite evidence group and propagate any failure."""
    evidence_parser(__doc__).parse_args()
    checks = runpy.run_path(str(Path(__file__).parent / 'util' / 'checks.py'))
    checker = Checker()
    for name in (
        'ordinary_checks',
        'formal_h1_blocks',
        'controller_run_checks',
        'sign_controls',
    ):
        try:
            result = checks[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
