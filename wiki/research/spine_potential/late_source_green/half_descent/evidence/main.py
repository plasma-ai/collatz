"""Check finite half-descent identities and exact counterexample witnesses.

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/late_source_green/half_descent/evidence/main.py

Checks: actual finite orbits and carries; every finite-horizon reset and paid
window boundary on the declared grid; native minus and five controls; complete
even-resolvent inequality constants; actual integer coasting rows. Integer and
Fraction comparisons carry every obligation. A finite-source occupation sum is
floating point diagnostic output only. Dependencies: standard library and tools.
Expected runtime: under a minute, single-threaded, under 1 GiB. All outputs are
disposable. Universal claims use the analytic proofs; no finite panel proves
the open labelled late-head norm. Required parameters resolve beside this file.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import closures  # noqa: E402
import heads  # noqa: E402
import windows  # noqa: E402


def coast(parameters):
    for a, b, j in parameters['coasting_parameters']:
        closures.coasting_row(a, b, j)
    # Pin the displayed witness by replaying it directly, independently of
    # the residue constructor's chosen positive representative.
    x = parameters['small_coasting_source']
    a, b, j = parameters['coasting_parameters'][0]
    for bit in ([1] * a + [0] * (b - a)) * j + [0]:
        heads.need(x % 2 == bit, 'displayed coasting source parity')
        x = heads.step(x)
    heads.need(x == parameters['small_coasting_endpoint'], 'displayed coasting endpoint')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    parameters = json.loads((HERE / 'assets/parameters.json').read_text())
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    checks = [
        ('distinct carries, half descents, native controls and finite diagnostics', heads.main),
        ('finite horizons with paid, late and full core terms', lambda: windows.run(parameters)),
        ('complete even-resolvent family constants and finite witnesses', closures.even_resolvent_family),
        ('actual integer coasting rows and displayed witness', lambda: coast(parameters)),
        ('source moments, paid windows and tail extremizers on controls', closures.head_windows),
        ('complete-band unfinished-head contraction refutation', closures.survivor_counterexample),
    ]
    for i, (name, fn) in enumerate(checks):
        try:
            with (output / f'check_{i}.txt').open('w') as stream, redirect_stdout(stream):
                fn()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
            break
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
