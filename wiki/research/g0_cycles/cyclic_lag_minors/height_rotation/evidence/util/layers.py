"""Exact multilayer parity rotation identity and charged first tests."""
import json
import math
from fractions import Fraction as F
from pathlib import Path
from local_lifts import source, DATA
from local_lifts import SOURCES
from local_lifts import power_threshold
from paths import OUTPUT, ASSETS
HERE = OUTPUT

def check(name, word):
    n, bits, D = source(word)
    positions = [i for i, b in enumerate(bits) if b]
    pos = min(range(len(word)), key=lambda j: n[positions[j]])
    word = word[pos:] + word[:pos]
    n, bits, D = source(word)
    A, K = (len(bits), len(word))
    if not math.gcd(A, K) == 1:
        raise AssertionError('Failed exact obligation: math.gcd(A, K) == 1')
    depths = [0] * K
    B = 0
    for t, e in enumerate(word):
        r = A * t % K
        depths[r] = A * t // K - B
        B += e
    if not min(depths) >= 0:
        raise AssertionError('Failed exact obligation: min(depths) >= 0')
    h = max(depths)
    counts = [1 if u < K else 0 for u in range(A)]
    V = 0
    for level in range(1, h + 1):
        I = {r for r, nr in enumerate(depths) if nr >= level}
        V += sum((r - 1 not in I for r in I))
        for r in I:
            counts[(r + K * level) % A] += 1
            counts[(r + K * (level - 1)) % A] -= 1
    if not set(counts) == {0, 1}:
        raise AssertionError('Failed exact obligation: set(counts) == {0, 1}')
    if not bits == [counts[-K * i % A] for i in range(A)]:
        raise AssertionError('Failed exact obligation: bits == [counts[-K * i % A] for i in range(A)]')
    boundary = sum((counts[u] != counts[(u - 1) % A] for u in range(A)))
    if not boundary <= 4 * V + 2:
        raise AssertionError('Failed exact obligation: boundary <= 4 * V + 2')
    if not 20 * 2 ** A < 21 * 3 ** K:
        raise AssertionError('Failed exact obligation: 20 * 2 ** A < 21 * 3 ** K')
    if not max(n) < 2 ** (h + 2) * n[0]:
        raise AssertionError('Failed exact obligation: max(n) < 2 ** (h + 2) * n[0]')
    H0 = F(K * 2 ** A, 3 * D)
    L = power_threshold(2 ** (h + 2) * H0)
    return {'name': name, 'A': A, 'K': K, 'max_depth': h, 'superlevel_components': V, 'exact_parity_boundary_count': boundary, 'boundary_bound': 4 * V + 2, 'L_from_height': L, 'complexity_bound': (4 * V + 2) * L, 'exact_boundary_bound': boundary * L, 'repetition_forced': A > boundary * L}

def main():
    rows = []
    for name, w, mu, c in SOURCES:
        if name in ['original 306', 'modified 306', 'third 306']:
            if not (mu == 3 and c == 1):
                raise AssertionError('Failed exact obligation: mu == 3 and c == 1')
            rows.append(check(name, w))
    for row in json.loads((ASSETS / 'profiles.json').read_text()):
        if row['K'] in [94, 306]:
            rows.append(check('retained depth-one ' + str(row['K']), row['word']))
    for row in DATA['long']:
        rows.append(check('long ' + str(row['trial']), row['word']))
    (HERE / 'layers.json').write_text(json.dumps(rows, indent=2))
    print(json.dumps(rows, indent=2))
