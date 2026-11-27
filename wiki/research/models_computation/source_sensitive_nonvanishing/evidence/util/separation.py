"""Deterministic separation checks; see the evidence index for scope."""
from checks import require
import itertools
import json
import math
from pathlib import Path
import flint
from recurrences import bm
from cyclotomic import homogeneous
from height import primitive_forward
BASE = Path(__file__).resolve().parents[1] / 'output'
p, q = (243, 128)

def seeds():
    out = []
    for h in range(1, 8):
        total = 0
        eligible = 0
        root = 0
        fail = []
        minratio = None
        cache = set()
        for ss in itertools.product((0, 1), repeat=2 * h):
            d, C = bm(ss)
            if d != h:
                continue
            total += 1
            ext = list(ss)
            while len(ext) < 4 * h:
                v = -sum((C[i] * ext[-i] for i in range(1, h + 1)))
                if v not in (0, 1):
                    break
                ext.append(int(v))
            if len(ext) < 4 * h:
                continue
            eligible += 1
            c = primitive_forward(C)
            key = tuple(c)
            if key in cache:
                continue
            cache.add(key)
            ev = homogeneous(c, p, q)
            H = sum(map(abs, c))
            B = len(ext)
            ok = p ** (B - h) * abs(ev) > H * q ** B
            if not ev:
                root += 1
            if not ok:
                fail.append(dict(bits=''.join(map(str, ext)), c=c, ev=str(ev), H=H))
            ratio = (B - h) * math.log(p / q) + math.log(abs(ev)) - h * math.log(q) - math.log(H) if ev else -math.inf
            if minratio is None or ratio < minratio:
                minratio = ratio
        row = dict(h=h, seeds=total, eligible=eligible, distinct_filters=len(cache), root_filters=root, RS4_failures=fail, min_log_ratio=minratio)
        out.append(row)
        print('SEEDS', row, flush=True)
    return out

def unit_value(h):
    N = 1
    c = []
    for i in range(h):
        qi = q ** (h - i)
        a = N * pow(qi, -1, p) % p
        if a > p // 2:
            a -= p
        c.append(a)
        require((N - a * qi) % p == 0, 'separation: (N - a * qi) % p == 0')
        N = (N - a * qi) // p
    c.append(N)
    require(c[-1] and homogeneous(c, p, q) == 1 and (math.gcd(*c) == 1), 'separation: c[-1] and homogeneous(c, p, q) == 1 and (math.gcd(*c) == 1)')
    require(max(map(abs, c)) <= 137, 'separation: max(map(abs, c)) <= 137')
    return c

def adverse():
    out = []
    for h in (1, 2, 4, 8, 16, 32, 64, 128):
        c = unit_value(h)
        H = sum(map(abs, c))
        B = 4 * h
        M = B - h + 1
        m = B - 2 * h + 1
        T = flint.fmpz_mat([[c[k - j] if j <= k <= j + h else 0 for k in range(M)] for j in range(m)])
        dt = int((T * T.transpose()).det())
        binary_limit = M ** h
        rejected = dt > binary_limit
        require(p ** (B - h) <= H * q ** B, 'separation: p ** (B - h) <= H * q ** B')
        eligible = None
        if h <= 8:
            eligible = 0
            for ss in itertools.product((0, 1), repeat=h):
                ext = list(ss)
                while len(ext) < B:
                    N = -sum((c[i] * ext[len(ext) - h + i] for i in range(h)))
                    if N not in (0, c[-1]):
                        break
                    ext.append(N // c[-1])
                if len(ext) == B and bm(ext)[0] == h:
                    eligible += 1
            require(not rejected or eligible == 0, 'separation: not rejected or eligible == 0')
        row = dict(h=h, c=c, H=H, homogeneous_value=1, geometric_log_ratio=(B - h) * math.log(p / q) - h * math.log(q) - math.log(H), gram_log2=math.log2(dt), binary_limit_log2=math.log2(binary_limit), rejected_as_minimal_binary=bool(rejected), eligible_seed_count=eligible)
        out.append(row)
        print('ADVERSE', {k: v for k, v in row.items() if k != 'c'}, flush=True)
    return out
