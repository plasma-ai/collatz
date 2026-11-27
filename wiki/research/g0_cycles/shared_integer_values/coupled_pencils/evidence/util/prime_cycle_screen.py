"""Look for full alias completion using actual cycles of 3x+p, p prime.

This is a bounded discovery search, not a cycle census. Exact finite-field
gcds screen full p-adic completion via the cyclotomic content identity.
"""
import json
import sys
import time
from pathlib import Path
from math import gcd
from flint import nmod_poly

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[2]
sys.path.insert(0, str(SHARED / 'balanced_returns/evidence/util'))
from algebra import normalize, stabilize, prefixes, source


def primes(limit):
    flags = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if flags[p]:
            yield p
            for j in range(p * p, limit + 1, p):
                flags[j] = 0


def discover(p, seed_bound, step_bound=2000):
    seen = set()
    result = []
    for n in range(1, seed_bound, 2):
        if n in seen:
            continue
        x, path, index = n, [], {}
        for _ in range(step_bound):
            if x in index:
                cycle = path[index[x]:]
                cut = cycle.index(min(cycle))
                cycle = cycle[cut:] + cycle[:cut]
                if min(cycle) >= 3*p and gcd(p, cycle[0]) == 1:
                    word = []
                    for a in cycle:
                        b = 3*a+p
                        word.append((b & -b).bit_length()-1)
                    result.append((cycle, word))
                break
            if x in seen or x > 2**64:
                break
            index[x] = len(path)
            path.append(x)
            b = 3*x+p
            x = b >> ((b & -b).bit_length()-1)
        seen.update(path)
    return result


def polynomial(a, T, p):
    return nmod_poly([(v*pow(2, T[i], p))%p
                      for i, v in reversed(list(enumerate(a)))], p)


def alias_anchor(k, p):
    # (X^k-3^k)/(X-3), including ramification at X=3 when p divides k.
    return nmod_poly([pow(3, k-1-j, p) for j in range(k)], p)


def inspect(p, cycle, word):
    w, eps, f = normalize(word)
    k, E = len(w), sum(w)
    D, N, S = 2**E-3**k, 0, 0
    for e in w:
        N = 3*N + 2**S
        S += e
    if D//gcd(D, N) != p:
        raise ValueError('physical cycle failed reduced-denominator check')
    T = prefixes(eps)
    A0, Ap = alias_anchor(k, p), alias_anchor(k+1, p)
    Pf = polynomial(f, T, p)
    entry = Ap.gcd(Pf)
    row = dict(p=p, K=k, E=E, minimum=min(cycle), word=w,
               entry_alias_degree=entry.degree())
    if entry.degree() == 0:
        row['first_failed'] = 'entry upper alias'
        return row
    h = f
    polys = []
    for j in range(3):
        h, _ = stabilize(h if j == 0 else [2*v for v in h], eps)
        polys.append(polynomial(h, T, p))
    degrees = [anchor.gcd(polys[j]).degree()
               for j in range(2) for anchor in (A0, Ap)]
    common = Ap
    for P in polys:
        common = common.gcd(P)
    row.update(member_alias_degrees=degrees, pencil_alias_degree=common.degree(),
               C2_complete=all(d > 0 for d in degrees),
               J3_complete=all(d > 0 for d in degrees) and common.degree() > 0)
    row['first_failed'] = ('none' if row['J3_complete'] else
                           'separate state alias' if not row['C2_complete'] else
                           'coupled upper alias')
    if row['J3_complete']:
        row['states'] = [[int(c) for c in P] for P in polys]
    return row


def main():
    limit, seed_bound = 1000, 10001
    start = time.monotonic()
    rows = []
    total = 0
    for p in primes(limit):
        if p < 5:
            continue
        for cycle, word in discover(p, seed_bound):
            _, _, values = source(word, forcing=p)
            if values != cycle or any(v.denominator != 1 for v in values):
                raise ValueError('every physical cycle row and closing value')
            row = inspect(p, cycle, word)
            rows.append(row)
            if row.get('C2_complete') or row.get('J3_complete'):
                print('CANDIDATE', json.dumps(row), flush=True)
        total += 1
        if total % 25 == 0:
            print('PROGRESS', p, len(rows), round(time.monotonic()-start, 3), flush=True)
    counts = {}
    for r in rows:
        counts[r['first_failed']] = counts.get(r['first_failed'], 0)+1
    output = dict(prime_limit=limit, seed_bound=seed_bound, step_bound=2000,
                  height_bound=2**64, counts=counts, sources=len(rows), rows=rows,
                  seconds=time.monotonic()-start)
    if len(rows) != 103 or counts != {'separate state alias': 5, 'entry upper alias': 98}:
        raise ValueError('bounded discovery and all exact alias screens')
    return output


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
