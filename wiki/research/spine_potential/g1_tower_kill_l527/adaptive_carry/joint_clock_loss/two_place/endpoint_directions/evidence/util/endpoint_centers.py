"""Exact endpoint-lattice and macroscopic-clock first tests.

Finite controls only. Output summaries use floating logarithms; every identity,
content formula, positivity, and claimed finite counterexample uses integers.
All disposable products are written to the evidence output directory.
"""
from checks import require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from paths import ROOT, OUT
LOCAL = OUT
JOINT = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss'
sys.path.insert(0, str(JOINT / 'evidence/util'))
from chain import chain, realizer, word_from_blocks

def val(n, p):
    require(n, 'endpoint_centers: n')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    e, power, step, powers = (0, p, 1, [])
    while n % power == 0:
        n //= power
        e += step
        powers.append((power, step))
        power *= power
        step *= 2
    for power, step in reversed(powers):
        if n % power == 0:
            n //= power
            e += step
    return e

def outside(n):
    require(n, 'endpoint_centers: n')
    n = abs(n) >> val(n, 2)
    return n // 3 ** val(n, 3)

def H(q):
    return max(abs(q.numerator), q.denominator)

def lg(x):
    if isinstance(x, F):
        return lg(abs(x.numerator)) - lg(x.denominator)
    require(x > 0, 'endpoint_centers: x > 0')
    shift = max(x.bit_length() - 60, 0)
    return shift + math.log2(x >> shift)

def price(M, m, N, S, q0, qk):
    A, B = (M + q0, m + qk)
    if A <= 0 or B <= 0:
        return None
    b, d = (q0.denominator, qk.denominator)
    L = math.lcm(b, d)
    U, V = (int(L * A), int(L * B))
    aa, zz = (3 ** S * U, (1 << N) * V)
    rr = zz - aa
    if not rr:
        return None
    gg = math.gcd(aa, rr)
    pp, qq = (aa // gg, rr // gg)
    alpha, beta = (A.numerator, B.numerator)
    require(math.gcd(U, V) == math.gcd(alpha, beta), 'endpoint_centers: math.gcd(U, V) == math.gcd(alpha, beta)')
    require(outside(gg) == math.gcd(outside(alpha), outside(beta)), 'endpoint_centers: outside(gg) == math.gcd(outside(alpha), outside(beta))')
    Jint = (M + 1) * H(q0) * H(qk) * outside(qq)
    delta = abs(B - F(3 ** S, 1 << N) * A)
    require(delta * L * (1 << N) == abs(rr), 'endpoint_centers: delta * L * (1 << N) == abs(rr)')
    identity = F((M + 1) * H(q0) * H(qk) * L * (1 << N), 2 ** val(rr, 2) * 3 ** val(rr, 3) * outside(gg)) * delta
    require(identity == Jint, 'endpoint_centers: identity == Jint')
    naive = min(F(1 << N, 2), F(3 ** S), F(1 << N, 2) * delta)
    vp2, vz2 = (val(U, 2), N + val(V, 2))
    vp3, vz3 = (S + val(U, 3), val(V, 3))
    if vp2 >= vz2:
        require(Jint >= 1 << N, 'endpoint_centers: Jint >= 1 << N')
        main = False
    elif vz3 < vp3:
        require(val(rr, 2) == vp2 and val(rr, 3) == vz3, 'endpoint_centers: val(rr, 2) == vp2 and val(rr, 3) == vz3')
        common = math.gcd(b, d)
        bp, dp = (b // common, d // common)
        charged = F(1 << N) * delta * b * H(qk) * F(dp, 2 ** val(dp, 2)) * F(3 ** val(alpha, 3), 3 ** (val(bp, 3) + val(beta, 3)))
        require(Jint >= charged, 'endpoint_centers: Jint >= charged')
        main = True
    else:
        main = False
    universal = min(F(1 << N), F(3 ** S * (M + 1), m + 1), F(1 << N, m + 1) * delta)
    require(Jint >= universal, 'endpoint_centers: Jint >= universal')
    return dict(J=lg(Jint), eta=lg(H(q0) * H(qk)), h0=lg(H(q0)), hk=lg(H(qk)), outQ=lg(outside(qq)), outg=lg(outside(gg)), R2=val(rr, 2), R3=val(rr, 3), U2=val(U, 2), U3=val(U, 3), V2=val(V, 2), V3=val(V, 3), delta=lg(delta), naive_fails=Jint < naive, main=main, qk_num=str(qk.numerator), qk_den=str(qk.denominator), P=str(pp), Q=str(qq), paid=str(Jint))

def build(M, edges):
    ms, ns, ss, us, ts = ([M], [0], [0], [F(M)], [])
    for D, K, C in edges:
        top = 3 ** D * ms[-1] + C
        m, r = divmod(top, 1 << K)
        require(r == 0 and m > 0 and (math.gcd(m * C, 6) == 1), 'endpoint_centers: r == 0 and m > 0 and (math.gcd(m * C, 6) == 1)')
        require(C ** 1000 <= 1 << 951 * K, 'endpoint_centers: C ** 1000 <= 1 << 951 * K')
        ts.append(F((1 << ns[-1]) * C, 3 ** (ss[-1] + D)))
        ms.append(m)
        ns.append(ns[-1] + K)
        ss.append(ss[-1] + D)
        us.append(F((1 << ns[-1]) * m, 3 ** ss[-1]))
        require(us[-1] == us[-2] + ts[-1], 'endpoint_centers: us[-1] == us[-2] + ts[-1]')
    return (ms, ns, ss, us, ts)

def actual(ds, stretches):
    word = word_from_blocks(ds, stretches + [[0]])
    seed = realizer(word)
    M = seed + 1 >> ds[0]
    shift = 1 << len(word) - ds[0]
    while M % 3 == 0:
        M += shift
    row = chain(ds, stretches, M)
    v = [val(m, 3) for m in row['banks']]
    edges = []
    for i, (D, K, C) in enumerate(zip(row['Dl'], row['Kl'], row['A'])):
        require(C % 3 ** v[i + 1] == 0, 'endpoint_centers: C % 3 ** v[i + 1] == 0')
        edges.append((D + v[i] - v[i + 1], K, C // 3 ** v[i + 1]))
    require(all((D > 0 and K > 0 for D, K, C in edges)), 'endpoint_centers: all((D > 0 and K > 0 for D, K, C in edges))')
    build(M, edges)
    return (M, edges)

def gauss(b1, b2):
    """Exact two-dimensional Gauss reduction in the Euclidean norm."""
    dot = lambda u, v: u[0] * v[0] + u[1] * v[1]
    while True:
        if dot(b2, b2) < dot(b1, b1):
            b1, b2 = (b2, b1)
        den = dot(b1, b1)
        num = dot(b1, b2)
        q = (2 * num + den) // (2 * den)
        if q == 0:
            return (b1, b2)
        b2 = (b2[0] - q * b1[0], b2[1] - q * b1[1])

def directional_candidates(m, w, delta0, tau, two_power=0):
    """Reduce a weighted lattice toward the real target q_k=delta0.

    This is a finite search, not a completeness or a shortest-vector claim.
    Both original coordinates are carried through each unimodular operation.
    """
    mod, scale = (3 ** w, 1 << two_power)
    r = -m * scale % mod
    b1, b2 = ((scale, r), (0, mod))
    num, den = (delta0.numerator, delta0.denominator)
    slope_scale = max(1, (abs(num) + den - 1) // den)
    wx, wy = (1 << max(tau, 0), 1 << max(-tau, 0))

    def image(b):
        d, u = b
        return (wx * slope_scale * den * d, wy * (den * u - num * d))

    def dot(b, c):
        x, y = image(b)
        z, t = image(c)
        return x * z + y * t
    while True:
        if dot(b2, b2) < dot(b1, b1):
            b1, b2 = (b2, b1)
        denominator, numerator = (dot(b1, b1), dot(b1, b2))
        q = (2 * numerator + denominator) // (2 * denominator)
        if q == 0:
            break
        b2 = (b2[0] - q * b1[0], b2[1] - q * b1[1])
    ans = set()
    for i in range(-1, 2):
        for j in range(-1, 2):
            d, u = (i * b1[0] + j * b2[0], i * b1[1] + j * b2[1])
            if d <= 0 or math.gcd(u, d) != 1:
                continue
            require((m * d + u) % mod == 0, 'endpoint_centers: (m * d + u) % mod == 0')
            ans.add(F(u, d))
    return ans

def thue_candidates(m, w, two_power=0):
    mod, scale = (3 ** w, 1 << two_power)
    r = -m * scale % mod
    if r > mod // 2:
        r -= mod
    b1, b2 = gauss((1, r), (0, mod))
    ans = set()
    for i in range(-2, 3):
        for j in range(-2, 3):
            d = scale * (i * b1[0] + j * b2[0])
            u = i * b1[1] + j * b2[1]
            if d <= 0 or math.gcd(u, d) != 1:
                continue
            require((m * d + u) % mod == 0, 'endpoint_centers: (m * d + u) % mod == 0')
            ans.add(F(u, d))
    return ans

def summarize(rec):
    return {k: v for k, v in rec.items() if k not in {'P', 'Q', 'paid', 'qk_num', 'qk_den'}}

def lattice_test(name, M, edges, endpoints):
    ms, ns, ss, us, ts = build(M, edges)
    rows = []
    for j in endpoints:
        for e in sorted(set([0, j // 4, j // 2, j - 1])):
            centers = [('prefix', us[e] - M)]
            if e + 1 < len(ts) and ts[e + 1] != ts[e]:
                centers.append(('geometric', us[e] - M + ts[e] ** 2 / (ts[e] - ts[e + 1])))
            maxw = min(ss[j] + 2, max(12, 2 * ms[j].bit_length()))
            ws = sorted(set(range(1, min(maxw, 32) + 1)) | {maxw * t // 32 for t in range(1, 33)})
            candidates = {F(0)}
            for w in ws:
                for s in sorted(set([0, 1, max(0, (ns[j] - ns[e]) // 4)])):
                    candidates.update(thue_candidates(ms[j], w, s))
            for label, q0 in centers:
                baseline = price(M, ms[j], ns[j], ss[j], q0, F(0))
                if baseline is None:
                    continue
                best, best_q = (baseline, F(0))
                naive_count = 0
                count = 0
                for qk in candidates:
                    r = price(M, ms[j], ns[j], ss[j], q0, qk)
                    if r is None:
                        continue
                    count += 1
                    naive_count += r['naive_fails']
                    if int(r['paid']) < int(best['paid']):
                        best, best_q = (r, qk)
                rows.append(dict(family=name, j=j, e=e, center=label, N=ns[j], S=ss[j], logM=lg(M), logm=lg(ms[j]), tested=count, naive_failures=naive_count, baseline=summarize(baseline), best=best, saving=baseline['J'] - best['J']))
        print(name, j, 'best J/N', min((r['best']['J'] / r['N'] for r in rows if r['j'] == j)), 'max saving', max((r['saving'] for r in rows if r['j'] == j)), flush=True)
    return rows

def exact_counterexample():
    state = 255
    word = [1] * 8 + [0] * 5 + [1] + [0] * 2
    for ch in word:
        require(state % 2 == ch, 'endpoint_centers: state % 2 == ch')
        state = (3 * state + 1) // 2 if ch else state // 2
    require(state == 77, 'endpoint_centers: state == 77')
    require((1 << 9) * 39 == 3 ** 9 + 285, 'endpoint_centers: (1 << 9) * 39 == 3 ** 9 + 285')
    require((1 << 9) * 13 == 3 ** 8 + 95, 'endpoint_centers: (1 << 9) * 13 == 3 ** 8 + 95')
    require(95 ** 1000 <= 1 << 951 * 9, 'endpoint_centers: 95 ** 1000 <= 1 << 951 * 9')
    r = price(1, 13, 9, 8, F(0), F(1, 2))
    require(int(r['paid']) == 52 and int(r['P']) == 243 and (int(r['Q']) == 13), "endpoint_centers: int(r['paid']) == 52 and int(r['P']) == 243 and (int(r['Q']) == 13)")
    require(r['naive_fails'], "endpoint_centers: r['naive_fails']")
    return r

def run():
    sys.set_int_max_str_digits(1000000)
    result = {'naive_counterexample': exact_counterexample()}
    asset = JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json'
    data = json.loads(asset.read_text())
    source_edges = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    result['source_one'] = lattice_test('source_one', int(data['source']), source_edges, [8, 16, 32, 64])
    result['actual'] = []
    for n in [8, 16, 32]:
        for family in ['regular', 'burst']:
            ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
            stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
            M, edges = actual(ds, stretches)
            result['actual'].extend(lattice_test(family, M, edges, [n]))
    (LOCAL / 'endpoint_centers.json').write_text(json.dumps(result, indent=2) + '\n')
    print('exact counterexample', result['naive_counterexample'], flush=True)
if __name__ == '__main__':
    run()
