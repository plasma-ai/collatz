"""Check diagonal-source identities, exact obstructions and finite diagnostics.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py

Default coverage: 1016 finite progression parity checks; 1827 exact endpoint
inventories; moving all-odd sources through K=128; the literal original
controls 13,20,27,31,2047,63728127; complete diagonal bands K=8,12,16;
64 jointly spiked sources; complete block-drift bands K=2,...,18; fresh-band
envelopes K=8,10,12,16 and moving atoms through K=96; rational twentieth-root
certificates for B_7 expansion, the 2047 envelope obstruction and native-five
expansion; exact paid-cycle entry for all sources 1,...,4095.

Integer paths, rational certificates and endpoint inventories are exact.
Other real weights are floating diagnostics with analytic complete {1,2}
tails, not asymptotic estimates. Every exhausted orbit guard fails. Required
checks remain active under python -O. Dependencies: standard library and tools.
Typical runtime is under a minute, single threaded with a memory ceiling.
Output is disposable; every invocation recomputes the block data before
reading it for the defect telescope. No cache supplies a verification tier.
"""

from contextlib import redirect_stdout
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'
PROBES = (
    'progression', 'boundaries', 'diagonal_green', 'structured',
    'block_drift', 'defect_budget', 'band_envelope', 'certificates',
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    sys.path.insert(0, str(UTIL))
    try:
        for name in PROBES:
            try:
                with (output / (name + '.jsonl')).open('w') as stream:
                    with redirect_stdout(stream):
                        runpy.run_path(str(UTIL / (name + '.py')), run_name='__main__')
            except Exception as exc:
                checker.check(name, False, f'{type(exc).__name__}: {exc}')
                break
            else:
                checker.check(name, True)
    finally:
        sys.path.pop(0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
