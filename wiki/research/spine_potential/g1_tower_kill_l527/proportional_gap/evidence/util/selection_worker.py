"""Sequential memory-isolated subdomain of the real-selection evidence suite."""

from __future__ import annotations

import sys
from pathlib import Path

# Replace the script directory so local compression.py cannot shadow the
# standard-library compression package used by gzip on recent Python.
sys.path[0] = str(Path(__file__).resolve().parents[1])

from tools import Checker
from util import real_selection_checks as checks, selection_profiles


def main():
    checker = Checker()
    part = sys.argv[1]
    quick = sys.argv[2] == 'quick'
    if part == 'profile_case':
        selection_profiles.run(checker, quick, only=tuple(map(int, sys.argv[3:5])))
    elif part == 'profile_image':
        selection_profiles.image(checker)
    elif part == 'analytic':
        checks.analytic(checker)
        checks.radial_counterfamily(checker)
        checks.grouped_transfer(checker)
    elif part == 'pade':
        checks.pade(checker, quick)
    elif part == 'flat':
        checks.flat_witnesses(checker)
        checks.constant_images(checker)
        if not quick:
            checks.flat_rank(checker)
    else:
        raise ValueError('unknown internal finite subdomain')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
