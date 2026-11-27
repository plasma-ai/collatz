"""Exact finite checks for the signed terminal bank and its countermodels.

Run from the repository root with ``uv run --no-sync python <this file>``.
The default checks every retained fixture and all 8190 formal prefixes of
one through twelve blocks. Only Python integers and fractions decide checks.
The rational certificate is proved on the L4051 proof page. Finite checks
do not prove the all-parameter boundary inequality or the asymptotic count.
"""

from pathlib import Path

from tools import Checker, evidence_parser
from util import bank


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    assets = Path(__file__).resolve().parent / 'assets'
    tasks = [
        ('8190 formal switch prefixes', bank.denominator_checks),
        ('fixed parameter a=40806', lambda: bank.actual(40806)),
        ('fixed parameter a=1778076', lambda: bank.actual(1778076)),
        ('two periodic-past boundary fixtures', bank.periodic),
        ('3x-1, 5x+1, and approximation rejection controls', bank.controls),
        ('true power has rational bound B=12', lambda: bank.rational_bound(3**122420)),
        (
            'stronger-bound countermodel',
            lambda: bank.replay(assets / 'strong_fake.json'),
        ),
        (
            'displayed-bound countermodel',
            lambda: bank.replay(assets / 'weak_fake.json'),
        ),
    ]
    for name, run in tasks:
        try:
            run()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
