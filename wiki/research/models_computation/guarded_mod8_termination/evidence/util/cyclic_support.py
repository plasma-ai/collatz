"""Finite group steering test using loops at common carry zero.

For fixed L, a word of value u and width d with 9^L*u < 2^d
returns common carry 0 to 0. Its zero-count vector modulo a prime
can be read exactly from the simultaneous outputs 9^j*u.
"""
from support_checks_common import require, output_file, CHECKER
import json

def basis(L, p, bound):
    coefficients = [9 ** j for j in range(L + 1)]
    pivots = {}
    witnesses = []
    for u in range(bound + 1):
        d = max(1, (coefficients[-1] * u).bit_length())
        vector = [(d - (a * u).bit_count()) % p for a in coefficients]
        row = vector.copy()
        for k in sorted(pivots):
            multiplier = row[k]
            if multiplier:
                row = [(x - multiplier * y) % p for x, y in zip(row, pivots[k])]
        nz = next((i for i, x in enumerate(row) if x), None)
        if nz is None:
            continue
        inv = pow(row[nz], -1, p)
        row = [x * inv % p for x in row]
        pivots[nz] = row
        witnesses.append({'u': u, 'width': d, 'vector': vector})
        if len(pivots) == L + 1:
            break
    return {'L': L, 'modulus': p, 'search_bound': bound, 'rank': len(pivots), 'basis': witnesses}
if __name__ == '__main__':
    results = []
    for L in [1, 2, 3, 4, 8, 12, 20]:
        result = basis(L, 3, 2000)
        require(result['rank'] == L + 1, 'full residue span')
        results.append(result)
        print(json.dumps({k: v for k, v in result.items() if k != 'basis'}), 'inputs', [x['u'] for x in result['basis']], flush=True)
    output_file('cyclic_support_results.json').write_text(json.dumps(results, indent=2) + '\n')
    raise SystemExit(CHECKER.finish())
