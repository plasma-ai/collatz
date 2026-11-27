"""Check the exact complete-release image index on 27 finite windows."""

import importlib.util
from pathlib import Path

from tools import Checker, evidence_parser

AREA = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    'release_diagnostics',
    AREA / 'L3459_orbit_convolution_identity/evidence/util/diagnostics.py',
)
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    d.CHECKER = d.ex.CHECKER = checker
    rows = d.complete_release()
    checker.check('declared finite coverage', len(rows) == 27)
    checker.check(
        'retained odd index values', {r['odd_index'] for r in rows} == {1, 3, 7}
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
