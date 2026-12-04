"""Exact minimum-pinned raw-band and normalized comparison first tests.
All source numerators retain the full original denominator. Author tests only.
"""
from pathlib import Path
import importlib, sys, json, argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
OWNER = ROOT / 'wiki/research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence'
sys.path.insert(0, str(OWNER))
from util.checks import word_data, v2, check_certificate, need
from util.inverse import decode
HERE = Path(__file__).resolve().parent

def decoder(n, k, r, p):
    if r < 0 or not 0 <= k <= n:
        return None
    lo = (p ** k - 2 ** k) // (p - 2)
    if not lo <= r <= lo * 2 ** (n - k):
        return None
    bits = []
    for t in range(n):
        b = r & 1
        bits.append(str(b))
        if b:
            if not k:
                return None
            r -= p ** (k - 1)
            k -= 1
            if r < 0:
                return None
        r //= 2
        if k > n - t - 1:
            return None
    return ''.join(bits) if r == k == 0 else None

def data(bits, p=3, offset=1):
    r = k = 0
    for t, b in enumerate(bits):
        if b == '1':
            r = p * r + offset * 2 ** t
            k += 1
    return (2 ** len(bits) - p ** k, r)

def pinned(bits, strong=False):
    return bool(bits) and bits[0] == '1' and (bits[-1] == '0') and (not strong or bits.startswith('11'))

def band(word, cap, p=3, offset=1, strong=False):
    D, rhos = word_data(word, p, offset)
    anchor = min(range(len(word)), key=lambda i: rhos[i])
    rho = rhos[anchor]
    count = Counter()
    hits = []
    piset = []
    for n in range(2, cap + 1):
        for k in range(1, n):
            du = 2 ** n - p ** k
            if offset == 1 and du <= 0:
                continue
            lo = (p ** k - 2 ** k) // (p - 2)
            hi = lo * 2 ** (n - k)
            if offset < 0:
                lo, hi = (-hi, -lo)
            if not D * (lo - 2) < du * rho < D * (hi + 2):
                continue
            piset.append([n, k])
            target = du * rho
            for r in range((target - 2 * D) // D + 1, (target + 2 * D - 1) // D + 1):
                bits = decoder(n, k, offset * r, p)
                if bits is None or not pinned(bits, strong):
                    continue
                need(data(bits, p, offset) == (du, r), 'data(bits, p, offset) == (du, r)')
                N = target - D * r
                rec = dict(n=n, k=k, bits=bits, N=N)
                if N == 0:
                    cat = 'zero'
                else:
                    c = v2(N)
                    q = N // 2 ** c
                    rec.update(c=c, q=q, residual=str(Q(q, D)))
                    if abs(q) < D:
                        cat = 'strict'
                    elif abs(q) == D:
                        cat = 'boundary'
                    else:
                        cat = 'outside_normalized'
                count[cat] += 1
                rec['category'] = cat
                hits.append(rec)
    return dict(word=word, p=p, offset=offset, D=D, rho=rhos, anchor=anchor, minimum=str(Q(rho, D)), cap=cap, strong=strong, pair_count=len(piset), pairs=piset, counts=dict(count), hits=hits)

def normalized(word, cap, strong=False, p=3, offset=1):
    D, rhos = word_data(word, p, offset)
    anchor = min(range(len(word)), key=lambda i: rhos[i])
    rho = rhos[anchor]
    A = sum(word)
    powers = [p ** k for k in range(cap + 1)]
    period_bits = ''.join(('1' + '0' * (e - 1) for e in word[anchor:] + word[:anchor]))
    fullbits = (period_bits * ((cap + A - 1) // A))[:cap]
    hits = []
    for n in range(2, cap + 1):
        for k in range(1, n):
            du = 2 ** n - powers[k]
            if du <= 0 and offset == 1:
                continue
            lift, rem = divmod(du * rho, D)
            two = 1
            for c in range(n):
                if not rem:
                    break
                if rem % 2:
                    q = rem
                    r = lift
                    lift -= two
                    rem = (rem + D) // 2
                else:
                    q = rem - D
                    r = lift + two
                    rem //= 2
                two *= 2
                bits = decoder(n, k, offset * r, p)
                if bits is None or not pinned(bits, strong):
                    continue
                hits.append(dict(n=n, k=k, c=c, q=q, bits=bits))
        if True:
            bits = fullbits[:n]
            if pinned(bits, strong):
                du, r = data(bits, p, offset)
                if offset == 1 and du <= 0:
                    continue
                N = du * rho - D * r
                if N and v2(N) >= n and (abs(N // 2 ** v2(N)) < D):
                    hits.append(dict(n=n, k=bits.count('1'), c=v2(N), q=N // 2 ** v2(N), bits=bits))
    return dict(word=word, p=p, offset=offset, D=D, anchor=anchor, cap=cap, strong=strong, hits=hits)

def exhaustive_check():
    subjects = [(3, 1, [1, 1, 3]), (3, 1, [1, 2, 2]), (3, 1, [1, 1, 1, 2, 3]), (3, 1, [2]), (3, -1, [1, 2]), (5, 1, [1, 1, 5])]
    for p, off, w in subjects:
        D, rr = word_data(w, p, off)
        rho = min(rr)
        for strong in [False, True]:
            got = band(w, 11, p, off, strong)
            want = []
            for n in range(2, 12):
                for mask in range(2 ** n):
                    bits = ''.join((str(mask >> j & 1) for j in range(n)))
                    if not pinned(bits, strong):
                        continue
                    du, r = data(bits, p, off)
                    if p == 3 and off == 1 and (du <= 0):
                        continue
                    N = du * rho - D * r
                    if abs(N) < 2 * D:
                        want.append((n, bits, N))
            need(set(want) == {(r['n'], r['bits'], r['N']) for r in got['hits']}, "set(want) == {(r['n'], r['bits'], r['N']) for r in got['hits']}")
    return len(subjects) * 2
