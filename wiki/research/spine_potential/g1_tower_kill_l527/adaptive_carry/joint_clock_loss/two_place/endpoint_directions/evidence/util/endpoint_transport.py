"""Exact transport, primitive content, and adaptive endpoint first tests.

Finite tests are controls. L3799 records the proofs. Run through the evidence
entry point; products are confined to its output directory.
"""
from checks import require
from fractions import Fraction as F
import json
import math
import sys
from endpoint_centers import LOCAL, JOINT, H, actual, build, directional_candidates, lg, outside, price, val

def vp(q, p):
    require(q, 'endpoint_transport: q')
    return val(q.numerator, p) - val(q.denominator, p)

def move(m, nxt, D, K, C, q):
    require((1 << K) * nxt == 3 ** D * m + C, 'endpoint_transport: (1 << K) * nxt == 3 ** D * m + C')
    u, d = (q.numerator, q.denominator)
    beta = m * d + u
    require(beta > 0 and math.gcd(beta, d) == 1 and (math.gcd(C, 6) == 1), 'endpoint_transport: beta > 0 and math.gcd(beta, d) == 1 and (math.gcd(C, 6) == 1)')
    rawu, rawd = (3 ** D * u - C * d, (1 << K) * d)
    g = math.gcd(rawu, rawd)
    expected = 2 ** min(K, val(beta, 2)) * 3 ** min(D, val(d, 3))
    require(g == expected, 'endpoint_transport: g == expected')
    ans = F(rawu, rawd)
    require(nxt + ans == F(3 ** D, 1 << K) * (m + q), 'endpoint_transport: nxt + ans == F(3 ** D, 1 << K) * (m + q)')
    require(outside(ans.denominator) == outside(d), 'endpoint_transport: outside(ans.denominator) == outside(d)')
    require(outside((nxt + ans).numerator) == outside(beta), 'endpoint_transport: outside((nxt + ans).numerator) == outside(beta)')
    require(vp(nxt + ans, 2) == vp(m + q, 2) - K, 'endpoint_transport: vp(nxt + ans, 2) == vp(m + q, 2) - K')
    require(vp(nxt + ans, 3) == vp(m + q, 3) + D, 'endpoint_transport: vp(nxt + ans, 3) == vp(m + q, 3) + D')
    return ans

def composed(edges):
    N, S, B = (0, 0, 0)
    for D, K, C in edges:
        B = 3 ** D * B + (1 << N) * C
        N += K
        S += D
    if edges:
        require(math.gcd(B, 6) == 1, 'endpoint_transport: math.gcd(B, 6) == 1')
        require(math.gcd(math.gcd(3 ** S, 1 << N), B) == 1, 'endpoint_transport: math.gcd(math.gcd(3 ** S, 1 << N), B) == 1')
    return (N, S, B)

def transport(M, ms, ns, ss, edges, birth, end, q0, q):
    p0 = price(M, ms[birth], ns[birth], ss[birth], q0, q)
    if p0 is None:
        return None
    initial = q
    start_beta = (ms[birth] + q).numerator
    start_den = q.denominator
    DN, DS, B = composed(edges[birth:end])
    require((1 << DN) * ms[end] == 3 ** DS * ms[birth] + B, 'endpoint_transport: (1 << DN) * ms[end] == 3 ** DS * ms[birth] + B')
    for i in range(birth, end):
        D, K, C = edges[i]
        q = move(ms[i], ms[i + 1], D, K, C, q)
    require(q == F(3 ** DS * initial - B, 1 << DN), 'endpoint_transport: q == F(3 ** DS * initial - B, 1 << DN)')
    expected = (1 << DN) * start_den // (2 ** min(DN, val(start_beta, 2)) * 3 ** min(DS, val(start_den, 3)))
    require(q.denominator == expected, 'endpoint_transport: q.denominator == expected')
    p = price(M, ms[end], ns[end], ss[end], q0, q)
    require(p is not None and p['P'] == p0['P'] and (p['Q'] == p0['Q']), "endpoint_transport: p is not None and p['P'] == p0['P'] and (p['Q'] == p0['Q'])")
    require(F(int(p['paid']), int(p0['paid'])) == F(H(q), H(initial)), "endpoint_transport: F(int(p['paid']), int(p0['paid'])) == F(H(q), H(initial))")
    require(H(q) >= 2 ** max(0, DN - vp(ms[birth] + initial, 2)), 'endpoint_transport: H(q) >= 2 ** max(0, DN - vp(ms[birth] + initial, 2))')
    if initial == 0:
        require(H(q) == max(B, 1 << DN), 'endpoint_transport: H(q) == max(B, 1 << DN)')
        require(int(p['paid']) >= (1 << DN) * int(p0['paid']), "endpoint_transport: int(p['paid']) >= (1 << DN) * int(p0['paid'])")
    return dict(price=p, birth_price=p0, q=q)

def formula_test():
    count = 0
    resets = 0
    for m in [1, 5, 7, 13]:
        for D in range(1, 5):
            for K in range(1, 6):
                nxt = 3 ** D * m // (1 << K) + 1
                if nxt % 2 == 0:
                    nxt += 1
                C = (1 << K) * nxt - 3 ** D * m
                if math.gcd(C * nxt, 6) != 1:
                    continue
                for d in range(1, 13):
                    for u in range(-min(12, m * d - 1), 13):
                        if math.gcd(u, d) != 1:
                            continue
                        q = F(u, d)
                        new = move(m, nxt, D, K, C, q)
                        count += 1
                        if new.denominator % 2 == 0:
                            nearest = F((2 * new.numerator + new.denominator) // (2 * new.denominator))
                            correction = nearest - new
                            s = val(new.denominator, 2)
                            require(vp(correction, 2) == -s, 'endpoint_transport: vp(correction, 2) == -s')
                            require(H(correction) >= 1 << s, 'endpoint_transport: H(correction) >= 1 << s')
                            resets += 1
    return dict(transport_vectors=count, integer_resets=resets)

def candidates(m, N, S, q0, M):
    slope = F(3 ** S, 1 << N) * (M + q0) - m
    ans = {F(0)}
    for w in sorted(set([1, 2, 4, 8] + [max(1, S * k // 4) for k in range(1, 5)])):
        for s in sorted(set([0, N // 4])):
            for tau in [-N, -N // 2, 0, N // 2]:
                ans.update(directional_candidates(m, w, slope, tau, s))
    return [q for q in ans if m + q > 0]

def test_family(name, M, edges, ends):
    ms, ns, ss, us, ts = build(M, edges)
    rows = []
    for end in ends:
        births = sorted(set([1, max(1, end // 4), max(1, end // 2), end - 1, end]))
        best = None
        count = 0
        by_birth = []
        for birth in births:
            bb = None
            for e in sorted(set([0, birth // 2])):
                q0 = us[e] - M
                for q in candidates(ms[birth], ns[birth], ss[birth], q0, M):
                    r = transport(M, ms, ns, ss, edges, birth, end, q0, q)
                    if r is None:
                        continue
                    count += 1
                    row = dict(birth=birth, e=e, birth_N=ns[birth], end_N=ns[end], q_birth=[str(q.numerator), str(q.denominator)], q_end=[str(r['q'].numerator), str(r['q'].denominator)], initial_v2_B=vp(ms[birth] + q, 2), binary_den_end=val(r['q'].denominator, 2), price=r['price'], birth_price=r['birth_price'])
                    if bb is None or int(row['price']['paid']) < int(bb['price']['paid']):
                        bb = row
                    if best is None or int(row['price']['paid']) < int(best['price']['paid']):
                        best = row
            by_birth.append(bb)
        rows.append(dict(family=name, end=end, N=ns[end], S=ss[end], source=str(M), tested=count, best=best, best_by_birth=by_birth))
        print(name, end, 'transport best J/N', best['price']['J'] / ns[end], 'birth', best['birth'], 'tested', count, flush=True)
    return rows

def exact_examples():
    M = 1
    edges = [(8, 9, 95)]
    D, K = (8, 5)
    nxt = 3 ** D * 13 // (1 << K) + 1
    if nxt % 2 == 0:
        nxt += 1
    C = (1 << K) * nxt - 3 ** D * 13
    while math.gcd(nxt * C, 6) != 1:
        nxt += 2
        C = (1 << K) * nxt - 3 ** D * 13
    q = move(13, nxt, D, K, C, F(1, 2))
    r = price(M, nxt, 9 + K, 8 + D, F(0), q)
    require(r['P'] == '243' and r['Q'] == '13', "endpoint_transport: r['P'] == '243' and r['Q'] == '13'")
    require(q.denominator == 64, 'endpoint_transport: q.denominator == 64')
    require(int(r['paid']) >= 52 * (1 << K), "endpoint_transport: int(r['paid']) >= 52 * (1 << K)")
    q0 = F(16 - 13)
    q1 = move(13, nxt, D, K, C, q0)
    require(nxt + q1 == F(3 ** D * 16, 1 << K), 'endpoint_transport: nxt + q1 == F(3 ** D * 16, 1 << K)')
    require(q1.denominator == 2, 'endpoint_transport: q1.denominator == 2')
    return dict(later_edge=[D, K, C], later_bank=nxt, transported_counterexample=dict(q=[str(q.numerator), str(q.denominator)], price=r), binary_credit=dict(q_start=str(q0), v2_B_start=4, q_end=str(q1)))

def main():
    sys.set_int_max_str_digits(1000000)
    result = dict(formulas=formula_test(), examples=exact_examples())
    print('formula tests', result['formulas'], flush=True)
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    edges = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    result['source_one'] = test_family('source_one', int(data['source']), edges, [8, 16, 32, 64])
    result['actual'] = []
    for n in [8, 16, 32]:
        for family in ['regular', 'burst']:
            ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
            stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
            M, es = actual(ds, stretches)
            result['actual'].extend(test_family(family, M, es, [n]))
    result['seed_seven'] = test_family('seed_seven', 1, [(3, 2, 1), (2, 7, 65)] + [(1, 2, 1)] * 6, [2, 4, 6, 8])
    (LOCAL / 'endpoint_transport.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
