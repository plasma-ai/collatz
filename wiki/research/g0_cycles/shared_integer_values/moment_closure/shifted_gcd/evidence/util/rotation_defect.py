"""Exact tests of local rotation defects, not a cycle search."""
from .support import require
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
import json

def data(w):
    H = 0
    for e in w:
        H = gcd(H, e - 1)
    require(H > 0, 'rotation_defect: H > 0')
    M = 2 ** H - 1
    S = C = T = 0
    for e in w:
        C = 3 * C + 2 ** S
        T = 3 * T + 2 ** S * ((2 ** (e - 1) - 1) // M)
        S += e
    D = 2 ** S - 3 ** len(w)
    require(C + D == 2 * M * T, 'rotation_defect: C + D == 2 * M * T')
    return (D, H, T, gcd(abs(D), T))

def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))]

def swap_witness(w):
    rs = set(rots(w))
    for j in range(len(w) - 1):
        if w[j] == w[j + 1]:
            continue
        z = w[:j] + (w[j + 1], w[j]) + w[j + 2:]
        if z in rs:
            return (j, z)
    return None

def strip(n):
    n = abs(n)
    if not n:
        return 0
    n >>= (n & -n).bit_length() - 1
    while n % 3 == 0:
        n //= 3
    return n

def numerator(w):
    S = C = 0
    for e in w:
        C = 3 * C + 2 ** S
        S += e
    return C

def main():
    ans = {}
    counts = Counter()
    failures = []
    cancellations = []
    for K in range(2, 15):
        for b in product(range(2), repeat=K):
            if not any(b) or all(b):
                continue
            if b != min(rots(b)) or len(set(rots(b))) < K:
                continue
            for H in range(2, 6):
                w = tuple((1 + H * x for x in b))
                D, H, T, tau = data(w)
                if not 0 < D < 2 ** (2 * K) - 3 ** K:
                    continue
                counts['live_primitive_words'] += 1
                z = w[1:] + w[:1]
                first = next((j for j in range(K) if w[j] != z[j]))
                last = max((j for j in range(K) if w[j] != z[j]))
                aa, bb = (w[first:last + 1], z[first:last + 1])
                require(sum(aa) == sum(bb), 'rotation_defect: sum(aa) == sum(bb)')
                M = 2 ** H - 1
                delta = (numerator(aa) - numerator(bb)) // (2 * M)
                require(numerator(aa) - numerator(bb) == 2 * M * delta, 'rotation_defect: numerator(aa) - numerator(bb) == 2 * M * delta')
                require(T - data(z)[2] == 2 ** sum(w[:first]) * 3 ** (K - last - 1) * delta, 'rotation_defect: T - data(z)[2] == 2 ** sum(w[:first]) * 3 ** (K - last - 1) * delta')
                r, s = (len(aa), sum(aa))
                bound = (2 ** (s - r) - 1) // M * (3 ** (r - 1) - 2 ** (r - 1))
                require(0 < abs(delta) <= bound and delta % tau == 0, 'rotation_defect: 0 < abs(delta) <= bound and delta % tau == 0')
                counts['window_identity_and_bound'] += 1
                jj = next((j for j in range(K) if w[j] == 1 and w[(j + 1) % K] == H + 1))
                tr = [data(rots(w)[(jj + k) % K])[2] for k in range(3)]
                require(gcd(abs(tr[1] - tr[0]), abs(tr[2] - tr[1])) == tau, 'rotation_defect: gcd(abs(tr[1] - tr[0]), abs(tr[2] - tr[1])) == tau')
                counts['two_defect_identity'] += 1
                sw = swap_witness(w)
                if sw:
                    j, z = sw
                    Dz, Hz, Tz, tz = data(z)
                    require((Dz, Hz, tz) == (D, H, tau), 'rotation_defect: (Dz, Hz, tz) == (D, H, tau)')
                    expected = 3 ** (K - j - 2) * 2 ** sum(w[:j])
                    require(abs(T - Tz) == expected, 'rotation_defect: abs(T - Tz) == expected')
                    require(tau == 1, 'rotation_defect: tau == 1')
                    counts['single_swap'] += 1
                elif tau > 1:
                    counts['uncovered_with_cancellation'] += 1
                    if len(cancellations) < 8:
                        cancellations.append(dict(word=w, D=D, tau=tau, shifted_denominator=D // tau))
                Ts = [data(z)[2] for z in rots(w)]
                mindiff = min((strip(a - c) for a in Ts for c in Ts if a != c))
                require(mindiff % tau == 0, 'rotation_defect: mindiff % tau == 0')
                if (2 ** H - 1) * mindiff >= D:
                    counts['difference_size_failure'] += 1
                    if len(failures) < 5:
                        failures.append(dict(word=w, D=D, tau=tau, min_stripped_difference=mindiff, ratio=str(F((2 ** H - 1) * mindiff, D))))
    ans['counts'] = dict(counts)
    ans['uncovered_cancellation_examples'] = cancellations
    ans['difference_size_failures'] = failures
    mechanical = 0
    for K in range(2, 101):
        for m in range(1, K):
            if gcd(K, m) > 1:
                continue
            b = tuple(((j + 1) * m // K - j * m // K for j in range(K)))
            for H in (2, 3, 7):
                w = tuple((1 + H * x for x in b))
                sw = swap_witness(w)
                require(sw is not None, 'rotation_defect: sw is not None')
                D, hh, T, tau = data(w)
                require(hh == H and tau == 1, 'rotation_defect: hh == H and tau == 1')
                mechanical += 1
    ans['mechanical_cases'] = mechanical
    w = (1, 3, 1, 1, 1, 3)
    D, H, T, tau = data(w)
    rr = rots(w)
    ans['two_block_control'] = dict(word=w, D=D, H=H, tau=tau, T_rotations=[data(z)[2] for z in rr])
    print(json.dumps(ans, indent=2))
