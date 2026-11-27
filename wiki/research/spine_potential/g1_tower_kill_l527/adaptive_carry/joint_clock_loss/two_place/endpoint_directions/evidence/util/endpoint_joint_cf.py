"""Joint source-convergent / endpoint-lattice first test with full charges.

The source center is chosen from the CURRENT full prefix rather than an
earlier prefix or a geometric extrapolation. Neither center's price is free.
"""
from checks import require
from fractions import Fraction as F
import json
import sys
from endpoint_centers import LOCAL, JOINT, H, actual, build, directional_candidates, lg, price
from endpoint_repairs import convergents

def test(name, M, edges, ends):
    ms, ns, ss, us, ts = build(M, edges)
    rows = []
    for j in ends:
        N, S = (ns[j], ss[j])
        qs = {F(0)}
        for q in convergents(us[j] - M):
            if H(q).bit_length() <= N + 1:
                qs.add(q)
        best = price(M, ms[j], N, S, F(0), F(0))
        best['q0_num'] = '0'
        best['q0_den'] = '1'
        bestmeta = None
        onesided = best.copy()
        count = 0
        zero = 0
        for q0 in sorted(qs, key=H):
            A = M + q0
            if A <= 0:
                continue
            slope = F(3 ** S, 1 << N) * A - ms[j]
            r0 = price(M, ms[j], N, S, q0, F(0))
            if r0 is not None and int(r0['paid']) < int(onesided['paid']):
                onesided = {**r0, 'q0_num': str(q0.numerator), 'q0_den': str(q0.denominator)}
            if r0 is not None and int(r0['paid']) < int(best['paid']):
                best = {**r0, 'q0_num': str(q0.numerator), 'q0_den': str(q0.denominator)}
                bestmeta = dict(one_sided=True)
            ws = sorted(set([1, 2, 4, 8] + [max(1, S * k // 6) for k in range(1, 7)]))
            smax = max(0, N - H(q0).bit_length())
            for w in ws:
                for s in sorted(set([0, smax // 4])):
                    for tau in sorted(set([-N, -N // 2, 0, N // 2])):
                        for qk in directional_candidates(ms[j], w, slope, tau, s):
                            r = price(M, ms[j], N, S, q0, qk)
                            if r is None:
                                if ms[j] + qk > 0 and slope == qk:
                                    zero += 1
                                continue
                            count += 1
                            if int(r['paid']) < int(best['paid']):
                                best = {**r, 'q0_num': str(q0.numerator), 'q0_den': str(q0.denominator)}
                                bestmeta = dict(w=w, s=s, tau=tau)
        rows.append(dict(family=name, j=j, N=N, S=S, source=str(M), bank=str(ms[j]), source_centers=len(qs), tested=count, zero_residuals_excluded=zero, best=best, parameters=bestmeta, best_one_sided=onesided))
        print(name, j, 'source centers', len(qs), 'evals', count, 'joint J/N', best['J'] / N, 'one-sided', onesided['J'] / N, flush=True)
    return rows

def main():
    sys.set_int_max_str_digits(1000000)
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    es = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    result = dict(source_one=test('source_one', int(data['source']), es, [8, 16, 32]))
    result['actual'] = []
    for family in ['regular', 'burst']:
        n = 8
        ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
        stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
        M, es = actual(ds, stretches)
        result['actual'].extend(test(family, M, es, [n]))
    result['cycles'] = []
    for D, K, C in [(2, 4, 7), (5, 8, 13), (41, 65, 2 ** 65 - 3 ** 41)]:
        require(C ** 1000 <= 1 << 951 * K, 'endpoint_joint_cf: C ** 1000 <= 1 << 951 * K')
        result['cycles'].extend(test('generalized_bank_one_cycle', 1, [(D, K, C)] * 4, [1, 4]))
    result['seed_seven'] = test('actual_seed_seven', 1, [(3, 2, 1), (2, 7, 65)] + [(1, 2, 1)] * 6, [2, 6])
    (LOCAL / 'endpoint_joint_cf.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
