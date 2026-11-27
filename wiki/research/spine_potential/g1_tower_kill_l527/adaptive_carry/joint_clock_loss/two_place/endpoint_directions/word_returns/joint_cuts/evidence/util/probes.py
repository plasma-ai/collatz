"""Finite falsification probes. All witness predicates are integer-exact.

Floating logarithms rank candidates and summarize; they certify no bound.
Disposable output stays in the owner evidence output directory. Run from the project root under the wrapper.
"""
from local_checks import require, OUT
from pathlib import Path
from fractions import Fraction
import importlib.util
import json
import math
import sys
import time
HERE = OUT
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').exists()))
JOINT = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss'
sys.path.insert(0, str(JOINT / 'evidence/util'))
from chain import chain, realizer, word_from_blocks, v3

def lg(n):
    require(n > 0, 'n > 0')
    s = max(0, n.bit_length() - 60)
    return s + math.log2(n >> s)

def entropy(k, n, s):
    return k * math.log2(math.e * (n + s) / k)

def replay(M, es, floor=False):
    m = M
    N = S = 0
    sumlog = 0.0
    banks = [M]
    for D, K, C in es:
        require(D >= 1 and K >= 1 and (math.gcd(m * C, 6) == 1) and (C > 0), 'D >= 1 and K >= 1 and (math.gcd(m * C, 6) == 1) and (C > 0)')
        q, r = divmod(3 ** D * m + C, 1 << K)
        require(r == 0 and q > 0 and (math.gcd(q, 6) == 1), 'r == 0 and q > 0 and (math.gcd(q, 6) == 1)')
        if floor:
            require(C ** 1000 <= 1 << 951 * K, 'C ** 1000 <= 1 << 951 * K')
        m = q
        N += K
        S += D
        sumlog += lg(C)
        banks.append(m)
    k = len(es)
    L = N - lg(M) - sumlog
    eps = 49 / (2000 * (0.951 + math.log2(3) - 1))
    return dict(M=str(M), m=str(m), k=k, N=N, S=S, loss=L, entropy=entropy(k, N, S), A0=L / entropy(k, N, S), Aeps=(L - eps * (lg(M) + sumlog + lg(m))) / entropy(k, N, S), max_bank_bits=max((lg(b) for b in banks)), edges=[list(e) for e in es])

def forced(m, D, K):
    x = 3 ** D * m
    C = -x % (1 << K)
    n = x + C >> K
    if C and math.gcd(C * n, 6) == 1:
        return (D, K, C, n)

def outgoing(m, kmin, kmax, dmax, floor=False):
    masks = [(1 << K) - 1 for K in range(kmin, kmax + 1)]
    bounds = [1 << (951 * K + 999) // 1000 for K in range(kmin, kmax + 1)]
    modulus = 1 << kmax + 1
    x = m * 3 % modulus if floor else m * 3
    for D in range(2, dmax + 1):
        x = x * 3 % modulus if floor else x * 3
        for off, K in enumerate(range(kmin, kmax + 1)):
            C = -x & masks[off]
            if floor and C >= bounds[off]:
                continue
            if C == 0 or C % 3 == 0:
                continue
            if (x + C >> K) % 2 == 0:
                continue
            if floor and C ** 1000 > 1 << 951 * K:
                continue
            n = (3 ** D * m if floor else x) + C >> K
            require(n % 3 != 0, 'n % 3 != 0')
            yield (D, K, C, n)

def inputs():
    result = []
    for family in ('regular', 'burst'):
        ds = list(range(8, 17)) if family == 'regular' else [10 + 6 * i for i in range(9)]
        st = [[0]] * 8 if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(8)]
        word = word_from_blocks(ds, st + [[0]])
        M = realizer(word) + 1 >> ds[0]
        while M % 3 == 0:
            M += 1 << len(word) - ds[0]
        data = chain(ds, st, M)
        vs = [v3(m) for m in data['banks']]
        es = [(D + vs[i] - vs[i + 1], K, C // 3 ** vs[i + 1]) for i, (D, K, C) in enumerate(zip(data['Dl'], data['Kl'], data['A']))]
        result.append((family, M, es))
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    es = [tuple((int(e[t]) for t in ('D', 'K', 'C'))) for e in data['sequence'][:32]]
    result.append(('source_one', int(data['source']), es))
    cyc = json.loads((JOINT / 'two_place/endpoint_directions/word_returns/evidence/assets/cycle_inputs.json').read_text())
    for c in cyc:
        m = c['start_bank']
        es = []
        for D, K in c['edges_D_K']:
            d, k, C, n = forced(m, D, K)
            es.append((d, k, C))
            m = n
        require(m == c['start_bank'], "m == c['start_bank']")
        result.append(('cycle_' + str(len(es)), m, es))
    return result

def seeded(floor=False):
    result = []
    for name, M, base in inputs():
        base_info = replay(M, base, True)
        beam = [(base_info['loss'], base_info['N'], base_info['S'], int(base_info['m']), base)]
        best = []
        for depth in range(1, 9):
            cand = {}
            k = len(base) + depth
            for L, N, S, m, es in beam:
                for D, K, C, n in outgoing(m, 201, 320, 500, floor):
                    L1 = L + K - lg(C)
                    N1 = N + K
                    S1 = S + D
                    score = L1 - 2 * entropy(k, N1, S1)
                    key = (n, N1, S1)
                    if key not in cand or score > cand[key][0]:
                        cand[key] = (score, L1, N1, S1, n, es + [(D, K, C)])
            rows = sorted(cand.values(), key=lambda q: q[0], reverse=True)[:4]
            if not rows:
                break
            beam = [q[1:] for q in rows]
            q = max(beam, key=lambda q: q[0] / entropy(k, q[1], q[2]))
            record = replay(M, q[4])
            require(all((e[1] > 200 for e in q[4][len(base):])), 'all((e[1] > 200 for e in q[4][len(base):]))')
            best.append({k: v for k, v in record.items() if k not in ('M', 'm', 'edges')})
        record = replay(M, max(beam, key=lambda q: q[0] / entropy(len(q[4]), q[1], q[2]))[4], floor)
        result.append(dict(name=name, seed={k: v for k, v in base_info.items() if k not in ('M', 'm', 'edges')}, best_by_depth=best, final=record))
        print('seeded', name, 'A0', record['A0'], 'Aeps', record['Aeps'], flush=True)
    (HERE / ('seeded_floor.json' if floor else 'seeded.json')).write_text(json.dumps(result, indent=2) + '\n')

def seeded_floor():
    seeded(True)

def phase(m, n, D, K, C, depth_floor=1):
    ell = 0
    p = 1
    while p * 3 <= C:
        p *= 3
        ell += 1
    vmax = K - depth_floor - 1 - ell
    result = []
    for z in range(max(depth_floor, D - (K - depth_floor)), D + vmax + 1):
        x = (pow(3, z, 1 << K + 1) * m - 1) % (1 << K + 1)
        A = o = 0
        for G in range(1, K - depth_floor + 1):
            bit = x & 1
            if bit:
                x = (3 * x + 1) // 2
                A *= 3
                o += 1
            else:
                x //= 2
                A += 1 << G - 1
            if bit:
                continue
            dp = K - G
            vp = z + o - D
            if vp < 0:
                continue
            if A == 3 ** vp * C:
                require(3 ** D * m + C >> K == n, '3 ** D * m + C >> K == n')
                result.append(dict(z=z, znext=vp + dp, depth_next=dp, G=G, odds=o))
    return result

def departure():
    es = list(outgoing(1, 300, 450, 100000, True))
    result = []
    for D, K, C, n in es:
        tr = phase(1, n, D, K, C)
        for t in tr:
            x = 3 ** t['z'] - 1
            odds = 0
            last = None
            for _ in range(t['G']):
                last = x & 1
                odds += last
                x = (3 * x + 1) // 2 if last else x // 2
            require(last == 0 and odds == t['odds'], "last == 0 and odds == t['odds']")
            require(x + 1 == (1 << t['depth_next']) * 3 ** (t['znext'] - t['depth_next']) * n, "x + 1 == (1 << t['depth_next']) * 3 ** (t['znext'] - t['depth_next']) * n")
        result.append(dict(D=D, K=K, C=str(C), bank=str(n), transitions=tr))
    controls = []
    for m, n, D, K, C in [(1, 7, 3, 2, 1), (7, 1, 2, 7, 65), (1, 1, 1, 2, 1), (1, forced(1, 328, 275)[3], 328, 275, forced(1, 328, 275)[2])]:
        controls.append(dict(D=D, K=K, transitions=phase(m, n, D, K, C)))
    require(controls[0]['transitions'] and controls[1]['transitions'] and controls[2]['transitions'], "controls[0]['transitions'] and controls[1]['transitions'] and controls[2]['transitions']")
    require([r['z'] for r in controls[-1]['transitions']] == [197, 198, 199, 200], "[r['z'] for r in controls[-1]['transitions']] == [197, 198, 199, 200]")
    ans = dict(box=dict(bank=1, K=[300, 450], D=[2, 100000]), departures=result, controls=controls)
    (HERE / 'departure.json').write_text(json.dumps(ans, indent=2) + '\n')
    print('departures', len(result), 'accepted', sum((bool(r['transitions']) for r in result)), flush=True)

def convergents():
    source = ROOT / 'wiki/theory/g1_tower/L328_rhin87_effective_measure/evidence/main.py'
    spec = importlib.util.spec_from_file_location('rhin', source)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ln2, ln3 = mod.ln_brackets(100)
    low, high = (ln3[0] / ln2[1], ln3[1] / ln2[0])
    p0, p1, q0, q1 = (0, 1, 1, 0)
    x = low
    ys = high
    result = []
    while len(result) < 2:
        a = x.numerator // x.denominator
        b = ys.numerator // ys.denominator
        require(a == b, 'a == b')
        p, q = (a * p1 + p0, a * q1 + q0)
        if q > 15601 and Fraction(p, q) > high:
            require(1 << p > 3 ** q, '1 << p > 3 ** q')
            result.append((p, q))
        p0, p1, q0, q1 = (p1, p, q1, q)
        x, ys = (1 / (ys - a), 1 / (x - a))
    return result

def cycle_search():
    result = []
    for nt, st in convergents():
        beam = [(1, 0, 0, [])]
        generated = 0
        success = None
        reached = 0
        for depth in range(1, 1001):
            cand = []
            for m, N, S, es in beam:
                Dr, Kr = (st - S, nt - N)
                if Dr >= 2 and Kr >= 300:
                    if Kr <= 450 and Dr <= 2000:
                        C = (1 << Kr) - 3 ** Dr * m
                        if C > 0 and math.gcd(C, 6) == 1 and (C ** 1000 <= 1 << 951 * Kr):
                            success = es + [(Dr, Kr, C)]
                            break
                dcap = 100000 if depth == 1 else 2000
                for D, K, C, n in outgoing(m, 300, 450, min(dcap, st - S - 2), True):
                    if N + K > nt - 300:
                        continue
                    if n.bit_length() > 12000:
                        continue
                    generated += 1
                    n1, s1 = (N + K, S + D)
                    if (n << n1) * 3 ** (st - s1) >= 1 << nt:
                        continue
                    closeness = abs(lg(n) - min(800, max(100, nt - n1 - 380)))
                    cand.append((closeness, n, n1, s1, es + [(D, K, C)]))
            if success is not None:
                break
            if not cand:
                break
            cand.sort(key=lambda t: t[0])
            beam = [t[1:] for t in cand[:24]]
            reached = depth
            if depth % 20 == 0:
                print('cycle target', nt, st, 'depth', depth, 'beam', len(beam), flush=True)
        row = dict(N_target=nt, S_target=st, depth_reached=reached, generated=generated, found=success is not None, exhaustive=False, box=dict(K=[300, 450], D=[2, 2000], first_D=[2, 100000], bank_bits=12000, width=24, depth=1000))
        if success is not None:
            got = replay(1, success, True)
            require(got['m'] == '1', "got['m'] == '1'")
            row['witness'] = got
        result.append(row)
        print('cycle', row, flush=True)
    (HERE / 'cycles.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    globals()[sys.argv[1]]()
