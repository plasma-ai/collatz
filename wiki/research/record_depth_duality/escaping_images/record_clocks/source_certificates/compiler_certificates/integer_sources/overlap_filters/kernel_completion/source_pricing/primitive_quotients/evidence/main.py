"""Verify primitive quotient, source-charge, and Newton transport certificates.

From the repository root: uv run --no-sync python <this-file>.
Exact integer/rational arithmetic uses python-flint and the shared Checker.
Full mode checks all retained periods, 870 pulse identities, 40 paired
families, 18 ordinary controls, 27369 negative sources and 128 signatures.
Expect under two minutes on a workstation, one thread, within 4 GiB.
--quick omits the negative-source census and the largest period fixtures.
Finite checks do not prove the asymptotic or universal suppliers; read the
claim proofs. No scratch path, external service, or cached PASS is needed.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from flint import ctx, fmpz_mat
from util.clocks import check_clock
from util.cyclic import (
    check_complementary,
    check_cyclic,
    check_paired,
    ordinary_controls,
    paired_identities,
)
from util.native import need
from util.newton import check_newton

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def asset(name):
    return json.loads((ASSETS / name).read_text())


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(100000)
    ctx.threads = 1
    checker = Checker()

    def run(label, operation):
        try:
            operation()
        except Exception as exc:
            checker.check(label, False, str(exc))
        else:
            checker.check(label, True)

    run(
        'Newton transport and complete dyadic register',
        lambda: check_newton(args.quick),
    )
    cyclic = asset('cyclic_periods.json')
    need(len(cyclic) == 15, 'declared cyclic fixtures')
    for row in cyclic:
        if not args.quick or row['m'] <= 64:
            run(
                f'cyclic primitive coordinate m={row["m"]} {row["label"]}',
                lambda r=row: check_cyclic(r),
            )
    complementary = asset('complementary_periods.json')
    need(len(complementary) == 6, 'declared complementary fixtures')
    for row in complementary:
        if not args.quick or row['m'] <= 32:
            run(
                f'complementary primitive basis m={row["m"]}',
                lambda r=row: check_complementary(r),
            )
    run('ordinary source controls', ordinary_controls)
    run('paired pulse inverse grid', lambda: paired_identities(args.quick))
    paired = asset('paired_periods.json')
    need(len(paired) == 40, 'declared paired fixtures')
    for i, row in enumerate(paired):
        if not args.quick or row['m'] <= 32:
            run(f'paired complete family {i}', lambda r=row: check_paired(r))
    clocks = asset('clock_periods.json')
    need(len(clocks) == 29, 'declared clock fixtures')
    for i, row in enumerate(clocks):
        if args.quick and row['ell'] > 64:
            continue
        dense = (
            (row['kind'] == 'sparse' and row['ell'] <= 32)
            or (row['kind'] == 'linear' and row['ell'] == 53)
            or (row['kind'] == 'quadratic' and row['ell'] == 251)
        )
        run(
            f'clock quotient and source charge {i}',
            lambda r=row, d=dense: check_clock(r, d),
        )

    def ternary():
        row = asset('ternary_family.json')
        e = [int(x) for x in row['word']]
        m = row['m']
        delta = [v - u for u, v in zip(e, e[1:])]
        q = fmpz_mat([[delta[i + j] for j in range(2 * m)] for i in range(m)])
        z = fmpz_mat(row['certificate'])
        need(
            q * z.transpose() == fmpz_mat(m, m) and z.rank() == m and q.rank() == m,
            'full height-one ternary family',
        )
        need(max(abs(int(t)) for t in z.entries()) == 1, 'ternary height')
        y = row['potential']
        need(
            all(sum(y[i] * int(q[i, j]) for i in range(m)) > 0 for j in range(2 * m)),
            'strict dual',
        )
        minor = fmpz_mat([[q[i, j] for j in (1, 10)] for i in (0, 2)])
        need(minor.det() == 2, 'not totally unimodular')

    run('ternary certificate and non-TU counterexample', ternary)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
