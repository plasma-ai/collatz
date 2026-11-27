"""Exact first test: unrestricted cheap forms, primitive roots, and tracking.

All sources and norms are built from the full original prefix.  This is a
finite diagnostic, not a cofinal source-irrationality certificate.
"""
from local_checks import require
from pathlib import Path
import sys
import json
from fractions import Fraction as F
from math import gcd, log2
HERE = Path(__file__).resolve().parent.parent / 'output'
import source_control as C
S = C.S

def val2(x):
    require(x, 'x')
    return (abs(x) & -abs(x)).bit_length() - 1

def letters(ds):
    return [b for d in ds for b in [1] * d + [0]]

def path(name):
    ds = [4]
    for i in range(99):
        inc = 1 + (i.bit_count() & 1) if name == 'tm' else 1
        if name == 'worst' and i < 12:
            inc = [2, 2, 1, 2, 1, 2, 2, 1, 1, 1, 1, 1][i]
        ds.append(ds[-1] + inc)
    return ds

def follow(r, w, cap):
    """Actual rational iteration in Z_(2), not iteration of a rounded root."""
    if r.denominator % 2 == 0:
        return 0
    for t, b in enumerate(w[:cap]):
        actual = r.numerator & 1
        if actual != b:
            return t
        r = (3 * r + 1) / 2 if b else r / 2
        require(r.denominator & 1, 'r.denominator & 1')
    return min(cap, len(w))

def run(name, Ns):
    ds = path(name)
    w = letters(ds)
    out = []
    old = None
    for N in Ns:
        nd = C.norm_data(ds, N)
        if not nd:
            continue
        H = nd['H']
        prec = H + 128
        src = S.vf.original_seed(ds, prec)
        rho = src % (1 << H)
        TT = [(a - rho * b, (1 << H) * b) for a, b in nd['T']]
        (raw, z), _ = S.integral.minimum(TT, odd_first=False)
        (raw_second, z_second), _ = S.integral.minimum(TT, excluded=z)
        (raw_odd, zo), _ = S.integral.minimum(TT, odd_first=True)
        (raw_pair, zp), _ = S.integral.minimum(TT, excluded=zo, odd_first=True)
        a, b = (z[0], (1 << H) * z[1] - rho * z[0])
        common = gcd(a, b)
        require(a, 'a')
        root = F(-b, a)
        nu = val2((a * src + b) % (1 << prec))
        promised = max(0, nu - val2(a))
        tracked = follow(root, w, H + 100)
        require(tracked == promised or tracked == H + 100, 'tracked == promised or tracked == H + 100')
        den = nd['scale'] * (1 << H)
        require(raw_second <= raw_pair <= 2 * raw_second, 'raw_second <= raw_pair <= 2 * raw_second')
        row = dict(name=name, N=N, H=H, a=str(a), b=str(b), root_num=str(root.numerator), root_den=str(root.denominator), root_sign=(root > 0) - (root < 0), height_bits=max(abs(root.numerator), root.denominator).bit_length(), common_v2=val2(common), valuation=nu, tracking=tracked, same_root=bool(old == root), lg_first=log2(den) - log2(raw), lg_pair=log2(den) - log2(raw_pair), unrestricted_pair_gap=log2(raw_pair) - log2(raw_second))
        out.append(row)
        old = root
        print(name, N, H, row['root_sign'], row['height_bits'], row['common_v2'], tracked, row['same_root'], round(row['lg_pair'], 3), flush=True)
    return out

def run_all():
    data = []
    for name in ('tm', 'ap', 'worst'):
        data += run(name, range(20, 321, 4))
    (HERE / 'tracking.json').write_text(json.dumps(data, indent=2) + '\n')
    print('all exact assertions passed', len(data), flush=True)
