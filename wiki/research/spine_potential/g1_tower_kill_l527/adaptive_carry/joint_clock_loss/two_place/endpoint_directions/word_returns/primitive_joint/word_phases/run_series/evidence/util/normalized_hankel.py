"""Exact normalized Hankel and source-congruence tests.

The kernel is v_j=F_j/2^sigma_j. Row denominators are cleared before
interpolation, then the entire coefficient content is removed. For the
actual finite word M=r (mod 2^K), the fixed divisor of P(r+2^K t) is
computed exactly using its Newton coefficients. This charges every word
letter and works on the single original M; it is not a new free source.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json, math, sys
from nonlinear_hankel import det, interpolate, schedules, v2int
sys.set_int_max_str_digits(0)

def value(P, x):
    z = 0
    for a in P[::-1]:
        z = z * x + a
    return z

def shifted(P, r):
    return [sum((P[k] * math.comb(k, j) * r ** (k - j) for k in range(j, len(P)))) for j in range(len(P))]

def uniform_valuation(P, r, K):
    values = [value(P, r + (1 << K) * t) for t in range(len(P))]
    newton = []
    while values:
        newton.append(values[0])
        values = [y - x for x, y in zip(values, values[1:])]
    return (min((v2int(x) for x in newton if x)), newton)

def test(runs, n, normalize=True, base=3, toll=1):
    d0 = runs[0]
    sig = 0
    tau = 0
    AA = []
    BB = []
    ss = []
    vv = []
    for j in range(2 * n - 1):
        d = runs[j]
        sig += d
        tau = base ** d * tau + toll * (1 << j + sig - d0)
        AA.append(base ** sig)
        BB.append(tau)
        ss.append(sig)
        vv.append(j + 1 + sig + runs[j + 1] - d0)
    rowexp = [ss[i + n - 1] for i in range(n)] if normalize else [0] * n

    def entry(i, j, x):
        q = i + j
        e = rowexp[i] - ss[q] if normalize else 0
        require(e >= 0, 'normalized_hankel: e >= 0')
        return AA[q] * x + BB[q] << e
    vals = [det([[entry(i, j, x) for j in range(n)] for i in range(n)]) for x in range(n + 1)]
    pp = interpolate(vals)
    g = math.gcd(*pp)
    if not g:
        return {'identically_zero': True}
    P = [x // g for x in pp]
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    degree = len(P) - 1
    require(value(P, n + 2) * g == det([[entry(i, j, n + 2) for j in range(n)] for i in range(n)]), 'normalized_hankel: value(P, n + 2) * g == det([[entry(i, j, n + 2) for j in range(n)] for i in range(n)])')
    K = vv[-1] + 1
    mod = 1 << K
    r = ((1 << vv[-1]) - BB[-1]) * pow(AA[-1], -1, mod) % mod
    require(r % 2, 'normalized_hankel: r % 2')
    for A, B, V in zip(AA, BB, vv):
        require(v2int(A * r + B) == V, 'normalized_hankel: v2int(A * r + B) == V')
    v, newton = uniform_valuation(P, r, K)
    for t in range(n + 1, 2 * n + 4):
        z = value(P, r + mod * t)
        require(not z or v2int(z) >= v, 'normalized_hankel: not z or v2int(z) >= v')
    signs = {1 if z > 0 else -1 for z in shifted(P, r) if z}
    nonzero = value(P, r) != 0 and len(signs) == 1
    H = sum(map(abs, P))
    godd = g >> v2int(g)
    g3 = 0
    while godd % 3 == 0:
        godd //= 3
        g3 += 1
    return {'degree': degree, 'source_modulus_bits': K, 'least_source': str(r), 'log2_least_source': round(math.log2(r), 6), 'v2_fixed_divisor': v, 'log2_L1_height': round(math.log2(H), 6), 'margin_per_degree': round((v - math.log2(H)) / max(1, degree), 6), 'positive_class_nonvanishing': nonzero, 'coefficient_content_v2': v2int(g), 'coefficient_content_v3': g3, 'coefficient_content_out6_bits': godd.bit_length(), 'coefficients': [str(x) for x in P]}

def main():
    out = []
    sch = schedules(T=600)
    for name in ('AP slope 1', 'Sturmian slope 3/2', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt'):
        for n in (2, 4, 6, 8, 10, 12):
            for normalize in (False, True):
                row = {'schedule': name, 'n': n, 'normalized': normalize, **test(sch[name], n, normalize)}
                out.append(row)
                print(name, n, normalize, {k: row.get(k) for k in ('margin_per_degree', 'positive_class_nonvanishing', 'v2_fixed_divisor', 'log2_L1_height')}, flush=True)
                (OUT / 'normalized_hankel.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
