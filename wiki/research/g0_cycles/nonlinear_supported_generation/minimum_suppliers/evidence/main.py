"""Exact author checks for free minimum suppliers and selection obstructions.

Run from the repository root with uv run --no-sync python -O <this path>.
Default checks every declared finite panel and all exact examples, including
native minimum certificates with arbitrary possible target period. --quick
omits only finite-state panel enumeration and reports that reduced scope.
All arithmetic is integral or rational. The unbounded supplier and rational
function theorems depend on the written proofs, not finite samples.
Outputs go only to ignored output/. No private paths or cached PASS inputs.
"""

import contextlib
import importlib
import io
import json
from pathlib import Path
import sys
from types import SimpleNamespace

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'util'))
from storage import output_path


def require(test, message):
    if not test:
        raise RuntimeError(message)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    products = {}
    cases = [
        ('suppliers', 'main'),
        ('family_audit', 'main'),
        ('macro_repair', 'main'),
        ('period_tripling', 'run'),
        ('period_family', 'run'),
        ('nonlinear_certificate', 'run'),
    ]
    for name, entry in cases:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                out = getattr(importlib.import_module(name), entry)()
            if name == 'family_audit':
                require(
                    out['distinct_maps'] == 9 and out['nonrotations'] == [],
                    'complete rotation panel',
                )
            if name == 'macro_repair':
                require(
                    all(
                        r['summaries'][0]['accepted'] == 6
                        and all(t['accepted'] == 0 for t in r['summaries'][1:])
                        for r in out
                    ),
                    'short-run macro failures',
                )
            if name == 'period_family':
                require(
                    out['cutoff_below_17'] == 61 and len(out['rows']) == 88,
                    'isolated expanding family domain',
                )
                require(
                    all(
                        r['targets'][0]['status'] == 'no_return_in_bound'
                        for r in out['rows']
                    ),
                    'bounded period-multiplication test',
                )
            products[name] = out
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    if args.quick:
        print(
            'Reduced coverage: finite-state panels omitted; exact suppliers, nonlinear witnesses and native minima checked.'
        )
    else:
        panels = json.loads((ROOT / 'assets/panels.json').read_text())
        for panel in panels:
            name = panel['name']
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    out = importlib.import_module(panel['engine']).run(
                        SimpleNamespace(**panel['parameters'])
                    )
                out = json.loads(json.dumps(out))
                for key, value in panel['expected'].items():
                    require(
                        out[key] == value, 'panel result differs: ' + name + ' / ' + key
                    )
                require(
                    out.get('complete', out.get('box_complete', False)),
                    'incomplete finite box',
                )
                products[name] = {key: out[key] for key in panel['expected']}
            except Exception as error:
                checker.check(name, False, str(error))
            else:
                checker.check(name, True)
            print('checked panel', name, flush=True)
    output_path('checked.json').write_text(json.dumps(products, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
