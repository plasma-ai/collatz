"""Compare masked modules with the source congruence alone.

All linear candidates are proved nonzero on the entire positive integer
source class: their unique rational root is either not a positive integer,
or is not in that class. No sign heuristic is necessary for degree one.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json
import itertools
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from polynomial_module import inspect, normalize
from adapted_operators import value
sys.set_int_max_str_digits(0)

def linear(rho, K, actual_M=None):
    B = fmpz_mat([[1 << K, 0], [-rho, 1]])
    L, U = B.lll(transform=True)
    require(L == U * B, 'endpoint_comparison: L == U * B')
    basis = [[int(L[i, j]) for j in range(2)] for i in range(2)]
    candidates = []
    seen = set()
    for a, b in itertools.product(range(-3, 4), repeat=2):
        co = normalize([a * basis[0][j] + b * basis[1][j] for j in range(2)])
        if co is None or len(co) < 2 or co in seen:
            continue
        seen.add(co)
        p = inspect(co, rho, K)
        c, d = co
        root = -c // d if -c % d == 0 else None
        good = root is None or root <= 0 or (root - rho) % (1 << K) != 0
        p.update(integer_root=root, nonzero_integer_source_class=good)
        if actual_M is not None:
            z = value(co, actual_M)
            if good:
                require(z, 'endpoint_comparison: z')
                require(1 << p['nu'] <= int(p['H']) * actual_M, "endpoint_comparison: 1 << p['nu'] <= int(p['H']) * actual_M")
            if not z:
                require(not good, 'endpoint_comparison: not good')
        candidates.append(p)
    good = [p for p in candidates if p['nonzero_integer_source_class']]
    best = max(good, key=lambda p: p['margin_per_degree']) if good else None
    return dict(best=best, candidates=candidates, reduced_basis=[[str(x) for x in row] for row in basis])

def main():
    output = []
    for filename in ('module_scale.json', 'module_controls.json'):
        rows = json.loads((OUT / filename).read_text())
        for row in rows:
            s = row['summary']
            if s.get('all_zero'):
                continue
            K = s['source_modulus_bits']
            rho = int(row['source_residue'])
            result = linear(rho, K, s.get('actual_M'))
            summary = dict(schedule=s['schedule'], n=s['n'], K=K, module=s.get('best_margin'), endpoint=None if result['best'] is None else result['best']['margin_per_degree'], actual_M=s.get('actual_M'))
            print(summary, flush=True)
            output.append(dict(summary=summary, source_residue=str(rho), **result))
    for K in (64, 128, 256):
        for label, rho in (('one_third', pow(3, -1, 1 << K)), ('negative_five', -5 % (1 << K)), ('integer_seven', 7), ('endpoint_half_plus_one', (1 << K - 1) + 1)):
            result = linear(rho, K, 7 if label == 'integer_seven' else None)
            summary = dict(schedule=label, K=K, endpoint=None if result['best'] is None else result['best']['margin_per_degree'])
            print(summary, flush=True)
            output.append(dict(summary=summary, source_residue=str(rho), **result))
    (OUT / 'endpoint_comparison.json').write_text(json.dumps(output, indent=1))
if __name__ == '__main__':
    main()
