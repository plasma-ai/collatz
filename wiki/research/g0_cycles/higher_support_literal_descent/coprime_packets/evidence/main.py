"""Exact evidence for compatible coprime packets and their scoped failures.

The full deterministic run checks seven affine interfaces, parameter values
0..40, 1867 primitive mixed packet words, two native and two high rational
witnesses, 19 controls, native-53 failure, clock counterexamples, two
finite binary-chart searches and bounded three-phase local laws.
Arithmetic is rational/integer throughout.
The universal theorems use the separate proofs, not finite extrapolation.
Run from the repository root with uv run --no-sync python -O and this path.
Expected runtime is about fifteen seconds; no external service or scratch input.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from packets import controls, finite_words, identities, witnesses
from scope import clock_example, local_rigidity, native_failure
from binary import binary_graph, other_centre
from local_laws import finite_local_laws


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE / 'assets/fixtures.json').read_text())
    checker = Checker()
    tasks = [
        ('seven interfaces, four actual phases and parameters 0..40', identities),
        ('two native and two exact high rational witnesses', lambda: witnesses(data)),
        ('1867 primitive mixed words, 965 with coprime counts', finite_words),
        ('19 ordinary and native controls, multiplier-five defects', lambda: controls(data)),
        ('native-53 integer seeds without literal completion', native_failure),
        ('paid packet outside the positive smooth clock class', clock_example),
        ('finite check of the local three-value lemma', local_rigidity),
        ('35-state binary bridge graph through source length seven', lambda: binary_graph(data)),
        ('eight smooth charts at centre 23/5, binary bridges through seven', other_centre),
        ('bounded positive and signed three-phase local-law tests', finite_local_laws),
    ]
    for name, task in tasks:
        try:
            task()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
