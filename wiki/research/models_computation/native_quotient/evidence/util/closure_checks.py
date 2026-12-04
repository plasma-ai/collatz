"""Exact rank, re-entry, uniform-coordinate and finite-carry checks.

Finite evidence only; the universal statements use their written proofs.
"""
from fractions import Fraction as F
from math import comb, gcd
from . import calibrations
from .cells import rank_data
from .complete_donors import all_odd_heads, orbit
from .common import need


def ms(p, q, s):
    if s % (2*q) == 1:
        d = 1
    elif s % (2*q) == 2*q-1:
        d = -1
    else:
        return None
    return (p*s-(p-q)*d)//q


def ge_distance(x, a=3, b=1):
    prefix = ''
    for i in range(1000):
        prefix += str(x % 2)
        if not any(w.startswith(prefix) for w in ('1101110', '1110110')):
            return i
        if len(prefix) == 7:
            prefix = ''
        x = (a*x+b)//2 if x % 2 else x//2
    raise RuntimeError('distance cap; no exclusion inferred')


def rank_and_exits():
    for n in range(1, 10001):
        d = rank_data(n)
        u = n
        while u % 2 == 0:
            u //= 2
        v, b = u+1, 0
        while v % 3 == 0:
            v //= 3
            b += 1
        h = d['rank']-1
        need(h > 0 and rank_data(h)['rank'] == d['rank'], 'head and full divisor')
        for _ in range(b):
            need(h % 2 == 1, 'native head odd run')
            h = (3*h+1)//2
        need(h == u, 'head reaches exact odd part')
    xs = orbit(27)
    donors = all_odd_heads(28)
    ys = {m: orbit(m) for m in donors}
    union = set().union(*map(set, ys.values()))
    need(len(donors) == 16 and max(union) == 80, 'complete lower-rank fibers')
    first_drop = next(t for t, x in enumerate(xs) if rank_data(x)['rank'] < 28)
    first_odd_meet = next(t for t, x in enumerate(xs) if x in union)
    need((first_drop, first_odd_meet) == (57, 59), 'all-clock unpaid prefix')
    cuts = [dict(t=t, x=xs[t], rank=rank_data(xs[t])['rank'], distance=ge_distance(xs[t]))
            for t in (2, 3, 11, 26)]
    need(cuts[0]['distance'] == 0 and cuts[1]['distance'] == 3, 'one-step distance reset')
    need(cuts[2] == dict(t=11, x=91, rank=92, distance=10), 'first actual GE entry')
    need(cuts[3] == dict(t=26, x=167, rank=112, distance=10), 'later GE entry without price reset')
    need(xs[21:27] == [593, 890, 445, 668, 334, 167], 'actual exit to next GE entry')
    x = 79
    path = [x]
    for _ in range(6):
        x = calibrations.T(x)
        path.append(x)
    need(path == [79, 119, 179, 269, 404, 202, 101], 'discount witness path')
    need(min(path) == 79 and rank_data(101)['rank'] == 68, 'rank stopping can precede ordinary descent')
    return dict(checked_heads=10000, lower_rank_heads=sorted(donors), max_lower_rank_value=max(union),
                first_rank_drop=first_drop, first_odd_meeting=first_odd_meet, cuts=cuts,
                actual_exit_to_reentry=dict(clocks=list(range(21, 27)), values=xs[21:27]),
                rank_discount=dict(path=path, original_rank=80, later_rank=68))


def conjugacies():
    count = 0
    for q in range(2, 17):
        for p in range(q+1, 3*q+1):
            if gcd(p, q) != 1:
                continue
            h = p-q
            for r in range(1-q, 0):
                for u in range(-2*q, 2*q+1):
                    sigma = 2*h*u-(2*r+1)
                    image = ms(p, q, sigma)
                    domain = p*u % q in {r % q, (r+1) % q}
                    need((image is not None) == domain, 'corrected ceiling domain')
                    if domain:
                        v = -((-p*u)//q)
                        need(image == 2*h*v-(2*r+1), 'corrected ceiling image')
                    count += 1
    # The asserted unrestricted-r ceiling conjugacy is false, away from fixed points.
    p, q, r, u = 9, 8, 0, 9
    s = 2*(p-q)*u-(2*r+1)
    sm = ms(p, q, s)
    got = (sm+(2*r+1))//(2*(p-q))
    need((s, sm, got, -((-p*u)//q)) == (17, 19, 10, 11), 'r=0 counterexample')
    return dict(exact_corrected_tests=count, unrestricted_r_counterexample=dict(p=p, q=q, r=r, u=u,
                sigma=s, image=sm, induced_u=got, ceiling=11))


def q_counts(q, depth=16):
    p = q+1
    # A cell (r,y) means F^k(r)=y for its unique k-step native code.
    cells = [(0, 0)]
    modulus = 1
    out = []
    for k in range(depth):
        nxt = []
        slope = p**k
        for r, y in cells:
            for s in (0, q-1):
                t = ((s-y)*pow(slope, -1, q)) % q
                nr = r+modulus*t
                ny = y+slope*t
                need(ny % q == s, 'native next digit')
                nxt.append((nr, (p*ny+q-1)//q))
        cells = nxt
        modulus *= q
        need(len(cells) == len({r for r, y in cells}) == 2**(k+1), 'exact two-branch count')
        need((0, 0) in cells and (modulus-1, p**(k+1)-1) in cells, 'both fixed q-adic paths retained')
        out.append(dict(depth=k+1, cells=len(cells), least_positive=min(r for r, y in cells if r)))
    return out


def boundary_example():
    # q=2 has no hole: every odd integer is +/-1 mod4.
    # Thus s0=3 supplies a rigorous infinite, unbounded positive M orbit.
    p, q, s = 3, 2, 3
    ss, gg, digits = [s], [], []
    for n in range(160):
        delta = 1 if s % 4 == 1 else -1
        g = (s-delta)//4
        ns = ms(p, q, s)
        nd = 1 if ns % 4 == 1 else -1
        ng = (ns-nd)//4
        d = q*ng-p*g
        need(ns > s and d == (delta-nd)//2, 'unbounded positive no-hole orbit')
        gg.append(g)
        digits.append(d)
        s = ns
        ss.append(s)
    nz = [d for d in digits if d]
    need(all(a == -b for a, b in zip(nz, nz[1:])), 'alternating nonzero signs')
    # Every truncated rational evaluation has the necessary 2-adic divisibility.
    need(p**160*gg[0]+sum(d*p**(159-i)*q**i for i, d in enumerate(digits))
         == q**160*((ss[-1]-(1 if ss[-1] % 4 == 1 else -1))//4), 'exact integer-series identity')
    return dict(p=p, q=q, initial_sigma=3, sigma_prefix=ss[:12], initial_g=gg[0],
                digit_prefix=digits[:24], checked_steps=len(digits))


def run():
    out = dict(rank_and_exits=rank_and_exits(), corrected_conjugacies=conjugacies(),
               q_counts={str(q):q_counts(q) for q in (8, 16, 32)},
               positive_product_boundary=boundary_example())
    hh = out['q_counts']['8']
    need(hh[6]['least_positive'] == 9664 and hh[13]['least_positive'] == 5545023,
         'exact minimum-height composition test')
    need(hh[13]['least_positive'] < hh[6]['least_positive']**2,
         'scalar supermultiplicativity is false at q=8')
    u, path, blocks = 5545023, [5545023], []
    for _ in range(14):
        need(u % 8 in (0, 7), 'ordinary positive minimum survivor')
        x = 2*u-5
        w = ''
        for _ in range(3):
            w += str(x % 2)
            x = calibrations.T(x)
        u = (9*u+7)//8
        need(x == 2*u-5 and w in ('110', '101'), 'literal 14-block witness')
        blocks.append(w)
        path.append(u)
    need(u % 8 not in (0, 7), 'the finite witness exits')
    out['q8_height_failure'] = dict(h7=9664, h14=5545023, h7_squared=9664**2,
                                   source=11090041, u_path=path, native_blocks=blocks)
    digits = [8*b-9*a for a, b in zip(path, path[1:])]
    differences = [sum((-1)**(m-i)*comb(m, i)*digits[i] for i in range(m+1))
                   for m in range(14)]
    carry, carries = path[0], [path[0]]
    for c in differences:
        need((carry+c) % 8 == 0, 'Euler difference carry is integral')
        carry = (carry+c)//8
        carries.append(carry)
    need(carries == [5545023, 693128, 86641, 10830, 1354, 169, 21, 4,
                      -4, 11, -25, 54, -113, 232, -470], 'ordinary positive input has signed expanding carries')
    out['difference_carry_failure'] = dict(digits=digits, differences=differences, carries=carries)
    return out
