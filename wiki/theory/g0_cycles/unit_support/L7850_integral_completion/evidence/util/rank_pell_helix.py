"""Exact valuation ranks, Pell witnesses, cubic chords and finite word census.

All ranks are computed over exact fields; no floating-point certificate is used.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod
from sympy import Matrix, factorint
from . import fixtures as ft

def is_cube(q):
    return all((int(v) % 3 == 0 for v in valuation(q).values()))

def valuation(q):
    q = Fraction(q)
    d = dict(factorint(abs(q.numerator)))
    for p, v in factorint(q.denominator).items():
        d[p] = d.get(p, 0) - v
    return {int(p): int(v) for p, v in d.items() if v}

def support(q):
    return set(valuation(q))

def canonical_line(vec, p):
    first = next((int(x) % p for x in vec if int(x) % p), None)
    if first is None:
        return None
    inv = pow(first, -1, p)
    return tuple((int(x) * inv % p for x in vec))

def cheby(j, x):
    a, b = (1, x)
    for _ in range(1, j):
        a, b = (b, 2 * x * b - a)
    return a if j == 0 else b

def run():
    out = {}
    s3_rows = [[0, 1, 1, 1], [0, -1, 1, 0], [1, 0, 0, -1], [1, 1, 0, 1], [-1, 0, -1, -1], [-1, -1, -1, 0]]
    if not Matrix(s3_rows).rank() == 4:
        raise ValueError('Failed exact obligation: Matrix(s3_rows).rank() == 4')
    out['cubic_s3_pair_rank'] = 4
    for name, data in ft.FIX.items():
        pairs = ft.pairs_of(data['rows'], data['mult'], data['c'], data['denom'])
        coords = [q for pair in pairs for q in pair]
        primes = ft.support(coords)
        pair_matrix = Matrix([ft.val_vec(b, primes) + ft.val_vec(a, primes) for b, a in pairs])
        coordinate_matrix = Matrix([ft.val_vec(q, primes) for q in coords])
        lines = {}
        for ell in (2, 3, 5):
            vs = [ft.val_vec(b / a, primes) for b, a in pairs]
            keys = [canonical_line(v, ell) for v in vs]
            lines[str(ell)] = dict(nonzero=all((key is not None for key in keys)), distinct=len(keys) == len(set(keys)), keys=keys)
        out[name] = dict(pair_rank=int(pair_matrix.rank()), coordinate_rank=int(coordinate_matrix.rank()), support=primes, kummer_lines=lines)
    x = 43
    j = 5
    small = (cheby(j, x) - 1) // 2
    big = small + 1
    small0, big0 = ((x - 1) // 2, (x + 1) // 2)
    n, successor = (small // 3, big // 2)
    if not (small % 3 == 0 and n % 2 == 1 and (n % 3 != 0) and (big % 4 == 2)):
        raise ValueError('Failed exact obligation: small % 3 == 0 and n % 2 == 1 and (n % 3 != 0) and (big % 4 == 2)')
    if not 3 * n + 1 == 2 * successor:
        raise ValueError('Failed exact obligation: 3 * n + 1 == 2 * successor')
    if not (isqrt(small) ** 2 != small and isqrt(big) ** 2 != big):
        raise ValueError('Failed exact obligation: isqrt(small) ** 2 != small and isqrt(big) ** 2 != big')
    if not support(small0 * big0) <= support(small * big):
        raise ValueError('Failed exact obligation: support(small0 * big0) <= support(small * big)')
    if not ft.pell_index(small)[2] == 5:
        raise ValueError('Failed exact obligation: ft.pell_index(small)[2] == 5')
    out['pell_counterexample'] = dict(source=[n, 1, successor], pair=[small, big], descended_source=[small0 // 3, 1, big0 // 2], pair0=[small0, big0], source_factors=[valuation(small), valuation(big)], lower_factors=[valuation(small0), valuation(big0)], square_multipliers=[isqrt(small // small0), isqrt(big // big0)], pell_index=5)
    control_pell = []
    for name, B, A, multiplier, sign, power in [('M5_first', 15, 14, 3, -1, 5), ('M17_first', 51, 50, 3, -1, 5), ('F13_first', 66, 65, 5, 1, 7), ('F17_first', 86, 85, 5, 1, 7)]:
        X = cheby(power, A + B)
        lower, upper = ((X - 1) // 2, (X + 1) // 2)
        input_side, output_side = (lower, upper) if sign > 0 else (upper, lower)
        if not input_side % multiplier == 0:
            raise ValueError('Failed exact obligation: input_side % multiplier == 0')
        n0 = input_side // multiplier
        n1, a = ft.odd_part(output_side)
        if not (n0 % 2 and n1 % 2 and (multiplier * n0 + sign == 2 ** a * n1)):
            raise ValueError('Failed exact obligation: n0 % 2 and n1 % 2 and (multiplier * n0 + sign == 2 ** a * n1)')
        if not support(A * B) <= support(lower * upper):
            raise ValueError('Failed exact obligation: support(A * B) <= support(lower * upper)')
        control_pell.append(dict(name=name, power=power, source=[n0, a, n1], smaller_pair=[A, B], larger_pair=[lower, upper], larger_factors=[valuation(lower), valuation(upper)]))
    q = Fraction(47)
    qsmall = q * (cheby(5, Fraction(437, 47)) - 1) / 2
    qbig = qsmall + q
    if not (qsmall.denominator != 1 and qbig.denominator != 1):
        raise ValueError('Failed exact obligation: qsmall.denominator != 1 and qbig.denominator != 1')
    out['pell_controls'] = control_pell
    out['pell_offset47'] = dict(small=str(qsmall), big=str(qbig), difference=str(qbig - qsmall), denominator=qsmall.denominator)
    indices = {}
    descents = []
    for n0 in range(1, 2000, 2):
        if n0 % 3 == 0:
            continue
        a = 3 * n0
        D, y, index, fundamental, ds = ft.pell_index(a)
        indices[index] = indices.get(index, 0) + 1
        for lo, hi in ds:
            if lo % 3 == 0 and lo // 3 % 2 == 1 and lo // 3 % 3:
                descend_y, descend_a = ft.odd_part(hi)
                original_y, original_a = ft.odd_part(a + 1)
                descents.append(dict(n=n0, index=index, lower_n=lo // 3, old_a=original_a, new_a=descend_a))
    out['small_pell_scan'] = dict(domain='odd n < 2000 with 3 not dividing n', counts=indices, literal_descents=descents)
    for name, data in ft.FIX.items():
        k = len(data['rows'])
        mu = data['mult']
        scale = Fraction(1)
        z = []
        for n0, a, n1 in data['rows']:
            z.append(scale * Fraction(mu * n0, data['denom']))
            scale *= Fraction(2 ** a, mu)
        gamma = scale
        rational_chords = []
        cube_exceptions = []
        for s in range(k):
            for t in range(k):
                for winding in range(-3, 4):
                    if s == t and winding == 0:
                        continue
                    X, Y = (z[s], gamma ** winding * z[t])
                    if abs(t + winding * k - s) == 1:
                        continue
                    if is_cube(X / Y):
                        r = Fraction(1)
                        for p, v in valuation(X / Y).items():
                            r *= Fraction(p) ** (v // 3)
                        d3 = Y * (r - 1) ** 3
                        is_s_unit = d3 != 0 and support(d3) <= {2, mu}
                        cube_exceptions.append([s, t, winding, str(d3), is_s_unit])
                    elif support(X - Y) <= {2, mu}:
                        rational_chords.append([s, t, winding, str(X - Y)])
        out[name]['helix_cubic_screen'] = dict(noncube_chords=rational_chords, cube_ratios=cube_exceptions)

    def compositions(total, length):
        for cuts in combinations(range(1, total), length - 1):
            yield tuple((b - a for a, b in zip((0,) + cuts, cuts + (total,))))
    stats = {}
    for k in range(1, 8):
        E0 = (3 ** k).bit_length()
        recs = []
        for E in (E0, E0 + 1):
            for word in compositions(E, k):
                rotations = [word[i:] + word[:i] for i in range(k)]
                if word != min(rotations) or len(set(rotations)) != k:
                    continue
                nums = []
                for w in rotations:
                    total, prefix = (0, 0)
                    for a in w:
                        total = 3 * total + 2 ** prefix
                        prefix += a
                    nums.append(total)
                denominator = 2 ** E - 3 ** k
                common = gcd(denominator, *nums)
                nums = [n // common for n in nums]
                q = denominator // common
                vals = [2, 3, q] + nums
                pp = sorted(set().union(*(support(v) for v in vals)))
                rank = int(Matrix([ft.val_vec(Fraction(v), pp) for v in vals]).rank())
                recs.append(dict(word=word, offset=q, rank=rank))
        stats[k] = dict(count=len(recs), min_rank=min((r['rank'] for r in recs)), max_rank=max((r['rank'] for r in recs)), exceptions=[r for r in recs if r['rank'] != k + 3])
    out['word_scan'] = stats
    for name in ft.FIX:
        row = out[name]
    return out
