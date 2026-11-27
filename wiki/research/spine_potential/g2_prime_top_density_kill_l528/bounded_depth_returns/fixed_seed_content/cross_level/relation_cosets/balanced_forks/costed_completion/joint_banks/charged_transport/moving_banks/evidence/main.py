"""Exact evidence for L4330--L4333 and moving-bank scope controls."""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import kernels  # noqa: E402
import patterns  # noqa: E402
import pd_residuals  # noqa: E402
import power_classes  # noqa: E402
import replay  # noqa: E402


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    report = {}
    tasks = [
        ('power_classes', power_classes.run),
        ('pd_residuals', pd_residuals.run),
        ('pd_repeated', patterns.positive_completions),
        ('formal_pattern', patterns.formal_double),
        ('double_roots', replay.double_banks),
        ('map_controls', replay.map_controls),
        ('neighbouring_prices', replay.neighbouring_prices),
    ]
    for name, task in tasks:
        try:
            report[name] = task()
        except Exception as exc:
            check.check(name, False, repr(exc))
            return check.finish()
        check.check(name, True)
    try:
        cache, report['lattices'] = replay.lattice_banks()
        report['prices'] = replay.price_frontiers(cache)
        report['exhaustive'] = replay.exhaustive_prices(cache)
        kernels.check(
            report['formal_pattern']['resultant']
            == 14936521830174515788142593534672681883330337045306623617701359532166348800000,
            'exact displayed nonzero resultant',
        )
        kernels.check(
            [x['residual_content'] for x in report['formal_pattern']['checks']]
            == [2**33] * 3,
            'full content after formal gcd removal',
        )
    except Exception as exc:
        check.check('saturation_content_price', False, repr(exc))
        return check.finish()
    check.check('saturation_content_price', True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'replay.json').write_text(json.dumps(report, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
