"""Exact finite first tests; no asymptotic or orbit-exclusion assertion.

Paths resolve from this file. Disposable products use evidence/output/.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math
HERE = Path(__file__).resolve().parents[1] / 'output'
BASE = Path(__file__).resolve().parents[3]
import sys
sys.path.insert(0, str(BASE / 'packet_trees/evidence/util'))
from common import require
WORDS = json.loads((BASE / 'packet_trees/evidence/assets/words.json').read_text())

def out(n):
    n = abs(n)
    require(n, 'exact obligation: n')
    n >>= (n & -n).bit_length() - 1
    while n % 3 == 0:
        n //= 3
    return n

def height(q):
    return max(abs(q.numerator), q.denominator)

def history(es):
    ms = [es[0]['m']]
    ns, ss = ([0], [0])
    for e in es:
        require(ms[-1] == e['m'], "exact obligation: ms[-1] == e['m']")
        require(e['m2'] << e['K'] == 3 ** e['D'] * e['m'] + e['C'], "exact obligation: e['m2'] << e['K'] == 3 ** e['D'] * e['m'] + e['C']")
        ms.append(e['m2'])
        ns.append(ns[-1] + e['K'])
        ss.append(ss[-1] + e['D'])
    return (ms, ns, ss)

def relation(ms, ns, ss, qs):
    L = math.lcm(*(q.denominator for q in qs))
    aa = [int(L * (m + q)) for m, q in zip(ms, qs)]
    require(min(aa) > 0, 'exact obligation: min(aa) > 0')
    residuals = [(aa[i + 1] << ns[i + 1] - ns[i]) - 3 ** (ss[i + 1] - ss[i]) * aa[i] for i in range(len(qs) - 1)]
    terms = [3 ** ss[-1] * aa[0]] + [(r << ns[i]) * 3 ** (ss[-1] - ss[i + 1]) for i, r in enumerate(residuals)] + [-(aa[-1] << ns[-1])]
    require(sum(terms) == 0, 'exact obligation: sum(terms) == 0')
    active = [v for v in terms if v]
    g = math.gcd(*active)
    yp = [v // g for v in active]
    W = (ms[0] + 1) * math.prod((height(q) for q in qs)) * math.prod((out(r) for r in residuals if r))
    outside = math.prod((out(y) for y in yp))
    H = max(map(abs, yp))
    hg = out(g)
    active_links = sum((bool(r) for r in residuals))
    Wstar = F(W, hg ** (active_links + 1))
    require(math.gcd(hg, L) == 1, 'exact obligation: math.gcd(hg, L) == 1')
    require(all((a % hg == 0 for a in aa)), 'exact obligation: all((a % hg == 0 for a in aa))')
    shifted_numerators = [m * q.denominator + q.numerator for m, q in zip(ms, qs)]
    require(math.gcd(*aa) == math.gcd(*shifted_numerators), 'exact obligation: math.gcd(*aa) == math.gcd(*shifted_numerators)')
    require(hg == out(math.gcd(*shifted_numerators)), 'exact obligation: hg == out(math.gcd(*shifted_numerators))')
    require(all(((m + 1) * height(q) >= hg for m, q in zip(ms, qs))), 'exact obligation: all(((m + 1) * height(q) >= hg for m, q in zip(ms, qs)))')
    require(Wstar >= math.prod((height(q) for q in qs[1:])), 'exact obligation: Wstar >= math.prod((height(q) for q in qs[1:]))')
    require(Wstar * (ms[-1] + 1) >= (ms[0] + 1) * height(qs[0]), 'exact obligation: Wstar * (ms[-1] + 1) >= (ms[0] + 1) * height(qs[0])')
    require(H * Wstar >= (1 << ns[-1]) * outside, 'exact obligation: H * Wstar >= (1 << ns[-1]) * outside')
    require(H <= 2 * (1 << ns[-1]) * ms[-1] * math.prod((height(q) for q in qs)), 'exact obligation: H <= 2 * (1 << ns[-1]) * ms[-1] * math.prod((height(q) for q in qs))')
    require(H <= 2 * (1 << ns[-1]) * (ms[-1] + 1) ** 2 * Wstar ** 2, 'exact obligation: H <= 2 * (1 << ns[-1]) * (ms[-1] + 1) ** 2 * Wstar ** 2')
    require(H * aa[0] * math.prod((out(r) for r in residuals if r)) >= (1 << ns[-1]) * outside, 'exact obligation: H * aa[0] * math.prod((out(r) for r in residuals if r)) >= (1 << ns[-1]) * outside')
    require(aa[0] <= (ms[0] + 1) * math.prod((height(q) for q in qs)), 'exact obligation: aa[0] <= (ms[0] + 1) * math.prod((height(q) for q in qs))')
    require(H <= 2 * (1 << ns[-1]) * (ms[-1] + 1) * W, 'exact obligation: H <= 2 * (1 << ns[-1]) * (ms[-1] + 1) * W')
    zeros = [[i for i in range(len(yp)) if mask >> i & 1] for mask in range(1, (1 << len(yp)) - 1) if sum((yp[i] for i in range(len(yp)) if mask >> i & 1)) == 0]
    return dict(L=L, A=aa, Q=residuals, terms=terms, primitive=yp, W=W, Wstar=str(Wstar), H=H, outside=outside, zeros=zeros)

def rationals_by_height(cap):
    by = [[] for _ in range(cap + 1)]
    for d in range(1, cap + 1):
        for p in range(-cap, cap + 1):
            if math.gcd(p, d) == 1:
                by[max(abs(p), d)].append((p, d))
    return by

def paid_cover(M, m, N, S, R, cap):
    """All pairs with H(q0)H(q1)out(raw Q)<=cap, without a height cutoff.

    Completeness: each of the three integer factors is at least one,
    hence H(q0)H(q1)<=cap. Zero residuals are reported separately.
    """
    by = rationals_by_height(cap)
    tw, th = (1 << N, 3 ** S)
    best = None
    count = candidates = zeros = 0
    for h in range(1, cap + 1):
        for p, d in by[h]:
            if M * d + p <= 0:
                continue
            for hh in range(1, cap // h + 1):
                for pp, dd in by[hh]:
                    if m * dd + pp <= 0:
                        continue
                    candidates += 1
                    L = math.lcm(d, dd)
                    Q = L * R + tw * (L // dd) * pp - th * (L // d) * p
                    if not Q:
                        zeros += 1
                        continue
                    P = h * hh * out(Q)
                    if P <= cap:
                        count += 1
                        row = dict(P=P, q0=str(F(p, d)), q1=str(F(pp, dd)), Q=Q, L=L)
                        if best is None or P < best['P']:
                            best = row
    return dict(cap=cap, candidates=candidates, cheap_pairs=count, zero_pairs=zeros, best=best)

def main():
    output = {}
    free = []
    for w in WORDS:
        es = w['edges']
        ms, ns, ss = history(es)
        for length in (1, 2, 4, 8):
            if length > len(es):
                continue
            p = 0
            e = length
            N, S = (ns[e], ss[e])
            R = (ms[e] << N) - 3 ** S * ms[0]
            q = F(R - 1, 3 ** S)
            L = q.denominator
            Q = L * R - 3 ** S * int(L * q)
            require(Q == L and out(Q) == 1 and (ms[0] + q > 0), 'exact obligation: Q == L and out(Q) == 1 and (ms[0] + q > 0)')
            free.append(dict(word=w['name'], length=length, N=N, S=S, start_height=height(q), paid_price=height(q), free_gain=N))
    output['unpriced_start'] = free
    deg = []
    for w in WORDS:
        if w['name'] not in ('content_27', 'chronology_379', 'prefix_first_4099'):
            continue
        es = w['edges'][:2]
        ms, ns, ss = history(es)
        qs = [F((1 << es[0]['K']) - ms[0]), F(3 ** es[0]['D'] + (1 << es[1]['K']) - ms[1]), F(3 ** es[1]['D'] - ms[2])]
        z = relation(ms, ns, ss, qs)
        require(z['Q'] == [1 << ns[-1], -3 ** ss[-1]], "exact obligation: z['Q'] == [1 << ns[-1], -3 ** ss[-1]]")
        require(all(z['terms']) and z['zeros'], "exact obligation: all(z['terms']) and z['zeros']")
        deg.append(dict(word=w['name'], centers=list(map(str, qs)), N=ns[-1], **z))
    output['crossing_degeneracies'] = deg
    w = next((w for w in WORDS if w['name'] == 'content_27'))
    ms, ns, ss = history(w['edges'][:2])
    small = sorted({F(p, d) for p in range(-3, 4) for d in range(1, 4)})
    checked = degenerate = 0
    for qs in product(small, repeat=3):
        if any((m + q <= 0 for m, q in zip(ms, qs))):
            continue
        z = relation(ms, ns, ss, qs)
        checked += 1
        degenerate += bool(z['zeros'])
    output['chain_checks'] = dict(checked=checked, degenerate=degenerate)
    print('Chain identity/height checks:', output['chain_checks'], flush=True)
    old = json.loads((HERE.parent / 'assets/chain_witnesses.json').read_text())
    repaired = []
    for row in old:
        w = next((w for w in WORDS if w['name'] == row['word']))
        ms, ns, ss = history(w['edges'])
        p, j = (row['p'], row['j'])
        cs = list(map(F, row['centers']))
        z = relation([ms[0], ms[p], ms[j]], [0, ns[p], ns[j]], [0, ss[p], ss[j]], cs)
        require(not z['zeros'], "exact obligation: not z['zeros']")
        repaired.append(dict(word=w['name'], j=j, p=p, centers=list(map(str, cs)), **z))
    output['repaired_old_chain_witnesses'] = repaired
    new = json.loads((HERE / 'content_price.json').read_text())
    coupled = []
    for w in WORDS:
        rows = sorted((z for z in new['rows'] if z['word'] == w['name']), key=lambda z: z['j'])
        if len(rows) < 2:
            continue
        ms, ns, ss = history(w['edges'])
        for left, right in zip(rows, rows[1:]):
            p, j = (left['j'], right['j'])
            qp = F(left['best']['qj'])
            qj = F(right['best']['qj'])
            qa, qb = (F(left['best']['q0']), F(right['best']['q0']))
            R = (ms[j] << ns[j] - ns[p]) - 3 ** (ss[j] - ss[p]) * ms[p]
            qt = (3 ** (ss[j] - ss[p]) * qp - R) / (1 << ns[j] - ns[p])
            for label, cs in [('old_source_new_end', [qa, qp, qj]), ('new_source_old_middle', [qb, qp, qj]), ('transport', [qa, qp, qt])]:
                z = relation([ms[0], ms[p], ms[j]], [0, ns[p], ns[j]], [0, ss[p], ss[j]], cs)
                mu = ns[j] - math.log2(F(z['Wstar']))
                gamma = math.log2(z['H']) - math.log2(z['outside'])
                coupled.append(dict(word=w['name'], p=p, j=j, kind=label, centers=list(map(str, cs)), mu=mu, Gamma=gamma, **z))
    output['coupled_new_minima'] = coupled
    covers = []
    for w in WORDS:
        if w['name'] not in ('content_27', 'chronology_379', 'prefix_first_4099', 'regular_ramp', 'shallow_burst'):
            continue
        es = w['edges']
        ms, ns, ss = history(es)
        for length in (1, 2, 4):
            if length > len(es):
                continue
            N, S = (ns[length], ss[length])
            R = (ms[length] << N) - 3 ** S * ms[0]
            z = paid_cover(ms[0], ms[length], N, S, R, 64)
            row = dict(word=w['name'], length=length, N=N, S=S, **z)
            covers.append(row)
            print('Paid complete threshold:', w['name'], length, z['cheap_pairs'], z['best'], flush=True)
    output['paid_covers'] = covers
    require(3 ** 89 < 2 ** 144 and 199 ** 2 < 5 * 89 ** 2, 'exact obligation: 3 ** 89 < 2 ** 144 and 199 ** 2 < 5 * 89 ** 2')
    output['theta_window'] = dict(rational_upper='55/144', Gamma_lower=True)
    (HERE / 'checks.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()
