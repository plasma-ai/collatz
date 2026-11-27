"""Exact all-cut alignment tradeoff and finite exceptional-cut controls.

Writes only beside this file. No finite family is an infinite growing-clock path.
"""
from local_checks import require, OUT
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from source_phase import H, JOINT, lg, price
HERE = OUT

def exponent(K):
    target = (1 << K) - 7
    D = 0
    for j in range(3, K + 1):
        if pow(3, D, 1 << j + 1) != target % (1 << j + 1):
            D += 1 << j - 2
    D += 1 << K - 1
    require(pow(3, D, 1 << K + 1) == target % (1 << K + 1), 'pow(3, D, 1 << K + 1) == target % (1 << K + 1)')
    return D

def build(M, edges):
    ms, ns, ss, us = ([M], [0], [0], [F(M)])
    for D, K, C in edges:
        m, rem = divmod(3 ** D * ms[-1] + C, 1 << K)
        require(not rem and m > 0 and (math.gcd(6, m * C) == 1), 'not rem and m > 0 and (math.gcd(6, m * C) == 1)')
        ms.append(m)
        ns.append(ns[-1] + K)
        ss.append(ss[-1] + D)
        us.append(F(m << ns[-1], 3 ** ss[-1]))
    return (ms, ns, ss, us)

def convergents(num, den):
    n, d = (num, den)
    pm, p, rm, r = (0, 1, 1, 0)
    em, err = (-num, den)
    while d:
        a, rem = divmod(n, d)
        pn, rn, en = (a * p + pm, a * r + rm, a * err + em)
        if rem:
            yield (pn, rn, en, d // rem)
        pm, p, rm, r, em, err = (p, pn, r, rn, err, en)
        n, d = (d, rem)

def check_candidate(M, hist, edges, e, j, g, s, z, w, b, r, Q, an):
    ms, ns, ss, us = hist
    me, m, N, S = (ms[e], ms[j], ns[j], ss[j])
    L, T = (N - ns[e], S - ss[e])
    h = me // g
    if b < 1 or math.gcd(r, 6 * g) != 1 or math.gcd(b, 3 * h) != 1 or (s and b % 2 == 0):
        return None
    d = (1 << s) * 3 ** z * r
    u = g * 3 ** w * b - m * d
    require(math.gcd(u, d) == 1 and Q and (math.gcd(Q, 6) == 1), 'math.gcd(u, d) == 1 and Q and (math.gcd(Q, 6) == 1)')
    q, q0 = (F(u, d), us[e] - M)
    P0 = (M + 1) * H(q0)
    gamma = max(F(1), abs(q))
    W = P0 * H(q) * abs(Q)
    omega = F(W, 1 << N)
    delta = F(m) * (1 - us[e] / us[j])
    error = q + delta
    require(error == F(g * 3 ** w * Q, (1 << L) * 3 ** z * r), 'error == F(g * 3 ** w * Q, (1 << L) * 3 ** z * r)')
    require(abs(error) <= (m + 1) * omega, 'abs(error) <= (m + 1) * omega')
    D, _, C = edges[e]
    factor = F(C * m, 3 ** D) * (us[e] / us[j]) / (1 + (m + 1) * omega)
    require(me * gamma >= factor, 'me * gamma >= factor')
    lam = F(1 << L - s, r * abs(Q))
    require(F(an) <= lam < an + 2, 'F(an) <= lam < an + 2')
    require(F(W) == F(P0 * 3 ** z * (1 << L)) * gamma / lam, 'F(W) == F(P0 * 3 ** z * (1 << L)) * gamma / lam')
    require(lam >= factor * 3 ** z / omega, 'lam >= factor * 3 ** z / omega')
    return dict(e=e, s=s, z=z, w=w, g=str(g), b=str(b), r=str(r), Q=str(Q), a_next=an, W=str(W), source_cost=str(P0), endpoint_shift=str(q), J_over_N=lg(W) / N, cheap=W ** 100 < 1 << 99 * N)

def scan(M, edges, cuts, endpoints, include_content=True):
    hist = build(M, edges)
    ms, ns, ss, us = hist
    results = []
    for j in endpoints:
        count = cells = cheap = global_checks = 0
        best = None
        for e in sorted(set(cuts(j))):
            L, T = (ns[j] - ns[e], ss[j] - ss[e])
            gs = {1, ms[e], math.gcd(ms[e], ms[j]), math.gcd(ms[e], 5), math.gcd(ms[e], 19)} if include_content else {1}
            sv = {0, 1, L // 2, L - 1}
            params = {(s, z, 0) for s in sv if 0 <= s < L for z in (0, 1)}
            params |= {(0, 0, w) for w in {1, T // 2, T - 1} if 0 < w < T}
            for g in sorted(gs):
                h = ms[e] // g
                for s, z, w in sorted(params):
                    num, den = (h * 3 ** (T + z - w), 1 << L - s)
                    cells += 1
                    for b, r, Q, an in convergents(num, den):
                        item = check_candidate(M, hist, edges, e, j, g, s, z, w, b, r, Q, an)
                        if item is None:
                            continue
                        count += 1
                        cheap += item['cheap']
                        new_best = best is None or int(item['W']) < int(best['W'])
                        if new_best or count % 97 == 0:
                            got = price(M, ms[j], ns[j], ss[j], us[e] - M, F(item['endpoint_shift']))
                            require(got and got[0] == int(item['W']) and (got[1] == Q), "got and got[0] == int(item['W']) and (got[1] == Q)")
                            global_checks += 1
                        if new_best:
                            best = item
        row = dict(j=j, N=ns[j], S=ss[j], cells=cells, candidates=count, full_global_gcd_checks=global_checks, cheap=cheap, best=best)
        results.append(row)
        print('cut scan', j, ns[j], count, cheap, best['J_over_N'], flush=True)
    return results

def cycle_edges():
    raw = json.loads((JOINT / 'two_place/endpoint_directions/word_returns/evidence/assets/cycle_inputs.json').read_text())[0]
    m = int(raw['start_bank'])
    es = []
    for D, K in raw['edges_D_K']:
        C = -pow(3, D, 1 << K) * m % (1 << K)
        require(C and C ** 1000 <= 1 << 951 * K, 'C and C ** 1000 <= 1 << 951 * K')
        m, r = divmod(3 ** D * m + C, 1 << K)
        require(not r and math.gcd(m * C, 6) == 1, 'not r and math.gcd(m * C, 6) == 1')
        es.append((D, K, C))
    require(m == 1, 'm == 1')
    return es

def late_cut_controls(es):
    nc, sc = (sum((t[1] for t in es)), sum((t[0] for t in es)))
    rows = []
    for reps in (1, 2, 4, 8, 64):
        ne, se = (reps * nc, reps * sc)
        ue = F(1 << ne, 3 ** se)
        q0, qj = (ue - 1, F(1, 2))
        W, Q, _ = price(1, 13, ne + 9, se + 8, q0, qj)
        require(Q == 13 and W == 52 * H(q0), 'Q == 13 and W == 52 * H(q0)')
        require(W < 1 << ne + 8, 'W < 1 << ne + 8')
        rows.append(dict(repeated_cycle=reps, source=1, prefix_N=ne, N=ne + 9, source_cut_fraction=F(ne, ne + 9).__str__(), J_over_N=lg(W) / (ne + 9), saving_bits=ne + 9 - lg(W), primitive_Q=13, tail_edge=[8, 9, 95], endpoint_shift='1/2'))
    return rows

def exceptional_cut_controls(es):
    nc = sum((t[1] for t in es))
    m, N, c = (1, 0, 32)
    for D, K, C in es:
        m = 3 ** D * m + C >> K
        N += K
        require(m << N <= 3 ** N << c, 'm << N <= 3 ** N << c')
    rows, scans = ([], [])
    for K in (6, 8, 10, 12, 14):
        D = exponent(K)
        reps = (4 * D + nc - 1) // nc
        ne = reps * nc
        require(ne >= 4 * D, 'ne >= 4 * D')
        burst_m, rem = divmod(3 ** D + 7, 1 << K)
        require(not rem and math.gcd(burst_m, 6) == 1, 'not rem and math.gcd(burst_m, 6) == 1')
        m, n, s = (burst_m, ne + K, reps * sum((t[0] for t in es)) + D)
        r = max(1, D // 10)
        tails = []
        power3 = 3 ** n
        require(m << n <= power3 << c, 'm << n <= power3 << c')
        for _ in range(r):
            d, toll = next(((d, (8 - pow(3, d, 16) * (m % 16)) % 16) for d in range(2, 6) if (8 - pow(3, d, 16) * (m % 16)) % 16 in (1, 5, 7)))
            m, rem = divmod(3 ** d * m + toll, 8)
            require(not rem and math.gcd(m, 6) == 1, 'not rem and math.gcd(m, 6) == 1')
            n += 3
            s += d
            power3 *= 27
            require(m << n <= power3 << c, 'm << n <= power3 << c')
            tails.append((d, 3, toll))
        require(7 ** 1000 <= 1 << 951 * K, '7 ** 1000 <= 1 << 951 * K')
        se = reps * sum((t[0] for t in es))
        source_cost = 2 * H(F(1 << ne, 3 ** se) - 1)
        require(source_cost ** 100 < 1 << 99 * n, 'source_cost ** 100 < 1 << 99 * n')
        row = dict(K=K, D=str(D), repetitions=reps, tail_edges=r, source=1, fixed_envelope_c=c, N=n, S=s, prefix_N=ne, cut_fraction=ne / n, jump_fraction=D / n, source_price_bits=lg(source_cost), source_cost_passes_one_percent=True, all_floors_exact=True, minimum_clock=3, original_actual_word_phase_claimed=False, tail_rule='Least D in 2..5 with C=(8-3^D*m) mod16 in {1,5,7}; K=3')
        rows.append(row)
        if K <= 8:
            edges = es * reps + [(D, K, 7)] + tails
            cut = len(es) * reps
            scans.append(dict(K=K, scan=scan(1, edges, lambda j: [cut], [len(edges)], False)))
    return (rows, scans)

def main():
    sys.set_int_max_str_digits(1000000)
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    edges = [tuple((int(e[k]) for k in ('D', 'K', 'C'))) for e in data['sequence'][:32]]
    chosen = lambda j: {0, j // 4, j // 2, 3 * j // 4, j - 2, j - 1}
    same_history = scan(int(data['source']), edges, chosen, [8, 16, 32])
    seed_seven = scan(1, [(3, 2, 1), (2, 7, 65)], lambda j: range(j), [1, 2])
    unit_cycle = scan(1, [(1, 2, 1)], lambda j: [0], [1])
    cycles = cycle_edges()
    late = late_cut_controls(cycles)
    exceptional, scans = exceptional_cut_controls(cycles)
    ans = dict(same_source_history=same_history, seed_seven=seed_seven, unit_cycle=unit_cycle, late_cut_controls=late, exceptional_controls=exceptional, exceptional_scans=scans, scope='Selected cuts/content/valuation cells; every proper convergent in each tested cell. Exact tradeoff checks for every valid candidate. Generalized finite controls do not have growing minimum clocks or one compatible actual-word phase.')
    (HERE / 'cut_tradeoff.json').write_text(json.dumps(ans, indent=2) + '\n')
    print('late cut controls', [(t['repeated_cycle'], t['saving_bits']) for t in late], flush=True)
    print('exceptional cuts', [(t['K'], t['N'], t['jump_fraction']) for t in exceptional], flush=True)
if __name__ == '__main__':
    main()
