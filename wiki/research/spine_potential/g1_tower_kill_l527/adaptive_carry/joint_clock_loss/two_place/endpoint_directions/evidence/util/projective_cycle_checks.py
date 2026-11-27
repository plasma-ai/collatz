"""Check projective charges, cycle accounting, and stored exact witnesses."""
from checks import require
from fractions import Fraction as F
from functools import reduce
import json
import math
from endpoint_centers import LOCAL, H, lg, outside, price, val
from endpoint_transport import move, vp

def projective():
    qs = sorted({F(u, d) for u in range(-3, 4) for d in range(1, 4)})
    count = 0
    for M in [1, 5]:
        for m in [1, 5, 7, 13]:
            for N in range(1, 6):
                for S in range(1, 6):
                    for q0 in qs:
                        for q in qs:
                            r = price(M, m, N, S, q0, q)
                            if r is None:
                                continue
                            P, Q = (int(r['P']), int(r['Q']))
                            rho = F(P + Q, P)
                            lower = F(1 << N) * outside(Q) * F(2) ** (-vp(rho, 2))
                            require(int(r['paid']) >= lower, "projective_cycle_checks: int(r['paid']) >= lower")
                            count += 1
    for q in qs:
        if 1 + q > 0:
            move(1, 1, 2, 3, -1, q)
    five = 0
    for q in qs:
        if 1 + q <= 0:
            continue
        u, d = (q.numerator, q.denominator)
        beta = d + u
        g = math.gcd(25 * u - 7 * d, 32 * d)
        require(g == 2 ** min(5, val(beta, 2)) * 5 ** min(2, val(d, 5)), 'projective_cycle_checks: g == 2 ** min(5, val(beta, 2)) * 5 ** min(2, val(d, 5))')
        require(1 + F(25 * u - 7 * d, 32 * d) == F(25, 32) * (1 + q), 'projective_cycle_checks: 1 + F(25 * u - 7 * d, 32 * d) == F(25, 32) * (1 + q)')
        five += 1
    return dict(projective_prices=count, five_controls=five)

def cycle_row(source, edges):
    m = source
    N = S = 0
    Cprod = 1
    terms = [source]
    for D, K, C in edges:
        require(C > 0 and C ** 1000 <= 1 << 951 * K, 'projective_cycle_checks: C > 0 and C ** 1000 <= 1 << 951 * K')
        nxt, rem = divmod(3 ** D * m + C, 1 << K)
        require(rem == 0 and math.gcd(nxt * C, 6) == 1, 'projective_cycle_checks: rem == 0 and math.gcd(nxt * C, 6) == 1')
        terms = [3 ** D * z for z in terms] + [(1 << N) * C]
        N += K
        S += D
        Cprod *= C
        m = nxt
    require(m == source, 'projective_cycle_checks: m == source')
    require(sum(terms) == (1 << N) * source, 'projective_cycle_checks: sum(terms) == (1 << N) * source')
    require(math.prod((outside(z) for z in terms)) == source * Cprod, 'projective_cycle_checks: math.prod((outside(z) for z in terms)) == source * Cprod')
    g = reduce(math.gcd, terms)
    require(math.gcd(g, 6) == 1 and source % g == 0, 'projective_cycle_checks: math.gcd(g, 6) == 1 and source % g == 0')
    primitive = [z // g for z in terms]
    require(val(sum(primitive), 2) == N and min((val(z, 2) for z in primitive)) == 0, 'projective_cycle_checks: val(sum(primitive), 2) == N and min((val(z, 2) for z in primitive)) == 0')
    require(math.prod((outside(z) for z in primitive)) == source * Cprod // g ** len(terms), 'projective_cycle_checks: math.prod((outside(z) for z in primitive)) == source * Cprod // g ** len(terms)')
    require(max(primitive) <= (1 << N) * source, 'projective_cycle_checks: max(primitive) <= (1 << N) * source')
    require(Cprod ** 1000 <= 1 << 951 * N, 'projective_cycle_checks: Cprod ** 1000 <= 1 << 951 * N')
    return dict(source=source, edges=len(edges), N=N, S=S, gcd=g, log_outside_product=lg(source * Cprod) - len(terms) * lg(g))

def cycles():
    samples = []
    for r in [1, 2, 4, 8]:
        samples.append(cycle_row(1, [(5, 8, 13)] * r))
        samples.append(cycle_row(5, [(41, 65, 5 * (2 ** 65 - 3 ** 41))] * r))
        samples.append(cycle_row(1, [(3, 2, 1), (2, 7, 65)] * r))
        samples.append(cycle_row(7, [(2, 7, 65), (3, 2, 1)] * r))
    repeated = []
    for r in [1, 4, 16, 64, 256]:
        p = price(1, 1, 8 * r, 5 * r, F(0), F(0))
        require(int(p['paid']) == 2 * (2 ** (8 * r) - 3 ** (5 * r)), "projective_cycle_checks: int(p['paid']) == 2 * (2 ** (8 * r) - 3 ** (5 * r))")
        repeated.append(dict(repetitions=r, N=8 * r, price=p))
    return dict(fixed_support_accounts=samples, repeated_cycle_baseline=repeated)

def joint_witnesses():
    file = LOCAL / 'endpoint_joint_cf.json'
    data = json.loads(file.read_text())
    count = 0
    for rows in data.values():
        for row in rows:
            for field in ['best', 'best_one_sided']:
                z = row[field]
                q0 = F(int(z['q0_num']), int(z['q0_den']))
                q = F(int(z['qk_num']), int(z['qk_den']))
                p = price(int(row['source']), int(row['bank']), row['N'], row['S'], q0, q)
                require(p is not None, 'projective_cycle_checks: p is not None')
                require((p['P'], p['Q'], p['paid']) == (z['P'], z['Q'], z['paid']), "projective_cycle_checks: (p['P'], p['Q'], p['paid']) == (z['P'], z['Q'], z['paid'])")
                count += 1
    return dict(exact_winners_rechecked=count)

def main():
    result = dict(projective=projective(), cycles=cycles(), joint=joint_witnesses())
    (LOCAL / 'projective_cycle_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(result['projective'], result['joint'], flush=True)
    print('cycle accounts', len(result['cycles']['fixed_support_accounts']), flush=True)
if __name__ == '__main__':
    main()
