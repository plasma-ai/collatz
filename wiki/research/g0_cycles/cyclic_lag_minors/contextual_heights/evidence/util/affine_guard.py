"""Exact paid affine tests using the previously proved depth-mass interval.

All source numerators are reconstructed, not substituted as a height bound.
The integer-root test is independent of a sign test on the real interval.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(100000)
from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
ASSETS = SOURCE_ASSETS


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def valuation(n, p):
    if not n:
        return 10000000
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def source(w, mu=3, c=1):
    k, A = len(w), sum(w)
    D, B, S = 2**A - mu**k, 0, 0
    for e in w:
        S = mu * S + 2**B
        B += e
    ns, bits, x = [], [], c * S
    for e in w:
        ns.append(x)
        bits.append(1)
        y = mu * x + c * D
        for t in range(1, e):
            require(y % 2**t == 0, 'exact row division')
            ns.append(y // 2**t)
            bits.append(0)
        require(y % 2**e == 0, 'exact odd endpoint')
        x = y // 2**e
    require(x == c * S, 'closing seam')
    if D < 0:
        ns, D = [-n for n in ns], -D
    return ns, bits, D


def rooted(w):
    ns, bits, D = source(w)
    root = min(range(len(ns)), key=ns.__getitem__)
    ns, bits = ns[root:] + ns[:root], bits[root:] + bits[:root]
    require(bits[0] == 1, 'minimum odd')
    pos = [i for i, b in enumerate(bits) if b]
    wr = [v - u for u, v in zip(pos, pos[1:] + [len(bits)])]
    return ns, bits, D, wr, root


def interval(w):
    A, K = sum(w), len(w)
    D, B = 2**A - 3**K, 0
    ds = []
    for t, e in enumerate(w):
        ds.append(A*t//K - B)
        B += e
    require(min(ds) == 0, 'nonnegative minimum-rooted depths')
    dmax = max(ds)
    mass = F(sum(1 << (dmax - d) for d in ds), 1 << dmax)
    return F(3**K, 6*D)*mass, F(2**A, 3*D)*mass


def affine(bits, t, mu=3):
    a, b = F(1), F(0)
    rows = range(t) if t >= 0 else range(-1, t-1, -1)
    for j in rows:
        odd = bits[j % len(bits)]
        p = mu if odd else 1
        if t >= 0:
            a, b = p*a/2, (p*b + odd)/2
        else:
            a, b = 2*a/p, (2*b-odd)/p
    return a, b


def residue(bits, h):
    r, y, mult = 0, 0, 1
    for j in range(h):
        bit = bits[j % len(bits)]
        delta = (bit-y) % 2
        r += delta << j
        y += mult*delta
        y = (3*y+1)//2 if bit else y//2
        mult *= 3 if bit else 1
    return r


def local_check(bits, a, b, v2, v3):
    C = lcm(a.denominator, b.denominator)
    A, B = int(C*a), int(C*b)
    u, v = valuation(C, 2), valuation(C, 3)
    require(C == 2**u * 3**v, 'two-three coefficient denominator')
    h = max(0, u+v2-valuation(A, 2))
    z = max(0, v+v3-valuation(A, 3))
    r2 = residue(bits, h)
    left, count = 0, 0
    while count < z:
        left -= 1
        count += bits[left % len(bits)]
    aa, bb = affine(bits, left)
    Q2, Q3 = 2**h, 3**z
    r3 = -int(bb*Q3) * pow(int(aa*Q3), -1, Q3) % Q3 if z else 0
    R = r2 + Q2*((r3-r2)*pow(Q2, -1, Q3) % Q3) if z else r2
    Q = Q2*Q3
    M = 2**v2 * 3**v3
    require((a*R+b).denominator == 1 and int(a*R+b) % M == 0, 'base divisor')
    require((a*Q).denominator == 1 and int(a*Q) % M == 0, 'whole-class divisor')
    return {'clearing_exponents': [u, v], 'precision': [h, z],
            'window': [left, h], 'least_lift': str(R), 'class_modulus': str(Q)}


def form_row(ns, bits, D, low, high, coeff):
    pairs = [(u, *affine(bits, i)) for i, u in coeff]
    a, b = sum(u*x for u, x, y in pairs), sum(u*y for u, x, y in pairs)
    val = sum(u*ns[i % len(ns)] for i, u in coeff)
    require(a*F(ns[0],D)+b == F(val,D), 'actual affine form')
    if not val or not a:
        return None
    v2, v3 = valuation(val, 2), valuation(val, 3)
    M = 2**v2 * 3**v3
    root = -b/a
    bound = max(abs(a*low+b), abs(a*high+b)) / M
    guard = root.denominator != 1 or not low <= root <= high
    row = {'coeff': coeff, 'alpha': str(a), 'beta': str(b), 'root': str(root),
           'root_display': float(root), 'integer_root_excluded': guard,
           'same_sign_on_interval': (a*low+b)*(a*high+b) > 0,
           'vp': [v2,v3], 'norm_display': float(abs(F(val,D))/M),
           'endpoint_bound': str(bound), 'bound_display': float(bound),
           'strict': bound < 1 and guard, 'degree': 1, 'coefficient_l1': sum(abs(u) for i,u in coeff)}
    row['support_window'] = [min(i for i,u in coeff), max(i for i,u in coeff)]
    if bound < 1:
        row['local'] = local_check(bits,a,b,v2,v3)
        row['local']['full_window'] = [min(row['local']['window'][0], row['support_window'][0]),
                                        max(row['local']['window'][1], row['support_window'][1])]
    q = D // gcd(ns[0],D)
    cleared = q*F(val,D)
    require(cleared.denominator == 1, 'literal clearing integral')
    if cleared:
        cval = abs(cleared.numerator)
        cval //= 2**valuation(cval,2) * 3**valuation(cval,3)
        require(cval >= 1, 'literal clearing restores norm floor')
    return row


def main():
    data = json.loads((ASSETS/'sources.json').read_text())
    fixed = {
        'original 306': [(416,-1),(417,1),(418,-1),(422,1)],
        'modified 306': [(0,1),(1,-1),(3,1),(483,-1)],
        'third 306': [(7,1),(34,-1),(42,-1),(443,1)],
    }
    out = []
    for name, w, mu, c in data['sources']:
        if name not in fixed:
            continue
        ns, bits, D, wr, shift = rooted(w)
        low, high = interval(wr)
        N = len(bits)
        coeff = [(((i-shift+N//2) % N)-N//2,u) for i,u in fixed[name]]
        row = {'name': name, 'root_shift': shift, 'interval': [str(low),str(high)],
               'interval_display': [float(low),float(high)],
               'fixed': form_row(ns,bits,D,low,high,coeff)}
        # Test every pair with two-three divisibility, using the exact affine
        # endpoint bound. This is 117370 pairs on each fixed 485-row word.
        af = [affine(bits, i if i <= N//2 else i-N) for i in range(N)]
        best, count = None, 0
        for i,j in combinations(range(N),2):
            val = ns[i]-ns[j]
            if not val:
                continue
            aa, bb = af[i][0]-af[j][0], af[i][1]-af[j][1]
            M = 2**valuation(val,2)*3**valuation(val,3)
            score = max(abs(aa*low+bb),abs(aa*high+bb))/M
            count += score < 1
            if best is None or score < best[0]:
                best = score, i, j
        _, i, j = best
        row['pairs_strict'] = count
        row['best_pair'] = form_row(ns,bits,D,low,high,
                                   [(i if i<=N//2 else i-N,1), (j if j<=N//2 else j-N,-1)])
        out.append(row)
        print(name, 'fixed',row['fixed']['bound_display'],row['fixed']['strict'],
              'pairs',count,'best',row['best_pair']['bound_display'], flush=True)
    for item in data['long']:
        ns,bits,D,wr,shift = rooted(item['word'])
        require(shift == 0, 'retained long roots')
        low,high = interval(wr)
        coeff = [(11,1),(13,-2),(-552,1)] if item['trial']==1 else [(4,1),(5,-1),(-50,-1),(-3,1)]
        row = {'name': 'long '+str(item['trial']), 'interval': [str(low),str(high)],
               'interval_display': [float(low),float(high)],
               'fixed': form_row(ns,bits,D,low,high,coeff)}
        out.append(row)
        print(row['name'],row['interval_display'],
              {k:row['fixed'][k] for k in ['root_display','bound_display','strict']},flush=True)
    (HERE/'affine_guard.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
