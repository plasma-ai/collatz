"""Replay the 19-edge, 297-edge and 519-edge exact feature balances.

Run: uv run --no-sync python wiki/theory/models_computation/L7711_run_and_budget_feature_balances/evidence/main.py
Python integers and fractions only, usually a few seconds. Full and --quick
check all three complete witnesses, feature definitions, literal unit edges,
and a damaged-witness rejection. No optimizer, cached verdict or search log
is used. These certificates exclude only the three stated feature maps.
"""
from copy import deepcopy
from pathlib import Path

from tools import Checker, evidence_parser
from util.balances import check, load

ASSETS = Path(__file__).resolve().parent / 'assets'


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, kind, count in [('run_balance.json', 'run', 19),
                              ('coupled_run_balance.json', 'coupled', 297),
                              ('budget_balance.json', 'budget', 519)]:
        try:
            data = load(ASSETS / name)
            width = check(data, kind, count)
            damaged = deepcopy(data)
            damaged['witness'][0][2] = '0'
            try:
                check(damaged, kind, count)
            except ValueError:
                pass
            else:
                raise ValueError('Zero coefficient was accepted')
        except (ValueError, TypeError, KeyError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(f'{count} literal edges balance all {width} features', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
