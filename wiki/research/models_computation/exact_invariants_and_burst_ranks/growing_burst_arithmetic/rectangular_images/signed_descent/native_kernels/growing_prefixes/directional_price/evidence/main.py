"""Exact source-price certificates, finite binary identities and controls.

The full deterministic replay is the default. It certifies finite witnesses
and rational LP optima, not an unbounded source estimate or a proof of L529.
"""
import json
import sys
from pathlib import Path

from flint import ctx
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
# Reuse the canonical native chart and its always-active Checker. New replay
# modules have distinct names and live under this owner's evidence/util/.
sys.path.insert(0, str(HERE/'util'))
sys.path.insert(0, str(HERE.parents[1]/'evidence'))
from util.checks import checker
import ge_checks
import lp_certificates
import pade_checks

ctx.threads = 1


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = {}
    try:
        results['primal_dual'] = lp_certificates.main()
        print('Exact primal/dual optima and complete original lifts passed.', flush=True)
        results['native_and_binary'] = ge_checks.main()
        print('Native first tests, CRT, finite words and actual affine controls passed.', flush=True)
        results['pade_and_point'] = pade_checks.main()
        print('Padé, point ideal, quotient, signs and congruence arcs passed.', flush=True)
    except Exception as exc:
        checker.check('complete declared source-price replay', False,
                      f'{type(exc).__name__}: {exc}')
        print(f'{type(exc).__name__}: {exc}', flush=True)
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'records.json').write_text(json.dumps(results, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
