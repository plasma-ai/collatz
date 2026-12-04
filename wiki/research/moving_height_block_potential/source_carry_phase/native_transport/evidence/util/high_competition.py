"""Exact donor competition for selected retained high-cell positive demands.

For every donor adjacent to a selected source, enumerate ALL its native
positive one-exchange neighbors. This computes the global one-pass offer to
the selected sources without enumerating the entire height population.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json, sys, time
from common import OUT, capacities, SCALE, lam, need
from local_transport import native, source
EPS = 1 << 44
RHO_SCALE = 1 << 40
CHUNK = 12
TABLE = []
for residue in range(1 << CHUNK):
    nn = residue
    kk = cc = 0
    for j in range(CHUNK):
        if nn & 1:
            cc = 3 * cc + (1 << j)
            kk += 1
            nn = (3 * nn + 1) // 2
        else:
            nn //= 2
    need(nn << CHUNK == 3 ** kk * residue + cc, 'nn << CHUNK == 3 ** kk * residue + cc')
    TABLE.append((3 ** kk, cc, kk))

def v2(n):
    return (n & -n).bit_length() - 1

def run(h, r, xs):
    clock = time.monotonic()
    mask = (1 << h) - 1
    p3 = [3 ** j for j in range(2 * h + 10)]
    p2 = [1 << j for j in range(2 * h + 20)]
    inverse = {}
    cache = {}
    sample_checks = 0

    def profile(word, k, C):
        nonlocal sample_checks
        if word in cache:
            return cache[word]
        if k not in inverse:
            inverse[k] = pow(p3[k], -1, 1 << h)
        x = (1 << h) + (-C * inverse[k] & mask)
        numerator = p3[k] * x + C
        need(numerator & mask == 0, 'numerator & mask == 0')
        nh = numerator >> h
        if nh & 1:
            t = k + 1
            z = 3 * nh + 1
            A = h + v2(z)
            y = z >> A - h
        else:
            t = k
            A = h + v2(nh)
            y = nh >> A - h
        expected_carry = 3 * C + (1 << h) if nh & 1 else C
        need(y << A == p3[t] * x + expected_carry, 'y << A == p3[t] * x + expected_carry')
        H = (p3[t] * x).bit_length() - 1 - A
        if not (100 * k < 99 * h and (EPS + 1) * p3[k + 1] > 1 << h + 45 and ((EPS + 1) * p3[t] >= EPS * (1 << A)) and (H >= h) and (H >= r)):
            cache[word] = -1
            return -1
        n = (3 * y + 1) // 2
        w = 0
        left = r - 1
        while left >= CHUNK:
            fac, add, count = TABLE[n & (1 << CHUNK) - 1]
            n = fac * n + add >> CHUNK
            w += count
            left -= CHUNK
        for j in range(left):
            b = n & 1
            w += b
            n = (3 * n + 1) // 2 if b else n // 2
        P = t + w
        Q = A + r - 1
        K = H - r + 1
        need(max(P, Q, K) < 256, 'max(P, Q, K) < 256')
        key = P + (Q << 8) + (K << 16)
        answer = 2 * key + (n & 1)
        cache[word] = answer
        if len(cache) % 10007 == 0:
            z = native(x, h)
            need(z and z['word'] == word and ((z['t'], z['A'], z['H'], z['w'][r - 1], z['bits'][r - 1]) == (t, A, H, w, n & 1)), "z and z['word'] == word and ((z['t'], z['A'], z['H'], z['w'][r - 1], z['bits'][r - 1]) == (t, A, H, w, n & 1))")
            sample_checks += 1
        return answer

    def carries(word, k):
        C = 0
        for i in range(h):
            if word >> i & 1:
                C = 3 * C + (1 << i)
        return C

    def neighbors(word, k, C):
        pre = [0] * (h + 1)
        pc = [0] * (h + 1)
        ones = []
        zeros = []
        for i in range(h):
            b = word >> i & 1
            pre[i + 1] = pre[i] + b
            pc[i + 1] = pc[i] + (p3[k - 1 - pre[i]] * p2[i] if b else 0)
            if i:
                (ones if b else zeros).append(i)
        need(pc[-1] == C, 'pc[-1] == C')
        earlier = {j: p3[k - 1 - pre[j]] * p2[j] for j in zeros if pre[j] < k}
        for i in ones:
            term = pc[i + 1] - pc[i]
            for j in zeros:
                if j > i:
                    ins = p3[k - pre[j]] * p2[j]
                    CC = C - term + 2 * (pc[j] - pc[i + 1]) + ins
                else:
                    CC = C - term - 2 * ((pc[i] - pc[j]) // 3) + earlier[j]
                yield (word ^ (p2[i] | p2[j]), CC)
    seeds = {}
    donors = {}
    for x in xs:
        z = native(x, h)
        need(z is not None, 'z is not None')
        word = z['word']
        k = z['k']
        C = carries(word, k)
        state = profile(word, k, C)
        need(state >= 0, 'state >= 0')
        if not state & 1:
            continue
        seeds[x] = {'word': word, 'k': k, 'state': state, 'donors': []}
        for other, CC in neighbors(word, k, C):
            ss = profile(other, k, CC)
            if ss >= 0 and (not ss & 1):
                seeds[x]['donors'].append(other)
                if other not in donors:
                    donors[other] = {'word': other, 'k': k, 'C': CC, 'state': ss}
    print(f'h={h} r={r} selected={len(seeds)} donors={len(donors)}', flush=True)
    capacity_cache = {}

    def cap(key):
        if key not in capacity_cache:
            capacity_cache[key] = capacities(key & 255, key >> 8 & 255, key >> 16 & 255)
        return capacity_cache[key]
    records = []
    for ix, (word, z) in enumerate(donors.items()):
        hist = Counter()
        for other, CC in neighbors(word, z['k'], z['C']):
            state = profile(other, z['k'], CC)
            if state >= 0 and state & 1:
                hist[state >> 1] += 1
        lo = sum((cap(key)[0] * count for key, count in hist.items()))
        hi = sum((cap(key)[1] * count for key, count in hist.items()))
        sl, sh = cap(z['state'] >> 1)
        need(0 < lo <= hi, '0 < lo <= hi')
        z['rho_lo'] = sl * RHO_SCALE // hi
        z['rho_hi'] = (sh * RHO_SCALE + lo - 1) // lo
        records.append({'word': str(word), 'k': z['k'], 'state': z['state'], 'positive_type_counts': dict(hist), 'load_interval_units': [lo, hi], 'supply_interval_units': [sl, sh]})
        if (ix + 1) % 200 == 0:
            print(f'donors={ix + 1}/{len(donors)} profiles={len(cache)} seconds={time.monotonic() - clock:.1f}', flush=True)
    rows = []
    cost = 0
    for x, z in seeds.items():
        lo = sum((donors[w]['rho_lo'] for w in z['donors']))
        hi = sum((donors[w]['rho_hi'] for w in z['donors']))
        dl, dh = cap(z['state'] >> 1)
        residual_upper = F(dh, SCALE) * max(F(0), 1 - F(lo, RHO_SCALE))
        cost += residual_upper
        rows.append({'x': str(x), 'word': str(z['word']), 'donors': len(z['donors']), 'rho_interval_units': [lo, hi], 'rho_interval': [lo / RHO_SCALE, hi / RHO_SCALE], 'residual_fraction_upper': float(max(F(0), 1 - F(lo, RHO_SCALE))), 'residual_upper': str(residual_upper)})
    allow = F(1 << h - 2) * lam[0] ** (2 * h)
    out = {'h': h, 'r': r, 'rho_scale': RHO_SCALE, 'capacity_scale': SCALE, 'native_profiles_examined': len(cache), 'independent_native_sample_checks': sample_checks, 'donor_count': len(donors), 'selected': rows, 'selected_residual_ratio_upper': float(cost / allow), 'seconds': time.monotonic() - clock, 'standing': 'exact local evaluation of the globally feasible one-pass rule; other source costs not bounded'}
    (OUT / f'high_competition_h{h}_r{r}.json').write_text(json.dumps(out, indent=2))
    (OUT / f'high_competition_donors_h{h}_r{r}.json').write_text(json.dumps(records, separators=(',', ':')))
    print(json.dumps(out), flush=True)
if __name__ == '__main__':
    h = int(sys.argv[1])
    r = int(sys.argv[2])
    if h == 75:
        m = 73
        res = 3558041424740990114919
    elif h == 90:
        m = 88
        res = 8261535110399321114279479
    else:
        raise ValueError('retained high cell')
    run(h, r, [res + (1 << m) * q for q in range(4, 8)])
