"""Certify the finite cell coverage without floating-point prefilters.

Uses integer log enclosures, Euclidean floor sums for every r <= 2**37,
and the exact prefix automaton. Finite height intervals are discharged by the ordinary-cylinder checker.
"""
import json
import math
import sys
import time
from pathlib import Path

from .band_language import req, log_ratio_bounds, language

HERE = Path(__file__).resolve().parent.parent / 'output'
sys.set_int_max_str_digits(0)


def floor_sum(n, m, a, b):
    out = 0
    while True:
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        out += qa*n*(n-1)//2+qb*n
        y = a*n+b
        if y < m:
            return out
        n, b = divmod(y, m)
        m, a = a, m


def hits_count(lo, hi, X, S, threshold):
    n = hi-lo+1
    return floor_sum(n, S, X, lo*X+threshold)-floor_sum(n, S, X, lo*X)


def hits(lo, hi, X, S, threshold, count=None):
    if count is None:
        count = hits_count(lo, hi, X, S, threshold)
    if not count:
        return []
    if lo == hi:
        req(count == 1, 'one hit at a singleton')
        return [lo]
    mid = (lo+hi)//2
    left = hits_count(lo, mid, X, S, threshold)
    return hits(lo, mid, X, S, threshold, left)+hits(mid+1, hi, X, S, threshold, count-left)


def count_bound(r, A, k):
    return (2*k+3) << (-(-(k+1)*(A-r)//r))


def exact_decide(r, A, Xlo, Xhi, bits, ln2lo, ln2bits):
    S = 1 << bits
    dlo = A*S-r*Xhi
    dhi = A*S-r*Xlo
    req(dlo > 0, 'positive lower delta')
    t = A-r
    # h < (4t+5r)/(27 delta ln2). Keep the whole rational inequality.
    Hnum = (4*t+5*r) << (bits+ln2bits)
    Hden = 27*dlo*ln2lo
    if Hnum < (r-1)*Hden:
        return True, 0, Hnum, Hden, dlo, dhi
    v = 2*Hnum
    e = max(0, v.bit_length()-Hden.bit_length())
    while Hden << e > v:
        e -= 1
    while Hden << (e+1) <= v:
        e += 1
    k = -(-r*(e+1)//A)
    req((Hden << (k*A//r)) > 2*Hnum, 'distinctness depth')
    return count_bound(r, A, k) < r, k, Hnum, Hden, dlo, dhi


def cfs(num, den):
    out = []
    while den:
        a, rem = divmod(num, den)
        out.append(a)
        num, den = den, rem
    return out


def first_tests(quick=False):
    start = time.time()
    bits = 256
    Xlo, Xhi, (ln2lo, ln2hi, ln2bits) = log_ratio_bounds(bits)
    S = 1 << bits
    req(Xhi == Xlo+1, 'unique certified log2(3) binary bin')
    req(10000*Xlo > 15849*S and 1000000*Xhi < 1584963*S,
        'outward slope constants in the nonconvergent tail proof')
    req(100*ln2lo > 69*(1 << ln2bits), 'outward natural logarithm constant')
    req(200*((Xhi-S)*(1 << 37)+S) < 117*S*(1 << 37),
        'uniform t/r below 0.585 for r at least 2^37')
    req(101**4 < (1 << 27), 'exact endpoint estimate for the nonconvergent tail')
    # Test the Euclidean count against literal enumeration before using it.
    checked = 0
    for m in (7, 13, 1009):
        for a in range(1, 20):
            for b in (0, 1, m-1, 2*m+1):
                for n in (0, 1, 10, 100):
                    req(floor_sum(n, m, a, b) == sum((a*j+b)//m for j in range(n)), 'floor-sum identity')
                    checked += 1
    blocks, candidates = [], list(range(2, 1024))
    for e in range(10, 38):
        lo, hi = 1 << e, min((1 << (e+1))-1, 1 << 37)
        if lo > hi:
            continue
        # rho <= Xhi/S-1+1/lo because delta<1 in the band.
        rhonum, rhoden = (Xhi-S)*lo+S, S*lo
        k = 1
        while ((2*k+3) << (-(-(k+1)*rhonum//rhoden))) < lo:
            k += 1
        k -= 1
        req(k >= 1, 'usable uniform exclusion depth')
        E = k*Xlo//S
        # delta > hi/2**E implies 2h < 2**E using ln2 > 2/3.
        # The lower log enclosure changes delta by < hi/S.
        threshold = -(-(hi*S)//(1 << E))+hi+1
        req(0 < threshold < S, 'one fractional hit per r')
        found = hits(lo, hi, Xlo, S, threshold)
        candidates.extend(found)
        blocks.append(dict(lo=lo, hi=hi, k=k, E=E, candidates=len(found)))
    survivors = []
    for r in candidates:
        A = r*Xlo//S+1
        req(A == r*Xhi//S+1, 'ceil r*alpha fixed by bounds')
        if math.gcd(r, A) != 1:
            continue
        ex, k, hn, hd, dl, dh = exact_decide(r, A, Xlo, Xhi, bits, ln2lo, ln2bits)
        if not ex:
            n, states, arcs = language(r, A, k, [A-r-1])
            survivors.append(dict(r=r, A=A, k=k, language=n,
                                  exact_language_excluded=n < r,
                                  upper_minimum_floor=hn//hd))
    req(len(candidates) == 5715 and len(survivors) == 964, 'complete finite cell coverage')
    kept = [x for x in survivors if not x['exact_language_excluded']]
    # Check the height window against the actually retained enumeration inputs.
    r, A = 190537, 301994
    ex, k, hn, hd, dl, dh = exact_decide(r, A, Xlo, Xhi, bits, ln2lo, ln2bits)
    # log(1+x) > x/(1+x) yields h > (r/(delta ln2)-4)/9.
    lbnum = (r << (bits+ln2bits))-4*dh*ln2hi
    lbden = 9*dh*ln2hi
    lower_floor, upper_floor = lbnum//lbden, hn//hd
    oddlow = lower_floor+1
    oddlow += 1-oddlow % 2
    oddhigh = upper_floor-(1-upper_floor % 2)
    req((oddlow, oddhigh) == (328190936995, 802957416613), 'certified exceptional height window')
    req(len(kept) == 46, 'complete relaxed-language residual count')
    req(all(v['upper_minimum_floor'] <= 10**10 for v in kept if v['r'] != 190537),
        'every other residual fits the first cylinder interval')
    req(max(v['upper_minimum_floor'] for v in kept if v['r'] != 190537) == 5885012211,
        'largest other residual height')
    from .ordinary_cylinders import run as cylinders
    for low, high in ((3,10**10),(328190936991,802957416616)):
        case = cylinders(low,high)
        req(not case['cycles'] and not case['unresolved'], 'all finite height cylinders emptied freshly')
    out = dict(floor_sum_checks=checked, blocks=blocks, candidates=len(candidates),
               crude_survivors=len(survivors),
               exact_language_kept=kept, certified_last_window=[oddlow, oddhigh],
               ordinary_cylinders_reexecuted=True)
    # Certified high-precision CF. Only points with a positive enclosed delta
    # and >=80 spare bits are tested, as in the original computation.
    bigbits = 2048 if quick else 120000
    Xlo, Xhi, (ln2lo, ln2hi, ln2bits) = log_ratio_bounds(bigbits)
    S = 1 << bigbits
    req(Xhi == Xlo+1, 'certified high-precision log bin')
    cf0, cf1 = cfs(Xlo, S), cfs(Xhi, S)
    n = 0
    while n < min(len(cf0), len(cf1)) and cf0[n] == cf1[n]:
        n += 1
    cf = cf0[:max(n-2, 0)]
    p0, q0, p1, q1 = 1, 0, cf[0], 1
    bad, tested, largest = [], 0, None
    for idx in range(1, len(cf)):
        nxt = cf[idx]
        if q1 >= 2 and 2*q1.bit_length()+80 < bigbits and p1*S-q1*Xhi > 0:
            ex, k, *_ = exact_decide(q1, p1, Xlo, Xhi, bigbits, ln2lo, ln2bits)
            tested += 1
            largest = dict(index=idx-1, denominator_digits=len(str(q1)), next_partial_quotient=nxt)
            if not ex:
                bad.append(dict(index=idx-1, r=str(q1), A=str(p1), k=k, next_partial_quotient=nxt))
        p0, q0, p1, q1 = p1, q1, nxt*p1+p0, nxt*q1+q0
    req(all(int(v['r']) <= (1 << 37) for v in bad), 'all unexcluded tested CF cells fall inside certified finite sweep')
    out['continued_fraction'] = dict(bits=bigbits, terms=len(cf), upper_tested=tested,
                                    largest=largest, not_excluded=bad)
    out['seconds'] = time.time()-start

    if not quick:
        req(tested == 17613 and len(cf) == 35256, 'complete certified continued-fraction range')
        req(largest == dict(index=35227,denominator_digits=18048,next_partial_quotient=11),
            'last certified upper convergent uses zero-based a_0 convention')
    return out
