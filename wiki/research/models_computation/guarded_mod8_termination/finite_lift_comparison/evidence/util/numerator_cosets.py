"""Enumerate actual parity-word numerator cosets at fixed block counts.

Words have A copies of 110 and B copies of 10. All binary cyclic phases
are retained before deduplicating their ACTUAL <2>-cosets modulo D.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path
import json

def constants(word):
    a, b = (1, 0)
    for t, p in enumerate(word):
        if p == '1':
            a, b = (3 * a, 3 * b + 2 ** t)
    return (a, b, a - 2 ** len(word))

def rotations(word):
    return {word[i:] + word[:i] for i in range(len(word))}

def enumerate_family(A, B):
    k, m = (2 * A + B, 3 * A + 2 * B)
    D = 3 ** k - 2 ** m
    if not (D > 0 and gcd(D, 6) == 1):
        raise ValueError('Failed mathematical obligation: D > 0 and gcd(D, 6) == 1')
    necklaces = {}
    words = set()
    for short in combinations(range(A + B), B):
        ss = set(short)
        w = ''.join(('10' if i in ss else '110' for i in range(A + B)))
        rr = rotations(w)
        canonical = min(rr)
        necklaces.setdefault(canonical, w)
        words.update(rr)
    candidates = defaultdict(list)
    for w in sorted(words):
        a, b, d = constants(w)
        if not (a == 3 ** k and d == D and (b % 3 != 0) and ('111' not in w + w)):
            raise ValueError("Failed mathematical obligation: a == 3 ** k and d == D and (b % 3 != 0) and ('111' not in w + w)")
        N = 2 * m + 8
        x = -b * pow(D, -1, 2 ** N) % 2 ** N + 2 ** N
        while x % 3 == 0:
            x += 2 ** N
        for i in range(2 * m + 4):
            if not (x > 1 and x % 3 != 0 and (x % 8 != 7) and (x % 2 == int(w[i % m]))):
                raise ValueError('Failed mathematical obligation: x > 1 and x % 3 != 0 and (x % 8 != 7) and (x % 2 == int(w[i % m]))')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        candidates[-b % D].append({'word': w, 'offset': b, 'necklace': min(rotations(w))})
    assigned = {}
    cosets = []
    for residue, examples in candidates.items():
        if residue in assigned:
            continue
        c = residue
        length = 0
        least = c
        members = []
        while True:
            if c in candidates:
                members.append(c)
            least = min(least, c)
            c = 2 * c % D
            length += 1
            if c == residue:
                break
        for c in members:
            if not c not in assigned:
                raise ValueError('Failed mathematical obligation: c not in assigned')
            assigned[c] = len(cosets)
        sample = examples[0]
        represented_necklaces = sorted({x['necklace'] for c in members for x in candidates[c]})
        cosets.append({'representative': sample, 'least_orbit_residue': least, 'gcd': gcd(residue, D), 'reduced_denominator': D // gcd(residue, D), 'period': length, 'candidate_residues': len(members), 'candidate_words': sum((len(candidates[c]) for c in members)), 'represented_necklaces': represented_necklaces})
    split = {}
    for canonical in necklaces:
        ids = sorted({assigned[-constants(w)[1] % D] for w in rotations(canonical)})
        split[canonical] = ids
    result = {'A': A, 'B': B, 'ones': k, 'parity_length': m, 'denominator': D, 'necklaces': len(necklaces), 'phase_words': len(words), 'numerator_residues': len(candidates), 'cosets': cosets, 'necklace_cosets': split, 'period_histogram': dict(Counter((c['period'] for c in cosets))), 'total_period_work': sum((c['period'] for c in cosets))}
    if not len(assigned) == len(candidates):
        raise ValueError('Failed mathematical obligation: len(assigned) == len(candidates)')
    print(json.dumps({key: value for key, value in result.items() if key not in ('cosets', 'necklace_cosets')}), flush=True)
    print('cosets', [(c['period'], c['gcd'], c['candidate_words'], len(c['represented_necklaces'])) for c in cosets], flush=True)
    print('parity rotations split', {w: ids for w, ids in split.items() if len(ids) > 1}, flush=True)
    return result
if __name__ == '__main__':
    out = [enumerate_family(A, B) for A, B in ((5, 2), (6, 2), (7, 2), (7, 1))]
    (Path(__file__).resolve().parents[1] / 'output').joinpath('numerator_cosets_out.json').write_text(json.dumps(out, indent=2) + '\n')
