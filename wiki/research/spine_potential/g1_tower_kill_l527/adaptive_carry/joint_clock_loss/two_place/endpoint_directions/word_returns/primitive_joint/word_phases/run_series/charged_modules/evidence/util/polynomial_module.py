"""Common-divisor combinations of the fully paid defect polynomials.

HNF and LLL select exact integer combinations. We reprice their entire
coefficient gcd and exact source-class divisor, and reject admissible
roots. A short vector alone is not a certificate.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from adapted_operators import certificate
from normalized_hankel import value, shifted, uniform_valuation
sys.set_int_max_str_digits(0)

def normalize(v):
    while len(v) > 1 and (not v[-1]):
        v.pop()
    g = math.gcd(*v)
    if not g:
        return None
    v = [x // g for x in v]
    if v[-1] < 0:
        v = [-x for x in v]
    return tuple(v)

def inspect(v, r, K):
    P = normalize(list(v))
    if P is None:
        return None
    nu, _ = uniform_valuation(P, r, K)
    H = sum(map(abs, P))
    degree = len(P) - 1
    sh = shifted(P, r)
    signs = {1 if x > 0 else -1 for x in sh if x}
    good = degree > 0 and value(P, r) != 0 and (len(signs) == 1)
    if good:
        require(1 << nu <= H * r ** degree, 'polynomial_module: 1 << nu <= H * r ** degree')
    return dict(coefficients=list(map(str, P)), nu=nu, H=str(H), degree=degree, root_at_least_source=value(P, r) == 0, nonzero_positive_class=good, margin_per_degree=(nu - math.log2(H)) / max(1, degree))

def main():
    data = json.loads((OUT / 'adapted_operators.json').read_text())
    summaries = []
    detailed = []
    for name, runs in data['schedules'].items():
        labels = [(runs[j + 1] - (4 + j + 1)) % 2 for j in range(len(runs) - 1)]
        for n in (4, 5, 6, 8):
            rows = [r for r in data['masked_rows'] if r['schedule'] == name and r['n'] == n and (not r.get('identically_zero'))]
            orig = certificate(runs, n, labels, None)
            if not orig.get('identically_zero'):
                rows.append(orig)
            if not rows:
                continue
            r = int(rows[0]['source_residue'])
            K = rows[0]['K']
            require(all((int(row['source_residue']) == r and row['K'] == K for row in rows)), "polynomial_module: all((int(row['source_residue']) == r and row['K'] == K for row in rows))")
            V = max((row['nu'] for row in rows))
            generators = []
            for row in rows:
                P = list(map(int, row['coefficients']))
                P += [0] * (n + 1 - len(P))
                generators.append([c << V - row['nu'] for c in P])
            A = fmpz_mat(generators)
            H, T = A.hnf(transform=True)
            require(H == T * A, 'polynomial_module: H == T * A')
            B = [[int(H[i, j]) for j in range(n + 1)] for i in range(H.nrows())]
            B = [row for row in B if any(row)]
            B = fmpz_mat(B)
            L, U = B.lll(transform=True)
            require(L == U * B, 'polynomial_module: L == U * B')
            basis = [[int(L[i, j]) for j in range(n + 1)] for i in range(L.nrows())]
            candidates = list(basis)
            for i, j in itertools.combinations(range(len(basis)), 2):
                for s in (-1, 1):
                    candidates.append([a + s * b for a, b in zip(basis[i], basis[j])])
            seen = set()
            evaluated = []
            for v in candidates:
                P = normalize(v[:])
                if P is None or P in seen:
                    continue
                seen.add(P)
                evaluated.append(inspect(P, r, K))
            good = [z for z in evaluated if z['nonzero_positive_class']]
            best = max(good, key=lambda z: z['margin_per_degree']) if good else None
            summary = dict(schedule=name, n=n, generators=len(generators), rank=len(basis), common_valuation=V, candidates=len(evaluated), admissible_roots=sum((z['root_at_least_source'] for z in evaluated)), nonzero_positive_class=len(good), original_margin=orig.get('margin_per_degree'), best_margin=None if best is None else best['margin_per_degree'])
            summaries.append(summary)
            detailed.append(dict(summary=summary, source_residue=str(r), source_modulus_bits=K, reduced_basis=[[str(x) for x in row] for row in basis], candidates=evaluated))
            print(summary, flush=True)
            (OUT / 'polynomial_module.json').write_text(json.dumps(dict(summaries=summaries, details=detailed), indent=1))
if __name__ == '__main__':
    main()
