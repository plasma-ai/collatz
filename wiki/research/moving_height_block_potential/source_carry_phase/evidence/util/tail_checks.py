"""Exact reference failures and native witness checks; no high-height census or convergence claim."""
from require import require
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import json
import sys
from native_census import replay_census
from reference_tail import orbit_terms, tail
HERE = Path(__file__).resolve().parent

def block(n, q=3, sigma=1):
    if n == 1:
        return (n, 0, 0, 0)
    x, H, t, A, C = (n, n.bit_length() - 1, 0, 0, 0)
    while A <= H and n != 1:
        m = q * n + sigma
        a = 0
        while m % 2 == 0:
            m //= 2
            a += 1
        require(a >= 1, 'exact evidence obligation failed')
        C = q * C + sigma * (1 << A)
        A += a
        t += 1
        n = m
        require(n << A == q ** t * x + C, 'exact evidence obligation failed')
    return (n, t, A, C)

def orbit(x, J=40, q=3, sigma=1):
    n, out = (x, [])
    for j in range(1, J + 1):
        y, t, A, C = block(n, q, sigma)
        out.append(dict(j=j, H=n.bit_length() - 1, t=t, A=A, C=str(C), y=str(y)))
        n = y
        if n < x:
            return (j, out)
    return (None, out)

def radical_floor(T, A, scale):
    return isqrt(3 ** T * scale ** 2 // (1 << A))

def reference_violation(h, J):
    scale = 1 << 48
    native_lower = 0
    native_xs = []
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        z, k = (x, 0)
        for _ in range(h):
            if z & 1:
                z = (3 * z + 1) // 2
                k += 1
            else:
                z //= 2
        terms = orbit_terms(h, k, z, 1, J)
        if len(terms) == J:
            T, A, _ = terms[-1]
            native_lower += radical_floor(T, A, scale)
            native_xs.append(x)
    reference_upper = 0
    reference_terms = 0
    for k in range(1, h + 1):
        P = 3 ** k
        factor = comb(h - 1, k - 1) * 3 ** (h - k)
        for z in range(P, 2 * P):
            terms = orbit_terms(h, k, z, 1, J)
            if len(terms) == J:
                T, A, _ = terms[-1]
                reference_upper += factor * (radical_floor(T, A, scale) + 1)
                reference_terms += 1
    require(native_lower * 3 ** h > reference_upper, 'exact evidence obligation failed')
    ratio = F(native_lower * 3 ** h, reference_upper)
    expected = {(4, 5): (2, F('3.9298019312')),
                (12, 2): (117, F('1.1822902962'))}
    if (h, J) in expected:
        count, bound = expected[h, J]
        require(len(native_xs) == count and ratio > bound,
                'retained complete killed-reference certificate')
    return dict(h=h, J=J, scale=str(scale), native_lower=str(native_lower), reference_upper_numerator=str(reference_upper), reference_upper_denominator=str(3 ** h), ratio_lower=float(F(native_lower * 3 ** h, reference_upper)), native_sources=native_xs, reference_terms=reference_terms)

def retained_checks():
    originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, (1 << 3000) - 1, 4934522710657]
    expected = [7, 8, 12, 3, 3, 4, 14]
    out = []
    for x, want in zip(originals, expected):
        j, rows = orbit(x)
        require(j == want, 'exact evidence obligation failed')
        out.append(dict(x=str(x) if x.bit_length() < 500 else '2^3000-1', first_descent=j))
    for x, want in ((12235060455, 14), (14500812391, 14), (493122600554790303, 16)):
        j, rows = orbit(x)
        require(j == want, 'exact evidence obligation failed')
        out.append(dict(x=str(x), first_descent=j))
        if want == 14:
            require(rows[10]['y'] == '406500138511', 'exact evidence obligation failed')
            require(rows[11]['y'] == '2819257528297', 'exact evidence obligation failed')
    controls = []
    for q, sigma, x in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)):
        j, rows = orbit(x, 32, q, sigma)
        require(j is None, 'exact evidence obligation failed')
        controls.append(dict(q=q, sigma=sigma, x=x, endpoints=[r['y'] for r in rows[:6]]))
    return (out, controls)

def relative_violation():
    x = 95592191
    j, rows = orbit(x)
    require(j == 13, 'exact evidence obligation failed')
    u, v = (int(rows[10]['y']), int(rows[11]['y']))
    c = F(7, 3) * F(29, 30) ** 26
    require(F(v) > c * c * u, 'exact evidence obligation failed')
    census = replay_census(26, Path(sys.argv[1]).parent)
    require(census['N'][11:14] == [1, 1, 0], 'exact evidence obligation failed')
    require(census['argmax'] == x and census['capped'] == 0, 'exact evidence obligation failed')
    return dict(x=x, h=26, j=11, yj=u, yj1=v, exact_squared_ratio=str(F(v) / (c * c * u)), rows=rows)

def empty_dyadic_cells():
    rows = []
    for r in (1, 2, 3, 8, 32, 100, 1000):
        x = 4 ** r + 1
        n, t, A, C = block(x)
        z = 3 ** r + 1
        a = (z & -z).bit_length() - 1
        require(n == z >> a and t == r and (A == 2 * r + a) and (n < x), 'exact evidence obligation failed')
        rows.append(dict(r=r, t=t, A=A, endpoint_bits=n.bit_length()))
    return rows

def reference_atom(h):
    k = (h + 5) * 100 // 159
    while 3 ** k < 1 << h + 5:
        k += 1
    while 3 ** (k - 1) >= 1 << h + 5:
        k -= 1
    P = 3 ** k
    a = (P.bit_length() - 1) // 2 * 2
    y = ((1 << a) - 1) // 3
    v = 0
    while y << v < P:
        v += 1
    z = y << v
    require(k <= h and 2 <= v <= 4 and (P <= z < 2 * P), 'exact evidence obligation failed')
    require(P >= 1 << h + v, 'exact evidence obligation failed')
    require(tail(z, 1) == (y, 0, v), 'exact evidence obligation failed')
    require(3 * y + 1 == 1 << a and a > y.bit_length() - 1, 'exact evidence obligation failed')
    require(3 * z + (1 << v) < 7 * P, 'exact evidence obligation failed')
    N = comb(h - 1, k - 1)
    left = 3 ** 65 * N * N * 30 ** (64 * h)
    right = P * (1 << 3 * h + v + a - 2) * 7 ** 64 * 29 ** (64 * h)
    return dict(h=h, k=k, a=a, v=v, z_bits=z.bit_length(), atom_exceeds_AW32=left > right, squared_ratio_lower_power_of_two=left.bit_length() - right.bit_length() - 1)

def main():
    require(3 ** 79 > 1 << 125, 'exact evidence obligation failed')
    require(125 ** 1000 > (1 << 949) * 79 ** 632 * 46 ** 368, 'exact evidence obligation failed')
    require(30 ** 1250 > (1 << 61) * 29 ** 1250, 'exact evidence obligation failed')
    require(7 ** 4 < 32 * 3 ** 4, 'exact evidence obligation failed')
    require(16 ** 16 > 2 * 15 ** 16, 'exact evidence obligation failed')
    require(2 ** 9 * 4 ** 8 < 9 ** 8, 'exact evidence obligation failed')
    originals, controls = retained_checks()
    data = dict(originals=originals, controls=controls, relative=relative_violation(), cells=empty_dyadic_cells(), killed_reference_failures=[reference_violation(4, 5), reference_violation(12, 2)], loose_reference_atoms=[reference_atom(h) for h in (32, 1024, 4096, 8192)])
    require(data['loose_reference_atoms'][-1]['atom_exceeds_AW32'], 'exact evidence obligation failed')
    for row, power in zip(data['loose_reference_atoms'][-2:], (14, 137)):
        require(row['atom_exceeds_AW32'] and row['squared_ratio_lower_power_of_two'] >= power,
                'retained loose-reference atom certificate')
    Path(sys.argv[1]).write_text(json.dumps(data, indent=2))
    print('PASS controls, seven sources, complete h26 relative failure,')
    print('empty dyadic cells, exact killed-reference failures, loose-reference atom')
    for row in data['killed_reference_failures']:
        print('KILLED', row['h'], row['J'], len(row['native_sources']), row['ratio_lower'])
    for row in data['loose_reference_atoms']:
        print('LOOSE', row)
if __name__ == '__main__':
    main()
