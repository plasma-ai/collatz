"""Exact minimum-pinned cell calibration; no inference from density."""
from mpw_attack import *
from math import gcd

def compositions(total, parts, prefix=()):
    if parts == 1:
        yield (prefix + (total,))
    else:
        for a in range(1, total - parts + 2):
            yield from compositions(total - a, parts - 1, prefix + (a,))

def is_primitive(w):
    return not any((len(w) % d == 0 and w == w[:d] * (len(w) // d) for d in range(1, len(w))))

def min_orbit_word(w):
    D, rr = word_data(list(w))
    i = min(range(len(w)), key=lambda i: rr[i])
    return (w[i:] + w[:i], D, rr[i])

def cell(K, A, limit=None):
    D = 2 ** A - 3 ** K
    if D <= 0:
        return dict(K=K, A=A, D=D, domain='no positive 3x+1 sources')
    seen = set()
    rows = []
    modcounts = Counter()
    allcomps = 0
    for w in compositions(A, K):
        allcomps += 1
        if not is_primitive(w):
            continue
        ww, D, rho = min_orbit_word(w)
        if ww in seen:
            continue
        seen.add(ww)
        if rho <= D:
            continue
        need(ww[0] == 1 and ww[-1] >= 2, 'ww[0] == 1 and ww[-1] >= 2')
        rec = band(list(ww), A + 8)
        norm = normalized(list(ww), A + 8)
        rows.append(dict(word=ww, rho=rho, minimum=str(Q(rho, D)), pairs=rec['pair_count'], raw_counts=rec['counts'], normalized_count=len(norm['hits']), raw_first=next((r for r in rec['hits'] if r['category'] == 'strict'), None), normalized_first=next(iter(norm['hits']), None)))
        modcounts[rho % D] += 1
        if limit and len(rows) >= limit:
            break
    return dict(K=K, A=A, D=D, compositions_visited=allcomps, orbits_seen=len(seen), sources_above_one=len(rows), hard=sum((not r['normalized_count'] for r in rows)), raw_hard=sum((not r['raw_counts'].get('strict', 0) for r in rows)), rows=rows)

def modulus_test(K, A, p):
    D = 2 ** A - 3 ** K
    need(D % p == 0, 'D % p == 0')
    residues = Counter()
    primitive_residues = Counter()
    source_minima = []
    for w in compositions(A, K):
        _, rr = word_data(list(w))
        residues[rr[0] % p] += 1
        if is_primitive(w):
            primitive_residues[rr[0] % p] += 1
        if rr[0] % p == 0:
            source_minima.append([w, min(rr), D])
    return dict(K=K, A=A, D=D, p=p, total=sum(residues.values()), zeros=residues[0], primitive_zero=primitive_residues[0], residues=dict(sorted(residues.items())), zero_examples=source_minima[:8])
