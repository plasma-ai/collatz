"""Complete cover of linearly cheap full-content prefix centers at a finite end.

Every candidate with W<2^(N-1), a prefix source center, maximal outside
source gcd, and the main valuation case is covered. No endpoint height
cutoff and no bound on the denominator's outside part is imposed.
The statement is finite, and does not supply or exclude cofinal centers.
"""
from checks import require
from fractions import Fraction as F
import json
import math
import sys
from endpoint_centers import LOCAL, JOINT, H, actual, build, lg, outside, price

def cf_errors(num, den):
    n, d = (num, den)
    p0, p1, q0, q1 = (0, 1, 1, 0)
    e0, e1 = (-num, den)
    while d:
        a, rem = divmod(n, d)
        p, q = (a * p1 + p0, a * q1 + q0)
        err = a * e1 + e0
        yield (p, q, err)
        p0, p1, q0, q1 = (p1, p, q1, q)
        e0, e1 = (e1, err)
        n, d = (d, rem)

def criterion_check():
    checked = 0
    hits = 0
    for A in range(1, 8):
        for B in range(1, 8):
            den, num = (1 << A, 3 ** B)
            cs = {(p, q) for p, q, e in cf_errors(num, den)}
            for r in range(1, 81):
                if math.gcd(r, 6) != 1:
                    continue
                top = num * r // den
                for b in [top, top + 1]:
                    if b < 1 or math.gcd(b, r) != 1:
                        continue
                    Q = den * b - num * r
                    checked += 1
                    if Q and 2 * r * abs(Q) < den:
                        require((b, r) in cs, 'endpoint_convergent_cover: (b, r) in cs')
                        hits += 1
    return dict(rational_candidates=checked, convergent_hits=hits)

def cover(name, M, edges, j):
    ms, ns, ss, us, ts = build(M, edges)
    N, S = (ns[j], ss[j])
    threshold = 1 << N - 1
    cuts = []
    skipped = []
    for e in range(j):
        q0 = us[e] - M
        cost = (M + 1) * H(q0)
        if cost >= threshold:
            skipped.append(e)
        else:
            cuts.append(dict(e=e, q0=q0, cost=cost, L=N - ns[e], T=S - ss[e], m=ms[e]))
    stats = dict(cells=0, convergents=0, priced_candidates=0, cheap_candidates=0)
    best = None
    p3 = [3 ** k for k in range(S + N + 1)]
    if cuts:
        maxL = max((z['L'] for z in cuts))
        for z in cuts:
            zmax = 0
            while z['cost'] * p3[zmax + 1] < threshold:
                zmax += 1
            z['maxB'] = z['T'] + zmax
        maxT = max((z['maxB'] for z in cuts))
        for A in range(1, maxL + 1):
            tw = 1 << A
            for B in range(1, maxT + 1):
                live = [z for z in cuts if z['L'] >= A and z['maxB'] >= B and (z['cost'] * (1 << z['L'] - A) * p3[max(0, B - z['T'])] < threshold)]
                if not live:
                    continue
                stats['cells'] += 1
                for b, r, Q in cf_errors(p3[B], tw):
                    stats['convergents'] += 1
                    if b <= 0 or Q == 0 or math.gcd(r, 6) != 1 or (b % 3 == 0):
                        continue
                    require(tw * b - p3[B] * r == Q and math.gcd(b, r) == 1 and (math.gcd(Q, 6) == 1), 'endpoint_convergent_cover: tw * b - p3[B] * r == Q and math.gcd(b, r) == 1 and (math.gcd(Q, 6) == 1)')
                    for z in live:
                        s, w = (z['L'] - A, max(0, z['T'] - B))
                        ternary = max(0, B - z['T'])
                        if s and b % 2 == 0 or math.gcd(r, z['m']) != 1:
                            continue
                        d = (1 << s) * p3[ternary] * r
                        base = z['cost'] * abs(Q)
                        if base * d >= threshold:
                            continue
                        u = z['m'] * p3[w] * b - ms[j] * d
                        W = base * max(abs(u), d)
                        stats['priced_candidates'] += 1
                        if W >= threshold:
                            continue
                        stats['cheap_candidates'] += 1
                        require(2 * r * abs(Q) < tw, 'endpoint_convergent_cover: 2 * r * abs(Q) < tw')
                        if best is None or W < int(best['price']['paid']):
                            q = F(u, d)
                            require(q.denominator == d, 'endpoint_convergent_cover: q.denominator == d')
                            rec = price(M, ms[j], N, S, z['q0'], q)
                            require(int(rec['paid']) == W, "endpoint_convergent_cover: int(rec['paid']) == W")
                            require(int(rec['P']) == p3[B] * r and int(rec['Q']) == Q, "endpoint_convergent_cover: int(rec['P']) == p3[B] * r and int(rec['Q']) == Q")
                            require(math.gcd(outside((M + z['q0']).numerator), outside((ms[j] + q).numerator)) == z['m'], "endpoint_convergent_cover: math.gcd(outside((M + z['q0']).numerator), outside((ms[j] + q).numerator)) == z['m']")
                            best = dict(cut=z['e'], s=s, w=w, ternary_denominator=ternary, b=str(b), r=str(r), q0_num=str(z['q0'].numerator), q0_den=str(z['q0'].denominator), price=rec)
    result = dict(family=name, j=j, N=N, S=S, source=str(M), bank=str(ms[j]), all_ternary_denominator_parts=True, all_prefix_cuts=j, paid_source_skips=skipped, stats=stats, best=best)
    print(name, j, 'cover', stats, 'paid-source skips', len(skipped), 'best cheap J/N', None if best is None else best['price']['J'] / N, flush=True)
    return result

def main():
    sys.set_int_max_str_digits(1000000)
    result = dict(criterion=criterion_check())
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    es = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    result['source_one'] = [cover('source_one', 1, es, j) for j in [8, 16]]
    result['actual'] = []
    for family in ['regular', 'burst']:
        n = 8
        ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
        stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
        M, es = actual(ds, stretches)
        result['actual'].append(cover(family, M, es, n))
    result['cycles'] = [cover('generalized_cycle', 1, [(5, 8, 13)] * 4, 4), cover('generalized_cycle', 1, [(46, 73, 2 ** 73 - 3 ** 46)], 1)]
    result['seed_seven'] = [cover('actual_seed_seven', 1, [(3, 2, 1), (2, 7, 65)] + [(1, 2, 1)] * 4, 6)]
    (LOCAL / 'endpoint_convergent_cover.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
