"""Reconstruct and check exact rational Farkas certificates from LP supports."""

import json
import argparse
from pathlib import Path
import sympy as sp

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('input')
parser.add_argument('output')
args = parser.parse_args()
path = Path(args.input)
destination = Path(args.output)
if path.resolve() == destination.resolve():
    raise ValueError('Reconstruction must write a separate output file')
destination.parent.mkdir(parents=True, exist_ok=True)
data = json.loads(path.read_text())
for record in data['dual_tests']:
    if 'inequalities' not in record:
        continue
    rows = record['inequalities']
    higher = sorted(record['higher_zero_multipliers'])
    target = 't' * record['leading_t_degree']
    patterns = sorted({target, *higher}.union(*(x['delta'].keys() for x in rows)))
    matrix = sp.Matrix(
        [
            [x['delta'].get(p, 0) for x in rows] + [int(p == h) for h in higher]
            for p in patterns
        ]
    )
    rhs = sp.Matrix([-int(p == target) for p in patterns])
    solution, parameters = matrix.gauss_jordan_solve(rhs)
    if parameters:
        solution = solution.subs({p: 0 for p in parameters})
    if not matrix * solution == rhs:
        raise ValueError('Exact obligation failed: matrix * solution == rhs')
    if not all((x >= 0 for x in solution[: len(rows)])):
        raise ValueError(
            'Exact obligation failed: all((x >= 0 for x in solution[:len(rows)]))'
        )
    for item, weight in zip(rows, solution[: len(rows)]):
        item['weight'] = str(weight)
    record['inequalities'] = [item for item in rows if item['weight'] != '0']
    record['higher_zero_multipliers'] = {
        h: str(x) for h, x in zip(higher, solution[len(rows) :])
    }
    record['exact_verified'] = True
    print(
        {
            'degree': record['leading_t_degree'],
            'verified': True,
            'support': len(record['inequalities']),
        },
        flush=True,
    )
destination.write_text(json.dumps(data, indent=2) + '\n')
