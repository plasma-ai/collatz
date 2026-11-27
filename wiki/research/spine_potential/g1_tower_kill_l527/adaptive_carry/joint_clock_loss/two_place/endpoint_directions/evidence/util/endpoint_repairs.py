"""First tests of directional lattices, macroscopic cuts, and interval structure."""
from checks import require
from fractions import Fraction as F
from itertools import product
import json
import math
import sys
from endpoint_centers import LOCAL, JOINT, actual, build, directional_candidates, H, lg, outside, price, summarize, val

def convergents(q):
    n, d = (q.numerator, q.denominator)
    p0, p1, q0, q1 = (0, 1, 1, 0)
    while d:
        a, r = divmod(n, d)
        p, v = (a * p1 + p0, a * q1 + q0)
        yield F(p, v)
        p0, p1, q0, q1 = (p1, p, q1, v)
        n, d = (d, r)

def directional(name, M, edges, endpoints):
    ms, ns, ss, us, ts = build(M, edges)
    rows = []
    for j in endpoints:
        for e in sorted(set([0, j // 2, j - 1])):
            centers = [('prefix', us[e] - M)]
            if e + 1 < len(ts) and ts[e] != ts[e + 1]:
                centers.append(('geometric', us[e] - M + ts[e] ** 2 / (ts[e] - ts[e + 1])))
            for name_c, q0 in centers:
                A = M + q0
                if A <= 0:
                    continue
                delta0 = F(3 ** ss[j], 1 << ns[j]) * A - ms[j]
                base = price(M, ms[j], ns[j], ss[j], q0, F(0))
                if base is None:
                    continue
                best, meta, count = (base, None, 0)
                W = max(2, ss[j] - ss[e])
                ws = sorted(set([1, 2, 4, 8] + [max(1, W * k // 8) for k in range(1, 9)]))
                taus = sorted(set([0] + [ns[j] * k // 4 for k in range(-4, 5)]))
                for w in ws:
                    for s in sorted(set([0, max(0, (ns[j] - ns[e]) // 4)])):
                        for tau in taus:
                            for qk in directional_candidates(ms[j], w, delta0, tau, s):
                                r = price(M, ms[j], ns[j], ss[j], q0, qk)
                                if r is None:
                                    continue
                                count += 1
                                if int(r['paid']) < int(best['paid']):
                                    best, meta = (r, dict(w=w, s=s, tau=tau))
                rows.append(dict(family=name, j=j, e=e, center=name_c, N=ns[j], S=ss[j], logM=lg(M), logm=lg(ms[j]), tested=count, baseline=summarize(base), best=best, parameters=meta, saving=base['J'] - best['J']))
        print('directional', name, j, 'min J/N', min((r['best']['J'] / r['N'] for r in rows if r['j'] == j)), 'max saving', max((r['saving'] for r in rows if r['j'] == j)), flush=True)
    return rows

def macro():
    rows = []
    for j in [8, 16, 32]:
        for factor in [1, 2, 4]:
            ds = list(range(8, 8 + j + 4))
            before = sum((ds[i + 1] + 1 for i in range(j - 1)))
            ds[j] = factor * before
            M, edges = actual(ds, [[0]] * (len(ds) - 1))
            ms, ns, ss, us, ts = build(M, edges)
            entries = []
            for e in [j - 2, j - 1, j]:
                q0 = us[e] - M + ts[e] ** 2 / (ts[e] - ts[e + 1])
                r = price(M, ms[j], ns[j], ss[j], q0, F(0))
                if r:
                    A = M + q0
                    if e >= j - 1:
                        require(val(A.numerator, 2) >= ns[j], 'endpoint_repairs: val(A.numerator, 2) >= ns[j]')
                        require(int(r['paid']) >= 1 << ns[j], "endpoint_repairs: int(r['paid']) >= 1 << ns[j]")
                    entries.append(dict(type='geometric', e=e, price=summarize(r)))
            best = None
            target = us[j + 1] - M
            count = 0
            for q0 in convergents(target):
                if H(q0).bit_length() > 2 * ns[j] + 2:
                    continue
                r = price(M, ms[j], ns[j], ss[j], q0, F(0))
                if r is None:
                    continue
                count += 1
                L = q0.denominator
                raw = L * 3 ** ss[j] * (us[j] - M - q0)
                require(raw.denominator == 1, 'endpoint_repairs: raw.denominator == 1')
                if 0 <= q0 <= 1 and val(raw.numerator, 2) < ns[j]:
                    lower = max(lg(H(q0)), lg(abs(raw.numerator)) - math.log2(3) * val(raw.numerator, 3))
                    require(int(r['paid']) >= max(F(H(q0)), F(abs(raw.numerator), 3 ** val(raw.numerator, 3))), "endpoint_repairs: int(r['paid']) >= max(F(H(q0)), F(abs(raw.numerator), 3 ** val(raw.numerator, 3)))")
                    r['source_free_lower'] = lower
                if best is None or int(r['paid']) < int(best['paid']):
                    best = r
                    best['q0_num'] = str(q0.numerator)
                    best['q0_den'] = str(q0.denominator)
            rows.append(dict(j=j, factor=factor, N=ns[j], S=ss[j], logM=lg(M), macroD=edges[j][0], priorK=edges[j - 1][1], convergents=count, best_cf=best, geometric=entries))
            print('macro', j, factor, 'N', ns[j], 'best CF J/N', best['J'] / ns[j], flush=True)
    return rows

def interval_test():
    allowed = [1, 5, 7, 11, 13]
    require(all((c ** 1000 <= 1 << 951 * 4 for c in allowed)), 'endpoint_repairs: all((c ** 1000 <= 1 << 951 * 4 for c in allowed))')
    rows = []
    for n in range(1, 7):
        N, S = (4 * n, 2 * n)
        modulus = 1 << N + 1
        residues = set()
        for word in product(allowed, repeat=n):
            B = 0
            clock = 0
            for C in word:
                B = 9 * B + (1 << clock) * C
                clock += 4
            M = ((1 << N) - B) * pow(3 ** S, -1, modulus) % modulus
            M += (1 - M) * pow(modulus, -1, 3) % 3 * modulus
            require(M > 0 and M % 6 == 1, 'endpoint_repairs: M > 0 and M % 6 == 1')
            m = M
            for C in word:
                m, rem = divmod(9 * m + C, 16)
                require(rem == 0 and m > 0 and (math.gcd(m, 6) == 1), 'endpoint_repairs: rem == 0 and m > 0 and (math.gcd(m, 6) == 1)')
            residues.add((M - 1) // 6)
        require(len(residues) == 5 ** n, 'endpoint_repairs: len(residues) == 5 ** n')
        ss = sorted(residues)
        components = sum((i == 0 or ss[i] != ss[i - 1] + 1 for i in range(len(ss))))
        require(all((x + 1 not in residues or x + 2 not in residues for x in residues)), 'endpoint_repairs: all((x + 1 not in residues or x + 2 not in residues for x in residues))')
        require(2 * components >= 5 ** n, 'endpoint_repairs: 2 * components >= 5 ** n')
        rows.append(dict(n=n, N=N, roots=len(ss), components=components, unit_progression_length=1 << N))
    print('interval first test', rows, flush=True)
    return rows

def main():
    sys.set_int_max_str_digits(1000000)
    result = dict(intervals=interval_test(), macro=macro())
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    edges = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    result['directional_source_one'] = directional('source_one', int(data['source']), edges, [8, 16, 32])
    ds = list(range(8, 8 + 17))
    M, es = actual(ds, [[0]] * 16)
    result['directional_regular'] = directional('regular', M, es, [8, 16])
    result['directional_seed_seven'] = directional('seed_seven', 1, [(3, 2, 1), (2, 7, 65)] + [(1, 2, 1)] * 6, [2, 4, 6])
    (LOCAL / 'endpoint_repairs.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
