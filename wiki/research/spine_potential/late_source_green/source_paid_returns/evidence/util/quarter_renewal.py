"""Exact first tests for a source-paid quarter-Green renewal on 3-free roots.

All paths are positive-integer paths.  No finite tail is assigned value zero.
The radical arithmetic is reduced modulo X^4=2,Y^4=3; zero identities here
are exact algebraic identities, without floating tolerances.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import sys
from joint_likelihood import window, val3
from source_structure import iroot

def val2(x):
    return (x & -x).bit_length() - 1

def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def ratpow(p, k):
    return F(p ** k) if k >= 0 else F(1, p ** (-k))

def mon(a=0, b=0, c=F(1)):
    qa, ra = divmod(a, 4)
    qb, rb = divmod(b, 4)
    c = F(c) * ratpow(2, qa) * ratpow(3, qb)
    return {(ra, rb): c} if c else {}

def add(*args):
    z = defaultdict(F)
    for p in args:
        for k, c in p.items():
            z[k] += c
    return {k: c for k, c in z.items() if c}

def neg(p):
    return {k: -c for k, c in p.items()}

def mul(p, q):
    z = {}
    for (a, b), c in p.items():
        for (d, e), f in q.items():
            z = add(z, mon(a + d, b + e, c * f))
    return z
ONE = mon()
EVEN = mon(-1, 0)
ODD = mon(-1, 1)
ODD_MINUS_ONE = add(ODD, neg(ONE))
ODD_MINUS_EVEN = add(ODD, neg(EVEN))

def green_n(m, N):
    if not N >= 0:
        raise ValueError('Failed mathematical obligation: N >= 0')
    x = m
    q = ONE
    total = {}
    for _ in range(N):
        total = add(total, q)
        odd = x & 1
        q = mul(q, ODD if odd else EVEN)
        x = step(x)
    return (x, total, q)

def root_data(z):
    v = val3(z + 1)
    m = 2 ** v * ((z + 1) // 3 ** v) - 1
    if not (m >= 1 and (m + 1) % 3):
        raise ValueError('Failed mathematical obligation: m >= 1 and (m + 1) % 3')
    return (m, v)

def renewal_data(m):
    if not (m >= 1 and (m + 1) % 3):
        raise ValueError('Failed mathematical obligation: m >= 1 and (m + 1) % 3')
    r = val2(m + 1)
    c = (m + 1) // 2 ** r
    y = (3 ** r * c - 1) // 2
    if not 2 * y == 3 ** r * c - 1:
        raise ValueError('Failed mathematical obligation: 2 * y == 3 ** r * c - 1')
    v = val3(y + 1)
    f = 2 ** v * ((y + 1) // 3 ** v) - 1
    if not (f >= 1 and (f + 1) % 3 and (v <= val2(f + 1))):
        raise ValueError('Failed mathematical obligation: f >= 1 and (f + 1) % 3 and (v <= val2(f + 1))')
    if not not (r and v):
        raise ValueError('Failed mathematical obligation: not (r and v)')
    return (f, r, v, y)

def finite_identity(m, N):
    f, r, v, y = renewal_data(m)
    if N < r + 1:
        x, g, q = green_n(m, N)
        pure = {}
        for j in range(N):
            pure = add(pure, mon(-j, j))
        if not g == pure:
            raise ValueError('Failed mathematical obligation: g == pure')
        return None
    x, g, q = green_n(m, N)
    nprime = N - r - 1 + v
    xp, gp, qp = green_n(f, nprime)
    if not x == xp:
        raise ValueError('Failed mathematical obligation: x == xp')
    d = mon(-(r + 1 - v), r - v)
    left = add(mul(ODD_MINUS_ONE, g), ONE)
    right = add(mul(ODD_MINUS_EVEN, mon(-r, r)), mul(d, add(mul(ODD_MINUS_ONE, gp), ONE)))
    if not left == right:
        raise ValueError('Failed mathematical obligation: left == right')
    return dict(m=str(m), r=r, v=v, f=str(f), N=N, Nprime=nprime)

def even_phase_identity(m, G=8):
    f = m
    x = m
    D = ONE
    q = ONE
    green = {}
    forcings = {}
    K = O = 0
    rows = []
    for g in range(G):
        fn, r, v, y = renewal_data(f)
        forcings = add(forcings, mul(D, mon(-r, r)))
        while x & 1:
            green = add(green, q)
            q = mul(q, ODD)
            x = step(x)
            K += 1
            O += 1
        green = add(green, q)
        q = mul(q, EVEN)
        x = step(x)
        K += 1
        if not x == y:
            raise ValueError('Failed mathematical obligation: x == y')
        if not add(mul(ODD_MINUS_ONE, green), ONE) == add(mul(ODD_MINUS_EVEN, forcings), q):
            raise ValueError('Failed mathematical obligation: add(mul(ODD_MINUS_ONE, green), ONE) == add(mul(ODD_MINUS_EVEN, forcings), q)')
        D = mul(D, mon(-(r + 1 - v), r - v))
        if not mul(D, mon(-v, v)) == q:
            raise ValueError('Failed mathematical obligation: mul(D, mon(-v, v)) == q')
        rows.append(dict(g=g + 1, K=K, O=O, root=str(fn), entry=v, actual_endpoint=str(x), prior_r=r))
        f = fn
    return rows

def inverse_roots(y):
    if not (y + 1) % 3:
        raise ValueError('Failed mathematical obligation: (y + 1) % 3')
    out = []
    if y % 3 == 1:
        r = val3(2 * y + 1)
        m = 2 ** r * ((2 * y + 1) // 3 ** r) - 1
        out.append((m, 'odd', r, 0))
    else:
        if not y % 3 == 0:
            raise ValueError('Failed mathematical obligation: y % 3 == 0')
        out.append((2 * y, 'even', 0, 0))
    for v in range(1, val2(y + 1) + 1):
        m = 2 * (3 ** v * ((y + 1) // 2 ** v) - 1)
        out.append((m, 'even', 0, v))
    if not len({m for m, _, _, _ in out}) == len(out):
        raise ValueError('Failed mathematical obligation: len({m for m, _, _, _ in out}) == len(out)')
    for m, _, r, v in out:
        f, rr, vv, _ = renewal_data(m)
        if not (f, rr, vv) == (y, r, v):
            raise ValueError('Failed mathematical obligation: (f, rr, vv) == (y, r, v)')
    return out

def certificates():
    if not F(7, 6) ** 5 < F(2 ** 17, 3 ** 10):
        raise ValueError('Failed mathematical obligation: F(7, 6) ** 5 < F(2 ** 17, 3 ** 10)')
    if not 2 ** 63 < 3 ** 40:
        raise ValueError('Failed mathematical obligation: 2 ** 63 < 3 ** 40')
    if not (F(4, 3) ** 4 > 3 and F(7, 3) ** 4 < 32):
        raise ValueError('Failed mathematical obligation: F(4, 3) ** 4 > 3 and F(7, 3) ** 4 < 32')
    if not (F(7, 5) ** 4 < 5 and F(12, 5) ** 4 > 32):
        raise ValueError('Failed mathematical obligation: F(7, 5) ** 4 < 5 and F(12, 5) ** 4 > 32')
    if not F(3, 10) ** 4 > F(1, 2 ** 7):
        raise ValueError('Failed mathematical obligation: F(3, 10) ** 4 > F(1, 2 ** 7)')
    if not F(41, 20) ** 4 > F(3 ** 7, 2 ** 7):
        raise ValueError('Failed mathematical obligation: F(41, 20) ** 4 > F(3 ** 7, 2 ** 7)')
    if not F(3, 10) + F(41, 60) == F(59, 60) < 1:
        raise ValueError('Failed mathematical obligation: F(3, 10) + F(41, 60) == F(59, 60) < 1')
    coeff = [0] * 8
    for k in range(7):
        c = comb(6, k) * 6 ** k * 3 ** (6 - k)
        coeff[k] += c
        coeff[k + 1] += c
        coeff[k + 1] -= comb(6, k) * 6 ** k * 4 ** (6 - k)
    if not (all((c >= 0 for c in coeff)) and coeff[0] > 0):
        raise ValueError('Failed mathematical obligation: all((c >= 0 for c in coeff)) and coeff[0] > 0')
    for j in range(1, 257):
        if not (6 * j + 4) ** 6 * j <= (6 * j + 3) ** 6 * (j + 1):
            raise ValueError('Failed mathematical obligation: (6 * j + 4) ** 6 * j <= (6 * j + 3) ** 6 * (j + 1)')
    return dict(distinct_odd_polynomial=coeff, kappa5=str(F(2 ** 17, 3 ** 10)), tail_profile_sigma_upper='59/60')

def distinct_path(z, cap=8192):
    x = z
    seen = set()
    P = F(1)
    O = K = 0
    slow = F(0)
    sum_checks = []
    while x not in seen and K < cap:
        seen.add(x)
        if not P ** 6 <= F(4, 3) ** 6 * max(1, O):
            raise ValueError('Failed mathematical obligation: P ** 6 <= F(4, 3) ** 6 * max(1, O)')
        lam = F(3 ** O, 2 ** K)
        if not lam * P == F(x, z):
            raise ValueError('Failed mathematical obligation: lam * P == F(x, z)')
        root = iroot((lam.numerator << 512) // lam.denominator, 4)
        slow += F(root, 2 ** 128)
        if x & 1:
            P *= F(3 * x + 1, 3 * x)
            O += 1
        x = step(x)
        K += 1
        if K in (1, 16, 64, 256, 1024, 4096) or x in seen:
            if not slow ** 24 >= F(3 ** 6 * 4 ** 18 * K ** 29, 5 ** 24 * z ** 6):
                raise ValueError('Failed mathematical obligation: slow ** 24 >= F(3 ** 6 * 4 ** 18 * K ** 29, 5 ** 24 * z ** 6)')
            sum_checks.append(K)
    if not K == len(seen):
        raise ValueError('Failed mathematical obligation: K == len(seen)')
    return dict(z=str(z), distinct_steps=K, ended_at_repeat=x in seen, endpoint=str(x), odd_count=O, quarter_sum_checks=sum_checks)

def main():
    out = {'certificates': certificates()}
    panel = {13, 20, 27, 31, 81809, 63728127}
    panel.update((2 ** (H + 1) - 1 for H in (4, 8, 12, 20, 40, 80, 160, 320)))
    roots = {root_data(z)[0] for z in panel}
    roots.update((m for m in range(2 ** 12, 2 ** 13) if (m + 1) % 3))
    finite = []
    count = 0
    growing_clocks = []
    for m in sorted(roots):
        for N in (1, 4, 16, 32):
            row = finite_identity(m, N)
            count += 1
            if row and row['Nprime'] > N and (len(growing_clocks) < 12):
                growing_clocks.append(row)
        rows = even_phase_identity(m)
        if m in {root_data(z)[0] for z in panel}:
            finite.append(dict(m=str(m), phases=rows))
    out['finite_renewal'] = dict(sources=len(roots), one_step_checks=count, even_phase_checks=8 * len(roots), growing_clock_examples=growing_clocks, panel=finite)
    print('finite renewal PASS', len(roots), flush=True)
    atom_checks = 0
    for z in sorted(panel | set(range(2 ** 12, 2 ** 13))):
        m, v = root_data(z)
        x = z
        K = O = 0
        for _ in range(28):
            x, k, o = window(x)
            K += k
            O += o
        left = F(2 ** (28 * v) * 3 ** (5 * O), (z + 1) ** 35 * 2 ** (5 * K))
        right = F(1, (m + 1) ** 35) * F(2 ** 68, 3 ** 40) ** v * F(3 ** (5 * (O + v)), 2 ** (5 * (K + v)))
        if not left == right:
            raise ValueError('Failed mathematical obligation: left == right')
        atom_checks += 1
    out['original_price_atoms'] = atom_checks
    print('original price PASS', atom_checks, flush=True)
    inv = {y: inverse_roots(y) for y in range(1, 1025) if (y + 1) % 3}
    direct = defaultdict(set)
    for m in range(1, 8193):
        if (m + 1) % 3:
            f, _, _, _ = renewal_data(m)
            if f <= 1024:
                direct[f].add(m)
    for y, rs in inv.items():
        if not direct[y] == {m for m, _, _, _ in rs if m <= 8192}:
            raise ValueError('Failed mathematical obligation: direct[y] == {m for m, _, _, _ in rs if m <= 8192}')
    out['predecessors'] = dict(targets=len(inv), parent_cutoff=8192, witnesses={str(y): inv[y] for y in (1, 3, 7, 13, 19, 31) if y in inv})
    print('predecessors PASS', len(inv), flush=True)
    out['distinct_paths'] = [distinct_path(z) for z in sorted(panel)]
    out['power_profile_failure'] = []
    for H in (4, 8, 16, 32, 64, 128, 256):
        m = 2 ** H - 1
        y, r, v, _ = renewal_data(m)
        if not (y == (3 ** H - 1) // 2 and (r, v) == (H, 0)):
            raise ValueError('Failed mathematical obligation: y == (3 ** H - 1) // 2 and (r, v) == (H, 0)')
        ratio4 = F(3 ** H * (3 ** H + 1) ** 6, 2 ** (7 * H + 7))
        lower4 = F(3 ** (7 * H), 2 ** (7 * H + 7))
        if not ratio4 >= lower4:
            raise ValueError('Failed mathematical obligation: ratio4 >= lower4')
        out['power_profile_failure'].append(dict(H=H, m=str(m), y=str(y), ratio_fourth_power=str(ratio4)))
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2) + '\n')
    print('distinctness and moving profile PASS', flush=True)
if __name__ == '__main__':
    main()
