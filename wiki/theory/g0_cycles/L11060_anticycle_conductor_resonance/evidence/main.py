"""Exact finite factor spectrum and conductor resonance for L11060.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/main.py

Reads assets/template.json; standard-library integers and Fraction only,
plus the repository Checker/parser. Full check takes seconds to a minute,
under 1 GiB, and writes nothing. Enumerates all positive target words by
split positions for each minimal failed modulus, including every allowable
box shift. This is target enumeration, not a source census. Positive
certificates, divisor coverage, the complete source/U path and the exact
resonance arithmetic are checked afresh. No independent review is claimed.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def numerator(word, forcing=None):
    if forcing is None:
        forcing = [1]*len(word)
    num, clock = 0, 0
    for e, f in zip(word, forcing, strict=True):
        num, clock = 3*num+f*2**clock, clock+e
    return num


def find_target(alpha, heights, modulus, offset, boxed):
    """Exhaust all increasing prefix positions, joining residue and q0 masks."""
    n, a = len(alpha), sum(alpha)
    prefix = [0]
    for e in alpha:
        prefix.append(prefix[-1]+e)
    split = a//2

    def mask_for(indices, positions):
        if not boxed:
            return 1
        lo, hi = 0, heights[0]
        for i, b in zip(indices, positions, strict=True):
            lo = max(lo, prefix[i]-b)
            hi = min(hi, heights[i]+prefix[i]-b)
        if lo > hi:
            return 0
        return ((1 << (hi+1))-1) ^ ((1 << lo)-1)

    splits = range(max(1, n-(a-split)), min(n, split)+1)
    need(sum(comb(split-1, j-1)*comb(a-split, n-j) for j in splits)
         == comb(a-1, n-1), 'complete positive-composition partition')
    for j in splits:
        m = n-j
        residues = {}
        for xs in combinations(range(1, split), j-1):
            bs = (0,)+xs
            mask = mask_for(range(j), bs)
            if not mask:
                continue
            num = sum(3**(j-1-i)*2**b for i, b in enumerate(bs))
            bucket = residues.setdefault(3**m*num % modulus, {})
            # The right half only sees this residue and this set of q0 values.
            bucket.setdefault(mask, xs)
        for ys in combinations(range(a-split), m):
            positions = tuple(split+y for y in ys)
            mask = mask_for(range(j, n), positions)
            if not mask:
                continue
            num = sum(3**(m-1-i)*2**y for i, y in enumerate(ys))
            wanted = (-offset-2**split*num) % modulus
            for left_mask, xs in residues.get(wanted, {}).items():
                intersection = mask & left_mask
                if intersection:
                    q0 = (intersection & -intersection).bit_length()-1
                    bs = (0,)+xs+positions+(a,)
                    word = [v-u for u, v in zip(bs, bs[1:])]
                    qs = [q0+bs[i]-prefix[i] for i in range(n)]
                    need((numerator(word)+offset) % modulus == 0,
                         'joined target congruence')
                    return word, qs
    return None


def check_search():
    """Compare split search with direct enumeration on small complete domains."""
    for alpha, heights in [([1, 2, 3], [1, 0, 2]),
                           ([2, 1, 1, 3], [0, 2, 1, 0])]:
        n, a = len(alpha), sum(alpha)
        for boxed in [False, True]:
            for modulus in [1, 3, 5, 7, 11, 19, 101]:
                for offset in [0, 2**a-3**n]:
                    found = False
                    for middle in combinations(range(1, a), n-1):
                        bs = (0,)+middle+(a,)
                        word = [v-u for u, v in zip(bs, bs[1:])]
                        if (numerator(word)+offset) % modulus:
                            continue
                        q, qs = 0, []
                        for e, v in zip(alpha, word, strict=True):
                            qs.append(q)
                            q += v-e
                        if not boxed or any(
                            all(0 <= x+shift <= h for x, h in zip(qs, heights, strict=True))
                            for shift in range(heights[0]+1)
                        ):
                            found = True
                    need((find_target(alpha, heights, modulus, offset, boxed) is not None)
                         == found, 'split search agrees with complete small oracle')


def check_source(row):
    e = row['source_word']
    n, t, a = len(e), len(e)//2, sum(e)//2
    need(n == 50 and sum(e) == 80 and min(e) >= 1, 'complete forcing-251 source word')
    x0 = F(numerator(e), 2**sum(e)-3**n)
    xs = [x0]
    for v in e:
        xs.append((3*xs[-1]+1)/2**v)
    need(xs.pop() == x0, 'unit rational source closure')
    hs = [sum(e[(i+j) % n] for j in range(t))-a for i in range(n)]
    left = [2**max(-h, 0)*x for h, x in zip(hs, xs, strict=True)]
    right = [2**max(hs[i], 0)*xs[(i+t) % n] for i in range(n)]
    ss = [x+y for x, y in zip(left, right, strict=True)]
    us = [x-y for x, y in zip(left, right, strict=True)]
    al = [e[i]+max(-hs[i], 0)-max(-hs[(i+1) % n], 0) for i in range(n)]
    need(all(u.denominator == 1 for u in us), 'complete unit U integrality')
    need(all(x > 0 and (251*x).denominator == 1 and int(251*x) % 2 for x in xs),
         'positive ordinary odd forcing-251 cycle')
    root, loops = row['source_root'], row['removed_fixed_edges']
    need(ss[root].denominator == 251, 'ordinary unit S remains absent')
    states = [[hs[(root+i) % n], int(us[(root+i) % n])] for i in range(t+1)]
    alpha = [al[(root+i) % n] for i in range(t)]
    need(loops == 4 and alpha[:loops] == [1]*loops
         and states[:loops+1] == [states[0]]*(loops+1), 'four initial fixed edges')
    need(states[loops:] == row['states'] and alpha[loops:] == row['alpha'],
         'literal stripped anticycle')
    need(2**a-3**t == 251*1004872583, 'full source conductor')
    return alpha, [abs(h) for h, u in states[:-1]]


def check_template(row):
    al, states = row['alpha'], row['states']
    n, a = len(al), sum(al)
    heights = [abs(h) for h, u in states[:-1]]
    need(n == row['n'] == 21 and a == row['a'] == 36 and min(al) >= 1,
         'bare template totals and positivity')
    need(states[0] == [2, 3] and states[-1] == [-2, -3], 'fixed-state anticycle seam')
    need(len(states) == n+1, 'complete template path length')
    for i, v in enumerate(al):
        h, u = states[i]
        hh, uu = states[i+1]
        need(2**v*uu == 3*u+2**max(-h, 0)-2**max(h, 0), 'full U edge')
        need(v+max(-hh, 0)-max(-h, 0) >= 1, 'first physical exponent')
        need(v+max(hh, 0)-max(h, 0) >= 1, 'second physical exponent')
    Q = numerator(al, [1+2**h for h in heights])
    c = 2**a-3**n
    L = Q+5*c
    need((Q, c, L) == (row['Q'], row['c'], row['L']), 'exact block constants')
    primes = row['primes']
    need(primes == [11, 13, 53, 191, 36791], 'complete core prime list')
    for p in primes:
        need(all(p % d for d in range(2, isqrt(p)+1)), 'core factor is prime')
    K = prod(primes)
    need(K == row['core6'] == 53258246899 and L == 16*K, 'full core with multiplicities')
    divisors = {prod(s) for r in range(6) for s in combinations(primes, r)}
    for spec in row['spectra']:
        boxed = spec['boxed']
        expected_bad = {21449153, 7027081} if boxed else {1004872583, 372435293}
        need(set(spec['minimal_bad']) == expected_bad, 'claimed minimal failed moduli')
        good = set()
        for target in spec['maximal_good']:
            g, word, qs = target['modulus'], target['word'], target['q']
            need(g in divisors and len(word) == len(qs) == n
                 and min(word) >= 1 and sum(word) == a, 'positive target certificate domain')
            N = numerator(word)
            need(N == target['rho'] and (N+c) % g == 0, 'target pays factor modulus')
            need(all(word[i] == al[i]+qs[(i+1) % n]-qs[i] for i in range(n)),
                 'periodic target profile equation')
            if boxed:
                need(all(0 <= q <= h for q, h in zip(qs, heights, strict=True)),
                     'complete target box')
            good.add(g)
        need(len(good) == (3 if boxed else 4)
             and all(not any(h != g and h % g == 0 for h in good) for g in good),
             'maximal-success certificate antichain')
        for g in divisors:
            success = any(h % g == 0 for h in good)
            failure = any(g % h == 0 for h in expected_bad)
            need(success != failure, 'all 32 divisors covered exactly once')
        for g in sorted(expected_bad):
            need(find_target(al, heights, g, c, boxed) is None,
                 f'complete empty factor class modulo {g}, boxed={boxed}')
    need(comb(a-1, n-1) == 3247943160, 'bare represented word count')
    return K


def check_resonance(row, K):
    gstar = 1004872583
    need(gstar == 11*13*191*36791 and K == 53*gstar, 'remaining odd conductor factor')
    rows = row['resonances']
    need(len(rows) == 5 and {r['prime'] for r in rows} == set(row['primes']),
         'complete prime residue table')
    for r in rows:
        p, order, x, y = (r[k] for k in ['prime', 'order', 'x', 'y'])
        need(0 < order < p and (p-1) % order == 0, 'multiplicative-order domain')
        need(x == pow(2, 36, p)*pow(pow(3, 21, p), -1, p) % p, 'template slope residue')
        need(y == 2*pow(3, -1, p) % p, 'fixed-edge slope residue')
        z = 1
        for j in range(1, order+1):
            z = z*y % p
            need((z == 1) == (j == order), 'exact multiplicative order')
        if p == 53:
            need(pow(x, 13, p) == 23 and pow(y, 13, p) == 1, '53 coset obstruction')
            need(pow(23, 4, p) == 1 and pow(23, 2, p) == p-1, 'coset order exactly four')
        else:
            need(x*pow(y, 4, p) % p == 1, 'source conductor resonance')
    modulus = lcm(*(r['order'] for r in rows if r['prime'] != 53))
    need(modulus == 1398020, 'complete resonance modulus')
    need(16*53 == 848 and row['L']//848 == gstar, 'ordinary boundary divisibility lower bound')
    need(81*(3**21+gstar) == 928683288666 < 2**40, 'nonpositive-resonance contradiction')
    need(2**1054 < 3**665, 'rational lower bound for log2(3)')
    need(modulus*389 == 543829780, 'positive-resonance count inequality')
    need(2175319*250 < modulus*389 < 2175321*250, 'first possible odd block count')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    row = json.loads((HERE/'assets/template.json').read_text())
    check_search()
    full_alpha, full_heights = check_source(row)
    K = check_template(row)
    D = 2**sum(full_alpha)-3**len(full_alpha)
    need(gcd(D, K) == D//251 == 1004872583, 'actual control conductor factor')
    need(find_target(full_alpha, full_heights, D//251, 0, False) is None,
         'complete empty full-control half cell modulo D/251')
    need(comb(39, 24) == 25140840660, 'full-control represented word count')
    check_resonance(row, K)
    raise SystemExit(CHECKER.finish())


if __name__ == '__main__':
    main()
