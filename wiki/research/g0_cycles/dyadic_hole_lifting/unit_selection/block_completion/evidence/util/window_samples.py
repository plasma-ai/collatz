"""First test of cluster-content removal on actual original-family members.

Rebuilds the literal K=190537 source. Tests 256 fixed-seed short windows,
their canonical triples, and one legal bounded correction per window.
This is a margin probe, not a full-source exclusion certificate.
"""
from checks import require, SPARSE_WORD, load
from fractions import Fraction as F
from itertools import combinations
from math import gcd, log2
from pathlib import Path
import json
import random
from local_forms import val, strip
WORD = SPARSE_WORD

def logbig(n):
    n = abs(n)
    b = n.bit_length()
    if b <= 53:
        return log2(n)
    return b - 53 + log2(n >> b - 53)

def main():
    w = json.loads(WORD.read_text())
    K = len(w)
    rng = random.Random(2311)
    starts = sorted(rng.sample(range(K - 5), 256))
    keep = {i + j for i in starts for j in range(5)}
    S = E = 0
    for a in w:
        S = 3 * S + (1 << E)
        E += a
    D = (1 << E) - 3 ** K
    G = gcd(S, D)
    n0, d = (S // G, D // G)
    require(D > 0 and gcd(d, 6) == 1 and (d > 1) and (gcd(K, E) == 1), 'D > 0 and gcd(d, 6) == 1 and (d > 1) and (gcd(K, E) == 1)')
    values = {}
    heights = {}
    n = n0
    for i, a in enumerate(w):
        require(n > d and n & 1, 'n > d and n & 1')
        if i in keep:
            h = n.bit_length() - d.bit_length()
            if n < d << h:
                h -= 1
            values[i] = n
            heights[i] = h
        v = 3 * n + d
        require(v & -v == 1 << a, 'v & -v == 1 << a')
        n = v >> a
    require(n == n0, 'n == n0')
    directions = [(p, q) for p in range(1, 4) for q in range(-3, 4) if q and gcd(p, q) == 1]
    result = dict(K=K, E=E, windows=0, canonical=0, bounded=0, formal_zero=0, nonformal_zero=0, constant=0, nonconstant=0, strict=0, min_effective_real_minus_height=None, min_effective_real_ratio=None, max_content2=0, max_content3=0, worst=None, effective_height_minus_six_pass=0, single_cluster_theorem_pass=0, constant_examples=[])

    def canon(labels):
        H = max((heights[i] for i in labels))
        l = {i: 1 << H - heights[i] for i in labels}
        ordered = sorted(labels, key=lambda i: l[i] * values[i])
        a, b, c = [l[i] for i in ordered]
        cs = [b - c, c - a, a - b] if len(set(l.values())) > 1 else [1, -2, 1]
        g = gcd(*cs)
        return {i: c // g for i, c in zip(ordered, cs) if c}

    def measure(vec, kind):
        result[kind] += 1
        labels = sorted(vec)
        left, right = (labels[0], labels[-1])
        contents = {}
        forms = {}
        for p in (2, 3):
            aa, bb = (F(1), F(0))
            A = B = F(0)
            if p == 3:
                for i in range(left, right + 1):
                    A += vec.get(i, 0) * aa
                    B += vec.get(i, 0) * bb
                    aa, bb = (3 * aa / (1 << w[i]), (3 * bb + 1) / (1 << w[i]))
            else:
                for i in range(right, left - 1, -1):
                    A += vec.get(i, 0) * aa
                    B += vec.get(i, 0) * bb
                    if i > left:
                        aa, bb = ((1 << w[i - 1]) * aa / 3, ((1 << w[i - 1]) * bb - 1) / 3)
            forms[p] = (A, B)
            if A or B:
                contents[p] = min((val(x, p) for x in (A, B) if x))
        V = sum((c * values[i] for i, c in vec.items()))
        for p, anchor in ((2, right), (3, left)):
            A, B = forms[p]
            den = A.denominator * B.denominator // gcd(A.denominator, B.denominator)
            require((A * den).numerator * values[anchor] + (B * den).numerator * d == V * den, '(A * den).numerator * values[anchor] + (B * den).numerator * d == V * den')
        if not V:
            if forms[2] == (0, 0):
                result['formal_zero'] += 1
            else:
                result['nonformal_zero'] += 1
            return
        if strip(V) < d:
            result['strict'] += 1
        if not forms[2][0]:
            result['constant'] += 1
            require(forms[2][1].denominator == 1 and strip(V) >= d, 'forms[2][1].denominator == 1 and strip(V) >= d')
            result['constant_examples'].append(dict(labels=labels, coefficients=[vec[i] for i in labels], word=w[left:right], heights=[heights[i] for i in labels], value=str(forms[2][1])))
            return
        result['nonconstant'] += 1
        s2, s3 = (contents[2], contents[3])
        require(val(V, 2) >= s2 and val(V, 3) >= s3, 'val(V, 2) >= s2 and val(V, 3) >= s3')
        ell = right - left
        Sspan = sum(w[left:right])
        require(values[left] << ell >= d * 48 * (1 << 2 * Sspan) * 3 ** ell, 'values[left] << ell >= d * 48 * (1 << 2 * Sspan) * 3 ** ell')
        require(abs(V) << Sspan + 1 >= values[left] * (1 << s2) * 3 ** s3, 'abs(V) << Sspan + 1 >= values[left] * (1 << s2) * 3 ** s3')
        result['single_cluster_theorem_pass'] += 1
        result['max_content2'] = max(result['max_content2'], s2)
        result['max_content3'] = max(result['max_content3'], s3)
        R = logbig(V) - logbig(d) - s2 - s3 * log2(3)
        h = max((heights[i] for i in labels))
        require(abs(V) >= (d << h - 6 + s2) * 3 ** s3, 'abs(V) >= (d << h - 6 + s2) * 3 ** s3')
        result['effective_height_minus_six_pass'] += 1
        diff = R - h
        if result['min_effective_real_minus_height'] is None or diff < result['min_effective_real_minus_height']:
            result['min_effective_real_minus_height'] = diff
            result['worst'] = dict(labels=labels, coefficients=[vec[i] for i in labels], word=w[left:right], heights=[heights[i] for i in labels], content2=s2, content3=s3, effective_real=R)
        ratio = R / h
        result['min_effective_real_ratio'] = ratio if result['min_effective_real_ratio'] is None else min(ratio, result['min_effective_real_ratio'])
    for start in starts:
        labels = list(range(start, start + 5))
        if min((heights[i] for i in labels)) < 400:
            continue
        result['windows'] += 1
        for tri in combinations(labels, 3):
            measure(canon(tri), 'canonical')
        pairs = [(i, j) for i, j in combinations(labels, 2) if heights[i] == heights[j]]
        if pairs:
            t, s = rng.choice(pairs)
            tri = [t] + rng.sample([i for i in labels if i != t], 2)
            p, q = rng.choice(directions)
            vec = {i: q * c for i, c in canon(tri).items()}
            vec[t] = vec.get(t, 0) + p
            vec[s] = vec.get(s, 0) - p
            vec = {i: c for i, c in vec.items() if c}
            if not vec:
                result['bounded'] += 1
                result['formal_zero'] += 1
                continue
            g = gcd(*vec.values())
            vec = {i: c // g for i, c in vec.items()}
            require(gcd(*vec.values()) == 1 and sum(vec.values()) == 0, 'gcd(*vec.values()) == 1 and sum(vec.values()) == 0')
            measure(vec, 'bounded')
    return result
