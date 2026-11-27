"""Exact evidence for mixed returns, compatible exits and sparse boundaries.

Checks all odd joint-word residues modulo 2^15, 65536 exit classifications,
90 compatible exit constructions, corrected even merger clocks, the rational
profiles proving finite-code no-descent families, 35 whole-progression payment
certificates, three same-companion merger progressions, real-tail identities,
12 complete native-cycle head families, six bounded-rank incoming enumerations,
six shadow windows, 18 reconstructed boundary cases and six nested-climb
progressions. Native cycle and ray controls are included.

All decisions use integers and Fraction; only Python and the repository Checker
are needed. No cached success or scratch file is read. Full and --quick use the
same domain, normally under ten seconds. Finite checks support the written
identities and witnesses, not coverage or global positive-tail estimates.
Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
"""

from __future__ import annotations
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from tools import Checker, evidence_parser
from util import algebra, boundaries, profiles, recoveries, terminal_suffix
from util.common import bind, require
from util.core import N0, PERIOD, actual_path, qclock, rank
from util.certificates import constructor_target, first_descent, descent_certificate


def payments():
    assets = Path(__file__).resolve().parent / 'assets'
    sources = json.loads((assets / 'exit_seeds.json').read_text())
    require(len(sources) == 11, 'eleven earliest-code source witnesses')
    rows = []
    for row in sources:
        n = int(row['n'])
        require(n >= N0 and (n - N0) % PERIOD == 0, 'original family source')
        code, z, clock, name = actual_path(n)
        require(
            code == row['code'] and name is None, 'witness is the first grammar exit'
        )
        rows.append(n)
    count = 0
    for code in ('DP', 'DPD'):
        for target in (-1, -7, -5, -61, -17):
            for K in (40, 80, 160):
                ell, mod = constructor_target(code, target, K)
                for lift in range(64):
                    n = N0 + PERIOD * (ell + mod * lift)
                    path, z, clock, name = actual_path(n)
                    if path == code and name is None:
                        rows.append(n)
                        count += 1
                        break
    require(count == 24, 'twenty-four specified extreme exit witnesses')
    certs = []
    for n in rows:
        result = []
        for factor in (F(1), F(8, 9)):
            t, y = first_descent(n, factor)
            cert = descent_certificate(n, t, factor)
            require(cert['certified'], 'whole-progression target rank inequality')
            result.append(dict(cert, quotient_clock=qclock(n, y)))
        certs.append(dict(n=str(n), certificates=result))
    seeds = json.loads((assets / 'companion_seeds.json').read_text())
    require(len(seeds) == 3, 'three same-companion certificates')
    merger = [recoveries.certificate(row) for row in seeds]
    require(
        [r['E'] for r in merger] == [119, 94, 92], 'fixed progression binary precisions'
    )
    require(
        [r['Q_clocks'] for r in merger] == [[27, 20], [23, 17], [25, 15]],
        'fixed actual merger clocks',
    )
    return dict(exits=certs, companion_mergers=merger)


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    bind(checker)
    report = {}
    for name, run in (
        ('algebra', algebra.run_suite),
        ('profiles', profiles.run_suite),
        ('payments', payments),
        ('boundaries', boundaries.run_suite),
        ('terminal_suffix', terminal_suffix.run_suite),
        ('ancillary', recoveries.ancillary),
    ):
        report[name] = run()
        print(name + ': exact checks completed', flush=True)
    out = Path(__file__).resolve().parent / 'output'
    out.mkdir(exist_ok=True)
    (out / 'witnesses.json').write_text(
        json.dumps(report, indent=2, default=str) + '\n'
    )
    print(
        'Scope: positive boundary transport; the full residual occupation remains open.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
