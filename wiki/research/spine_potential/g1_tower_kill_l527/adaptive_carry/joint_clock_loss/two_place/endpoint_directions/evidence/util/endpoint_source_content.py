"""Source-conditioned endpoint lattice with the full outside gcd imposed."""
from checks import require
from fractions import Fraction as F
import json
import math
import sys
from endpoint_centers import LOCAL, JOINT, H, actual, build, lg, outside, price, val
from endpoint_repairs import convergents

def directional(m, mod, delta, tau, s):
    scale = 1 << s
    b1, b2 = ((scale, -m * scale % mod), (0, mod))
    num, den = (delta.numerator, delta.denominator)
    slope_scale = max(1, (abs(num) + den - 1) // den)
    wx, wy = (1 << max(tau, 0), 1 << max(-tau, 0))

    def dot(b, c):
        x, y = (wx * slope_scale * den * b[0], wy * (den * b[1] - num * b[0]))
        z, t = (wx * slope_scale * den * c[0], wy * (den * c[1] - num * c[0]))
        return x * z + y * t
    while True:
        if dot(b2, b2) < dot(b1, b1):
            b1, b2 = (b2, b1)
        denom, numer = (dot(b1, b1), dot(b1, b2))
        quotient = (2 * numer + denom) // (2 * denom)
        if quotient == 0:
            break
        b2 = (b2[0] - quotient * b1[0], b2[1] - quotient * b1[1])
    ans = set()
    for k in range(-1, 2):
        for l in range(-1, 2):
            d, u = (k * b1[0] + l * b2[0], k * b1[1] + l * b2[1])
            if d <= 0 or math.gcd(u, d) != 1 or m * d + u <= 0:
                continue
            require((m * d + u) % mod == 0, 'endpoint_source_content: (m * d + u) % mod == 0')
            ans.add(F(u, d))
    return ans

def run_family(name, M, edges, ends):
    ms, ns, ss, us, ts = build(M, edges)
    rows = []
    for j in ends:
        N, S = (ns[j], ss[j])
        q0s = {us[e] - M: ('prefix', e) for e in sorted(set([0, j // 4, j // 2, 3 * j // 4]))}
        bins = {}
        for q0 in convergents(us[j] - M):
            h = H(q0).bit_length() - 1
            if h < N:
                binid = 8 * h // N
                bins.setdefault(binid, q0)
        for q0 in bins.values():
            q0s.setdefault(q0, ('current_cf', None))
        best = None
        count = main = 0
        bycenter = []
        for q0, (label, e) in q0s.items():
            A = M + q0
            if A <= 0:
                continue
            alpha = A.numerator
            c = outside(alpha)
            slope = F(3 ** S, 1 << N) * A - ms[j]
            cb = None
            ws = sorted(set([1, 2, 4, 8] + [max(1, S * k // 6) for k in range(1, 7)]))
            for w in ws:
                for s in sorted(set([0, max(0, N - H(q0).bit_length()) // 4])):
                    for tau in sorted(set([-N, -N // 2, 0, N // 2])):
                        for q in directional(ms[j], c * 3 ** w, slope, tau, s):
                            r = price(M, ms[j], N, S, q0, q)
                            if r is None:
                                continue
                            beta = (ms[j] + q).numerator
                            require(math.gcd(outside(alpha), outside(beta)) == c, 'endpoint_source_content: math.gcd(outside(alpha), outside(beta)) == c')
                            count += 1
                            if label == 'prefix' and ns[e] + val(q.denominator, 2) < N and (val(beta, 3) < S - ss[e]):
                                theta = F(H(q)) * abs(q.numerator - slope * q.denominator) / (2 ** val(q.denominator, 2) * 3 ** val(beta, 3))
                                factor = F((M + 1) * H(q0), alpha)
                                require(factor >= 1, 'endpoint_source_content: factor >= 1')
                                require(int(r['paid']) == (1 << N) * factor * theta, "endpoint_source_content: int(r['paid']) == (1 << N) * factor * theta")
                                main += 1
                            item = dict(price=r, q0_num=str(q0.numerator), q0_den=str(q0.denominator), source_outside=str(c), center=label, cut=e, parameters=dict(w=w, s=s, tau=tau))
                            if cb is None or int(r['paid']) < int(cb['price']['paid']):
                                cb = item
                            if best is None or int(r['paid']) < int(best['price']['paid']):
                                best = item
            bycenter.append(cb)
        rows.append(dict(family=name, j=j, N=N, S=S, source=str(M), bank=str(ms[j]), centers=len(q0s), tested=count, prefix_main_identities=main, best=best, best_by_center=bycenter))
        print(name, j, 'forced-content J/N', best['price']['J'] / N, 'tested', count, 'source factor bits', lg(int(best['source_outside'])), flush=True)
    return rows

def main():
    sys.set_int_max_str_digits(1000000)
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    es = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    result = dict(source_one=run_family('source_one', int(data['source']), es, [8, 16, 32]))
    result['actual'] = []
    for family in ['regular', 'burst']:
        n = 8
        ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
        stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
        M, es = actual(ds, stretches)
        result['actual'].extend(run_family(family, M, es, [n]))
    result['cycles'] = run_family('generalized_bank_one_cycle', 1, [(5, 8, 13)] * 8, [4, 8])
    result['seed_seven'] = run_family('actual_seed_seven', 1, [(3, 2, 1), (2, 7, 65)] + [(1, 2, 1)] * 6, [2, 6])
    (LOCAL / 'endpoint_source_content.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
