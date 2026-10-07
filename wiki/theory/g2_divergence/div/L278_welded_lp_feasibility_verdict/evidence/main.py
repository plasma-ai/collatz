#!/usr/bin/env python3
"""Evidence for L278 (welded LP feasibility verdict).

What this checks
----------------
Re-runs the full E5 certificate chain, in the registered order, on
the frozen legs under `util/` (filenames preserved -- sibling
imports pin them) against the committed certificate points under
`assets/`:

1. `lp5_build.py` -- rebuild the occupation-cell tables
   deterministically; 21 internal checks (exact certification of
   every hunted enclosure).
2. `lp5_assemble.py` -- serialize the V = 2^32 copy of the
   registered grid from the tables: 14 c=+1 LPs and 14 c=-1 LPs
   (28 in its banner), the 8 c=-1 type-P ones being the controls;
   the V = 2^40 c=+1 copy is re-assembled in memory by step 4.
3. `lp5_twin_control.py` -- the (5, 7) twin gate: the real c=-1
   basin-avoiding witness satisfies every row of all 8 control
   LPs; 9 checks; stamps the tables hash.
4. `lp5_verify.py` -- every committed exact-rational certificate
   point (assets/lp5_certs.json, assets/lp5_certs_v40.json)
   re-checked against every serialized row with an independent
   evaluation path, plus spot re-derivation of R2/R6/R7
   coefficients; 6 checks. This is clause (a)'s proof.
5. `lp5_price.py` -- the pricing account at the surviving ghost
   (R2 margin, R6 slack, R7 non-binding, R5 vacuity; closed-stratum
   margin exactly 1/10594047737); 9 checks. Clauses (b)/(d).

The chain runs inside `output/` (the legs read and write their
files relative to the working directory); the two large
intermediates (lp5_tables.json, lp5_lps.json, ~16 MB) are deleted
at the end of a successful run, leaving a small run summary. All
verdict arithmetic is exact rational; floats appear only inside the
builder's enclosure hunter and are certified exactly afterward.

Exit 0 iff every leg exits 0 and reports its full check count.

Runtime: ~30 s (--quick and full are identical: the chain is the
registered object and is not scalable).
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'

# (script, expected banner) in the registered order; None = no
# ALL-N-CHECKS banner (assemble just serializes and prints counts)
CHAIN = [
    ('lp5_build.py', 'ALL 21 CHECKS PASS'),
    ('lp5_assemble.py', 'lp5_lps.json written (28 LPs)'),
    ('lp5_twin_control.py', 'ALL 9 CHECKS PASS'),
    ('lp5_verify.py', 'ALL 6 CHECKS PASS'),
    ('lp5_price.py', 'ALL 9 CHECKS PASS'),
]

HEAVY = ['lp5_tables.json', 'lp5_lps.json']


def main():
    parser = evidence_parser(
        'Evidence for L278 (welded LP feasibility verdict).'
    )
    parser.parse_args()

    checker = Checker()
    OUT.mkdir(exist_ok=True)

    # stage the committed certificate points where the legs read them
    for cert in ('lp5_certs.json', 'lp5_certs_v40.json'):
        shutil.copy(HERE / 'assets' / cert, OUT / cert)

    env = {'PYTHONPATH': str(HERE / 'util'), 'PATH': '/usr/bin:/bin'}
    summary = []
    for script, banner in CHAIN:
        proc = subprocess.run(
            [sys.executable, str(HERE / 'util' / script)],
            cwd=OUT,
            env=env,
            capture_output=True,
            text=True,
        )
        tail = (proc.stdout or '').strip().splitlines()[-3:]
        ok = proc.returncode == 0 and any(
            banner in line for line in (proc.stdout or '').splitlines()
        )
        checker.check(
            f'{script}: exit 0 and "{banner}"',
            ok,
            f'rc={proc.returncode}; tail={tail}; err={proc.stderr[-300:]}',
        )
        summary.append(f'{script}: rc={proc.returncode}; {" | ".join(tail)}')
        if not ok:
            break

    # the gate stamp must pin the freshly rebuilt tables' hash
    stamp = OUT / 'e5_controls.PASS'
    ok = stamp.exists() and re.search(
        r'sha256 [0-9a-f]{64}', stamp.read_text()
    )
    checker.check('twin gate stamp present with tables sha256', bool(ok))

    (OUT / 'run_summary.txt').write_text('\n'.join(summary) + '\n')
    if checker.passed:
        for heavy in HEAVY:
            (OUT / heavy).unlink(missing_ok=True)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
