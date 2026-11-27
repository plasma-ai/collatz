"""Reprice derivatives and use gcds to certify simultaneous nonvanishing.

No root is discarded: on unchanged integer controls every accepted family
must contain a nonzero value. Integer arithmetic certifies the conclusions;
floating logs only rank candidate families and report their margins.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json
import math
import sys
from flint import fmpz_poly
HERE = Path(__file__).resolve().parent
from polynomial_module import inspect, normalize
from adapted_operators import value
sys.set_int_max_str_digits(0)

def safe_gcd(g):
    c = list(map(int, g.coeffs()))
    c = normalize(c)
    if c is None:
        return False
    if len(c) == 1:
        return True
    if len({1 if x > 0 else -1 for x in c if x}) == 1:
        return True
    if len(c) == 2:
        return c[0] >= 0 or -c[0] % c[1] != 0
    return False

def family(candidates, actual_M):
    g = fmpz_poly()
    selected = []
    for p in sorted(candidates, key=lambda z: z['margin_per_degree'], reverse=True):
        if p['degree'] == 0:
            continue
        co = list(map(int, p['coefficients']))
        g = g.gcd(fmpz_poly(co))
        selected.append(p)
        if safe_gcd(g):
            if actual_M is not None:
                require(any((value(list(map(int, q['coefficients'])), actual_M) for q in selected)), "root_filters: any((value(list(map(int, q['coefficients'])), actual_M) for q in selected))")
                for q in selected:
                    if value(list(map(int, q['coefficients'])), actual_M):
                        require(1 << q['nu'] <= int(q['H']) * actual_M ** q['degree'], "root_filters: 1 << q['nu'] <= int(q['H']) * actual_M ** q['degree']")
            return dict(margin=p['margin_per_degree'], size=len(selected), gcd=list(map(str, g.coeffs())), members=selected)
    return None

def run(row):
    summ = row['summary']
    if summ.get('all_zero'):
        return dict(summary=summ, no_polynomials=True)
    rho = int(row['source_residue'])
    K = summ['source_modulus_bits']
    actual_M = summ.get('actual_M')
    raw = row['candidates']
    candidates = []
    seen = set()
    derivatives = []
    for i, p in enumerate(raw):
        co = list(map(int, p['coefficients']))
        order = 0
        while len(co) > 1:
            q = normalize(co[:])
            if q and q not in seen:
                seen.add(q)
                item = inspect(q, rho, K)
                item.update(parent_candidate=i, derivative_order=order)
                candidates.append(item)
                if order:
                    derivatives.append(item)
            co = [j * co[j] for j in range(1, len(co))]
            order += 1
    good = [p for p in candidates if p['nonzero_positive_class']]
    best = max(good, key=lambda p: p['margin_per_degree']) if good else None
    original_family = family(raw, actual_M)
    derivative_family = family(candidates, actual_M)
    diagnostic = dict(schedule=summ['schedule'], n=summ['n'], K=K, original_best=summ.get('best_margin'), derivative_best=None if best is None else best['margin_per_degree'], original_gcd_bound=None if original_family is None else original_family['margin'], derivative_gcd_bound=None if derivative_family is None else derivative_family['margin'], original_gcd_size=None if original_family is None else original_family['size'], derivative_gcd_size=None if derivative_family is None else derivative_family['size'], actual_M=actual_M, candidates=len(candidates))
    print(diagnostic, flush=True)
    return dict(summary=diagnostic, best=best, original_family=original_family, derivative_family=derivative_family, derivative_candidates=derivatives)

def main():
    allrows = []
    for filename in ('module_scale.json', 'module_controls.json'):
        rows = json.loads((OUT / filename).read_text())
        if isinstance(rows, dict):
            print('unexpected mapping keys', rows.keys())
            raise ValueError(filename)
        for row in rows:
            allrows.append(run(row))
            (OUT / 'root_filters.json').write_text(json.dumps(allrows, indent=1))
if __name__ == '__main__':
    main()
