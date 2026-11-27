"""Source-derived balanced block exchanges, exact syndromes and full heights.

This enumerates one layer at every cyclic cut on the displayed finite fixtures.
It is not a universal source supplier or a search for unit countercycles.
"""

from __future__ import annotations

from functools import cache
from math import gcd

from util.arithmetic import require
from util.global_seams import get_cycle, report
from util.seam_words import data, trace


@cache
def affine(word, m=3):
    return data(word, m=m)


def canon(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def moment(word):
    return sum(i * e for i, e in enumerate(word))


def swaps(word, ell=2, kt=1, allow_empty=False):
    p = len(word)
    arcs = []
    if allow_empty:
        arcs.extend((i, i) for i in range(p + 1))
    for i in range(p):
        h = 0
        for j in range(i + 1, p + 1):
            h += ell * word[j - 1] - kt
            if not h:
                arcs.append((i, j))
    for i, j in arcs:
        for u, v in arcs:
            if u < j:
                continue
            left, middle, right = word[i:j], word[j:u], word[u:v]
            edited = word[:i] + right + middle + left + word[v:]
            if edited != word:
                yield (i, j, u, v), edited


def check_source(s, seed, m=3, ell=2, kt=1):
    source = get_cycle(seed, s, m)
    original = tuple(x % 2 for x in source)
    p, k = len(original), sum(original)
    D = 2**p - m**k
    unpaid = abs(D) // gcd(abs(D), abs(s))
    counts = {
        'equal_length': 0,
        'unequal_length': 0,
        'integral': 0,
        'strict_descents': 0,
    }
    hits = {}
    for cut in range(p):
        word = original[cut:] + original[:cut]
        a, b, q = affine(word, m)
        require((s * b) % D == 0, 'original integer closure')
        for (i, j, u, v), edited in swaps(word, ell, kt):
            au, bu, qu = affine(word[i:j], m)
            ar, br, qr = affine(word[j:u], m)
            av, bv, qv = affine(word[u:v], m)
            ap, bp, qp = affine(word[:i], m)
            at, bt, qt = affine(word[v:], m)
            aa, bb, qq = affine(edited, m)
            delta = (
                at
                * qp
                * (
                    bv * (au * ar - qr * qu)
                    - bu * (av * ar - qr * qv)
                    + br * (au * qv - av * qu)
                )
            )
            require(
                (aa, qq) == (a, q) and bb - b == delta, 'general source-block defect'
            )
            du, dv = j - i, v - u
            ku, kv = sum(word[i:j]), sum(word[u:v])
            kr, dr = sum(word[j:u]), u - j
            moment_delta = ku * (dr + dv) - kv * (du + dr) + (dv - du) * kr
            require(
                moment(edited) - moment(word) == moment_delta, 'position moment defect'
            )
            if du == dv:
                require(
                    ku == kv and moment_delta == 0, 'equal native type moment invariant'
                )
                counts['equal_length'] += 1
            else:
                counts['unequal_length'] += 1
            require(
                ((s * bb) % D == 0) == (delta % unpaid == 0),
                'source-coupled unpaid congruence',
            )
            if delta % unpaid:
                continue
            counts['integral'] += 1
            out = trace(edited, m, s)
            require(all(x.denominator == 1 for x in out), 'whole integer propagation')
            if not (min(out) > 0 and max(out) < max(source)):
                continue
            counts['strict_descents'] += 1
            cw = canon(edited)
            if cw not in hits:
                hits[cw] = {
                    'cut': cut,
                    'arcs': [i, j, u, v],
                    'source_word': ''.join(map(str, word)),
                    'output_word': ''.join(map(str, edited)),
                    'unit_numerator_defect': delta,
                    'unpaid_modulus': unpaid,
                    'moment_change': moment_delta,
                    'output': [int(x) for x in out],
                    'output_max': int(max(out)),
                }
    examples = sorted(hits.values(), key=lambda h: h['output_max'])
    report(
        'complete_one_source_block_exchange',
        {
            'm': m,
            's': s,
            'seed': seed,
            'p': p,
            'k': k,
            'D': D,
            'source_max': max(source),
            'counts': counts,
            'distinct_descending_cycles': len(hits),
            'examples': examples[:3],
        },
    )
    return hits


def moment_obstruction():
    source = get_cycle(131, 13)
    target = get_cycle(211, 13) * 3
    w, v = tuple(x % 2 for x in source), tuple(x % 2 for x in target)
    p, k = len(w), sum(w)
    g = gcd(p, k)
    require((len(v), sum(v)) == (p, k), 'same complete type')
    require(
        (moment(w) - moment(v)) % g != 0, 'rotation-invariant moment separates cycles'
    )
    for q in range(1, 31):
        require(
            (moment(w * q) - moment(v * q)) % (q * g) != 0,
            'source and target powers retain obstruction',
        )
    report(
        'arbitrary_layer_equal_type_obstruction',
        {
            's': 13,
            'source': 131,
            'target': 211,
            'p': p,
            'k': k,
            'gcd': g,
            'source_moment': moment(w),
            'target_moment': moment(v),
            'source_residue': moment(w) % g,
            'target_residue': moment(v) % g,
        },
    )


def run_checks():
    moment_obstruction()
    for s, seed in ((1, 1), (5, 19), (35, 133), (13, 131), (59, 133), (119, 125)):
        check_source(s, seed)
    for m, s, seed, ell, kt in (
        (3, -1, 5, 1, 1),
        (3, -1, 17, 1, 1),
        (5, 1, 13, 5, 2),
        (5, 1, 17, 5, 2),
    ):
        check_source(s, seed, m, ell, kt)
