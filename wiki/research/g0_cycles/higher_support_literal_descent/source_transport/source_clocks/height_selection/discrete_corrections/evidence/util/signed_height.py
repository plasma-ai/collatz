"""Integer-affine height repairs after complete min-max confinement."""

import json
from itertools import combinations_with_replacement, product
from math import gcd

from sympy import Matrix

from check_arithmetic import canonical, carry, cycle, need
from lattice_envelope import actual_word, heights, primitive_root

from output_paths import OUTPUT_DIR as OUT


def affine_basis(w, v):
    k = len(w)
    M = Matrix(k, k, lambda i, j: w[(i + j) % k])
    need(M.det() != 0, 'source word matrix nonsingular')
    c = M.inv() * Matrix(v)
    need(sum(c) == 1, 'mass one')
    return {
        'coefficients': list(map(str, c)),
        'denominators': sorted({int(a.q) for a in c}),
        'determinant': str(M.det()),
    }


def search(name, w, m, b, q):
    k, a = len(w), sum(w)
    d = abs(2**a - m**k)
    mod = d // gcd(d, abs(b * q))
    cols = [w[j:] + w[:j] for j in range(k)]
    max_source = max(cycle(w, m, b))
    records = {}
    for law in ('plus_plus_minus', 'triple_minus_double', 'double_plus_minus_minus'):
        words_seen = set()
        valid = admitted = 0
        hits = {}
        if law == 'plus_plus_minus':
            choices = (
                (p, q0, r)
                for p, q0 in combinations_with_replacement(range(k), 2)
                for r in range(k)
            )
        elif law == 'triple_minus_double':
            choices = (
                (p, q0, r, s)
                for p, q0, r in combinations_with_replacement(range(k), 3)
                for s in range(k)
            )
        else:
            choices = (
                (p, q0, r, s)
                for p, q0 in product(range(k), repeat=2)
                for r, s in combinations_with_replacement(range(k), 2)
            )
        for inds in choices:
            if law == 'plus_plus_minus':
                p, q0, r = inds
                v = tuple(cols[p][i] + cols[q0][i] - cols[r][i] for i in range(k))
            elif law == 'triple_minus_double':
                p, q0, r, s = inds
                v = tuple(
                    cols[p][i] + cols[q0][i] + cols[r][i] - 2 * cols[s][i]
                    for i in range(k)
                )
            else:
                p, q0, r, s = inds
                v = tuple(
                    2 * cols[p][i] + cols[q0][i] - cols[r][i] - cols[s][i]
                    for i in range(k)
                )
            if min(v) < 1 or v in words_seen:
                continue
            words_seen.add(v)
            valid += 1
            need(sum(v) == a, 'preserved total')
            if carry(v, m) % mod:
                continue
            admitted += 1
            vv = primitive_root(v)
            ys = cycle(vv, m, b)
            need(all(q % y.denominator == 0 for y in ys), 'full determinant admission')
            if (
                len(vv) == 1
                or canonical(vv) == canonical(w)
                or (len(vv), max(ys)) >= (k, max_source)
            ):
                continue
            key = canonical(vv)
            if key not in hits:
                hits[key] = {
                    'source_indices': inds,
                    'word': vv,
                    'height': heights(w, v),
                    'values': list(map(str, ys)),
                    'maximum': str(max(ys)),
                }
        records[law] = {
            'valid_words': valid,
            'admitted': admitted,
            'hits': list(hits.values()),
        }
        print(name, law, valid, admitted, 'lower classes', len(hits), flush=True)
    return {'name': name, 'source': w, 'm': m, 'b': b, 'q': q, 'tests': records}


def main():
    hard = actual_word(347, 3, 5)
    lower = actual_word(187, 3, 5)
    basis = affine_basis(hard, lower)
    print('hard exact affine basis denominators', basis['denominators'], flush=True)
    (OUT / 'affine_basis.json').write_text(json.dumps(basis, indent=2) + '\n')
    retained = (1,) * 12 + (2, 3, 7)
    cases = [
        ('minus5', (1, 2), 3, -1, 1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ('five13', (1, 1, 5), 5, 1, 1),
        ('five17', (1, 3, 3), 5, 1, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59, 1),
        ('hard347', hard, 3, 5, 1),
        ('retainedQ13', retained, 3, 1, 13),
        ('retainedQ1', retained, 3, 1, 1),
    ]
    ans = [search(*case) for case in cases]
    (OUT / 'signed_height.json').write_text(json.dumps(ans, indent=2) + '\n')


if __name__ == '__main__':
    main()
