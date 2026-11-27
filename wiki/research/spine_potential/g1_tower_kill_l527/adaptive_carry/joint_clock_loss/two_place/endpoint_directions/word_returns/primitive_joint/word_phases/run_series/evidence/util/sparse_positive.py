"""Source-positive sparse Hankel repair on arbitrary deep run schedules.

Select common row/column indices so both coefficient matrices A and B
are positive definite; then det(M A+B)>0 for every positive M. All
letters up to the last index are included in the original source code.
"""
from checks import OUT, ROOT, require
from fractions import Fraction as F
from pathlib import Path
import json, math
from normalized_hankel import det, interpolate, value, uniform_valuation, schedules, v2int

def arrays(runs, base=3, toll=1):
    d0 = runs[0]
    s = 0
    t = 0
    A = []
    B = []
    ss = []
    V = []
    for j in range(len(runs) - 1):
        s += runs[j]
        t = base ** runs[j] * t + toll * (1 << j + s - d0)
        A.append(base ** s)
        B.append(t)
        ss.append(s)
        V.append(j + 1 + s + runs[j + 1] - d0)
    return (A, B, ss, V)

def matrix(AA, ss, idx):
    return [[AA[i + j] << ss[i + idx[-1]] - ss[i + j] for j in idx] for i in idx]

def calculate(runs, idx, data=None):
    A, B, ss, V = data or arrays(runs)
    n = len(idx)
    aa = matrix(A, ss, idx)
    bb = matrix(B, ss, idx)
    da = det(aa)
    db = det(bb)
    vals = [det([[aa[i][j] * x + bb[i][j] for j in range(n)] for i in range(n)]) for x in range(n + 1)]
    pp = interpolate(vals)
    g = math.gcd(*pp)
    P = [p // g for p in pp]
    require(all((p > 0 for p in P)), 'sparse_positive: all((p > 0 for p in P))')
    end = 2 * idx[-1]
    K = V[end] + 1
    mod = 1 << K
    r = ((1 << V[end]) - B[end]) * pow(A[end], -1, mod) % mod
    for j in range(end + 1):
        require(v2int(A[j] * r + B[j]) == V[j], 'sparse_positive: v2int(A[j] * r + B[j]) == V[j]')
    val, _ = uniform_valuation(P, r, K)
    H = sum(P)
    require(da > 0 and db > 0, 'sparse_positive: da > 0 and db > 0')
    require(1 << val <= H * r ** n, 'sparse_positive: 1 << val <= H * r ** n')
    return {'indices': idx[:], 'degree': n, 'v2_fixed_divisor': val, 'log2_L1_height': round(math.log2(H), 6), 'margin_per_degree': round((val - math.log2(H)) / n, 6), 'source_modulus_bits': K, 'positive_coefficients': True, 'least_source': str(r), 'coefficients': [str(p) for p in P]}

def test(runs, nmax=10):
    data = arrays(runs)
    A, B, ss, V = data
    idx = [0]
    out = []
    rejected = []
    for n in range(2, nmax + 1):
        for t in range(idx[-1] + 1, (len(A) + 1) // 2):
            trial = idx + [t]
            da = det(matrix(A, ss, trial))
            db = det(matrix(B, ss, trial))
            if da > 0 and db > 0:
                idx = trial
                break
            rejected.append({'n': n, 'candidate': t, 'signA': (da > 0) - (da < 0), 'signB': (db > 0) - (db < 0)})
        else:
            return {'incomplete': True, 'selected': idx, 'rows': out, 'rejected': rejected}
        row = calculate(runs, idx, data)
        out.append(row)
        print(n, idx, row['margin_per_degree'], flush=True)
    return {'incomplete': False, 'selected': idx, 'rows': out, 'rejected': rejected}

def main():
    out = {}
    sch = schedules(T=600)
    for name in ('AP slope 1', 'Sturmian slope 3/2', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt', 'random incr {-1,1,2}'):
        print(name, flush=True)
        out[name] = test(sch[name][:150])
        (OUT / 'sparse_positive.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
