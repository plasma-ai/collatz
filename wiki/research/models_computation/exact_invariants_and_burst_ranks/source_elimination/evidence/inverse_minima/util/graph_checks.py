"""Exact author evidence: graph checks."""
from util.common import require, output_folder

from pathlib import Path
import json
OUT = output_folder('graph_checks')

def valuation(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def canonical(a):
    while a % 3 == 0:
        a = a // 3 * 2
    return a

def phi(r):
    return 4 * r - 2 if r % 3 == 1 else canonical(2 * r - 1)

def sigma(r):
    return canonical(4 * r - 2)

def siblings(r):
    i = valuation(r, 2)
    w = r // 2 ** i
    return {canonical(2 ** (i - j + 2) * 3 ** j * w - 2) for j in range(i)}

def phi_parents(q):
    i = valuation(q, 2)
    w = q // 2 ** i
    out = []
    if 3 ** i * w % 4 == 3:
        out.append(((3 ** i * w + 1) // 2, 'B'))
    if q % 24 == 14:
        out.append(((q + 2) // 4, 'A'))
    return out

def two_parents(q):
    out = phi_parents(q)
    i = valuation(q, 2)
    w = q // 2 ** i
    if i >= 2 and 3 ** (i - 1) * w % 4 == 3:
        out.append(((3 ** (i - 1) * w + 1) // 2, 'sibling'))
    return out

def full_parents(q):
    out = two_parents(q)
    if q % 24 == 22:
        out.append((canonical((q + 2) // 4), 'fiber_sibling'))
    return out

def forward_rank(r):
    i = valuation(r, 2)
    w = r // 2 ** i
    y = 3 ** i * w - 1
    h = y // 2 ** valuation(y, 2)
    return canonical(h + 1)

def even_stopping(r):
    n = r - 1
    e = 0
    for _ in range(10000):
        if n == 1:
            return e
        if n % 2:
            n = (3 * n + 1) // 2
        else:
            n //= 2
            e += 1
    raise AssertionError(('unresolved', r))

def main():
    out = {'ranks_checked': 0, 'even_clock_checks': 0, 'root_progression_checks': 1000}
    seen = {}
    for r in range(2, 12001, 2):
        if r % 3 == 0:
            continue
        q = phi(r)
        require(q not in seen, (r, seen.get(q), q))
        seen[q] = r
        pp = phi_parents(r)
        require(len(pp) <= 1, 'len(pp) <= 1')
        for p, _ in pp:
            require(phi(p) == r, 'phi(p) == r')
        i = valuation(r, 2)
        w = r // 2 ** i
        root = i == 1 and w % 12 == 11 or (i >= 2 and 3 ** i * w % 4 == 1)
        require((not pp) == root, '(not pp) == root')
        tp = two_parents(r)
        require(len(tp) == (0 if r % 24 == 22 else 1), 'len(tp) == (0 if r % 24 == 22 else 1)')
        for p, _ in tp:
            require(r in {phi(p), sigma(p)}, 'r in {phi(p), sigma(p)}')
        fp = full_parents(r)
        require(len(fp) == 1, 'len(fp) == 1')
        p, kind = fp[0]
        require(r in {phi(p)} | siblings(p), 'r in {phi(p)} | siblings(p)')
        if r <= 2000 and r != 2:
            delta = even_stopping(r) - even_stopping(p)
            expected = 1 if kind == 'B' else 3 if r == 4 else 2
            require(delta == expected, (r, p, kind, delta))
            out['even_clock_checks'] += 1
        out['ranks_checked'] += 1
    for j in range(1000):
        require(not phi_parents(48 * j + 4), 'not phi_parents(48 * j + 4)')
        require(not two_parents(24 * j + 22), 'not two_parents(24 * j + 22)')
    out['witness'] = [112]
    for _ in range(3):
        out['witness'].append(phi(out['witness'][-1]))
    require(out['witness'] == [112, 446, 176, 104], "out['witness'] == [112, 446, 176, 104]")
    require(forward_rank(22) == 2, 'forward_rank(22) == 2')
    require(22 in siblings(4), '22 in siblings(4)')
    out['full_forward_22'] = forward_rank(22)
    out['fiber_siblings_of_4'] = sorted(siblings(4))
    out['first_phi_roots'] = [r for r in range(2, 150, 2) if r % 3 and (not phi_parents(r))]
    (OUT / 'checks.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
