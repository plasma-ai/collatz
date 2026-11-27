from checks import require
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json

def main():
    p, q, source = (3, 2, 2)
    R = p - q
    lam = F(p, q)
    gamma = (27, 24, -25, 4, 45, -74, 15, -14, 8, 0, 0, 0, 0)
    L, T = (3, 12)
    w = [source]
    s = []
    for i in range(T + L + 2):
        bit = w[-1] % 2
        s.append(bit)
        require((p * w[-1] - R * bit) % q == 0, '(p * w[-1] - R * bit) % q == 0')
        w.append((p * w[-1] - R * bit) // q)
        require(w[-1] > w[-2] > 1, 'w[-1] > w[-2] > 1')
    cs = [sum((g * w[i + j] * s[i + j] for i, g in enumerate(gamma))) for j in range(L)]
    ts = [sum((g * s[i + j] for i, g in enumerate(gamma))) for j in range(L)]
    require(len(set(cs)) == len(set(ts)) == 1, 'len(set(cs)) == len(set(ts)) == 1')
    Ns = [(p + q) * sum((g * w[i + j] ** 2 for i, g in enumerate(gamma))) - 2 * p * cs[0] + R * ts[0] for j in range(L + 1)]
    require(all((q ** 2 * Ns[j + 1] == p ** 2 * Ns[j] for j in range(L))), 'all((q ** 2 * Ns[j + 1] == p ** 2 * Ns[j] for j in range(L)))')
    b = [F(0)]
    for bit in s:
        b.append(lam * b[-1] - F(R * bit, q))
    require(all((lam ** i * source + b[i] == w[i] for i in range(len(w)))), 'all((lam ** i * source + b[i] == w[i] for i in range(len(w))))')
    quad = (p + q) * sum((g * lam ** (2 * i) for i, g in enumerate(gamma)))
    A = 2 * sum((g * lam ** i * ((p + q) * w[i] - p * s[i]) for i, g in enumerate(gamma)))
    B = sum((g * ((p + q) * b[i] ** 2 - 2 * p * s[i] * b[i] + R * s[i]) for i, g in enumerate(gamma)))
    N = (p + q) * sum((g * w[i] ** 2 for i, g in enumerate(gamma))) - 2 * p * cs[0] + R * ts[0]
    require(quad == 0 and A == -F(45, 8) and (B == F(45, 4)), 'quad == 0 and A == -F(45, 8) and (B == F(45, 4))')
    require(N == A * source + B == 0, 'N == A * source + B == 0')
    D = lcm(A.denominator, B.denominator)
    content = reduce(gcd, (abs(int(D * A)), abs(int(D * B))))
    primitive = (int(D * A) // content, int(D * B) // content)
    require(D == 8 and content == 45 and (primitive == (-1, 2)), 'D == 8 and content == 45 and (primitive == (-1, 2))')
    require(primitive[0] * source + primitive[1] == 0, 'primitive[0] * source + primitive[1] == 0')
    require(F(-primitive[0] * source, primitive[1]) == 1, 'F(-primitive[0] * source, primitive[1]) == 1')
    result = dict(source=source, p=p, q=q, L=L, T=T, gamma=gamma, native_prefix=w, c=cs[0], t=ts[0], polynomial=[str(A), str(B)], denominator=D, content=content, primitive=primitive, primitive_formal_precision=2 * L + 3, scalar_value=N, failed_logarithmic_form_hypothesis='The ratio is exactly one, so the logarithmic form is zero.', scope='Exact fixed positive 3/2 control; no native GE exclusion or useful lift theorem.')
    return result
