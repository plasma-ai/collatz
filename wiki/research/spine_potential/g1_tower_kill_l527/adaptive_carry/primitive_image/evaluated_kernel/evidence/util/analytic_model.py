from exact import require
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
from flint import fmpz_mat

def vp(x, p):
    require(x != 0, 'valuation of zero')
    ans = 0
    n, d = (abs(x.numerator), x.denominator)
    while n % p == 0:
        n //= p
        ans += 1
    while d % p == 0:
        d //= p
        ans -= 1
    return ans

def run():
    C = 2 ** 14
    z = F(4, 3)
    partials = [F(1)]
    moments = [F(1)]
    units = [1]
    for j in range(1, 45):
        A = (j + 1) * (j + 3)
        B = j * (j + 1)
        delta = F(2 ** A, 3 ** B)
        low = C * (1 - F(1, 2 ** j))
        high = C * (1 - F(1, 2 ** (j + 1)))
        require(6 * delta < high - low, 'interval contains every residue class')
        threshold = ((low + 39) / delta - 1) / 6
        k = 1 + 6 * (threshold.numerator // threshold.denominator + 1)
        value = -39 + delta * k
        require(low < value < high and value > partials[-1], 'positive monotone partial sum')
        require(vp(value + 39, 2) == A, 'prescribed two-adic limit')
        f = (value - partials[-1]) / z ** j
        unit = f / F(2, 3) ** (j * j)
        require(unit.denominator == 1 and unit > 0 and (gcd(unit.numerator, 6) == 1), 'positive unit')
        require(vp(f, 2) == j * j and vp(f, 3) == -j * j, 'two-place convex valuations')
        if j >= 2:
            require(f <= F(3 * C, 2) * F(3, 8) ** j, 'analytic coefficient bound')
        moments.append(f)
        partials.append(value)
        units.append(unit.numerator)
    rows = []
    for N in (3, 4, 6, 8, 10, 12):
        c = N - 2
        eq = []
        for k in range(N + 1, N + c + 1):
            rr = [moments[k - i] for i in range(N + 1)]
            den = lcm(*(x.denominator for x in rr))
            rr = [int(x * den) for x in rr]
            g = gcd(*rr)
            eq.append([x // g for x in rr])
        matrix = fmpz_mat(eq).transpose()
        h, t = matrix.hnf(transform=True)
        require(t * matrix == h, 'kernel transform')
        require(all((not x for rr in h.tolist()[c:] for x in rr)), 'kernel zeros')
        kernel = [[int(x) for x in rr] for rr in t.tolist()[c:]]
        image = []
        for b in kernel:
            u = sum((b[i] * z ** i for i in range(N + 1)))
            v = -sum((sum((b[i] * moments[k - i] for i in range(k + 1))) * z ** k for k in range(N + 1)))
            image.append((u, v))
        den = lcm(*(x.denominator for rr in image for x in rr))
        require(den == 3 ** (N + 4), 'exact three-primary denominator')
        h = fmpz_mat([[int(x * den) for x in rr] for rr in image]).hnf()
        basis = fmpz_mat([rr for rr in h.tolist() if any(rr)])
        require(basis.nrows() == 2, 'image rank')
        determinant = F(abs(int(basis.det())))
        P = 2 * (N + c + 1) + (c + 1) ** 3 - c ** 3
        require(vp(determinant, 2) == P and vp(determinant, 3) == 4, 'two/three indices')
        evaluations = [int(v) - 39 * int(u) for u, v in basis.tolist()]
        require(min((vp(F(x), 2) if x else 10 ** 9 for x in evaluations)) == P, 'source frontier')
        forms = []
        for u, v in basis.lll(gram='exact').tolist():
            u, v = (int(u), int(v))
            g = gcd(u, v)
            u //= g
            v //= g
            a, b = (-3 * u, -3 * u + 2 * v)
            g = gcd(a, b)
            a //= g
            b //= g
            value = 25 * a + b
            if value:
                require(2 ** vp(F(value), 2) <= 25 * (abs(a) + abs(b)), 'positive-integer ceiling')
            forms.append(dict(A=str(a), B=str(b), value_at_25=str(value), root=str(F(-b, a)) if a else None))
        row = dict(N=N, c=c, P=P, denominator_v3=N + 4, source=-39, original_seed=25, not_an_orbit_word=True, forms=forms)
        rows.append(row)
        pass
    result = dict(real_value=C, two_adic_value=-39, original_seed=25, units_first_12=[str(x) for x in units[:12]], coefficient_checks=44, kernel_checks=rows, not_an_orbit_word=True)
    return rows
