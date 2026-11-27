"""Replay lag interpolation, modular carry lifts, signed descent and controls.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/main.py

Full and --quick have identical coverage. Dependencies: Python standard library,
tools.Checker, and the retained positive_convolution arithmetic and native_traces
source bank. The complete 57-word certificate replay and universal-guard
refutation use exact arithmetic only. Additional finite discovery probes use
floating point to propose rows; every accepted row is checked with integers
and Fractions. These probes prove no unrestricted absence theorem.

Inputs resolve relative to this file, not the current directory. Author-created
word/carry inputs live in assets/. Output is disposable and freshly regenerated.
No proof relies on cached success, bare assert statements, or scratch paths.
This is author evidence, not independent verification or ordinary coverage.
"""
import contextlib
import gc
import io
import json
from pathlib import Path
import runpy
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
sys.path.insert(0, str(HERE / 'util'))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def tables():
    def read(name):
        return json.loads((OUT / (name + '.json')).read_text())
    lag = read('lag_smoothing')
    require(lag['counts'] == dict(words=1536, rows=21590, admitted=18792,
            rejected=2798, period_drops=130, prime_power_moduli=2349,
            rescued_words=41), 'entire declared binary lag domain')
    c = read('certificates')
    require(c['cell']['counts'] == dict(lag=42, carry=14, signed=1),
            'complete 57-necklace replay')
    checks = read('checks')
    require(checks['period_bound'] == dict(first_unexcluded=1636, A=2593,
            all_earlier_excluded=True, floor=330750), 'exact integer slope window')
    follow = read('followups')
    require(follow['floor']['odd_starts'] == 165375, 'finite ordinary minimum input')
    require(follow['native']['full_modulus_checks'] == 656, 'entire native transport bank')
    require([r['words'] for r in follow['primitive']] == [20, 497, 6288]
            and [r['upper_admitted'] for r in follow['primitive']] == [0, 0, 2],
            'complete specified upper-factor cells')
    require([r['nonnegative_unit'] for r in follow['actual_spacing']] == [1204,1128,1016,0],
            'exact accepted spacing counts in the declared proposal lists')
    require(read('structural')['twisted']['rows'] == 8000, 'signed twisted-product domain')


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    for probe in ('checks', 'structural', 'lag_smoothing', 'certificates',
                  'criterion_controls', 'mixtures', 'followups'):
        start = time.monotonic()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(HERE / 'util' / (probe + '.py')), run_name='__main__')
        except Exception as error:
            checker.check(probe, False, str(error))
            return checker.finish()
        checker.check(probe, True)
        print(f'{probe}: {time.monotonic()-start:.1f}s', flush=True)
        gc.collect()
    try:
        tables()
    except Exception as error:
        checker.check('fresh finite coverage', False, str(error))
    else:
        checker.check('fresh finite coverage', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
