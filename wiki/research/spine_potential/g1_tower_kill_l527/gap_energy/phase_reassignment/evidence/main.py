"""Full exact finite evidence for paid phase reassignment and L3830--L3832.

See the adjacent evidence page for domains, commands and limitations.
No private paths, cached success reports, or external arithmetic solver
are needed. Floating logarithms are presentation only. All mathematical
obligations raise on failure, including under python -O.
"""

import contextlib
import json
import traceback

from tools import Checker, evidence_parser

from arithmetic import HERE
import finite_repairs
import operations
import phase_family
import one_residual
import source_cutoff


def families():
    records = [phase_family.instance(D, s) for D, s in [(6, 0), (6, 1), (6, 2), (9, 0)]]
    (HERE / 'phase_family.json').write_text(json.dumps(records, indent=2) + '\n')


def all_shifts():
    records = dict(fixtures=one_residual.ordinary(), controls=one_residual.controls())
    (HERE / 'one_residual.json').write_text(json.dumps(records, indent=2) + '\n')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    HERE.mkdir(exist_ok=True)
    checker = Checker()
    checks = [
        ('four globally pd integral reversal fixtures', families),
        ('exact signed splits on every retained lower phase', finite_repairs.transport),
        ('one residual, every lower phase and every nonnegative shift', all_shifts),
        (
            'cumulative normalization including 68921 free triples',
            operations.global_normalizations,
        ),
        (
            'local paid overlap, actual rows and deep reversal family',
            operations.overlaps,
        ),
        (
            'sparse copies, complete outside price and residual valuation',
            operations.source_expansions,
        ),
        (
            'fixed-bank grouping, cofinal-selection interface and controls',
            operations.shared_interface,
        ),
        ('bounded original-source absorption and full phase order', source_cutoff.run),
        ('concentrated finite restart fixtures', finite_repairs.restart),
        ('full prefix peeling costs', finite_repairs.peel),
        ('retained exact relation witnesses', finite_repairs.relation_certificates),
    ]
    for name, run in checks:
        try:
            with (HERE / (run.__name__ + '.txt')).open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    run()
        except Exception:
            checker.check(name, False, traceback.format_exc())
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
