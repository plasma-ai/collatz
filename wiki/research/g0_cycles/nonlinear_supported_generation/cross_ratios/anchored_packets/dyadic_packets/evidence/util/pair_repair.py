"""Source-pair affine packet repair, with exact guards and maximum comparison."""
from .attack_tests import carry, words, rotations, states, F, OUT
from itertools import combinations, product
from collections import Counter
import json

def step(x, q=3, d=1):
    y = q * x + d
    a = (y & -y).bit_length() - 1
    return (y >> a, a)

def line_states(w, p, c):
    ans = [(p, c)]
    for a in w:
        p, c = (3 * p / 2 ** a, (3 * c + 1) / 2 ** a)
        ans.append((p, c))
    return ans

def pair_panel(q, l, A):
    cs = {carry(w, q): w for w in words(l, A)}
    coefs = [(a, b) for a, b in product(range(-3, 4), repeat=2) if a and b and (abs(a) + abs(b) <= 3)]
    rows = []
    for w in words(l, A):
        if w != min(rotations(w)):
            continue
        vals = [carry(v, q) for v in rotations(w)]
        old = set(vals)
        matches = []
        for i, k in combinations(range(l), 2):
            for a, b in coefs:
                for j in range(4):
                    num = a * vals[i] + b * vals[k]
                    if num <= 0 or num % 2 ** j:
                        continue
                    c = num // 2 ** j
                    if c not in cs or c in old:
                        continue
                    v = cs[c]
                    peak = max((carry(t, q) for t in rotations(v)))
                    matches.append((i, k, a, b, j, v, peak < max(vals)))
        rows.append({'w': w, 'C': carry(w, q), 'desc': any((m[-1] for m in matches)), 'hits': len(matches), 'first': matches[:2]})
    print('pair repair', q, l, A, 'necklaces', len(rows), 'hits', sum((r['hits'] > 0 for r in rows)), 'desc', sum((r['desc'] for r in rows)), flush=True)
    return {'q': q, 'l': l, 'A': A, 'rows': rows}

def packet():
    w = (1, 1, 1, 2, 3)
    v = (1, 2, 1, 1, 3)
    if not 4 * carry(v) == 5 * carry(w) + 2 ** sum(w) - 3 ** len(w):
        raise ValueError('diagnostic obligation failed')
    src = line_states(w, F(1), F(0))
    tar = line_states(v, F(5, 4), F(1, 4))
    if not tar[-1] == (5 * src[-1][0] / 4, (5 * src[-1][1] + 1) / 4):
        raise ValueError('diagnostic obligation failed')
    lower = max(((5 - c) / p for p, c in src))
    cuts = {lower}
    for (p, c), (q, d) in combinations(src, 2):
        if p != q and (d - c) / (p - q) >= lower:
            cuts.add((d - c) / (p - q))
    margins = []
    for q, d in tar:
        if not max((p for p, c in src)) >= q:
            raise ValueError('diagnostic obligation failed')
        margins.append(min((max((p * x + c for p, c in src)) - (q * x + d) for x in cuts)))
    if not min(margins) == F(9, 64):
        raise ValueError('diagnostic obligation failed')
    window = None
    for x in range(7, 8192, 8):
        if x % 3 != 2:
            continue
        s = [x]
        found = []
        for _ in range(5):
            z, a = step(s[-1])
            s.append(z)
            found.append(a)
        if tuple(found) != w or s[-1] % 8 != 7:
            continue
        z = (5 * x + 1) // 4
        t = [z]
        tw = []
        for _ in range(5):
            z, a = step(t[-1])
            t.append(z)
            tw.append(a)
        if not (tuple(tw) == v and 4 * t[-1] == 5 * s[-1] + 1):
            raise ValueError('diagnostic obligation failed')
        window = {'source': s, 'target': t}
        break
    if not window:
        raise ValueError('diagnostic obligation failed')

    def primes(n):
        out = set()
        p = 2
        while p * p <= n:
            if n % p == 0:
                out.add(p)
                while n % p == 0:
                    n //= p
            p += 1 if p == 2 else 2
        if n > 1:
            out.add(n)
        return out
    x = window['source'][0]
    path = [x]
    while path[-1] != 1:
        path.append(step(path[-1])[0])
    S = set().union(*(primes(x) for x in path))
    target_primes = set().union(*(primes(x) for x in window['target']))
    window['unpaid_on_source_to_1'] = sorted(target_primes - S)
    nsrc = [carry(u) for u in rotations(w)]
    ntar = [carry(u) for u in rotations(v)]
    native_paid = set().union(*(primes(x) for x in nsrc))
    native_missing = sorted(set().union(*(primes(x) for x in ntar)) - native_paid)
    rec = {'w': w, 'v': v, 'Cw': carry(w), 'Cv': carry(v), 'source_lower': str(lower), 'minimum_peak_margin': str(min(margins)), 'source_lines': [[str(x) for x in y] for y in src], 'target_lines': [[str(x) for x in y] for y in tar], 'ordinary_window': window, 'native_offset': 13, 'native_source': nsrc, 'native_target': ntar, 'native_source_max': max(nsrc), 'native_target_max': max(ntar), 'native_missing': native_missing}
    print('packet', json.dumps(rec), flush=True)
    return rec

def exclusion_witness():
    w = (1, 1, 2, 2, 2)
    cs = [carry(u) for u in rotations(w)]
    D = 13
    allcs = {carry(v) for v in words(5, 8)}
    hits = []
    for c in cs:
        for j in range(1, 4):
            for s in range(1 - 2 ** j, 2 ** j, 2):
                if (c + s * D) % 2 ** j == 0 and (c + s * D) // 2 ** j in allcs:
                    hits.append((c, j, s))
    if not not hits:
        raise ValueError('diagnostic obligation failed')
    modulus = 2 ** 20 * 3 ** 6
    t = pow(D, -1, modulus)
    d = D * t
    native = [t * c for c in cs]
    if not d % modulus == 1:
        raise ValueError('diagnostic obligation failed')
    for i, a in enumerate(w):
        if not 3 * native[i] + d == 2 ** a * native[(i + 1) % len(w)]:
            raise ValueError('diagnostic obligation failed')
        if not (3 * native[i] + 1 - 2 ** a * native[(i + 1) % len(w)]) % modulus == 0:
            raise ValueError('diagnostic obligation failed')
        if not step(native[i])[1] == a:
            raise ValueError('diagnostic obligation failed')
    rec = {'w': w, 'rational_states': [str(F(c, D)) for c in cs], 'no_one_tour_depth_at_most_3': True, 'modulus': modulus, 'scale': t, 'native_offset': d, 'native_states': native, 'first_literal_failure': 3 * native[0] + 1 - 2 ** w[0] * native[1]}
    print('uncovered witness', json.dumps(rec), flush=True)
    return rec
if __name__ == '__main__':
    data = {'packet': packet(), 'uncovered': exclusion_witness(), 'pairs': [pair_panel(*p) for p in [(5, 3, 7), (3, 5, 8), (3, 7, 12), (3, 8, 13), (3, 10, 16)]]}
    (OUT / 'pair_repair.json').write_text(json.dumps(data, indent=2) + '\n')
