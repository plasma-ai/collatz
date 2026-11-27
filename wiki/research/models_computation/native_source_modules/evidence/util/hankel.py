"""Source-affine normalized Hankel determinant and its unavoidable content."""
from .checks import require
from fractions import Fraction as F
import math
from flint import fmpq, fmpq_mat, fmpz_mat
from .lattices import normalize
from .modules import v2

def matrix(rows):
    return fmpq_mat([[fmpq(x.numerator, x.denominator) for x in row] for row in rows])

def one(source, a, b, n):
    yy, ff, odds = normalize(source, a, b, 2 * n - 1)
    s = [2 ** j * y - source for j, y in enumerate(yy)]
    H = [[s[i + j + 1] for j in range(n)] for i in range(n)]
    Bq = F(str(matrix(H).det()))
    Aq = F(str(matrix([[x + 1 for x in row] for row in H]).det())) - Bq
    D = math.lcm(Aq.denominator, Bq.denominator)
    require('D % 2', D % 2)
    A, B = (int(D * Aq), int(D * Bq))
    native_matrix = matrix([[yy[i + j + 1] for j in range(n)] for i in range(n)])
    delta = F(str(native_matrix.det()))
    states = [int(y * a ** o) for y, o in zip(yy, odds)]
    parity_hankel = fmpz_mat([[states[i + j + 1] % 2 for j in range(n)] for i in range(n)])
    unit_mod2 = int(parity_hankel.det()) % 2
    require('unit_mod2 == delta.numerator % 2', unit_mod2 == delta.numerator % 2)
    value = A * source + B
    require('value == D * (1 << n * n) * delta', value == D * (1 << n * n) * delta)
    require('value % (1 << n * n) == 0', value % (1 << n * n) == 0)
    floor = (n - 1) ** 2
    require('A % (1 << floor) == B % (1 << floor) == 0', A % (1 << floor) == B % (1 << floor) == 0)
    g = math.gcd(A, B)
    result = dict(source=source, map=[a, b], n=n, normal=bool(delta), denominator=str(D), raw_pair=[str(A), str(B)], raw_value=str(value), source_affine=True, raw_precision=n * n, forced_content_precision=floor, parity_determinant_mod2=unit_mod2)
    if delta:
        vv = fmpq_mat([[2 ** (n - 1 - i)] for i in range(n)])
        q = F(str((vv.transpose() * native_matrix.inv() * vv)[0, 0])) * delta
        require('A == D * (1 << floor) * q', A == D * (1 << floor) * q)
        require('B == D * (1 << floor) * ((1 << 2 * n - 1) * delta - source * q)', B == D * (1 << floor) * ((1 << 2 * n - 1) * delta - source * q))
        result['cofactor_Q'] = str(q)
        R = q / delta
        p, qden = (R.numerator, R.denominator)
        c = min(v2(p), 2 * n - 1) if p else 2 * n - 1
        reduced_pair = [p // (1 << c), ((1 << 2 * n - 1) * qden - source * p) // (1 << c)]
        require('math.gcd(*reduced_pair) == 1', math.gcd(*reduced_pair) == 1)
        HH = []
        for i in range(n):
            row = yy[i + 1:i + n + 1]
            dd = math.lcm(*(x.denominator for x in row))
            require('dd % 2', dd % 2)
            HH.append([int(dd * x) for x in row])
        SNF = fmpz_mat(HH).snf()
        smith = [v2(int(SNF[i, i])) for i in range(n)]
        require('sum(smith) == v2(delta.numerator)', sum(smith) == v2(delta.numerator))
        require('v2(qden) <= max(smith)', v2(qden) <= max(smith))
        result.update(inverse_scalar=str(R), inverse_pair=list(map(str, reduced_pair)), inverse_denominator_v2=v2(qden), inverse_denominator_odd=str(qden // (1 << v2(qden))), smith_v2=smith)
    if g:
        u, v = (A // g, B // g)
        K = n * n - v2(g)
        require('K <= 2 * n - 1', K <= 2 * n - 1)
        result.update(content=str(g), content_v2=v2(g), K=K, primitive_pair=[str(u), str(v)], value=str(u * source + v), bill=str(source * abs(u) + abs(v)), excess=math.log2(source * abs(u) + abs(v)) - K)
        if value:
            require('v2(u * source + v) >= K', v2(u * source + v) >= K)
            tau = v2(delta.numerator) - v2(delta.denominator)
            require('tau >= 0', tau >= 0)
            exact_K = K + tau
            require('v2(u * source + v) == exact_K', v2(u * source + v) == exact_K)
            require('source * abs(u) + abs(v) >= 1 << exact_K', source * abs(u) + abs(v) >= 1 << exact_K)
            result.update(determinant_v2=tau, actual_valuation=exact_K, actual_excess=math.log2(source * abs(u) + abs(v)) - exact_K)
            require('[u, v] == reduced_pair or [u, v] == [-x for x in reduced_pair]', [u, v] == reduced_pair or [u, v] == [-x for x in reduced_pair])
            require('exact_K == 2 * n - 1 + v2(qden) - c', exact_K == 2 * n - 1 + v2(qden) - c)
    return result
