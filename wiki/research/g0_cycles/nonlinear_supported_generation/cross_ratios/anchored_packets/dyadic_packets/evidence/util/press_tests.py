"""First tests of local source-pair selection and period-doubled carry repair."""
from .attack_tests import carry, words, rotations, states, F, OUT
from .pair_repair import line_states
from itertools import product, combinations
from collections import Counter
from math import gcd
import json

def peak_certificate(u, v, p, Q, s, t):
    src = line_states(u, F(1), F(0))
    tar = line_states(v, F(p, Q), F(s, Q))
    if tar[-1] != (p * src[-1][0] / Q, (p * src[-1][1] + t) / Q):
        raise AssertionError('bad affine matching')
    low = max(((5 - c) / a for a, c in src))
    cuts = {low}
    for (a, b), (c, d) in combinations(src, 2):
        if a != c and (d - b) / (a - c) >= low:
            cuts.add((d - b) / (a - c))
    if any((a > max((c for c, d in src)) for a, b in tar)):
        return None
    margin = min((max((a * x + b for a, b in src)) - (c * x + d) for c, d in tar for x in cuts))
    return str(margin) if margin > 0 else None

def p5_binary():
    data = []
    for n in range(2, 11):
        matches = []
        desc = []
        vals = {A: {carry(v): v for v in words(n, A)} for A in range(n, 2 * n + 1)}
        for u in product((1, 2), repeat=n):
            A = sum(u)
            C = carry(u)
            residue = (2 ** A - C) * pow(3 ** n, -1, 2 ** (A + 1)) % 8
            for s, t in product((-1, 1), repeat=2):
                if (5 * residue + s) % 8 != 4:
                    continue
                num = 5 * C + 2 ** A * t - 3 ** n * s
                if num % 4 or num // 4 not in vals[A]:
                    continue
                v = vals[A][num // 4]
                rec = {'u': u, 'v': v, 's': s, 't': t}
                matches.append(rec)
                margin = peak_certificate(u, v, 5, 4, s, t)
                if margin:
                    desc.append(dict(rec, margin=margin))
        row = {'length': n, 'matching': len(matches), 'descending': len(desc), 'switches': dict(Counter((str((r['s'], r['t'])) for r in desc))), 'examples': desc[:5]}
        print('binary-p5', json.dumps(row), flush=True)
        data.append(row)
    return data

def primitive_period(w):
    for p in range(1, len(w) + 1):
        if len(w) % p == 0 and all((w[i] == w[i % p] for i in range(len(w)))):
            return p
    raise AssertionError('period')

def doubled(q, l, A):
    D = 2 ** A - q ** l
    E = 2 ** A + q ** l
    base = []
    for w in words(l, A):
        if w == min(rotations(w)):
            cs = [carry(u, q) for u in rotations(w)]
            base.append((w, min(cs), max(cs)))
    total = accepted = new = 0
    examples = []
    translates = []
    for w in words(2 * l, 2 * A):
        total += 1
        C = carry(w, q)
        if C % E:
            continue
        accepted += 1
        if primitive_period(w) <= l:
            continue
        new += 1
        if w != min(rotations(w)):
            continue
        ns = [carry(v, q) // E for v in rotations(w)]
        if any((carry(v, q) % E for v in rotations(w))):
            raise AssertionError('rotation divisibility')
        if len(examples) < 3:
            examples.append({'word': w, 'native_offset': D, 'states': ns, 'reduced_offset': abs(D) // gcd(abs(D), ns[0])})
        for source, sm, sM in base:
            if any((z < sm and (sm - z) % abs(D) == 0 for z in ns)):
                translates.append({'source': source, 'source_min_numerator': sm, 'target': w, 'target_min_numerator': min(ns), 'max_decreases': max(ns) < sM, 'integer_shift': next(((sm - z) // D for z in ns if z < sm and (sm - z) % abs(D) == 0))})
    rec = {'q': q, 'base_l': l, 'base_A': A, 'D': D, 'E': E, 'words': total, 'accepted_words': accepted, 'new_primitive_words': new, 'examples': examples, 'integer_translate_examples': translates[:5], 'integer_translate_pairs': len(translates)}
    print('double', json.dumps(rec), flush=True)
    return rec

def symmetric(l, A):
    vals = {carry(w): w for w in words(l, A)}
    D = 2 ** A - 3 ** l
    E = 2 ** A + 3 ** l
    count = 0
    hits = []
    for w in words(l, A):
        cs = [carry(v) for v in rotations(w)]
        if carry(w) != min(cs):
            continue
        count += 1
        C = carry(w)
        for t in range(2, (C - 1) // E + 1, 2):
            if C + E * t not in vals or C - E * t not in vals:
                continue
            u, v = (vals[C + E * t], vals[C - E * t])
            target = u + v
            if carry(target) != (2 ** A + 3 ** l) * (C - D * t):
                raise AssertionError('symmetric carry identity')
            hits.append({'source': w, 't': t, 'u': u, 'v': v, 'source_min': str(F(C, D)), 'target_start': str(F(C, D) - t)})
    row = {'l': l, 'A': A, 'minimum_phases': count, 'hits': len(hits), 'examples': hits[:5]}
    print('symmetric', json.dumps(row), flush=True)
    return row
if __name__ == '__main__':
    data = {'binary_p5': p5_binary(), 'doubled': [doubled(*args) for args in [(3, 2, 3), (3, 3, 5), (3, 4, 7), (3, 5, 8), (3, 6, 10), (3, 7, 12), (5, 3, 7)]], 'symmetric': [symmetric(*args) for args in [(13, 21), (14, 23), (15, 24)]]}
    (OUT / 'press_tests.json').write_text(json.dumps(data, indent=2) + '\n')
