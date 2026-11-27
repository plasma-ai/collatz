"""Replay exact finite mixed-block multipliers and their controls.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3711_mixed_interface_corrections/evidence/main.py

Uses Python integers, fractions and SymPy rational matrices. The default
checks all retained finite witnesses, including every product endpoint;
--quick selects smaller prefixes and first-level interface witnesses.
There is no quadrature, proof of a uniform bound, or independent review.
Run single-threaded with a 4 GiB ceiling; a full replay takes a few minutes.
All necessary inputs are in assets/finite_cases.json. Nothing is written.
"""

import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from checks import checker, require
from interfaces import boundary, solve
from polynomials import controls, fit, identities, orbit, toll_test
from source_checks import identities as source_identities


def main():
    args = evidence_parser(__doc__).parse_args()
    data = json.loads((HERE / 'assets' / 'finite_cases.json').read_text())
    cases = data['krylov_cases']
    interface_cases = data['interface_cases']
    if args.quick:
        cases = [r for r in cases if r['N'] <= 16 and r['mode'] != 'untwisted']
        interface_cases = [r for r in interface_cases if r['rounds'] == 1 and r['N'] <= 32]
    print('Reduced finite coverage.' if args.quick else 'Full retained finite coverage.')
    print(f'{len(cases)} Krylov cases; {len(interface_cases)} interface cases.')
    require(bool(cases) and bool(interface_cases), 'nonempty declared witness families')
    identities()
    controls()
    source_identities()
    boundary_cases = 0
    for a, c in ((3, 1), (3, -1), (5, 1), (5, -1)):
        for n in range(1, 101):
            xs = orbit(n, 32, a, c)
            if any((a - 2) * x + c <= 0 for x in xs):
                continue
            boundary(xs, a, c)
            boundary_cases += 1
    require(boundary_cases == 362, 'declared nonzero depth-boundary domain')
    for row in cases:
        actual = fit(orbit(row['seed'], row['N'], row['a'], row['c']),
                     row['mode'], row['rounds'], row['a'], row['c'])['fits']
        require([r['energy'] for r in actual] == row['energies'],
                'exact retained Krylov energies')
        require([[r['support_h'], r['support_hF'], r['max_time_hF']] for r in actual]
                == row['supports'], 'full product supports and final degrees')
    for row in interface_cases:
        actual = solve(orbit(row['seed'], row['N'], row['a'], row['c']),
                       row['a'], row['c'], row['rounds'])
        for key in ('separated_energy', 'independent_directions', 'support_h',
                    'support_hF', 'max_time_hF'):
            require(actual[key] == row[key], 'retained interface ' + key)
    xs = orbit(13719698702457, 32)
    depths = [((x + 1) & -(x + 1)).bit_length() - 1 for x in xs]
    require(depths == [d for top in range(1, 9) for d in range(top, -1, -1)][:32],
            'formal-tape witness forces full depths through the cut')
    for n, a, c in ((27, 3, 1), (65535, 3, 1), (23, 3, -1), (7, 5, 1)):
        toll_test(n, a, c, 600)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
