"""Exact prefix languages with correlated levels and positive native exponents.

Finite first tests; obligations survive -O via req. All complete test profiles
retain D and the original cyclic numerators, without rounding phase values.
"""
import json
import math
import random
import sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / 'output'
EVIDENCE = Path(__file__).resolve().parent.parent
from .core import numerators



def req(ok, why):
    if not ok:
        raise ValueError(why)


def signatures(r, t, n, cutoffs, brute=False):
    """Level ell is allowed only at ranks 1..cutoffs[ell-1].

    All generated prefixes are a relaxation when a rank recurs: repeated
    ranks need not have equal levels. For n<r no such relaxation occurs.
    """
    cuts = {0}
    for i in range(n+1):
        for b in [0, r-t, 1, *[q+1 for q in cutoffs]]:
            cuts.add((b-i*t) % r)
    starts = range(r) if brute else cuts
    out = set()
    for q in starts:
        qq = [(q+i*t) % r for i in range(n+1)]
        bb = tuple(1+int(x >= r-t) for x in qq[:-1])
        dd = tuple(sum(1 for Q in cutoffs if 1 <= x <= Q) for x in qq)
        out.add((bb, dd))
    return sorted(out)


def language(r, A, n, cutoffs, brute=False):
    sig = signatures(r, A-r, n, cutoffs, brute)
    st = frozenset((j, k) for j, (b, d) in enumerate(sig) for k in range(d[0]+1))
    level = {st: 1}
    states = 1
    for i in range(n):
        nxt = defaultdict(int)
        for st, count in level.items():
            for a in range(1, len(cutoffs)+3):
                ns = []
                for j, k in st:
                    b, d = sig[j]
                    kp = b[i]+k-a
                    if 0 <= kp <= d[i+1]:
                        ns.append((j, kp))
                if ns:
                    nxt[frozenset(ns)] += count
        level = nxt
        states = max(states, len(level))
    return sum(level.values()), states, len(sig)


def labels_count(b, d):
    vec = [1]*(d[0]+1)
    for i, bi in enumerate(b):
        vec = [sum(v for k, v in enumerate(vec) if kp <= k+bi-1)
               for kp in range(d[i+1]+1)]
    return sum(vec)


def binary_product(b, d):
    E = sum(d)
    B = sum(bi == 1 and d[i] == d[i+1] == 1 for i, bi in enumerate(b))
    req(2*B <= E, 'disjoint eligible b=1 pairs')
    return (1 << (E-2*B))*3**B, E, B


def exact_log_bounds(b, bits):
    """Certified integer bounds for 2*atanh(1/b), scaled by 2**bits.

    Recursive truncation of the geometric terms errs by <2 at each term.
    Each divided summand errs by <3; after termination the tail is <6.
    """
    term = (1 << bits)//b
    total = n = 0
    while term:
        total += term//(2*n+1)
        term //= b*b
        n += 1
    return 2*total, 2*total+6*n+6


def log_ratio_bounds(bits):
    a, b = exact_log_bounds(2, bits+64)  # ln3
    c, d = exact_log_bounds(3, bits+64)  # ln2
    S = 1 << bits
    lo, hi = a*S//d, -(-b*S//c)
    return lo, hi, (c, d, bits+64)


def first_tests():
    import mpmath as mp
    mp.mp.prec = 256
    out = {}
    checks = 0
    for r in range(3, 24):
        for t in range(r//2+1, r):
            if math.gcd(r, t) != 1:
                continue
            for Q in (t-1, t, (r+t)//2, r-1):
                for n in (2, 5, 8):
                    sig = signatures(r, t, n, [Q])
                    req(sig == signatures(r, t, n, [Q], True), 'exact arc signatures')
                    for b, d in sig:
                        bound, E, B = binary_product(b, d)
                        req(labels_count(b, d) <= bound, 'disjoint pair formula bounds positive words')
                    checks += len(sig)
    out['binary_signature_and_product_checks'] = checks
    alpha = mp.log(3, 2)
    rho = alpha-1
    beta_star = alpha/(2*rho)-1+rho
    out['critical_K'] = str(2*mp.power(2, beta_star))
    out['entropy'] = [{'K': K, 'beta': float(mp.log(K/2, 2)),
                       'free_label_bound': float(mp.log(K/2, 2)),
                       'new': float(rho*(mp.log(K/2, 2)+1-rho)),
                       'height_exponent': float(alpha/(rho*(mp.log(K/2, 2)+1-rho)))}
                      for K in (3, 3.2, 3.46, 3.8, 4)]
    tests = []
    for r, A in [(41, 65), (306, 485), (15601, 24727)]:
        delta = A-r*alpha
        H = r/(3*delta*mp.log(2))
        for K in (3.2, 3.46, 3.8, 4, 6, 8):
            # K=4 or 8: no exact integer phase equals that even multiple of h.
            ellmax = math.ceil(math.log2(K))-1
            Qs = [min(r-1, int(mp.ceil(r*(mp.log(mp.mpf(K)/(1 << ell), 2)+delta)))-1)
                  for ell in range(1, ellmax+1)]
            width = (K-1)*H
            n = 1
            while mp.power(2, (n*A)//r-ellmax+1) <= width:
                n += 1
            size, states, arcs = language(r, A, n, Qs)
            tests.append(dict(r=r, A=A, K=K, n=n, cutoffs=Qs,
                              language=size, states=states, arcs=arcs, excluded=size < r))
    out['first_wider_languages'] = tests
    # Positive native letters reduce the free-label entropy at K=8: compute label counts over long rational-rotation signatures.
    long = []
    for r, A in ((15601, 24727), (190537, 301994)):
        t = A-r
        for n in (32, 128, 512):
            b = tuple(1+int((i*t) % r >= r-t) for i in range(n))
            for L in (1, 2, 3, 7):
                val = labels_count(b, (L,)*(n+1))
                long.append(dict(r=r, n=n, maxlevel=L, log2_count=math.log2(val),
                                 rate=math.log2(val)/n))
    out['bounded_level_transfer_rates'] = long
    # Complete native controls. Nothing in the general separation proof uses
    # m=3,c=+1; the rank lower bound, unlike separation, does.
    controls = []
    for m, c, h in [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        w, xs = [], []
        x = h
        while not xs or x != h:
            req(x not in xs, 'return to specified minimum')
            xs.append(x)
            y = m*x+c
            a = (y & -y).bit_length()-1
            w.append(a)
            x = y >> a
        D, C = numerators(w, m)
        req([F(c*n, D) for n in C] == xs, 'original unit reconstruction')
        for i in range(len(w)):
            for j in range(i):
                V, k = 0, 0
                while w[(i+k) % len(w)] == w[(j+k) % len(w)]:
                    V += w[(i+k) % len(w)]
                    k += 1
                    req(k < len(w), 'distinct primitive rotations')
                power = V+min(w[(i+k) % len(w)], w[(j+k) % len(w)])
                d = abs(xs[i]-xs[j])
                req((d & -d).bit_length()-1 == power, 'exact v2 control')
        controls.append(dict(m=m, c=c, phases=xs, word=w, D=D))
    out['controls'] = controls
    witnesses = []
    for name in ('wide_word', 'prime_word'):
        w = json.load((EVIDENCE/'assets'/f'{name}.json').open())['word']
        D, C = numerators(w)
        den = D//math.gcd(D, C[0])
        violations = 0
        best = None
        for i in range(len(w)):
            for j in range(i):
                V, k = 0, 0
                while w[(i+k) % len(w)] == w[(j+k) % len(w)]:
                    V += w[(i+k) % len(w)]
                    k += 1
                    req(k < len(w), 'primitive witness')
                diff = abs(C[i]-C[j])
                bound = D << (V+1)
                violations += diff < bound
                best = min(best or F(diff, bound), F(diff, bound))
        witnesses.append(dict(name=name, r=len(w), A=sum(w), D=str(D),
                              gcd=math.gcd(D, C[0]), denominator=str(den),
                              separation_violations=violations, minimum_ratio=str(best)))
    out['mandatory_full_witnesses'] = witnesses

    return out
