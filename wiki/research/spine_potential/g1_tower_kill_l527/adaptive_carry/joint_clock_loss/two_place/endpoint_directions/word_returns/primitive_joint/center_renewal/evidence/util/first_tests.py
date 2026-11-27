"""Exact transport edge cases and finite first tests; no infinite conclusions.

The owner entry point resolves every input relative to this file. Sympy LLL
only chooses a basis; the small dual minima use a separate exhaustive bound.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd, lcm, log2, isqrt, prod
import json
import sys

import sympy as sp

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / "packet_trees/evidence/util"))
from common import records, hist, out, v
from common import require

HERE = Path(__file__).resolve().parents[1] / 'output'


def lg(n):
    n = abs(n)
    k = max(0, n.bit_length() - 53)
    return k + log2(n >> k)


def height(q):
    return max(abs(q.numerator), q.denominator)


def val(q, p):
    require(q, 'first_tests: q')
    return v(q.numerator, p) - v(q.denominator, p)


def price(M, m, N, S, q0, q):
    L = lcm(q0.denominator, q.denominator)
    A = int((1 << N) * L * (m + q))
    B = int(3**S * L * (M + q0))
    require(A > 0 and B > 0, 'first_tests: A > 0 and B > 0')
    if A == B:
        return None
    Q = (A - B) // gcd(A, B)
    return (M + 1) * height(q0) * height(q) * out(Q), Q


def transport(words):
    stats = dict(pairs=0, edges=0, zero_targets=0, even_denominators=0,
                 ternary_cancellations=0, fully_prepaid_edges=0)
    for name, original, es in words:
        ms, ns, ss = hist(es)
        M = ms[0]
        for p in range(len(es)):
            edge = es[p]
            # The first target becomes exactly zero.  The last family has
            # arbitrarily high 2-agreement and mixed ternary denominator.
            qs = [F(edge['C'], 3**edge['D']), F(0), F(1, 2), F(-1, 2),
                  F(1, 9), F(-1, 9), F(1, 6)]
            qs += [-ms[p] + F(1 << (edge['K'] + t), 3**r * 5)
                   for t, r in [(0, 0), (1, 1), (5, 2)]]
            for qp in qs:
                if ms[p] + qp <= 0:
                    continue
                q0 = F(0)
                first = price(M, ms[p], ns[p], ss[p], q0, qp)
                if first is None:
                    continue
                Wp, Qp = first
                q, etotal, ftotal = qp, 0, 0
                for i in range(p, len(es)):
                    e = es[i]
                    D, K, C = e['D'], e['K'], e['C']
                    w = q.denominator
                    ei = min(K, max(0, val(ms[i] + q, 2)))
                    fi = min(D, v(w, 3))
                    qnew = (3**D * q - C) / (1 << K)
                    require(qnew.denominator * (1 << ei) * 3 ** fi == (1 << K) * w, 'first_tests: qnew.denominator * (1 << ei) * 3 ** fi == (1 << K) * w')
                    require(ms[i + 1] + qnew == F(3 ** D, 1 << K) * (ms[i] + q), 'first_tests: ms[i + 1] + qnew == F(3 ** D, 1 << K) * (ms[i] + q)')
                    W, Q = price(M, ms[i+1], ns[i+1], ss[i+1], q0, qnew)
                    require(Q == Qp, 'first_tests: Q == Qp')
                    require(F(W, Wp) == F(height(qnew), height(qp)), 'first_tests: F(W, Wp) == F(height(qnew), height(qp))')
                    etotal += ei
                    ftotal += fi
                    require(W * 2 ** etotal * 3 ** ftotal * max(F(1), abs(qp)) == Wp * 2 ** (ns[i + 1] - ns[p]) * max(F(1), abs(qnew)), 'first_tests: W * 2 ** etotal * 3 ** ftotal * max(F(1), abs(qp)) == Wp * 2 ** (ns[i + 1] - ns[p]) * max(F(1), abs(qnew))')
                    require(etotal == min(max(0, val(ms[p] + qp, 2)), ns[i + 1] - ns[p]), 'first_tests: etotal == min(max(0, val(ms[p] + qp, 2)), ns[i + 1] - ns[p])')
                    require(ftotal == v(qp.denominator, 3) - v(qnew.denominator, 3), 'first_tests: ftotal == v(qp.denominator, 3) - v(qnew.denominator, 3)')
                    stats['edges'] += 1
                    stats['zero_targets'] += qnew == 0
                    stats['even_denominators'] += w % 2 == 0
                    stats['ternary_cancellations'] += fi > 0
                    stats['fully_prepaid_edges'] += ei == K
                    q = qnew
                stats['pairs'] += 1
    # Concrete floor edge refuting preservation of the REDUCED denominator.
    m, D, K, C, mnew = 29, 2, 4, 11, 17
    q = F(-71, 3)
    require(2 ** K * mnew == 3 ** D * m + C and C ** 1000 <= 2 ** (951 * K), 'first_tests: 2 ** K * mnew == 3 ** D * m + C and C ** 1000 <= 2 ** (951 * K)')
    require(val(m + q, 2) == K, 'first_tests: val(m + q, 2) == K')
    qnew = (3**D*q-C)/2**K
    require(qnew == -14 and qnew.denominator == 1, 'first_tests: qnew == -14 and qnew.denominator == 1')
    stats['reduced_denominator_counterexample'] = dict(m=m, D=D, K=K, C=C, mnew=mnew, q=str(q), qnew=str(qnew))
    # Even with w=1, agreement through exactly K bits need not leave an odd
    # shadow endpoint.  Thus T4 is not automatically another qualified path.
    require((3 ** 2 * 13 + 11) // 2 ** 4 == 8, 'first_tests: (3 ** 2 * 13 + 11) // 2 ** 4 == 8')
    stats['even_shadow_endpoint'] = dict(m=29, q=-13, shadow_source=13,
                                       shadow_endpoint=8, D=2, K=4, C=11)
    # Stronger versions are on the replayed actual words, not merely abstract
    # floor edges: seed seven changes the reduced ternary denominator;
    # source 379 keeps a six-unit shadow source but ends at an even bank.
    by_name = {name: es for name, _, es in words}
    seed = by_name['seed_seven'][0]
    require((seed['m'], seed['m2'], seed['D'], seed['K'], seed['C']) == (1, 7, 3, 2, 1), "first_tests: (seed['m'], seed['m2'], seed['D'], seed['K'], seed['C']) == (1, 7, 3, 2, 1)")
    q = F(-5,9)
    require(val(seed['m'] + q, 2) == seed['K'], "first_tests: val(seed['m'] + q, 2) == seed['K']")
    qnew = (3**seed['D']*q-seed['C'])/2**seed['K']
    require(qnew == -4, 'first_tests: qnew == -4')
    stats['actual_denominator_counterexample'] = dict(word='seed_seven', q=str(q), qnew=str(qnew))
    edge = by_name['chronology_379'][0]
    require((edge['m'], edge['m2'], edge['D'], edge['K'], edge['C']) == (95, 107, 2, 3, 1), "first_tests: (edge['m'], edge['m2'], edge['D'], edge['K'], edge['C']) == (95, 107, 2, 3, 1)")
    require(val(F(95) - 71, 2) == 3 and gcd(71, 6) == 1, 'first_tests: val(F(95) - 71, 2) == 3 and gcd(71, 6) == 1')
    require((9 * 71 + 1) // 8 == 80, 'first_tests: (9 * 71 + 1) // 8 == 80')
    stats['actual_even_shadow_endpoint'] = dict(word='chronology_379', q=-71, source=71, endpoint=80)
    # A growing denominator is not made negligible by having r=o(L).
    growing = []
    for K in [6, 12, 24, 48, 96]:
        M = (2**K-1)//9
        require(9 * M + 1 == 2 ** K and gcd(M, 6) == 1, 'first_tests: 9 * M + 1 == 2 ** K and gcd(M, 6) == 1')
        w = 2**K+1
        u = w*M-2**K
        require(u > 0 and gcd(u, w) == 1 and (gcd(w, 6) == 1), 'first_tests: u > 0 and gcd(u, w) == 1 and (gcd(w, 6) == 1)')
        require(val(F(M) - F(u, w), 2) == K, 'first_tests: val(F(M) - F(u, w), 2) == K')
        growing.append(dict(K=K, r=1, M=str(M), u=str(u), w=str(w),
                            denominator_charge_per_clock=lg(w)/K))
    stats['growing_denominator_controls'] = growing
    return stats


def ranks(words):
    results = []
    for name, original, es in words:
        rows = []
        for i, edge in enumerate(es):
            if i == 0:
                continue  # No inherited K_{-1} bound for the first edge.
            K, m, actualD, C = (edge[k] for k in ['K', 'm', 'D', 'C'])
            lo = min(2, actualD)  # retains D=1 boundary controls
            hi = es[i-1]['K'] + K - 3
            require(lo <= actualD <= hi, 'first_tests: lo <= actualD <= hi' + ": " + str((name, i, actualD, hi)))
            residues = [(-pow(3, D, 1 << K)*m) % (1 << K)
                        for D in range(lo, hi+1)]
            require(residues[actualD - lo] == C, 'first_tests: residues[actualD - lo] == C')
            rank = 1 + sum(r < C for r in residues)
            rows.append(dict(i=i, D=actualD, K=K, C=str(C), width=len(residues),
                             rank=rank, ties=residues.count(C),
                             floor_hits=sum(r**1000 <= 2**(951*K) for r in residues)))
        results.append(dict(name=name, log2M=lg(es[0]['m']), rows=rows,
                            rank_one=sum(r['rank']==1 for r in rows),
                            tested=len(rows)))
    return results


def entropy_controls():
    # A single repeated generalized cycle tests the proposed leading constant.
    require(2 ** 8 == 3 ** 5 + 13 and 13 ** 1000 <= 2 ** (951 * 8), 'first_tests: 2 ** 8 == 3 ** 5 + 13 and 13 ** 1000 <= 2 ** (951 * 8)')
    require((13 * 15) ** 25 < 2 ** 198, 'first_tests: (13 * 15) ** 25 < 2 ** 198')  # Ex-.01*log2(X)>entropy, per repeated edge.
    cycles = []
    for K in range(4, 513):
        D = 1
        while 3**(D+1) < 2**K:
            D += 1
        C = 2**K - 3**D
        if gcd(C, 6) != 1 or C**1000 > 2**(951*K):
            continue
        ex = K-lg(C)
        ent = log2(2+K+D)
        cycles.append(dict(K=K, D=D, C=str(C), excess=ex, entropy=ent,
                           ratio=ex/ent, eps_break=(ex-ent)/K))
    # The full multiplicative order and the cyclotomic family are exact.
    orders = []
    for K in range(3, 41):
        T = 1 << (K-2)
        require(pow(3, T, 1 << K) == 1, 'first_tests: pow(3, T, 1 << K) == 1')
        require(pow(3, T // 2, 1 << K) != 1, 'first_tests: pow(3, T // 2, 1 << K) != 1')
        orders.append(dict(K=K, order=T))
    cyclo = []
    for t in range(1, 13):
        D = 1 << t
        require(v(3 ** D - 1, 2) == t + 2, 'first_tests: v(3 ** D - 1, 2) == t + 2')
        require(v(3 ** D + 1, 2) == 1, 'first_tests: v(3 ** D + 1, 2) == 1')
        cyclo.append(dict(t=t, D=D, minus_valuation=t+2, plus_valuation=1))
    return dict(repeated_cycle=dict(K=8, D=5, C=13, excess=8-log2(13),
                 entropy=log2(15), eps_break=(8-log2(13)-log2(15))/8),
                best_cycles=sorted(cycles, key=lambda r:r['ratio'], reverse=True)[:8],
                multiplicative_orders=orders, cyclotomic=cyclo)


def svp_small(B):
    """Exact Euclidean minimum in <=4 dimensions after LLL.

    If ||z B||^2<=R2, Cauchy gives |z_i|^2<=R2*||col_i(B^-1)||^2.
    Thus enumeration of this certified coefficient box covers every minimizer.
    """
    R = B.lll(delta=sp.Rational(3, 4))
    dim = R.rows
    rb = [[int(R[i,j]) for j in range(dim)] for i in range(dim)]
    best = min(rb, key=lambda row:sum(x*x for x in row))
    best2 = sum(x*x for x in best)
    inv = R.inv()
    bounds = []
    for i in range(dim):
        x = sp.Rational(best2) * sum(inv[j,i]**2 for j in range(dim))
        bounds.append(isqrt(int(x.p)//int(x.q)))
    count = prod(2*b+1 for b in bounds)
    require(count <= 1000000, 'first_tests: count <= 1000000' + ": " + str(('exact SVP enumeration budget', bounds)))
    for z in product(*(range(-b,b+1) for b in bounds)):
        if not any(z):
            continue
        row = [sum(z[i]*rb[i][j] for i in range(dim)) for j in range(dim)]
        norm2 = sum(x*x for x in row)
        if norm2 < best2:
            best, best2 = row, norm2
    return best, best2, bounds, count


def dual_tests(words):
    results = []
    for name, original, all_es in words:
        es = all_es[:4]
        ms, ns, ss = hist(es)
        Q = 1 << ns[-1]
        a = [(1 << ns[i])*pow(3, -ss[i+1], Q) % Q for i in range(len(es))]
        a0inv = pow(a[0], -1, Q)
        anorm = [x*a0inv % Q for x in a]
        widths = [1 << ((951*e['K']+999)//1000) for e in es]
        basis = [anorm]
        for i in range(1, len(es)):
            row = [0]*len(es)
            row[i] = Q
            basis.append(row)
        B = sp.Matrix([[x*widths[i] for i, x in enumerate(row)] for row in basis])
        best, best2, bounds, count = svp_small(B)
        vec = [x//w for x,w in zip(best, widths)]
        require(all((x % w == 0 for x, w in zip(best, widths))), 'first_tests: all((x % w == 0 for x, w in zip(best, widths)))')
        k = vec[0]*a0inv % Q
        require(all(((vi - k * ai) % Q == 0 for vi, ai in zip(vec, a))), 'first_tests: all(((vi - k * ai) % Q == 0 for vi, ai in zip(vec, a)))')
        actual = sum(vi*e['C'] for vi,e in zip(vec,es))
        require((actual + k * ms[0]) % Q == 0, 'first_tests: (actual + k * ms[0]) % Q == 0')
        lower = sum(min(0, vi*w) for vi,w in zip(vec,widths))
        upper = sum(max(0, vi*w) for vi,w in zip(vec,widths))
        box_contains_actual = all(0 < e['C'] <= w for e,w in zip(es,widths))
        if box_contains_actual:
            require(lower <= actual <= upper, 'first_tests: lower <= actual <= upper')
        results.append(dict(name=name, r=len(es), N=ns[-1], squared_norm=str(F(best2,Q*Q)),
                            shortest_numerators=list(map(str,vec)), denominator=str(Q),
                            coefficient_bounds=bounds, enumerated=count,
                            box_contains_actual=box_contains_actual,
                            actual_projection=str(actual), lower=str(lower), upper=str(upper)))
    # Direct count in a small triangular toll box: injectivity, not independence.
    Ds, Ks = [3,2,4], [4,3,5]
    N = sum(Ks); Q = 1 << N
    ns, ss = [0], [0]
    for D,K in zip(Ds,Ks): ns.append(ns[-1]+K); ss.append(ss[-1]+D)
    a = [2**ns[i]*pow(3,-ss[i+1],Q)%Q for i in range(3)]
    allowed = [[1,5,7], [1,5], [1,5,7,11,13]]
    counts = {}
    for cs in product(*allowed):
        M = -sum(ai*ci for ai,ci in zip(a,cs)) % Q
        counts[M] = counts.get(M,0)+1
    require(len(counts) == prod(map(len, allowed)) and max(counts.values()) == 1, 'first_tests: len(counts) == prod(map(len, allowed)) and max(counts.values()) == 1')
    return dict(shortest_vectors=results, density_control=dict(N=N, classes=len(counts), total=Q))


def main():
    words = records()
    result = {}
    for key, fn in [('transport', lambda: transport(words)), ('ranks', lambda: ranks(words)),
                    ('entropy', entropy_controls), ('dual', lambda: dual_tests(words))]:
        result[key] = fn()
        print(key, 'done', flush=True)
        (HERE/'first_tests.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(transport=result['transport'],
          ranks=[{k:r[k] for k in ['name','tested','rank_one','log2M']} for r in result['ranks']],
          entropy=result['entropy']['repeated_cycle'],
          dual=[{k:r[k] for k in ['name','r','N','enumerated','box_contains_actual']} for r in result['dual']['shortest_vectors']]), indent=2))


if __name__ == '__main__':
    main()
