"""Exact Fourier-polynomial ranks and closed source-interval tests."""
from flint import nmod_poly
from common import ck, order

def phase_rank(a, p, d=1):
    m = order(a, p)
    H = 3 * m
    eps = (-1) ** (m + 1)
    q = a * pow(2, -1, p) % p
    if pow(2, H, p) == eps % p:
        return {'a': a, 'p': p, 'm': m, 'resonant': True}
    w = 0
    for j in range(1, H + 1):
        w = (pow(q, d + (j + 2) // 3, p) * w - pow(2, j, p)) % p
    w0 = w * pow((pow(2, H, p) - eps) % p, -1, p) % p
    aa = [1]
    bb = [w0]
    w = w0
    for j in range(1, H):
        u = pow(q, d + (j + 2) // 3, p)
        aa.append(u * aa[-1] % p)
        w = (u * w - pow(2, j, p)) % p
        bb.append(w * pow(pow(2, j, p), -1, p) % p)
    A = nmod_poly(aa, p)
    B = nmod_poly(bb, p)
    GA = A.gcd(nmod_poly([-eps] + [0] * (H - 1) + [1], p))
    GB = B.gcd(nmod_poly([-1] + [0] * (H - 1) + [1], p))
    return {'a': a, 'p': p, 'm': m, 'H': H, 'hom_zero_modes': GA.degree(), 'part_zero_modes': GB.degree(), 'hom_zero_poly': str(GA), 'part_zero_poly': str(GB), 'part_zero_coefficients': [int(GB[i]) for i in range(GB.degree()+1)]}

def add(v, w, p):
    return ((v[0] + w[0]) % p, (v[1] + w[1]) % p)

def scale(v, k, p):
    return (v[0] * k % p, v[1] * k % p)

def mul(v, w, p):
    return ((v[0] * w[0] - v[1] * w[1]) % p, (v[0] * w[1] + v[1] * w[0] - v[1] * w[1]) % p)

def zero_mult(v, p):
    if p % 3 == 2:
        return 2 if v == (0, 0) else 0
    roots = []
    for z in range(2, p):
        if (z * z + z + 1) % p == 0:
            roots.append(z)
    return sum(((v[0] + v[1] * z) % p == 0 for z in roots))

def polys(x, p, mult=3):
    kappa = 54 * mult * pow((mult - 2) ** 2, -1, p) % p
    P = lambda z: (z ** 3 + kappa * z + kappa) % p
    Q = lambda z: (mult * mult * (1 - z + z * z) ** 3 - 2 * mult * (1 + z) ** 3 * (2 - 3 * z - 3 * z * z + 2 * z ** 3) + 4 * (1 + z) ** 6) % p
    return {'J0': pow(x, 6, p) * P((x + 1) * pow(x, -2, p) % p) % p, 'J1': pow(x, 3, p) * P((x + pow(x, -1, p)) % p) % p, 'J2': P((x * x + x) % p), 'Q1': Q(x), 'Q2': Q(x * x % p)}

def predict(p, mult=3):
    m = order(mult, p)
    if m < 4 or m % 3 == 0:
        return None
    eps = (-1) ** (m + 1)
    t = pow(2, m, p)
    x = eps * t % p
    if pow(x, 3, p) == 1:
        return None
    a = pow(3, -1, m)
    b = 2 * a % m
    u = pow(mult * pow(2, -1, p) % p, a, p)
    C = (1 + u + pow(u, -1, p)) * pow(3, -1, p) % p
    h = pow(x, -3, p)
    SA = (x * x if m % 3 == 1 else x) * C % p
    SB = (x if m % 3 == 1 else x * x) * C % p
    early, late = (SA, SB) if a < b else (SB, SA)
    lengths = [min(a, b), abs(a - b), m - max(a, b)]
    nums = [(1 + h * (SA + SB)) % p, (1 + early + h * late) % p, (1 + SA + SB) % p]
    zero0 = sum((L for L, z in zip(lengths, nums) if z == 0))
    Z = (0, 1)
    Z2 = (p - 1, p - 1)
    A = add((1, 0), add(scale(Z, u, p), scale(Z2, u * u, p), p), p)
    B = add((1, 0), add(scale(Z2, u, p), scale(Z, u * u, p), p), p)
    SA = scale(A, x * x if m % 3 == 1 else x, p)
    SB = scale(B, x if m % 3 == 1 else x * x, p)
    early, late = (SA, SB) if a < b else (SB, SA)
    outer = zero_mult(add(SA, SB, p), p)
    inner = zero_mult(add(early, scale(late, h, p), p), p)
    zeros = zero0 + (m - abs(a - b)) * outer + abs(a - b) * inner
    return {'mult': mult, 'p': p, 'm': m, 'a': a, 'b': b, 'u': u, 'x': x, 'orbit0_zero_lengths': [L for L, z in zip(lengths, nums) if z == 0], 'primitive_outer_zero_count': outer, 'primitive_inner_zero_count': inner, 'predicted_zeros': zeros, 'polynomial_residues': polys(x, p, mult)}
