"""Normalized Hankel on index sets I (sparse/decimated), full price paid.

Same accounting as normalized_hankel.test, but entries v_(i_a+i_b)
for an index set I. Source modulus is taken at the last used prefix
h=2*max(I). Finite diagnostic only.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json, math, sys
from normalized_hankel import value, shifted, uniform_valuation
from nonlinear_hankel import det, interpolate, v2int
sys.set_int_max_str_digits(0)

def test_I(runs, I, base=3, toll=1):
    n = len(I)
    h = 2 * I[-1]
    d0 = runs[0]
    sig = 0
    tau = 0
    AA = []
    BB = []
    ss = []
    vv = []
    for j in range(h + 1):
        d = runs[j]
        sig += d
        tau = base ** d * tau + toll * (1 << j + sig - d0)
        AA.append(base ** sig)
        BB.append(tau)
        ss.append(sig)
        vv.append(j + 1 + sig + runs[j + 1] - d0)
    rowexp = [ss[I[a] + I[-1]] for a in range(n)]

    def entry(a, b, x):
        q = I[a] + I[b]
        e = rowexp[a] - ss[q]
        require(e >= 0, 'decimated: e >= 0')
        return AA[q] * x + BB[q] << e
    vals = [det([[entry(a, b, x) for b in range(n)] for a in range(n)]) for x in range(n + 1)]
    pp = interpolate(vals)
    g = math.gcd(*pp)
    if not g:
        return {'identically_zero': True}
    P = [x // g for x in pp]
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    degree = len(P) - 1
    K = vv[-1] + 1
    mod = 1 << K
    r = ((1 << vv[-1]) - BB[-1]) * pow(AA[-1], -1, mod) % mod
    for A, B, V in zip(AA, BB, vv):
        require(v2int(A * r + B) == V, 'decimated: v2int(A * r + B) == V')
    v, _ = uniform_valuation(P, r, K)
    signs = {1 if z > 0 else -1 for z in shifted(P, r) if z}
    H = sum(map(abs, P))
    return {'coefficients': list(map(str, P)), 'least_source': str(r), 'K': K, 'content': str(g), 'degree': degree, 'v2_fixed_divisor': v, 'log2_L1_height': round(math.log2(H), 3), 'total_margin': round(v - math.log2(H), 3), 'margin_per_degree': round((v - math.log2(H)) / max(1, degree), 3), 'nonvanishing': value(P, r) != 0 and len(signs) == 1, 'log2_least_source': round(math.log2(r), 3)}

def main():
    out = []
    for p in (2, 3, 4, 6, 8):
        runs = [3 + l // p for l in range(2 * p * 12 + 8)]
        for n in (3, 4, 6, 8, 10):
            for label, I in (('consecutive', list(range(n))), ('decimated', [p * a for a in range(n)])):
                row = test_I(runs, I)
                row.update(p=p, n=n, kernel=label)
                out.append(row)
                print(row, flush=True)
                (OUT / 'decimated.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
