"""Exact common-slope maps on whole two-return cylinders; no coefficient-height cutoff."""
import itertools
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from .exact import carries, carry, residue, bits
HERE = Path(__file__).resolve().parents[1] / 'assets'

@lru_cache(None)
def wordset(k, a):
    return carries(k, a)

def search(spec):
    ws = [tuple([1] * d + [0] * g) for d, g in spec]
    k = list(map(len, ws))
    p = [3 ** sum(w) for w in ws]
    q = [1 << j for j in k]
    c = list(map(carry, ws))
    S = [wordset(len(w), sum(w)) for w in ws]
    m = len(ws)
    states = list(itertools.product(range(m), repeat=2))
    idx = {s: i for i, s in enumerate(states)}
    edges = [(idx[a, b], idx[b, d], a) for a, b, d in itertools.product(range(m), repeat=3)]
    residues = [residue(ws[a] + ws[b]) for a, b in states]
    mods = [q[a] * q[b] for a, b in states]
    denominator = min(mods)
    records, diag_count, eliminated, branches = ([], 0, 0, 0)
    for num in range(1, denominator):
        lam = F(num, denominator)
        base = []
        for a in range(m):
            vals = [(lam * c[a] - out) / (p[a] - q[a]) for out in S[a]]
            z = idx[a, a]
            base.append([v for v in vals if (lam * residues[z] + v).denominator == 1])
        for diagonals in itertools.product(*base):
            diag_count += 1
            domains = []
            for a, b in states:
                if a == b:
                    vals = {diagonals[a]}
                else:
                    vals = {(out - lam * c[a] + p[a] * diagonals[a]) / q[a] for out in S[a]}
                z = idx[a, b]
                domains.append({v for v in vals if (lam * residues[z] + v).denominator == 1})
            if any((not d for d in domains)):
                eliminated += 1
                continue

            def consistent(ds):
                changing = True
                while changing:
                    changing = False
                    for s, t, a in edges:
                        keep_s, keep_t = (set(), set())
                        for u in ds[s]:
                            for v in ds[t]:
                                if q[a] * v - p[a] * u + lam * c[a] in S[a]:
                                    keep_s.add(u)
                                    keep_t.add(v)
                        if not keep_s or not keep_t:
                            return None
                        if keep_s != ds[s] or keep_t != ds[t]:
                            ds[s] = keep_s
                            ds[t] = keep_t
                            changing = True
                return ds

            def solve(ds):
                nonlocal branches
                branches += 1
                ds = consistent([set(d) for d in ds])
                if ds is None:
                    return
                split = next((i for i, d in enumerate(ds) if len(d) > 1), None)
                if split is None:
                    betas = [next(iter(d)) for d in ds]
                    code = [bits(S[a][q[a] * betas[t] - p[a] * betas[s] + lam * c[a]]) for s, t, a in edges]
                    records.append(dict(lam=str(lam), beta=list(map(str, betas)), code=code))
                else:
                    for value in ds[split]:
                        newer = list(ds)
                        newer[split] = {value}
                        solve(newer)
            solve(domains)
    return dict(alphabet=spec, states=states, edges=edges, denominator=denominator, diagonal_candidates=diag_count, immediate_eliminations=eliminated, constraint_nodes=branches, records=records)

def main():
    results = []
    for spec in (((2, 1), (3, 1)), ((2, 1), (4, 1)), ((3, 1), (4, 1)), ((2, 1), (3, 1), (4, 1)), ((2, 1), (3, 1), (2, 2)), ((2, 1), (3, 1), (3, 2))):
        out = search(spec)
        results.append(out)
    return results
