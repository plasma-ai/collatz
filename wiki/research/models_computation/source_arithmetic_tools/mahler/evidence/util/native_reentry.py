"""Deterministic reentry checks; see the evidence index for scope."""
from .checks import require
from fractions import Fraction as Q
import json
from pathlib import Path
from .recurrence import bm
BASE = Path(__file__).resolve().parents[1] / 'output'
JFIX = 326211293769454532
A = 121033243190 + 125524238436 * JFIX
N = 3 * (A - 2) // 2
T = 121

def valuation(x, p):
    require(x, 'reentry: x')
    x = abs(x)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v

def replay(exp, constant, L):
    bits = []
    rows = []
    o = 0
    C = constant
    for t in range(L + 1):
        modulus = 2 ** (t + 20)
        z = (pow(3, exp + o, modulus) + C) % modulus
        require(z % 2 ** t == 0, 'reentry: z % 2 ** t == 0')
        xmod = z // 2 ** t
        require(xmod, 'reentry: xmod')
        qt = valuation(xmod, 2)
        rows.append(dict(t=t, o=o, C=C, q=qt))
        if t == L:
            break
        bit = xmod % 2
        bits.append(bit)
        if bit:
            C = 3 * C + 2 ** t
            o += 1
    return (bits, rows)

def entry():
    mod = 3 ** 24
    z = (pow(2, N + 6, mod) + 17) % mod
    require(z == 2 * 3 ** 23 and N % 54 == 0 and (N % 162 != 0), 'reentry: z == 2 * 3 ** 23 and N % 54 == 0 and (N % 162 != 0)')
    a = 2 ** 36
    b = 17 * 2 ** 30 - 5 * 3 ** 23
    den = 3 ** 23
    bits = []
    for t in range(36):
        res = b * pow(den, -1, 2 ** (t + 1)) % 2 ** (t + 1)
        require(res % 2 ** t == 0, 'reentry: res % 2 ** t == 0')
        bit = res // 2 ** t
        bits.append(bit)
        if bit:
            a *= 3
            b = 3 * b + den * 2 ** t
    require(a == 9 * den * 2 ** 36 and b == -10 * den * 2 ** 36, 'reentry: a == 9 * den * 2 ** 36 and b == -10 * den * 2 ** 36')
    require((N - 3) % 3 == 0 and 4 + 2 * ((N - 3) // 3) == A, 'reentry: (N - 3) % 3 == 0 and 4 + 2 * ((N - 3) // 3) == A')
    require(2 ** 36 < 3 ** 23 < 2 ** 37, 'reentry: 2 ** 36 < 3 ** 23 < 2 ** 37')
    require(2 ** 39 * (2 ** 37 - 3 ** 23) + 17 * 2 ** 30 - 4 * 3 ** 23 > 0, 'reentry: 2 ** 39 * (2 ** 37 - 3 ** 23) + 17 * 2 ** 30 - 4 * 3 ** 23 > 0')
    return ''.join(map(str, bits))

def state(source, donor, d, t):
    s = source[t]
    z = donor[t]
    e = d + z['o'] - s['o']
    u = 3 ** max(-e, 0)
    v = 3 ** max(e, 0)
    cnum = u * z['C'] - v * s['C']
    require(cnum % 2 ** t == 0, 'reentry: cnum % 2 ** t == 0')
    c = cnum // 2 ** t
    return (e, c, max(u, v, abs(c), 1))

def main():
    initial = entry()
    bits, src = replay(A, -10, T + 20)
    prefix = ''.join(map(str, bits[:63]))
    require(prefix == '111100110101101101011011011010110110101101101101011011010110110', "reentry: prefix == '111100110101101101011011011010110110101101101101011011010110110'")
    unblocks = [r['t'] for r in src[:T + 1] if r['C'] + 2 ** r['t'] >= 0]
    require(min(unblocks) == 63, 'reentry: min(unblocks) == 63')
    ranks = []
    for row in src[:T + 1]:
        t, o, C, qt = (row['t'], row['o'], row['C'], row['q'])
        JJ = C + 2 ** (t + qt)
        rr = valuation(JJ, 3)
        require(rr < A + o, 'reentry: rr < A + o')
        require(19 * ((A - 1 - rr) // 12) - (t + qt) >= N, 'reentry: 19 * ((A - 1 - rr) // 12) - (t + qt) >= N')
        ranks.append(dict(t=t, q=qt, r=rr, J=str(JJ)))
    runs = []
    t = 0
    while t < T:
        row = src[t]
        require(row['q'] == 0, "reentry: row['q'] == 0")
        k = 0
        while bits[t + k] == 1:
            k += 1
        qt = 0
        while bits[t + k + qt] == 0:
            qt += 1
        nxt = t + k + qt
        if nxt > T:
            break
        K = row['C'] + 2 ** t
        Kn = src[nxt]['C'] + 2 ** nxt
        require(src[nxt]['o'] == row['o'] + k, "reentry: src[nxt]['o'] == row['o'] + k")
        require(Kn == 3 ** k * K + (2 ** qt - 1) * 2 ** (t + k), 'reentry: Kn == 3 ** k * K + (2 ** qt - 1) * 2 ** (t + k)')
        r = valuation(K, 3)
        rn = valuation(Kn, 3)
        sv = valuation(2 ** qt - 1, 3)
        require(rn == min(k + r, sv) if k + r != sv else rn >= sv, 'reentry: rn == min(k + r, sv) if k + r != sv else rn >= sv')
        runs.append(dict(t=t, next=nxt, k=k, q=qt, r=r, r_next=rn))
        t = nxt
    lo = src[T]['o'] - T
    hi = src[T]['o']
    require((lo, hi) == (-52, 69), 'reentry: (lo, hi) == (-52, 69)')
    meetings = []
    compact = []
    all_compact = []
    states13 = []
    minH = [None] * (T + 1)
    for d in range(-T, T + 1):
        require(1 <= A + d < N - 1, 'reentry: 1 <= A + d < N - 1')
        donor_bits, don = replay(A + d, -1, T)
        for t in range(T + 1):
            e, c, H = state(src, don, d, t)
            if t < T:
                aa, bb = (bits[t], donor_bits[t])
                u, v = (3 ** max(-e, 0), 3 ** max(e, 0))
                g = 3 ** min(aa + max(-e, 0), bb + max(e, 0))
                numerator = 3 ** (aa + bb) * c + 3 ** aa * u * bb - 3 ** bb * v * aa
                require(numerator % (2 * g) == 0, 'reentry: numerator % (2 * g) == 0')
                en, cn, _ = state(src, don, d, t + 1)
                require(en == e + bb - aa and cn == numerator // (2 * g), 'reentry: en == e + bb - aa and cn == numerator // (2 * g)')
                require(3 ** aa * u // g == 3 ** max(-en, 0), 'reentry: 3 ** aa * u // g == 3 ** max(-en, 0)')
                require(3 ** bb * v // g == 3 ** max(en, 0), 'reentry: 3 ** bb * v // g == 3 ** max(en, 0)')
                if aa == bb == 1:
                    require(2 * (cn - (v - u)) == 3 * (c - (v - u)), 'reentry: 2 * (cn - (v - u)) == 3 * (c - (v - u))')
            if minH[t] is None or H < minH[t]:
                minH[t] = H
            if e == c == 0:
                meetings.append((t, d))
            if (e, c) == (1, 2):
                all_compact.append((t, d))
            if d == 13:
                states13.append(dict(t=t, e=e, c=str(c), H=str(H), next_bit=bits[t]))
                if (e, c) == (1, 2):
                    compact.append(t)
    first = min((t for t, d in meetings))
    ds = sorted((d for t, d in meetings if t == first))
    require(first == 121 and 5 in ds and (13 in ds), 'reentry: first == 121 and 5 in ds and (13 in ds)')
    require([(r['e'], int(r['c'])) for r in states13[63:71]] == [(1, 2), (1, 2), (1, 1), (2, 2), (2, 1), (1, -1), (2, -1), (1, -2)], "reentry: [(r['e'], int(r['c'])) for r in states13[63:71]] == [(1, 2), (1, 2), (1, 1), (2, 2), (2, 1), (1, -1), (2, -1), (1, -2)]")
    require(compact == [63, 64, 119], 'reentry: compact == [63, 64, 119]')
    require(sorted({t for t, d in all_compact}) == [63, 64, 107, 108, 109, 119], 'reentry: sorted({t for t, d in all_compact}) == [63, 64, 107, 108, 109, 119]')
    h, _ = bm(bits[:T])
    ans = dict(j=str(JFIX), A=str(A), N=str(N), entry_bits=initial, source_bits=''.join(map(str, bits[:T])), source_linear_complexity=h, unblocking=63, first_formal_payment=first, first_offsets=ds, complete_offsets=[lo, hi], compact_times_d13=compact, all_compact=all_compact, original_rank_remains_above_R=True, ranks=ranks, runs=runs, states_d13=states13, minH=[str(x) for x in minH])
    print({k: v for k, v in ans.items() if k not in ('ranks', 'runs', 'states_d13', 'minH')}, flush=True)
    (BASE / 'reentry.json').write_text(json.dumps(ans, indent=2) + '\n')
