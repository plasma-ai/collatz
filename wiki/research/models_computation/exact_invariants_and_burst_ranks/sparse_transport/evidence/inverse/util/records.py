"""Original-label eighth-power records and exact occupation comparisons."""

from collections import defaultdict
from fractions import Fraction
from util.common import Q, height, require, valuation


def add(dst, src, scale=1):
    for x, mass in src.items():
        dst[x] = dst.get(x, Fraction(0))+scale*mass
        if not dst[x]:
            del dst[x]

def push(vec):
    out = defaultdict(Fraction)
    for x, mass in vec.items():
        y = Q(x)
        if y != (1, 1):
            out[y] += mass
    return out

def pushed(vec, n):
    for _ in range(n):
        vec = push(vec)
    return vec

def new_reset(x, record):
    j, v = x
    if j < 2 or 3**j*v % 4 != 3:
        return None
    t = 2**j*v
    if (t-2) % 3:
        return None
    d = valuation(t-2, 3)
    u = (t-2)//3**d
    s = valuation(2+4**d*u, 3)
    if 4*s < 3*d:
        return None
    p = (s+1, (1+2**(2*d-1)*u)//3**s)
    if 9**d*(height(p)+1)**8 > 8**d*record**8:
        return None
    k = defaultdict(Fraction)
    y = p
    for _ in range(d):
        k[y] -= 1
        y = Q(y)
    require(y == x, 'reset literal merger')
    check = dict(k)
    add(check, push(k), -1)
    require(check == {x: Fraction(1), p: Fraction(-1)}, 'reset coboundary')
    return p, d, k

def record_checks():
    # The first two labels coalesce immediately after the new reset.
    initial = [(2, 1175), (4, 275), (2, 366323), (7, 7529)]
    labels = [{'original': x, 'state': x, 'record': height(x)+1,
               'charge': 0, 'weight': Fraction(1, 2**x[0]*x[1]**2)}
              for x in initial]
    original = defaultdict(Fraction)
    for l in labels:
        original[l['original']] += l['weight']
    corrections = []
    resets = 0
    # f_0 includes initial resets; k[0] denotes k_{-1}.
    projected_history = []
    for t in range(65):
        k = defaultdict(Fraction)
        f = defaultdict(Fraction)
        for l in labels:
            x = l['state']
            if x == (1, 1):
                continue
            while (reset := new_reset(x, l['record'])) is not None:
                p, d, kk = reset
                add(k, kk, l['weight'])
                x = p
                l['record'] = height(p)+1
                l['charge'] += d
                resets += 1
                require(9**l['charge']*l['record']**8 <=
                        8**l['charge']*(height(l['original'])+1)**8,
                        'exact per-label charge budget')
            f[x] += l['weight']
            l['state'] = Q(x)
        corrections.append(k)
        projected_history.append(f)
    for N in (1, 4, 8, 16, 32, 64):
        w = defaultdict(Fraction)
        fsum = defaultdict(Fraction)
        z = original
        for t in range(N):
            add(w, z)
            add(fsum, projected_history[t])
            z = push(z)
        left = dict(w)
        add(left, fsum, -1)
        right = defaultdict(Fraction)
        for index in range(N):
            add(right, corrections[index])
            add(right, pushed(corrections[index], N-index), -1)
        require(left == right, 'occupation identity with coalesced labels')
    # Returning to the source after four Q steps cannot repeat the reset.
    require(new_reset((2, 1175), 4400) is None, 'repeat reset rejected')
    return {'labels': len(labels), 'horizons': [1, 4, 8, 16, 32, 64],
            'resets': resets, 'charges': [l['charge'] for l in labels],
            'repeat_guard_rejected': True}
