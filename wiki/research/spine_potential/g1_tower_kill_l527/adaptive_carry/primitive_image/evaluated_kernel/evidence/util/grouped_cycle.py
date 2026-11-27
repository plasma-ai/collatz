from exact import require
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
from flint import fmpz_mat

def v2(x):
    require(x != 0, 'valuation of zero')
    return (abs(x.numerator) & -abs(x.numerator)).bit_length() - 1

def moment(j):
    return F(2 ** (j * j) * (4 ** (j + 1) - 3 ** (j + 1)), 3 ** (j * (j + 3) // 2))

def odd_control(multiplier):
    q = F(2, multiplier)
    ee = lambda k: k * (k + 1) // 2 + k // 2 * ((k + 1) // 2)
    mat = []
    for i in range(2):
        row = [q ** ee(1 + i + j) for j in range(3)]
        den = lcm(*(x.denominator for x in row))
        mat.append([int(x * den) for x in row])
    h = fmpz_mat(mat).transpose().hnf()
    delta = abs(int(h[0, 0] * h[1, 1]))
    for p in (2, multiplier):
        while delta % p == 0:
            delta //= p
    return dict(multiplier=multiplier, prime_to_2a_divisor=delta)

def run():
    rows = []
    for N in (3, 4, 6, 8, 10, 12):
        c = N - 2
        phi = [moment(j) for j in range(N + c + 1)]
        require(all((v2(x) == j * j for j, x in enumerate(phi))), 'convex valuations')
        mat = []
        for k in range(N + 1, N + c + 1):
            fractions = [phi[k - i] for i in range(N + 1)]
            den = lcm(*(x.denominator for x in fractions))
            values = [int(x * den) for x in fractions]
            g = gcd(*values)
            mat.append([x // g for x in values])
        hm, tr = fmpz_mat(mat).transpose().hnf(transform=True)
        require(tr * fmpz_mat(mat).transpose() == hm, 'kernel transform')
        kernel = [[int(x) for x in r] for r in tr.tolist()[c:]]
        require(all((not x for r in hm.tolist()[c:] for x in r)), 'exact kernel')
        image = []
        for b in kernel:
            u = sum((b[i] * 2 ** i for i in range(N + 1)))
            v = -sum((sum((b[i] * phi[k - i] for i in range(k + 1))) * 2 ** k for k in range(N + 1)))
            image.append((F(u), v))
        den = lcm(*(x.denominator for pair in image for x in pair))
        integral = fmpz_mat([[int(x * den) for x in pair] for pair in image])
        h = integral.hnf()
        basis = fmpz_mat([r for r in h.tolist() if any(r)])
        require(basis.nrows() == 2, 'image rank')
        P = N + c + 1 + (c + 1) ** 3 - c ** 3
        require(v2(F(abs(int(basis.det())))) == P, 'general convex frontier determinant')
        vals = [int(v) - 3 * int(u) for u, v in basis.tolist()]
        require(min((v2(F(x)) if x else 10 ** 9 for x in vals)) == P, 'actual rational source frontier')
        short = basis.lll(gram='exact')
        forms = []
        for u, v in short.tolist():
            u, v = (int(u), int(v))
            g = gcd(u, v)
            u //= g
            v //= g
            a, b = (-3 * u, -3 * u + 2 * v)
            gg = gcd(a, b)
            a //= gg
            b //= gg
            value = a + b
            forms.append(dict(U=str(u), V=str(v), A=str(a), B=str(b), value_at_one=str(value), root=str(F(-b, a)) if a else None, valuation=None if not value else v2(F(value)), norm=str(abs(a) + abs(b))))
            if value:
                require(2 ** v2(F(value)) <= abs(a) + abs(b), 'integer ceiling')
        rows.append(dict(N=N, c=c, P=P, source=-3, original_seed=1, forms=forms))
        pass
    controls = [odd_control(3), odd_control(5)]
    require([x['prime_to_2a_divisor'] for x in controls] == [1, 3], 'multiplier control')
    result = dict(grouped_cycle=rows, odd_controls=controls)
    pass
    return result
