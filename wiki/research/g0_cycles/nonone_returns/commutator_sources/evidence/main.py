"""Exact evidence for paired commutator accounting and source obstructions.

Run from the repository root with uv run --no-sync python -O and this path.
Default coverage: all retained witnesses, 134 unequal-tail sources, 140
all-phase conductor checks, six complete shift censuses, six tall sources,
the exact high-source height/guard certificate and all transport controls.
--full-phases additionally streams both 381074-phase high-source inputs.
Only Python integers/Fractions enter accepting conditions; no cached PASS
or discovery decimal is used. Outputs are disposable and ignored.
"""

from pathlib import Path
import json

from tools import Checker, evidence_parser
from util import high_certificate, high_source, interpolation, relaxation
from util import shifts, sources, tall, transport, unequal_tails


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--full-phases', action='store_true')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    (here / 'output').mkdir(exist_ok=True)
    check = Checker()
    for label, action in (
        ('positive transport and changing contexts', transport.main),
        ('all native interpolation paths', interpolation.main),
        ('two-conductor relaxation and map controls', relaxation.main),
        ('tall primitive guarded source family', tall.main),
        ('complete high-source certificate', high_certificate.main),
        ('unequal tails including 57 failures', unequal_tails.main),
        ('same-source conductor chains and thin families', sources.main),
        ('all proper shifts of six complete sources', shifts.main),
    ):
        try:
            action()
        except Exception as exc:
            check.check(label, False, str(exc))
        else:
            check.check(label, True)
    actual = json.loads((here / 'output' / 'interpolation.json').read_text())
    expected = json.loads((here / 'assets' / 'interpolation.json').read_text())
    check.check('retained entire interpolation potential', actual == expected)
    if args.full_phases:
        for name in ('high_source', 'failed_guard_source'):
            record = json.loads((here / 'assets' / f'{name}.json').read_text())
            try:
                high_source.full_replay(record, name)
            except Exception as exc:
                check.check(f'all phases: {name}', False, str(exc))
            else:
                check.check(f'all phases: {name}', True)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
