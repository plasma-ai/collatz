"""Exact native arithmetic; all obligations raise under python -O.

Coefficients and carries use integers and Fraction. Floating values in returned
diagnostics are never used to decide a mathematical check.
"""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
sys.set_int_max_str_digits(0)


def trace(m, cap, a=3, b=1, stop=True):
    xs, cs, bits = ([m], [F(1)], [])
    p, d, x = (1, 1, m)
    sig = None
    for u in range(1, cap + 1):
        v = x & 1
        bits.append(v)
        if v:
            x = (a * x + b) // 2
            p *= a
        else:
            x //= 2
        d *= 2
        xs.append(x)
        cs.append(F(p, d))
        if p < d and sig is None:
            sig = u
            if stop:
                break
    return (xs, cs, bits, sig)

def runs(bs):
    return sum((b and (j == 0 or not bs[j - 1]) for j, b in enumerate(bs)))

def cuts(cs, u):
    out, low = ([], None)
    for j in range(u, -1, -1):
        if low is None or cs[j] < low:
            low = cs[j]
            out.append(j)
    return list(reversed(out))

def primitive(cs, i, j):
    return cs[j] > cs[i] and all((cs[k] > cs[j] for k in range(i + 1, j)))

def exact_carry(xs, bs, i, j, a=3, b=1):
    p, d, num = (1, 1, 0)
    for bit in bs[i:j]:
        if bit:
            p *= a
            num *= a
        else:
            num += b * d
        d *= 2
    c = F(p, d)
    g = F(num, p)
    if not c * ((a - 2) * xs[i] + b + g) == (a - 2) * xs[j] + b:
        raise RuntimeError('Exact obligation failed: c * ((a - 2) * xs[i] + b + g) == (a - 2) * xs[j] + b')
    return (c, g)

def factor(xs, cs, bs, i, j, a=3, b=1):
    if not primitive(cs, i, j):
        raise RuntimeError('Exact obligation failed: primitive(cs, i, j)')
    if not bs[i] == 1:
        raise RuntimeError('Exact obligation failed: bs[i] == 1')
    lo = [i + 1]
    for k in range(i + 2, j + 1):
        if cs[k] < cs[lo[-1]]:
            lo.append(k)
    if not lo[-1] == j:
        raise RuntimeError('Exact obligation failed: lo[-1] == j')
    y, z, c = (xs[i], xs[j], cs[j] / cs[i])
    if not 1 < c <= F(a, 2):
        raise RuntimeError('Exact obligation failed: 1 < c <= F(a, 2)')
    exc, gtotal = ([], F(0))
    for p, q in zip(lo, lo[1:]):
        ww, cc, bb, sg = trace(xs[p], q - p, a, b)
        if not (sg == q - p and ww[-1] == xs[q]):
            raise RuntimeError('Exact obligation failed: sg == q - p and ww[-1] == xs[q]')
        if not bb == bs[p:q]:
            raise RuntimeError('Exact obligation failed: bb == bs[p:q]')
        ce, g = exact_carry(xs, bs, p, q, a, b)
        if not F(1, 2) <= ce < 1:
            raise RuntimeError('Exact obligation failed: F(1, 2) <= ce < 1')
        e = bb.count(0)
        if not bb[-1] == 0:
            raise RuntimeError('Exact obligation failed: bb[-1] == 0')
        if a == 3 and b == 1:
            if not F(1, 2) < g <= e:
                raise RuntimeError('Exact obligation failed: F(1, 2) < g <= e')
            if not ce * (xs[p] + 1) <= xs[q] + 1 <= ce * (xs[p] + 1 + e):
                raise RuntimeError('Exact obligation failed: ce * (xs[p] + 1) <= xs[q] + 1 <= ce * (xs[p] + 1 + e)')
        gtotal += g / (cs[p] / cs[i])
        exc.append(dict(w=xs[p], z=xs[q], L=q - p, R=runs(bb), c=str(ce), g=str(g), gfloat=float(g), log2w=math.log2(xs[p] + 1)))
    cv, gv = exact_carry(xs, bs, i, j, a, b)
    if not (cv == c and gv == gtotal):
        raise RuntimeError('Exact obligation failed: cv == c and gv == gtotal')
    if not j - i == 1 + sum((e['L'] for e in exc)):
        raise RuntimeError("Exact obligation failed: j - i == 1 + sum((e['L'] for e in exc))")
    if not runs(bs[i:j]) == int(not exc or bs[i + 1] == 0) + sum((e['R'] for e in exc)):
        raise RuntimeError("Exact obligation failed: runs(bs[i:j]) == int(not exc or bs[i + 1] == 0) + sum((e['R'] for e in exc))")
    e = bs[i:j].count(0)
    d = F(b, a - 2)
    for t in lo:
        if b > 0:
            if not c * (y + d) <= xs[t] + d <= F(a, 2) * (z + d) / c:
                raise RuntimeError('Exact obligation failed: c * (y + d) <= xs[t] + d <= F(a, 2) * (z + d) / c')
        elif not z + d <= xs[t] + d <= F(a, 2) * (y + d):
            raise RuntimeError('Exact obligation failed: z + d <= xs[t] + d <= F(a, 2) * (y + d)')
    if a == 3 and b == 1:
        if not c * (y + 1) >= z + 1 - e:
            raise RuntimeError('Exact obligation failed: c * (y + 1) >= z + 1 - e')
        if not (c * (y + 1) > z + 1 - e) == (e > 0):
            raise RuntimeError('Exact obligation failed: (c * (y + 1) > z + 1 - e) == (e > 0)')
    peak = max(xs[i:j + 1])
    R = runs(bs[i:j])
    if not j - i <= 2 * R * (peak + 1).bit_length():
        raise RuntimeError('Exact obligation failed: j - i <= 2 * R * (peak + 1).bit_length()')
    return dict(i=i, j=j, y=y, z=z, L=j - i, R=R, n=len(exc), exc=exc, peak=peak, L_R_logpeak=(j - i) / (R * math.log2(peak + 1)), run_trial=2 ** R <= (z + 1) ** 8)

def report(m, cap, a=3, b=1, whole=False):
    xs, cs, bs, sig = trace(m, cap if not whole else 40000, a, b)
    u = len(bs) if sig is None else sig - 1
    u = min(u, cap)
    cc = cuts(cs, u)
    if not cc[0] == 0:
        raise RuntimeError('Exact obligation failed: cc[0] == 0')
    rr = [factor(xs, cs, bs, i, j, a, b) for i, j in zip(cc, cc[1:])]
    return dict(m=m, sigma=sig, u=u, N=len(rr), maxL=max((r['L'] for r in rr)), maxn=max((r['n'] for r in rr)), max_L_R_logpeak=max((r['L_R_logpeak'] for r in rr)), factors=rr)

def source_for(word, a=3, b=1):
    p, B, d = (1, 0, 1)
    for c in word:
        if c == '1':
            B = a * B + b * d
            p *= a
        d *= 2
    m = -B * pow(p, -1, d) % d
    if m == 0:
        m = d
    xx, cc, bb, _ = trace(m, len(word), a, b, stop=False)
    if not ''.join(map(str, bb)) == word:
        raise RuntimeError("Exact obligation failed: ''.join(map(str, bb)) == word")
    return m

def fixtures():
    rows = []
    for r in (1, 2, 4, 8, 16, 32):
        rows.append(('local', r, report(8 ** r - 5, 3 * r)))
    for e in (1, 2, 3, 4, 8, 16, 32, 64):
        r = 1
        while 9 ** r <= 2 ** (3 * r + e):
            r += 1
        A = 5 * pow(9 ** r, -1, 2 ** e) % 2 ** e
        m = 8 ** r * A - 5
        row = report(m, 3 * r + e)
        if not (row['N'] == 1 and row['factors'][0]['R'] == r):
            raise RuntimeError("Exact obligation failed: row['N'] == 1 and row['factors'][0]['R'] == r")
        rows.append(('many_run', e, row))
    for J in range(2, 9):
        t = 2 * 3 ** (J - 1)
        m = 2 ** J * ((2 ** t - 1) // 3 ** J) - 1
        rows.append(('two_run', J, report(m, J + t + 1)))
    cases = json.loads((ROOT / 'wiki/research/spine_potential/paid_excursion/evidence/assets/inputs.json').read_text())['finite_optima']
    for r in cases:
        rows.append(('optimum', r['H'], report(int(r['m']), int(r['H']))))
    retained = json.loads((ROOT / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/assets/counterexamples.json').read_text())
    for m in (int(retained['three_block']['source']), 2 ** 3988 * 407 - 1):
        rows.append(('long', m.bit_length(), report(m, 40000, whole=True)))
    return rows

def explicit_failures():
    flat = []
    for k in (0, 1, 17, 1000, 87380):
        y, w = (8 * k + 3, 12 * k + 5)
        xx, cc, bb, _ = trace(y, 3, stop=False)
        row = factor(xx, cc, bb, 0, 3)
        if not (xx[1] == w and row['exc'][0]['g'] == '2/3'):
            raise RuntimeError("Exact obligation failed: xx[1] == w and row['exc'][0]['g'] == '2/3'")
        flat.append((y, w, xx[-1]))
    long = []
    for h in (3, 5, 8, 17, 29, 41, 53, 106, 665, 665 + 1, 1000, 1001, 5000, 5001):
        L = (3 ** h).bit_length()
        cE = F(3 ** h, 2 ** L)
        if cE <= F(2, 3):
            continue
        word = '1' + '1' * h + '0' * (L - h)
        m = source_for(word)
        xx, cc, bb, _ = trace(m, len(word), stop=False)
        row = factor(xx, cc, bb, 0, len(word))
        if not row['n'] == 1:
            raise RuntimeError("Exact obligation failed: row['n'] == 1")
        r = row['exc'][0]
        g = 1 / cE - F(2, 3) ** h
        if not (F(r['g']) == g and 0 < g < F(3, 2)):
            raise RuntimeError("Exact obligation failed: F(r['g']) == g and 0 < g < F(3, 2)")
        if not (r['L'] == L and xx[1] % 3 == 2):
            raise RuntimeError("Exact obligation failed: r['L'] == L and xx[1] % 3 == 2")
        long.append(dict(h=h, L=L, m=m, w=xx[1], z=xx[-1], c=str(cE), g=str(g)))
    repeated = []
    for n in (3, 7):
        word = '1' + '11111000' * n
        m = source_for(word)
        xx, cc, bb, _ = trace(m, len(word), stop=False)
        row = factor(xx, cc, bb, 0, len(word))
        if not row['n'] == n:
            raise RuntimeError("Exact obligation failed: row['n'] == n")
        repeated.append(dict(n=n, m=m, z=xx[-1], word=word))
    xx, cc, bb, _ = trace(3, 1)
    if not cc[-1] * (3 + 1) == xx[-1] + 1:
        raise RuntimeError('Exact obligation failed: cc[-1] * (3 + 1) == xx[-1] + 1')
    return dict(flat=flat, long=long, repeated=repeated, strict_boundary=dict(m=3, word='1', z=5))

def controls():
    out = []
    for a, b, m, cap in ((3, -1, 5, 12), (3, -1, 17, 100), (5, 1, 13, 12), (5, 1, 17, 100)):
        out.append((a, b, report(m, cap, a, b)))
    return out

def short_ladders():
    from itertools import product
    count, mins, maxn = (0, [], 0)
    for r in range(1, 9):
        low = None
        for code in product((0, 1), repeat=r):
            word = ''.join((('1101110', '1110110')[e] for e in code))
            m = source_for(word)
            xx, cc, bb, _ = trace(m, len(word), stop=False)
            cuts0 = cuts(cc, len(word))
            ff = [factor(xx, cc, bb, i, j) for i, j in zip(cuts0, cuts0[1:])]
            words = [''.join(map(str, bb[i:j])) for i, j in zip(cuts0, cuts0[1:])]
            if not set(words) <= {'1', '110'}:
                raise RuntimeError("Exact obligation failed: set(words) <= {'1', '110'}")
            if not (words.count('1') == r and words.count('110') == 2 * r):
                raise RuntimeError("Exact obligation failed: words.count('1') == r and words.count('110') == 2 * r")
            if not (len(ff) == 3 * r and cc[-1] == F(243, 128) ** r):
                raise RuntimeError('Exact obligation failed: len(ff) == 3 * r and cc[-1] == F(243, 128) ** r')
            for f in ff:
                if not f['n'] <= 1:
                    raise RuntimeError("Exact obligation failed: f['n'] <= 1")
                if f['exc']:
                    if not (f['exc'][0]['L'] == 2 and f['exc'][0]['g'] == '2/3'):
                        raise RuntimeError("Exact obligation failed: f['exc'][0]['L'] == 2 and f['exc'][0]['g'] == '2/3'")
            gamma = F(xx[-1] + 1) / cc[-1]
            if not 0 < gamma - m - 1 < 4:
                raise RuntimeError('Exact obligation failed: 0 < gamma - m - 1 < 4')
            if r >= 2:
                if not (xx[7] + 5) % 36 == 0:
                    raise RuntimeError('Exact obligation failed: (xx[7] + 5) % 36 == 0')
                v = (xx[7] + 5) // 36
                for j in range(1, r - 1):
                    digit = 8 + code[j]
                    if not (xx[7 * j + 7] + 5) % 36 == 0:
                        raise RuntimeError('Exact obligation failed: (xx[7 * j + 7] + 5) % 36 == 0')
                    if not 128 * ((xx[7 * j + 7] + 5) // 36) == 243 * v - digit:
                        raise RuntimeError('Exact obligation failed: 128 * ((xx[7 * j + 7] + 5) // 36) == 243 * v - digit')
                    v = (xx[7 * j + 7] + 5) // 36
            for j in range(r):
                B = (287, 251)[code[j]]
                if not 128 * xx[7 * j + 7] == 243 * xx[7 * j] + B:
                    raise RuntimeError('Exact obligation failed: 128 * xx[7 * j + 7] == 243 * xx[7 * j] + B')
            price = F(8, 5) ** (3 * r) / (xx[-1] + 1)
            if not price <= 1:
                raise RuntimeError('Exact obligation failed: price <= 1')
            low = m if low is None else min(low, m)
            count += 1
        mins.append((r, low))
    repeated = []
    for r in (1, 2, 4, 8, 32, 128):
        m = 8 ** r - 5
        z = 9 ** r - 5
        gamma = F(z + 1, 1) / F(9, 8) ** r
        if not gamma - m - 1 == 4 * (1 - F(8, 9) ** r):
            raise RuntimeError('Exact obligation failed: gamma - m - 1 == 4 * (1 - F(8, 9) ** r)')
        repeated.append((r, m, z))
    return dict(words=count, least_originals=mins, repeated=repeated)
