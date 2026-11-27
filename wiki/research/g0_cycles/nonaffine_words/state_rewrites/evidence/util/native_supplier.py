"""Countertest E-cancellation plus size as a forcing-uniform supplier."""
import json
from collections import defaultdict, Counter
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
from .core import carry as C, words, native, phases, period

def cell(t, R):
    D, E = ((1 << R) - 3 ** t, (1 << R) + 3 ** t)
    buckets = defaultdict(list)
    conductors = {}
    for w in words(t, R):
        c = C(w)
        q = D // gcd(D, c)
        conductors.setdefault(q, w)
        buckets[c % E].append((c, w))
    primitive_conductors = [q for q in conductors if not any((p < q and q % p == 0 for p in conductors))]
    stats = Counter()
    bad = []
    small = []
    for bucket in buckets.values():
        for i, (cu, u) in enumerate(bucket):
            for cv, v in bucket[i + 1:]:
                stats['E_pairs'] += 1
                q = D // gcd(D, cu + cv)
                if any((q % p == 0 for p in primitive_conductors)):
                    stats['has_same_forcing_target'] += 1
                    continue
                stats['no_target_pairs'] += 1
                w = u + v
                if not q == native(w):
                    raise ValueError('q == native(w)')
                xs = phases(w, q)
                mn = min(xs)
                if not all((x.denominator == 1 for x in xs)):
                    raise ValueError('all((x.denominator == 1 for x in xs))')
                rec = {'u': u, 'v': v, 'q': q, 'source_period': period(w), 'min': str(mn), 'normalized_min': str(mn / q)}
                if mn >= 3 * q:
                    bad.append(rec)
                elif len(small) < 2:
                    small.append(rec)
    out = {'t': t, 'R': R, 'D': D, 'E': E, 'stats': dict(stats), 'minimal_target_conductors': primitive_conductors, 'bad': bad, 'below_size_controls': small}
    return out

def beta_control():
    u = (1, 1, 2, 3, 1, 2, 2, 1, 2, 2, 5, 1)
    v = (4, 2, 3, 2, 1, 1, 2, 1, 1, 2, 2, 2)
    D, E = ((1 << 23) - 3 ** 12, (1 << 23) + 3 ** 12)
    if not (D == 31 * 1327 * 191 and (C(u) - C(v)) % E == 0 and (native(u + v) == 191)):
        raise ValueError('D == 31 * 1327 * 191 and (C(u) - C(v)) % E == 0 and (native(u + v) == 191)')
    n = D // 191
    counts = {'words': 0, 'mod31': 0, 'mod1327': 0, 'joint': 0}
    for f in words(12, 23):
        c = C(f)
        counts['words'] += 1
        counts['mod31'] += c % 31 == 0
        counts['mod1327'] += c % 1327 == 0
        counts['joint'] += c % n == 0
    if not (counts['joint'] == 0 and counts['mod31'] and counts['mod1327']):
        raise ValueError("counts['joint'] == 0 and counts['mod31'] and counts['mod1327']")
    rec = {'D': D, 'E': E, 'required_modulus': n, 'counts': counts, 'normalized_minimum': str(min(phases(u + v)))}
    return rec
