"""Exact finite evidence helpers; domains and limitations are on the owning page."""
from fractions import Fraction
from fractions import Fraction as F
from pathlib import Path
import itertools
import random
import runpy


def need(condition, message):
    if not condition:
        raise ValueError(message)

def step(z):
    return (3 * z + 1) // 2 if z & 1 else z // 2

def replay(n, length):
    x, y, a, u, v = (n, n - 1, 0, '', '')
    first = None
    rows = []
    for L in range(1, length + 1):
        ex, ey = (x & 1, y & 1)
        u += str(ex)
        v += str(ey)
        x, y = (step(x), step(y))
        a += ex - ey
        if a == 0:
            row = dict(n=n, L=L, x=x, y=y, D=y - x, u=u, v=v)
            if first is None:
                first = row
            rows.append(row)
    return (first, rows)

def exhaustive(depth):
    stack = [(2, 3, 8, 2, 9, 3)]
    tested = leaves = 0
    best = None
    failure = []
    extrema = []
    while stack:
        L, r, x, y, sx, sy = stack.pop()
        for bit in (0, 1):
            R = r + (bit << L)
            X, Y = (x + bit * sx, y + bit * sy)
            ex, ey = (X & 1, Y & 1)
            X, Y = (step(X), step(Y))
            SX, SY = (sx * (3 if ex else 1), sy * (3 if ey else 1))
            tested += 1
            if SX == SY:
                D = Y - X
                need(D >= 0, 'Exact obligation: D >= 0')
                leaves += 1
                if best is None or D * best['n'] > best['D'] * R:
                    best = dict(n=R, L=L + 1, D=D, x=X, y=Y)
                    extrema.append(best)
                if D >= R:
                    failure.append(dict(n=R, L=L + 1, D=D, x=X, y=Y))
            elif L + 1 < depth:
                need(SX > SY, 'Exact obligation: SX > SY')
                stack.append((L + 1, R, X, Y, SX, SY))
    return dict(depth=depth, visited=tested, first_balances=leaves, best=best, record_examples=extrema, failures=failure)

def structured_trials():
    rng = random.Random(4869)
    sources = {3, 7, 27, 23547}
    for k in range(4, 257):
        for j in (1, 3, 5, 7, 11, 13, 31, 101):
            for n in ((1 << k) - j, (1 << k) + j):
                if n > 2 and n % 4 == 3:
                    sources.add(n)
        for _ in range(10):
            sources.add(rng.getrandbits(k) | 3)
    best = None
    first_best = None
    fail = []
    cuts = 0
    for n in sorted(sources):
        x, y, a = (step(n), (n - 1) // 2, 1)
        seen = set()
        first = True
        for t in range(2000):
            key = (x, y, a)
            if key in seen:
                break
            seen.add(key)
            if a == 0:
                cuts += 1
                D = abs(x - y)
                row = dict(n=n, L=t + 1, D=D, x=x, y=y, first=first)
                if best is None or D * best['n'] > best['D'] * n:
                    best = row
                if first and (first_best is None or D * first_best['n'] > first_best['D'] * n):
                    first_best = row
                if D >= n:
                    fail.append(row)
                    break
                first = False
            ex, ey = (x & 1, y & 1)
            a += ex - ey
            x, y = (step(x), step(y))
    return dict(sources=len(sources), limit=2000, cuts=cuts, best=best, first_best=first_best, failures=fail)

def T(z, multiplier=3):
    if isinstance(z, Fraction):
        odd = z.numerator & 1
    else:
        odd = z & 1
    return (multiplier * z + 1) / 2 if odd and isinstance(z, Fraction) else (multiplier * z + 1) // 2 if odd else z / 2 if isinstance(z, Fraction) else z // 2

def parity(z):
    return z.numerator & 1 if isinstance(z, Fraction) else z & 1

def carry(w):
    C, s = (0, 0)
    for j, e in enumerate(w):
        if e:
            C = 3 * C + 2 ** j
            s += 1
    return (C, s)

def ballot(n, limit=2000, multiplier=3):
    x, y, a = (n, n - 1, 0)
    u, v = ([], [])
    floor = True
    for L in range(1, limit + 1):
        ex, ey = (parity(x), parity(y))
        u.append(ex)
        v.append(ey)
        x, y = (T(x, multiplier), T(y, multiplier))
        floor &= x >= n
        a += ex - ey
        if a == 0:
            return dict(n=n, L=L, x=x, y=y, D=y - x, u=u, v=v, floor=floor)
    return None

def root_check(row):
    n, L, x, y, D = (row[k] for k in ('n', 'L', 'x', 'y', 'D'))
    C, s = carry(row['u'])
    need(C % 3 and (C + 3 ** s) % 2 == 0, 'Exact obligation: C % 3 and (C + 3 ** s) % 2 == 0')
    P = (C + 3 ** s) // 2
    z = Fraction(-P, 3 ** s)
    need(z < 0 and z.denominator == 3 ** s, 'Exact obligation: z < 0 and z.denominator == 3 ** s')
    source = z
    j = 0
    for e in row['v'][1:]:
        need(parity(z) == e, 'Exact obligation: parity(z) == e')
        need(z.denominator == 3 ** (s - j), 'Exact obligation: z.denominator == 3 ** (s - j)')
        z = T(z)
        j += e
        if j < s:
            need(z.denominator > 1, 'Exact obligation: z.denominator > 1')
    need(j == s and z == D and (z.denominator == 1), 'Exact obligation: j == s and z == D and (z.denominator == 1)')
    need(row['v'][-1] == 1 and row['u'][-1] == 0, "Exact obligation: row['v'][-1] == 1 and row['u'][-1] == 0")
    need(2 ** L * D == carry(row['v'])[0] - C - 3 ** s, "Exact obligation: 2 ** L * D == carry(row['v'])[0] - C - 3 ** s")
    if D > 0:
        need((D + 1) * 2 ** s < 3 ** s, 'Exact obligation: (D + 1) * 2 ** s < 3 ** s')
    return dict(n=n, L=L, s=s, D=D, root=str(source))

def run_checks():
    tree=exhaustive(21)
    need((tree['visited'],tree['first_balances'])==(283146,8365),'complete binary-tree domain')
    need(not tree['failures'],'first-balance price on exact cylinders')
    rows=structured_trials()
    need((rows['sources'],rows['cuts'])==(4493,1881852),'structured finite-prefix domain')
    need(not rows['failures'],'price on tested zero-lag cuts')
    for part in (tree,rows):
        row=part['best']
        actual=replay(row['n'],row['L'])[1][-1]
        need(actual['x']==row['x'] and actual['y']==row['y'],'original replay of extremal witness')
    roots=[]
    for n in (7,39,111,127,415,447,487,4347,23547):
        row=ballot(n)
        if row:
            roots.append(root_check(row))
    rational=F(111)-F(2**23,80001)
    row=ballot(rational,23)
    need(row['L']==23 and row['D']==16 and 1<rational<16 and row['floor'],'rational price failure with original floor')
    need((row['x'],row['y'])==(F(115328,2963),F(162736,2963)),'rational endpoint values')
    ordinary=ballot(111)
    need(row['u']==ordinary['u'] and row['v']==ordinary['v'],'identical ordinary and rational ballot words')
    need((ordinary['x'],ordinary['y'])==(577,593),'ordinary first-balance control')
    need((T(577),T(593))==(866,890),'difference can increase at next zero lag')
    x,y,a=23,22,0
    for _ in range(17):
        a+=(x&1)-(y&1)
        x,y=T(x,5),T(y,5)
    need((x,y,a)==(8749,8958,0) and y-x>23,'quinary 3-mod-4 price control')
    need((T(T(3,5),5),T(2,5))==(4,1),'quinary raw convention check')
    # At clocks 2,1 for n=3,h=1 the actual endpoints are 4,3.
    need((T(T(3,5),5),T(1,5))==(4,3),'quinary first-balance sign failure')
    for n,A in ((27,8),(31,7)):
        x,y,a=T(n),(n-1)//2,1
        seen=set()
        for _ in range(3000):
            need(a!=0,'complete no-balance control')
            if (x,y,a) in seen:
                need(a==A,'certified eventual lag')
                break
            seen.add((x,y,a))
            a+=(x&1)-(y&1)
            x,y=T(x),T(y)
        else:
            raise ValueError('uncertified complete pair')
    return rows['sources']
