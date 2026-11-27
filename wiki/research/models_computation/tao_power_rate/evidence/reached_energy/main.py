#!/usr/bin/env python3
"""Replay actual reached-energy diagnostics and exact phase witnesses.

Run from the repository root with:
uv run --no-sync python wiki/research/models_computation/tao_power_rate/evidence/reached_energy/main.py

The full run checks integer witnesses, 8,526 rational hypergeometric cells,
independent finite-word versus transfer computations, filter loss identities,
all primitive frequencies at n=6,8,10,12 at the declared late splits, dyadic
families through n=200, an actual-frequency lift beam through n=100, and
100-digit late-trap samples through n=160 with a 70-digit repeat.
It also checks the dyadic-line recursion independently at n=10.
Dependencies: the repository environment, NumPy, SciPy, SymPy and mpmath.
Expected full runtime is several minutes on one thread, memory below 1 GiB.
--quick keeps the integer checks, n=6,8 census, n=40 dyadic families, and
the independent recurrence checks; it omits the beam and precision scans.

All witness congruences and rational inequalities are exact. Complex and
high-precision computations are floating diagnostics, not interval certificates.
There is no certified asymptotic rate or positive lower phase observation.
Every failed obligation remains a failure under python -O. Generated products
go only to this evidence directory's ignored output/ folder.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
import sys
from pathlib import Path

import numpy as np
from tools import Checker, evidence_parser

from util import beam, census, energy, precision, window, words

HERE = Path(__file__).resolve().parent


def exact_staircases(checker: Checker) -> None:
    witnesses = json.loads((HERE / 'assets' / 'staircase_witnesses.json').read_text())
    domains = set()
    for witness in witnesses:
        n, xi = witness['n'], int(witness['xi'])
        domains.add((n, len(witness['geometry'])))
        found = []
        height, top = 0, -1
        valid = 0 < xi < 3**n and xi % 3 != 0
        for column, b in enumerate(witness['word'], 1):
            valid = valid and b >= 2
            height += b
            if b != 3 or height <= top:
                continue
            q = 3 ** (n - 2 * column + 2)
            numerator = (xi * pow(2, 1 - height, q) + q // 2) % q - q // 2
            if 128 * abs(numerator) > q:
                continue
            depth = (abs(numerator) & -abs(numerator)).bit_length() - 1
            top = height + depth
            found.append(dict(column=column, entry=height, depth=depth, top=top,
                              numerator=str(numerator)))
        expected = [(r['column'], r['entry'], r['depth']) for r in witness['geometry']]
        actual = [(r['column'], r['entry'], r['depth']) for r in found]
        checker.check(f'actual stopped staircase n={n}, entries={len(expected)}',
                      valid and actual == expected and found == witness['checked_entries']
                      and sum(r['depth'] for r in found) == witness['total_depth'])
    checker.check('retained two- and three-entry witness domains',
                  domains == {(n, k) for n in (30, 40, 60, 80, 120, 200) for k in (2, 3)}
                  and len(witnesses) == 12)


def line_check(checker: Checker) -> None:
    n, cutoff, radius = 10, 114, 20
    twists = (0.0, 0.7, math.pi / 2, math.pi)
    values = window.family(n, 1, radius, twists)
    error = 0.0
    for r in (5, 12, 20):
        head = words.head(n, 2**r, n, cutoff)
        for tau in twists:
            direct = np.dot(head, np.exp(1j * tau * np.arange(cutoff + 1)))
            error = max(error, float(abs(direct - values[tau][r])))
    checker.check('independent dyadic-line and height-coefficient recursions', error < 2e-13,
                  f'maximum absolute discrepancy {error}')


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    print('Checking exact witnesses and independent word recursions.', flush=True)
    geometry = words.geometry()
    checker.check('exact sloping exit and core-one reentry witnesses',
                  geometry == json.loads((HERE / 'assets' / 'phase_witnesses.json').read_text()))
    exact_staircases(checker)
    checker.check('rational symmetric-mean finite domain', words.hypergeometric_check() == 8526)
    reached = words.reachable()
    checker.check('finite-word versus actual head recursion', reached['independent_word_error'] < 2e-15)
    conditioned = words.conditioned_ceiling()
    (output / 'word_diagnostics.json').write_text(json.dumps(dict(
        geometry=geometry, reachable=reached, conditioned=conditioned), indent=2) + '\n')
    line_check(checker)

    print('Checking dyadic reached energies and the two-step inequality.', flush=True)
    with contextlib.redirect_stdout(io.StringIO()):
        rows = []
        for n in ((40,) if args.quick else (40, 80, 120, 160, 200)):
            steps = sorted({int(alpha * n) for alpha in (.8, .85, .9, .95)})
            for u in (1, 5, 13):
                rows += energy.dyadic(n, u, 3 * n, steps)
    checker.check('complete dyadic diagnostic domain', len(rows) == (24 if args.quick else 120))
    (output / 'energy.json').write_text(json.dumps(dict(energy_floor=1e-24, rows=rows), indent=2) + '\n')

    print('Checking the full primitive-frequency domains.', flush=True)
    rows = [row for n in ((6, 8) if args.quick else (6, 8, 10, 12)) for row in census.scan(n)]
    checker.check('primitive-frequency coverage',
                  sum(row['frequencies'] for row in rows) == (9720 if args.quick else 797040))
    checker.check('terminal phase ratio is three',
                  all(abs(row['min_ratio'] - 3) < 2e-13 for row in rows if row['k'] == row['n']))
    (output / 'census.json').write_text(json.dumps(rows, indent=2) + '\n')

    if not args.quick:
        print('Running the actual-frequency lift search.', flush=True)
        with contextlib.redirect_stdout(io.StringIO()):
            beam.main()
        rows = json.loads(beam.OUT.read_text())['rows']
        checker.check('beam conductor range', [row['n'] for row in rows] == list(range(8, 101, 2)))
        print('Checking 100-digit late traps and the 70-digit repeat.', flush=True)
        with contextlib.redirect_stdout(io.StringIO()):
            precision.main()
        repeat = json.loads((output / 'press_energy_mp_recheck.json').read_text())
        checker.check('independent working precisions agree in the printed quantities',
                      all(repeat['same_30_printed_digits_as_100_dps'].values()))
    print('Finite diagnostics only; no uniform observation or asymptotic rate certified.')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
