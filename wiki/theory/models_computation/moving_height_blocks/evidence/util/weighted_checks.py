"""Native weighted-block obligations and finite diagnostics, using exact integers.

No scratch inputs or cached success output are read. The optional importance
sample is a finite diagnostic, not an upper bound on any unsampled population.
"""

import json
from collections import Counter
from itertools import combinations
from math import comb, isqrt, log2, sqrt
from pathlib import Path
from random import Random

from .blocks import B, block, carry_cap, prefix_data, require, v2

ASSET = Path(__file__).resolve().parents[1] / 'assets' / 'weighted_witnesses.json'
ORIGINALS = [1723519, 1224961663, 2081751768559, 6852539645233079741799,
             7219136416377236271195, 2**3000 - 1, 4934522710657,
             493122600554790303, 60226439219176732679271]
DESCENTS = [7, 8, 12, 3, 3, 4, 14, 16, 5]
CONTROLS = [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]


def roots(n, d, precision=40):
    require(n > 0 and d > 0, 'positive square-root ratio')
    lo = isqrt((n << (2 * precision)) // d)
    require(lo*lo*d <= n << (2*precision), 'root lower enclosure')
    require((lo+1)**2*d > n << (2*precision), 'root upper enclosure')
    return lo, lo+1


def parities(x, h):
    n, out = x, []
    for _ in range(h):
        out.append(n & 1)
        n = (3*n+1)//2 if n & 1 else n//2
    return tuple(out)


def source(bits):
    r, power, C = 0, 1, 0
    for i, bit in enumerate(bits):
        require(bit in (0, 1), 'parity bit domain')
        if (((power*r+C) >> i) & 1) != bit:
            r += 1 << i
        if bit:
            power *= 3
            C = 3*C+(1 << i)
    x = (1 << len(bits))+r
    require(parities(x, len(bits)) == tuple(bits), 'native parity inverse')
    return x


def constants():
    require(3*450**2 < 782**2, 'lambda below 29/30')
    require(2*49 < 100, 'reference affine factor below 7/6')
    require(3**45 < 2**72, 'surviving blocks use at least 45 odd edges')
    require(2**44*(2**45+4*2**71) < 3*2**71*2**45, 'local carry constant')
    require((2**44+1)**32 < (2**38+1)*2**(44*32-38), '32-block carry constant')
    require(3**5 < 2**8 and 3**4*2**5 < 5**5, 'tail power relaxations')
    require(25*(2**44+1)**2 < 32*2**88, 'tail weight constant')
    require(129**100 < 8*128**100, 'binomial tail constant')
    require(144**25*30**3550 < 49**25*2**213*29**3550, 'half budget at h=71')
    require(8*29**50 > 30**50, 'half budget improves with height')
    require(2**70*7**32*29**2272 < 3**32*30**2272, 'conditional integer threshold')
    require(2*29**32 < 30**32, 'conditional count bound decreases with height')


def population(quick=False):
    for h in range(1, (10 if quick else 16)+1):
        counts, low, high = [0]*33, [0]*33, [0]*33
        code_counts = Counter()
        history = set()
        for x in range((1 << h)+1, 1 << (h+1), 2):
            bits = parities(x, h)
            code_counts[sum(bits)] += 1
            require(source(bits) == x, 'one actual source per initial code')
            first = block(x)
            if first.end >= x:
                require(first.vals not in history, 'full first word identifies its source')
                history.add(first.vals)
                second = block(first.end)
                t, u, A, D, C, E, y = first.t, second.t, first.A, second.A, first.C, second.C, first.end
                lhs = (3**(t+u)-(1 << (A+D)))*y+3**t*E+(1 << D)*C
                require((lhs >= 0) == (second.end >= x), 'unchanged-source second inequality')
                require(((1 << A)*y-C) % 3**t == 0, 'first ternary congruence')
                if second.end > 1:
                    rho = ((1 << D)-E)*pow(3**u, -1, 1 << (D+1)) % (1 << (D+1))
                    require(y % (1 << (D+1)) == rho, 'second exact parity congruence')
                    require(D-second.vals[-1] <= second.h < D, 'second native height guard')
            y = x
            for j in range(33):
                if y < x:
                    break
                counts[j] += 1
                a, b = roots(y, x)
                low[j] += a
                high[j] += b
                if j < 32:
                    y = B(y)
        require(code_counts == Counter({k: comb(h-1, k-1) for k in range(1, h+1)}), 'exact binomial parity count')
        require(high[1]*30**h < (1 << (h-1+40))*2*29**h, 'native first-block weighted bound')
        ell = 0
        while 3**ell < 1 << h:
            ell += 1
        n = ell-1
        geometric_count = (1 << h) if n == 0 else sum(comb(s-1, n-1)*(1 << (h-s)) for s in range(n, h+1))
        require(counts[1] <= geometric_count, 'integer input to native Chernoff bound')
    print(f'  complete native populations through height {h}', flush=True)


def refutations():
    data = json.loads(ASSET.read_text())
    low = data['low_population']
    survivors, moments = [], [[], []]
    for x in range((1 << low['height'])+1, 1 << (low['height']+1), 2):
        y, ends = x, []
        for _ in range(5):
            y = B(y)
            ends.append(y)
        if min(ends[:4]) >= x:
            survivors.append(x)
            moments[0].append(roots(ends[3], x, low['scale_bits']))
            i = low['sources'].index(x)
            require(ends == low['endpoints'][i], 'all five native witness endpoints')
        if min(ends) >= x:
            moments[1].append(roots(ends[4], x, low['scale_bits']))
    require(survivors == low['sources'], 'complete height-five survivor set')
    upper, lower = sum(b for _, b in moments[0]), sum(a for a, _ in moments[1])
    require((upper, lower) == (int(low['upper_previous']), int(low['lower_next'])), 'low-height root witness')
    require(lower*3*30**5 > upper*7*29**5, 'complete-population drift fails')

    high = data['high_cell']
    sources = [int(high['residue'])+(1 << high['modulus_bits'])*q for q in high['quotients']]
    require(sources == list(map(int, high['sources'])), 'complete high-height source cell')
    prefixes, upper, lower, survivors = set(), 0, 0, 0
    for x, pair in zip(sources, high['endpoints'], strict=True):
        first = block(x)
        second = block(first.end)
        require([first.end, second.end] == list(map(int, pair)), 'high-height native endpoints with full carries')
        require(x.bit_length()-1 == high['height'] and first.end >= x, 'high cell and first survival')
        prefixes.add(parities(x, high['modulus_bits']))
        upper += roots(first.end, x, high['scale_bits'])[1]
        if second.end >= x:
            survivors += 1
            lower += roots(second.end, x, high['scale_bits'])[0]
    require(len(prefixes) == 1 and survivors == 2, 'shared partial prefix and second survivors')
    require((upper, lower) == (int(high['upper_previous']), int(high['lower_next'])), 'high-height root witness')
    require(lower*3*30**75 > upper*7*29**75, 'conditional cell drift fails')
    f = data['fibre_example']
    x = f['source']
    y, z = B(x), B(B(x))
    require([y, z] == f['endpoints'] and sum(parities(x, f['height'])) == f['odd_count'], 'odd-count fibre witness')
    require(roots(z, x, 48)[0]*3*30**11 > roots(y, x, 48)[1]*7*29**11, 'all-height fibre strengthening fails')
    require(B(41) == 161 and B(161) == 155 and 41 < 155 < 161, 'source threshold cannot be reset')


def carry_and_controls():
    for x, expected in zip(ORIGINALS, DESCENTS, strict=True):
        y, C, A, T = x, 0, 0, 0
        first = None
        for j in range(1, 33):
            w = block(y)
            require(w.C <= carry_cap(w.h, w.t), 'sharp local carry cap')
            C = 3**w.t*C+(1 << A)*w.C
            A, T = A+w.A, T+w.t
            require((1 << A)*w.end == 3**T*x+C, 'cumulative original affine identity')
            if w.end < x:
                first = j
                break
            if x.bit_length()-1 >= 71:
                require(w.t >= 45, 'high-height survivor odd count')
                require((w.C << 44) < 3**w.t*y, 'local high-height carry')
                require((C << 38) < 3**T*x, 'cumulative high-height carry')
            y = w.end
        require(first == expected, 'retained original first descent')
    for m, c, x in CONTROLS:
        y = x
        for _ in range(32):
            w = block(y, m, c)
            cap = m**(w.t-1)+(1 << (w.h-w.t+2))*(m**(w.t-1)-2**(w.t-1))//(m-2)
            require(abs(w.C) <= cap and w.end >= x, 'native control stays unpaid with its signed carry')
            y = w.end


def partial_cells():
    data = json.loads(ASSET.read_text())
    for seed in map(int, data['cylinder_seeds']):
        h = seed.bit_length()-1
        for free in [2, 4, 6, 8, 10, 12]:
            modulus = 1 << (h-free)
            start = (1 << h)+seed % modulus
            lower = [0, 0]
            upper = [0, 0]
            for q in range(1 << free):
                x = start+q*modulus
                y = B(x)
                if y < x:
                    continue
                lo, hi = roots(y, x, 48)
                lower[0] += lo
                upper[0] += hi
                z = B(y)
                if z >= x:
                    lo, hi = roots(z, x, 48)
                    lower[1] += lo
                    upper[1] += hi
            if free == 2:
                require(lower[1]*3*30**h > upper[0]*7*29**h, 'four-source conditional drift fails')
            else:
                require(upper[1]*3*30**h < lower[0]*7*29**h, 'specified wider finite cell passes')


def tail_strips():
    for h, expected in [(71, (1, 1)), (90, (1, 1)), (100, (100, 98))]:
        count = survivors = 0
        for zeros in range(h//100+1):
            for positions in combinations(range(1, h), zeros):
                bits = [1]*h
                for position in positions:
                    bits[position] = 0
                x, k = source(bits), sum(bits)
                y, z = B(x), B(B(x))
                count += 1
                if min(y, z) >= x:
                    survivors += 1
                    require(z**25 < x**25*(1 << (100+64*k-25*h)), 'tail pointwise weight bound')
        require((count, survivors) == expected, 'complete selected tail strip')
        for k in range(1, h+1):
            if (2**44+1)*3**(k+1) > 2**(h+45):
                continue
            for positions in [range(1, k), range(h-k+1, h)]:
                bits = [1]+[0]*(h-1)
                for position in positions:
                    bits[position] = 1
                x = source(bits)
                require(sum(bits) == k and B(x) < x, 'empty low-count guard')


def valuation3(n):
    require(n > 0, 'positive ternary valuation input')
    r = 0
    while n % 3 == 0:
        r, n = r+1, n//3
    return r


def periodic_credit():
    words = [(1,), (2,), (1, 2), (2, 1), (1, 2, 1, 1, 2),
             (1, 1, 2, 1, 2), (1, 1, 1, 2, 1, 1, 4), (1, 1, 1, 2, 1, 2, 3)]
    for word in words:
        t = len(word)
        A, C = prefix_data(word, t)
        D = C+(1 << A)-3**t
        require((D == 0) == all(a == 1 for a in word) and D >= 0, 'shifted carry dichotomy')
        for k in range(1, 9):
            repeated = word*k
            totalA, totalC = prefix_data(repeated, t*k)
            modulus = 1 << (totalA+1)
            rho = ((1 << totalA)-totalC)*pow(3**(t*k), -1, modulus) % modulus
            for lift in [1, 2, 2**16]:
                x = rho+lift*modulus
                y = x
                for a in repeated:
                    numerator = 3*y+1
                    require(v2(numerator) == a, 'actual repeated valuation word')
                    y = numerator >> a
                carry_sum = sum(3**((k-1-i)*t)*(1 << (i*A)) for i in range(k))
                require((y+1)*(1 << (k*A)) == 3**(k*t)*(x+1)+D*carry_sum, 'repeated shifted affine identity')
                if D == 0:
                    require(valuation3(y+1) == k*t+valuation3(x+1), 'all-one credit grows')
                elif k*t+valuation3(x+1) > valuation3(D):
                    require(valuation3(y+1) == valuation3(D), 'guarded positive-carry stabilization')
    for m in range(2, 129):
        x = (1 << m)-1
        n = x
        for i in range(1, m):
            require(v2(3*n+1) == 1, 'Mersenne initial valuation one')
            n = (3*n+1)//2
            require(n == 3**i*(1 << (m-i))-1 and valuation3(n+1) == i, 'unbounded-family formula instance')


def importance_diagnostic():
    rng = Random(28872083)
    p = 1/log2(3)
    trials = 50000
    for h in [60, 75, 90]:
        total, core = 0.0, 0.0
        for _ in range(trials):
            bits = [1]+[int(rng.random() < p) for _ in range(h-1)]
            x, k = source(bits), sum(bits)
            y = B(x)
            if y < x:
                continue
            z = B(y)
            if z < x:
                continue
            weight = 2**(-(h-1)-(k-1)*log2(p)-(h-k)*log2(1-p))
            value = weight*sqrt(z/x)/trials
            total += value
            if 100*k < 99*h and (2**44+1)*3**(k+1) > 2**(h+45):
                core += value
        half_budget = 0.5*((7/3)*(29/30)**h)**2
        print(f'  h={h}, trials={trials}, estimated W2/W0={total:.9g}, estimated core/W0={core:.9g}, half budget={half_budget:.9g}', flush=True)
    print('  Finite importance estimates only: no confidence or unseen-tail bound; CORE2 remains open.', flush=True)


def phases(quick=False):
    return [
        ('weighted proof integer constants', constants),
        ('native parity populations and source-dependent CRT guards', lambda: population(quick)),
        ('exact weighted drift counterexamples', refutations),
        ('unchanged-source carry and all native controls', carry_and_controls),
        ('specified native partial-prefix cells', partial_cells),
        ('complete selected tail strips and empty low-count guards', tail_strips),
        ('periodic ternary-credit dichotomy and native families', periodic_credit),
    ]
