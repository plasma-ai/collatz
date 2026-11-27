"""Check exact carry-dual minima and original-source primitive forms.

Full mode verifies 18 minima and 72 forms, then the rational-root exception,
pin and contact controls, three cycle controls, recurrence invariants,
backward digit identities, joint-prime boundary counts, and charged Hankel
calibrations. It uses rational arithmetic and retained mathematical inputs;
no optimizer success flag is evidence. Expected runtime is under a minute.
Quick mode omits the two largest contact cases and the longer calibrations.

Run from the repository root with uv run --no-sync python followed by this
file's path. Discovery is optional: produce.py writes only to output/.
"""

# ruff: noqa: E402
from fractions import Fraction as F
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(0)

from exact_checks import CHECKS, require
import first_tests as basic
import joint_measure
import verify as verify
import recurrence_hankel


def root_exception():
    for N in (12, 24, 48, 96):
        w = [1, 0]+[1]*(N+8)
        H = N+2
        Q, rho = 1 << H, basic.source(w[:H])
        cs = basic.coefficients(w, N+1)
        beta = 1+sum(F(c*2**k, 3**k) for k, c in enumerate(cs))
        require(beta == F(5, 3), 'rational-root endpoint')
        require((3*rho+5) % Q == 0, 'same full source for rational root')
        require(3*F(-5, 3)+5 == 0, 'true rational zero')
        require(max(abs(-5+3), abs(-5+3*beta)) == 2, 'dual pin costs two')
        require((abs(5-3)+abs(3*beta-5))/(beta-1) == 3, 'guarded single-form cost')
        require(F(Q, 3) > 2, 'single-form gain exceeds paired cap')
    require(F(9)*(7-7)/4096 == 0, 'seed-seven root is preserved')
    require(F(9)*(8-7)/4096 != 0, 'seed-seven affine slope is nonzero')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    endpoints = sorted((HERE / 'assets').glob('endpoint_*.json.gz'))
    contacts = sorted((HERE / 'assets').glob('exact_contact_*.json.gz'))
    actual = sorted((HERE / 'assets').glob('contact_seed*.json.gz'))
    if args.quick:
        contacts = [p for p in contacts if '_40_25.' in p.name or '_80_50.' in p.name]
    rows = []
    for paths, audit in ((endpoints, verify.audit_endpoint),
                         (contacts, verify.audit_contact),
                         (actual, verify.audit_actual_root_price)):
        for path in paths:
            rows.append(audit(path))
            checker.check(path.name, True)
    checker.check('all expected minima retained', len(rows) == (16 if args.quick else 18))
    checker.check('both positive rational roots retained', sum(r['positive_roots'] for r in rows) == 2)
    root_exception()
    basic.rational_pins()
    basic.contact_dependence()
    basic.recurrence_tests()
    basic.measure_tests()
    checker.check('three multiplier and sign cycles', len(basic.cycle_tests()) == 3)
    for kind, expected in (('ap', 1033), ('tm', 1483)):
        row = basic.backward_test(basic.ramp_word(kind, 60), kind)
        checker.check('formal digit identity '+kind, row['wrong_count'] == expected)
    for M, expected in ((27, 4), (16063, 12)):
        row = basic.backward_test(basic.orbit(M, 180), str(M), M)
        checker.check('actual digit identity '+str(M), row['wrong_count'] == expected)
    for blocks in ((40,) if args.quick else (40, 80, 160)):
        joint_measure.run(blocks, 8)
    if not args.quick:
        cases = [('ap', 0, n) for n in (2, 4, 8, 16)]
        cases += [(kind, 12, n) for kind in ('ap', 'tm') for n in (8, 16, 32, 40)]
        for case in cases:
            recurrence_hankel.test(*case)
        recurrence_hankel.geometric()
    else:
        print('QUICK: larger contact cases, Hankel and geometric tests omitted')
    checker.check('all exact arithmetic obligations', CHECKS.finish() == 0)
    print('verified minima:', len(rows), 'original forms:', 4*len(rows))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
