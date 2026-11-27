"""Exact evidence for ordered harmonic transport.

Run from the repository root with uv run --no-sync python -O and this path.
Full default coverage includes all words through depth 16, marked coefficient
and measure recurrences, fixed sources 27/31 through 2000 steps, and explicit
atomic obstruction families. Expected runtime is a few minutes. Arithmetic is
integer/Fraction with rational root and kernel enclosures. Dependencies are
the standard library, repository harness, and harmonic_variation interval
helper. No external inputs, floating certificates or cached successes are used.
Finite tests do not prove the all-depth forcing estimate or L529.
"""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser
from util import coalesced, controls, marked, ordered


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    rows = [ordered.run(n) for n in range(1, 17)]
    checker.check('common primitive budgets through depth sixteen',
                  len(rows) == 16 and all(x['exact_common_abel_upper'] == '0' for x in rows))
    checker.check('complete depth sixteen multiplicity',
                  rows[-1]['words'] == 65536 and rows[-1]['distinct_endpoints'] == 36397)
    (output / 'ordered.json').write_text(json.dumps(rows, indent=2))
    report = controls.main()
    checker.check('original-source phase, loss and transport domain',
                  report['root_phase_tests'] == 511 and report['finite_loss_fibers'] == 127
                  and report['fair_transport_cumulative_checks'] == 9611)
    (output / 'controls.json').write_text(json.dumps(report, indent=2))
    for name, module in (('marked', marked), ('coalesced', coalesced)):
        capture = StringIO()
        with redirect_stdout(capture):
            module.main()
        text = capture.getvalue()
        (output / (name + '.jsonl')).write_text(text)
        report = json.loads(text.splitlines()[-1])
        if name == 'marked':
            checker.check('original coefficient and complete measure checks',
                          report['original_coefficient_checks'] == 152
                          and report['tail_checks'] == 408 and report['recurrence_checks'] == 45)
        else:
            checker.check('block and atomic witness coverage',
                          report['cycle_block_repairs'] == 14
                          and len(report['local_charge_witnesses']) == 6
                          and len(report['block_atomic_witnesses']) == 5
                          and report['endpoint_depth_max'] == 16)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
