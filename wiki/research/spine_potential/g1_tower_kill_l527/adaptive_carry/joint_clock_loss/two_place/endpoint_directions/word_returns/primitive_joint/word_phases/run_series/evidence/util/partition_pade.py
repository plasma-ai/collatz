"""Type-I Hermite-Pade on actual-word partitions, with one source coefficient.

a_s(t)=c_{I_s(t)} where the increasing I_s partition all indices.
Choose beta_{s,k} with all sums_k beta_{s,k}=B, cancel pn combined tail
coefficients, then B Psi-A=rho. All integer charges and the first omitted
index in every class enter the exact tail valuation bound.
"""
from checks import OUT, ROOT, require
from pathlib import Path
from fractions import Fraction as F
import json, math, sys
from hankel_pade import coeffs, nullvec, schedules, v2int, v2frac
sys.set_int_max_str_digits(0)

def test(runs, partition, n, m):
    p = len(partition)
    need = m + (p + 1) * n + 12
    partition = [ids[:need + 1] for ids in partition]
    c, sig = coeffs(runs[:max((max(ids) for ids in partition)) + 1])
    K = [(s, k) for s in range(p) for k in range(n + 1)]
    I = partition
    a = [[c[t] for t in ids] for ids in I]
    S = []
    for seq in a:
        acc = F(0)
        pp = []
        for z in seq:
            acc += z
            pp.append(acc)
        S.append(pp)
    R = p * n
    rows = [[a[s][k + L] for s, k in K] for L in range(m + 1, m + R + 1)]
    for j in range(1, p):
        rows.append([F(int(s == j) - int(s == 0)) for s, k in K])
    beta = nullvec(rows)
    if beta is None:
        return {'singular': True}
    require(all((sum((b * x for b, x in zip(beta, row))) == 0 for row in rows)), 'partition_pade: all((sum((b * x for b, x in zip(beta, row))) == 0 for row in rows))')
    Bs = [sum((b for (s, k), b in zip(K, beta) if s == j)) for j in range(p)]
    require(len(set(Bs)) == 1, 'partition_pade: len(set(Bs)) == 1')
    B = Bs[0]
    A = sum((b * S[s][k + m] for (s, k), b in zip(K, beta)))
    D = A.denominator
    Ai = int(D * A)
    Bi = D * B
    g = math.gcd(Ai, Bi)
    if not g:
        return {'zero_form': True}
    H = max(abs(Ai // g), abs(Bi // g))
    partial = F(0)
    for L in range(m + R + 1, min((len(ids) for ids in I)) - n - 1):
        partial += sum((b * a[s][k + L] for (s, k), b in zip(K, beta)))
        bd = min((v2int(b) + I[s][k + L + 1] + sig[I[s][k + L + 1]] for (s, k), b in zip(K, beta) if b))
        if partial and v2frac(partial) < bd:
            v = v2frac(partial) - v2int(g)
            return {'mu': round(v - math.log2(H), 3), 'floor_mu': v - H.bit_length(), 'v2_form': v, 'height_bits': H.bit_length(), 'v2g': v2int(g), 'tail_bound': bd - v2int(g), 'B_zero': B == 0, 'beta_bits': max((abs(b) for b in beta)).bit_length(), 'max_index': max((I[s][k + L + 1] for s, k in K)), 'A': str(Ai // g), 'B': str(Bi // g)}
    return {'uncertified': True}

def main():
    sch = schedules(T=600)
    out = []
    for name in ('AP slope 1', 'Sturmian slope 3/2', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt'):
        runs = sch[name]
        partitions = {'parity': [[i for i in range(len(runs) - 1) if i % 2 == j] for j in range(2)]}
        diffs = sorted(set((runs[i + 1] - runs[i] for i in range(len(runs) - 1))))
        if len(diffs) > 1:
            partitions['increment'] = [[i for i in range(len(runs) - 1) if runs[i + 1] - runs[i] == d] for d in diffs]
        for pname, I in partitions.items():
            if min(map(len, I)) < 45:
                continue
            for n in (2, 3, 4) if len(I) > 2 else (2, 3, 4, 5, 6, 8):
                for rat in (F(0), F(3, 5), F(1)):
                    m = int(rat * n)
                    ans = test(runs, I, n, m)
                    row = {'schedule': name, 'partition': pname, 'p': len(I), 'n': n, 'm': m, **ans}
                    out.append(row)
                print(name, pname, n, [(x['m'], x.get('mu'), x.get('max_index')) for x in out if x['schedule'] == name and x['partition'] == pname and (x['n'] == n)], flush=True)
                (OUT / 'partition_pade.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
