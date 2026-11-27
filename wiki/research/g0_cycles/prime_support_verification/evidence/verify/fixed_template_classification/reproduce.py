# evidence: entry
"""Fresh author replay followed by the independent reproduction.

Run from the repository root with uv run --no-sync python and this file's
repository-relative path. This program stages the retained frozen inputs,
executes their full evidence entry point, executes the adjacent independent
main.py, and compares the regenerated mathematical sets. It reads no preexisting
success record. Uses the existing repository environment; about 25 seconds.
The reviewed universal proofs, rather than these finite sets, warrant the
universal conclusions. Temporary products stay under this directory's output/.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from tools import Checker, evidence_parser

SUBJECT = 'L7858'
AUTHOR = Path('wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    here = Path(__file__).resolve().parent
    output = here / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    interpreter = [sys.executable] + (['-O'] if sys.flags.optimize else [])
    with tempfile.TemporaryDirectory(prefix='reproduction-', dir=output) as temporary:
        stage = Path(temporary) / 'frozen'
        shutil.copytree(here / 'assets/frozen', stage)
        subprocess.run(interpreter + [str(stage / AUTHOR / 'main.py')], cwd=stage, check=True)
        subprocess.run(interpreter + [str(here / 'main.py')], check=True)
        independent = json.loads((output / 'independent.json').read_text())
        if SUBJECT == 'L7856':
            author = json.loads((stage / AUTHOR / 'output/pell_count.json').read_text())
            check.check('seven complete parameter sets agree',
                        len(independent) == 7 and all(values == author[key]['values']
                                                     for key, values in independent.items()))
        elif SUBJECT == 'L7858':
            author = json.loads((stage / AUTHOR / 'output/template_tests.json').read_text())
            left = {row['K']: row['T'] for row in independent['integer_family']}
            right = {row['K']: 3 * row['new_row'][0] for row in author['integer_family']}
            right.update({row['K']: row['parameter'] for row in author['ineligible_pairs']})
            check.check('all 32 positive template specializations agree', len(left) == 32 and left == right)
            check.check('the source-fixed prime supports agree', independent['support'] == author['support'])
        else:
            raise ValueError(('unknown frozen subject', SUBJECT))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
