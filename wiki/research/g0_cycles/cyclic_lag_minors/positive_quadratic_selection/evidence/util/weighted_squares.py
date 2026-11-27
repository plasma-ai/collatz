"""Exact positive-cone selection for u*g1**2+v*g2**2, at fixed native precision.

All positive integer weights are decided by signed floor sums and two linear
height inequalities. No coefficient grid or radius is used. Precision remains
a declared finite first test; no uniform source or precision supplier is proved.
"""
from fractions import Fraction as F
from math import gcd, lcm
from random import Random
import json
from paid_squares import HERE, labels, rows, root_class, mass_bins
from square_selector import normalized_pairs, controls, vp, norm

def floor_sum(n, m, a, b):
    if not (n >= 0 and m > 0):
        raise AssertionError('n >= 0 and m > 0')
    qa, a = divmod(a, m)
    qb, b = divmod(b, m)
    ans = qa * n * (n - 1) // 2 + qb * n
    while True:
        if a >= m:
            ans += (n - 1) * n * (a // m) // 2
            a %= m
        if b >= m:
            ans += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            return ans
        n = y // m
        b = y % m
        m, a = (a, m)

def ceil(x):
    return -(-x.numerator // x.denominator)

def segment_count(start, stop, m, c, A, B):
    """Positive u=c*v mod m with A*u+B*v<m, start<=v<=stop."""
    if stop < start:
        return 0
    den = lcm(A.denominator, B.denominator)
    aa, bb = (int(A * den), int(B * den))
    n = stop - start + 1
    s1 = floor_sum(n, aa * m, -(bb + aa * c), m * den - 1 - (bb + aa * c) * start)
    s2 = floor_sum(n, m, -c, -c * start)
    result = s1 - s2
    if not result >= 0:
        raise AssertionError('result >= 0')
    return result

def select_positive(m, c, endpoints):
    (A0, B0), (A1, B1) = endpoints
    if not min(A0, A1, B0, B1) > 0:
        raise AssertionError('min(A0, A1, B0, B1) > 0')
    V = min(ceil(F(m, B0)) - 1, ceil(F(m, B1)) - 1)
    if V < 1:
        return (None, 0)
    cuts = {1, V + 1}
    slope = B0 / A0 - B1 / A1
    if slope:
        cross = (F(m) / A0 - F(m) / A1) / slope
        k = cross.numerator // cross.denominator
        for q in (k, k + 1, k + 2):
            if 1 < q < V + 1:
                cuts.add(q)
    cuts = sorted(cuts)
    total = 0
    witness = None
    for a, b in zip(cuts, cuts[1:]):
        stop = b - 1
        idx = 0 if (m - B0 * a) / A0 <= (m - B1 * a) / A1 else 1
        A, B = endpoints[idx]
        count = segment_count(a, stop, m, c, A, B)
        total += count
        if count and witness is None:
            low, high = (a, stop)
            while low < high:
                mid = (low + high) // 2
                if segment_count(a, mid, m, c, A, B):
                    high = mid
                else:
                    low = mid + 1
            v = low
            u = c * v % m
            if u == 0:
                u = m
            if not (u > 0 and v > 0 and all((A * u + B * v < m for A, B in endpoints))):
                raise AssertionError('u > 0 and v > 0 and all((A * u + B * v < m for A, B in endpoints))')
            if not (u - c * v) % m == 0:
                raise AssertionError('(u - c * v) % m == 0')
            witness = (u, v)
    return (witness, total)

def self_test():
    rng = Random(9503)
    checked = 0
    for _ in range(2500):
        n = rng.randrange(50)
        m = rng.randrange(1, 60)
        a = rng.randrange(-100, 101)
        b = rng.randrange(-100, 101)
        if not floor_sum(n, m, a, b) == sum(((a * i + b) // m for i in range(n))):
            raise AssertionError('floor_sum(n, m, a, b) == sum(((a * i + b) // m for i in range(n)))')
    for _ in range(1000):
        m = rng.randrange(2, 100)
        c = rng.randrange(m)
        ep = [(F(rng.randrange(1, 20), rng.randrange(1, 6)), F(rng.randrange(1, 20), rng.randrange(1, 6))) for _ in range(2)]
        answer, count = select_positive(m, c, ep)
        brute = []
        for v in range(1, min((ceil(F(m) / B) for A, B in ep))):
            for u in range(1, min((ceil((m - B * v) / A) for A, B in ep))):
                if (u - c * v) % m == 0:
                    brute.append((u, v))
        if not count == len(brute):
            raise AssertionError((m, c, ep, count, len(brute)))
        if not (answer is None) == (not brute):
            raise AssertionError('(answer is None) == (not brute)')
        if answer is not None:
            if not answer in brute:
                raise AssertionError('answer in brute')
        checked += 1
    return dict(floor_sums=2500, positive_cones=checked)

def source_rows(w, mu, c, pair_records, ordinary=False):
    D, ns = labels(w, mu, c)
    cut = min(range(len(w)), key=lambda i: F(ns[i], D)) if not ordinary else 0
    short_cut = sum(w[:cut])
    wr = w[cut:] + w[:cut]
    A = sum(w)
    DD, nn = labels(wr, mu, c)
    if not DD == D:
        raise AssertionError('DD == D')
    z = F(nn[0], D)
    bits = [b for a in wr for b in [1] + [0] * (a - 1)]
    mapped = []
    for rec in pair_records:
        inds = [(i - short_cut + A // 2) % A - A // 2 for i in rec['phases']]
        mapped.append((inds, rec['normalization']))
    indices = [i for inds, _ in mapped for i in inds]
    rr = rows(bits, indices, mu, c)
    gs = [tuple(((rr[inds[0]][j] - rr[inds[1]][j]) / M for j in (0, 1))) for inds, M in mapped]
    if ordinary:
        lo, hi = (z - F(1, 100), z + F(1, 100))
    else:
        lo, hi = mass_bins(wr, 16)
    ep = [tuple(((a * x + b) ** 2 for a, b in gs)) for x in (lo, hi)]
    if not all((v > 0 for row in ep for v in row)):
        raise AssertionError('all((v > 0 for row in ep for v in row))')
    return (bits, gs, indices, ep, (lo, hi), z)

def precision_test(w, mu, c, pairs, ts, ordinary=False):
    bits, gs, indices, ep, I, z = source_rows(w, mu, c, pairs, ordinary)
    baseL, baseR = (min([0] + indices), max([0] + indices))
    results = []
    for t in ts:
        m = mu ** t
        found = None
        for pad in range(129):
            left, right = (baseL - pad, baseR + pad)
            r, Q = root_class(bits, left, right, mu, c)
            values = [a * r + b for a, b in gs]
            slopes = [a * Q for a, b in gs]
            if all((v.denominator == 1 for v in values + slopes)) and all((int(s) % m == 0 for s in slopes)):
                found = (left, right, r, Q, values)
                break
        if not found is not None:
            raise AssertionError('found is not None')
        left, right, r, Q, values = found
        aa, bb = (int(v) ** 2 % m for v in values)
        if not gcd(aa, m) == gcd(bb, m) == 1:
            raise AssertionError('gcd(aa, m) == gcd(bb, m) == 1')
        residue = -bb * pow(aa, -1, m) % m
        answer, count = select_positive(m, residue, ep)
        result = dict(t=t, modulus=str(m), full_window=[left, right], Q_bits=Q.bit_length(), coefficient_residue=str(residue), positive_solutions=count, weights=answer)
        if answer:
            u, v = answer
            H = max((u * A + v * B for A, B in ep))
            P = sum((k * (a * z + b) ** 2 for k, (a, b) in zip(answer, gs)))
            if not (P > 0 and H < m):
                raise AssertionError('P > 0 and H < m')
            for j in range(3):
                val = sum((k * (a * (r + j * Q) + b) ** 2 for k, (a, b) in zip(answer, gs)))
                if not (val.denominator == 1 and val.numerator % m == 0):
                    raise AssertionError('val.denominator == 1 and val.numerator % m == 0')
            result.update(paid_ratio=str(H / m), actual_ratio=str(P / m))
            refinements = []
            for extra in (0, 1):
                r2, Q2 = root_class(bits, left, right + extra, mu, c)
                vals = [sum((k * (a * (r2 + j * Q2) + b) ** 2 for k, (a, b) in zip(answer, gs))) for j in range(3)]
                if not all((val.denominator == 1 for val in vals)):
                    raise AssertionError('all((val.denominator == 1 for val in vals))')
                dg = gcd(*(int(val) for val in vals))
                native = 2 ** vp(dg, 2) * mu ** vp(dg, mu)
                if not native % m == 0:
                    raise AssertionError('native % m == 0')
                refinements.append(dict(window=[left, right + extra], Q_bits=Q2.bit_length(), complete_native_divisor=str(native), paid_ratio=str(H / native)))
            L = lcm(*(p['normalization'] for p in pairs))
            coefficients = [k * (L // p['normalization']) ** 2 for k, p in zip(answer, pairs)]
            result.update(native_clearing=str(L), integer_coefficients=list(map(str, coefficients)), raw_monomial_l1=str(4 * sum(coefficients)), complete_refinements=refinements)
        if ordinary:
            if not answer is None:
                raise AssertionError('answer is None')
        results.append(result)
    return dict(interval=list(map(str, I)), pairs=[p['phases'] for p in pairs], tests=results)

def main():
    tests = self_test()
    out = []
    data = json.loads((HERE / 'square_selector.json').read_text())
    for rec in data:
        if rec['name'] not in ('original 306', 'modified 306'):
            continue
        pairs = rec['selection'][:2]
        result = precision_test(rec['word'], 3, 1, pairs, range(1, 13))
        result['name'] = rec['name']
        out.append(result)
        print(rec['name'], [(r['t'], r['weights'], float(F(r['paid_ratio'])) if r['weights'] else None) for r in result['tests']], flush=True)
    native = []
    for name, w, mu, c in controls():
        D, pairs, ns = normalized_pairs(w, mu, c)
        if not pairs:
            continue
        pair = pairs[:2] if len(pairs) > 1 else [pairs[0], pairs[0]]
        result = precision_test(w, mu, c, pair, (1, 3, 6), ordinary=True)
        native.append(dict(name=name, mu=mu, c=str(c), tested_precisions=[1, 3, 6], all_rejected=True))
    (HERE / 'weighted_squares.json').write_text(json.dumps(dict(self_tests=tests, sources=out, controls=native), indent=2) + '\n')
    print('controls', len(native), 'passed', flush=True)
if __name__ == '__main__':
    main()
