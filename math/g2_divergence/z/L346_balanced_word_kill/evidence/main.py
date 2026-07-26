#!/usr/bin/env python3
"""Evidence for L346 (balanced-word kill package).

What this checks
----------------
Runs the eight frozen machine legs under `util/` (filenames
preserved) that back the two proof pages, and gates on their exit
codes plus their assertion banners:

Assertion-gated legs (internal asserts abort on any failed check):
  1. checks_core.py   -- Lemma P / SER-P core algebra, all-ones
                         case ("ALL CORE CHECKS PASS").
  2. checks_jaws.py   -- jaw theorems J1-J3 constants and kills
                         ("JAWS CHECKS DONE").
  3. checks_defect.py -- one-defect extension floors
                         ("DEFECT CHECKS DONE").
  4. checks_chain.py  -- the two-step squeeze: CH0 threshold
                         algebra, CH1 certified floors (5 angles x
                         5 phases x 8-13 scales), CH2 exact-integer
                         end-to-end verification on true minimal
                         realizers (no floats), CH3 adversarial
                         boundary phases ("OVERALL: CH1 PASS | CH2
                         PASS | CH3 PASS").
Banner/structure-gated leg:
  5. checks_j7.py     -- J7 threshold algebra (root match, regime
                         bound) and per-stream two-value gap
                         structure ("PASS" lines demanded; the J7C
                         floors are transparency data, non-monotone
                         by design and not gated).
Transparency probes (exit-0 gated only; they print the empirical
tables quoted in the lemma package's sections and make no
assertions):
  6. checks_gaps.py, 7. checks_edge_pm.py, 8. checks_residue_edge.py.

Each leg's stdout is captured to `output/<leg>.log`.

Runtime: ~30 s full; --quick runs the assertion-gated legs and
checks_j7.py only (~13 s).
"""

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'

# (script, required stdout fragments, quick-mode member)
LEGS = [
    ('checks_core.py', ['ALL CORE CHECKS PASS'], True),
    ('checks_jaws.py', ['JAWS CHECKS DONE'], True),
    ('checks_defect.py', ['DEFECT CHECKS DONE'], True),
    ('checks_chain.py', ['OVERALL: CH1 PASS | CH2 PASS | CH3 PASS'], True),
    (
        'checks_j7.py',
        [
            'J7B structure (per-stream two-value gaps): PASS',
            'match: True',
            '> s_3*: True',
        ],
        True,
    ),
    ('checks_gaps.py', [], False),
    ('checks_edge_pm.py', [], False),
    ('checks_residue_edge.py', [], False),
]


def main():
    parser = evidence_parser('Evidence for L346 (balanced-word kill).')
    args = parser.parse_args()

    checker = Checker()
    OUT.mkdir(exist_ok=True)

    for script, fragments, in_quick in LEGS:
        if args.quick and not in_quick:
            continue
        proc = subprocess.run(
            [sys.executable, str(HERE / 'util' / script)],
            cwd=OUT,
            capture_output=True,
            text=True,
        )
        (OUT / f'{script[:-3]}.log').write_text(proc.stdout or '')
        missing = [f for f in fragments if f not in (proc.stdout or '')]
        checker.check(
            f'{script}: exit 0'
            + (f' + {len(fragments)} banner(s)' if fragments else ''),
            proc.returncode == 0 and not missing,
            f'rc={proc.returncode}; missing={missing};'
            f' err={proc.stderr[-200:]}',
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
