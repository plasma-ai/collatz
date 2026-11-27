"""Replay the frozen rational phase-three covariance witness, without a solver."""
from pathlib import Path
import sys
from fractions import Fraction as Q
import json

def require(test, label):
    if not test:
        raise AssertionError(label)
HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
data = json.loads((HERE.parent / 'assets' / 'phase3_certificate.json').read_text())
q = 3
d = 10
t = 6
require(len(data['edges']) == len(data['weights']) == 34, 'certificate coverage')
require(len(set(tuple(edge) for edge in data['edges'])) == 34, 'distinct native edges')
require(all(len(edge)==2 and all(type(n) is int and n>0 for n in edge) for edge in data['edges']), 'integer edge domain')

def phi(n):
    z = [1, 0, 1, 0, 0, 0, 0, 0, 0, 0]
    for bit in bin(n)[3:]:
        if bit == '1':
            z[t] += 1
        else:
            z[1] += 1
            z[3:6] = [z[5], z[3], z[4]]
            z[4] += z[2]
            z[2] = 0
            z[7:10] = [z[9], z[7], z[8]]
            z[8] += z[t]
            z[t] = 0
    return z

def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
moment = [[Q(0) for _ in range(d)] for _ in range(d)]
linear = [Q(0) for _ in range(d)]
length = Q(0)
for (n, m), weight in zip(data['edges'], data['weights']):
    w = Q(weight)
    require(w > 0 and n >= 2 and (step(n) == m), 'w > 0 and n >= 2 and (step(n) == m)')
    x, y = (phi(n), phi(m))
    require(n.bit_length() - 1 == x[1] + sum(x[6:]), 'n.bit_length() - 1 == x[1] + sum(x[6:])')
    require(m.bit_length() - 1 == y[1] + sum(y[6:]), 'm.bit_length() - 1 == y[1] + sum(y[6:])')
    for i in range(d):
        linear[i] += w * (y[i] - x[i])
        for j in range(d):
            moment[i][j] += w * (y[i] * y[j] - x[i] * x[j])
    length += w * (m.bit_length() - n.bit_length())
require(linear == [0] * d and length == 0, 'linear == [0] * d and length == 0')
require(moment == [[Q(int(i == j == t)) for j in range(d)] for i in range(d)], 'moment == [[Q(int(i == j == t)) for j in range(d)] for i in range(d)]')

def monomial(j):
    r = [Q(0)] * 4
    r[0 if j == 0 else 1 + (j - 1) % 3] = 1
    return r

def plus(a, b):
    return [x + y for x, y in zip(a, b)]

def scale(c, a):
    return [c * x for x in a]
total = [Q(0)] * 4
for j in range(1, 4):
    total = plus(total, monomial(j))
for n in range(1, 4097):
    f = phi(n)
    Z = f[1]
    s_poly = monomial(0)
    c_poly = [Q(0)] * 4
    v_poly = [Q(0)] * 4

    def times_x(a):
        return [Q(0), a[0] + a[3], a[1], a[2]]
    for bit in bin(n)[3:]:
        if bit == '1':
            v_poly = plus(v_poly, monomial(0))
        else:
            s_poly = times_x(s_poly)
            c_poly = plus(times_x(c_poly), monomial(0))
            v_poly = times_x(v_poly)
    expected_s = scale(f[2], monomial(0))
    expected_c = scale(Q(Z, 3), total)
    for r in range(3):
        rr = r if r else 3
        expected_s = plus(expected_s, scale(f[3 + r], monomial(rr)))
        phase = monomial(0)
        for j in range(1, rr):
            phase = plus(phase, monomial(j))
        phase = plus(phase, scale(Q(-rr, 3), total))
        expected_c = plus(expected_c, scale(f[3 + r], phase))
    expected_v = scale(f[t], monomial(0))
    for r in range(3):
        expected_v = plus(expected_v, scale(f[7 + r], monomial(r if r else 3)))
    require((s_poly, c_poly, v_poly) == (expected_s, expected_c, expected_v), '(s_poly, c_poly, v_poly) == (expected_s, expected_c, expected_v)')
out = dict(edges=len(data['edges']), exact_positive_weights=True, first_moments_zero=True, second_moment='e_trailing e_trailing^T', quotient_ring_interfaces=4096, scope='Author exact replay. Weakness forces ||v||^2<=0 for F^4=F; no L529 conclusion.')
(OUT / 'phase3_certificate_check.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
