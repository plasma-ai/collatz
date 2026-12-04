"""Exact small scalar conjugacies and finite actual-source shadow checks."""
from support import require
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json
HERE = Path(__file__).resolve().parent
BLOCKS = ('1101110', '1110110')

def data(w):
    C = O = 0
    for j, b in enumerate(w):
        if b == '1':
            C = 3 * C + 2 ** j
            O += 1
    return (len(w), O, C)

def replay(n, w):
    for b in w:
        require('n % 2 == int(b)', n % 2 == int(b), (n, w, b))
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return n

def carry_dictionary(k):
    ans = {}
    for ones in combinations(range(7 * k), 5 * k):
        ss = set(ones)
        w = ''.join(('1' if j in ss else '0' for j in range(7 * k)))
        M, P, C = data(w)
        require('C not in ans', C not in ans)
        ans[C] = w
    return ans

def all_scalar_embeddings(k):
    cs = carry_dictionary(k)
    p, q = (243 ** k, 128 ** k)
    den = p - q
    Ds = []
    patterns = list(product((106, 107), repeat=k))
    for pat in patterns:
        D = 0
        for j, d in enumerate(pat):
            D = 243 * D + 128 ** j * d
        Ds.append(D)
    g = 128 ** (k - 1)
    buckets = {}
    for C in cs:
        buckets.setdefault(C % g, []).append(C)
    found = []
    for bucket in buckets.values():
        bucket.sort()
        for i, C0 in enumerate(bucket):
            for C1 in bucket[i + 1:]:
                a = (C1 - C0) // g
                num = a * Ds[0] - C0
                if num % den:
                    continue
                b = num // den
                carries = [a * D - den * b for D in Ds]
                if all((c in cs for c in carries)):
                    found.append({'a': a, 'b': b, 'words': [cs[c] for c in carries]})
    return {'k': k, 'carry_count': len(cs), 'embeddings': found}

def checks():
    tested = transitions = 0
    samples = []
    for K in range(2, 10):
        for bits in product((0, 1), repeat=K):
            w = ''.join((BLOCKS[b] for b in bits))
            M, O, C = data(w)
            n = -C * pow(3 ** O, -1, 2 ** M) % 2 ** M
            require('n > 0', n > 0)
            ys = [n]
            for b in bits:
                ys.append(replay(ys[-1], BLOCKS[b]))
            hs = [(ys[j] - 31) // 36 for j in range(1, K)]
            require('all((ys[j] == 36 * hs[j - 1] + 31 for j in range(1, K)))', all((ys[j] == 36 * hs[j - 1] + 31 for j in range(1, K))))
            m = 17 * hs[0] + 12
            offset = 809 if bits[0] == 0 else 877
            require('512 * m == 459 * n - offset', 512 * m == 459 * n - offset)
            require('0 < m < n', 0 < m < n)
            x = m
            for j in range(1, K - 1):
                d = 107 if bits[j] == 0 else 106
                h, h1 = (hs[j - 1], hs[j])
                require('128 * h1 == 243 * h + d', 128 * h1 == 243 * h + d)
                v = '1100111' if d == 107 else '0111110'
                require('x == 17 * h + 12', x == 17 * h + 12)
                y = replay(x, v)
                require('y == 17 * h1 + 12', y == 17 * h1 + 12)
                transitions += 1
                x = y
            if K >= 3:
                if bits[1] == 1:
                    reduced = replay(m, '0')
                    ratio = Fraction(459, 1024)
                else:
                    reduced = replay(m, '1100')
                    ratio = Fraction(4131, 8192)
                require('0 < reduced < ratio * n < n', 0 < reduced < ratio * n < n)
            if K <= 3:
                samples.append({'bits': bits, 'n': n, 'y1': ys[1], 'h1': hs[0], 'm': m, 'shadow_end': x})
            tested += 1
    return {'finite_originals': tested, 'shadow_transitions': transitions, 'samples': samples}

def cycle_classification():
    require('(3 * 319 - 115) ** 5 > 128 * 319 ** 5', (3 * 319 - 115) ** 5 > 128 * 319 ** 5)
    require('(3 * 318 - 115) ** 5 <= 128 * 318 ** 5', (3 * 318 - 115) ** 5 <= 128 * 318 ** 5)
    cycles = set()
    left_positive = 0
    longest = 0
    walk_states = 0
    for n in range(1, 319):
        x = n
        path = []
        seen = {}
        while x > 0 and x not in seen:
            if len(path) >= 1000000:
                raise RuntimeError('unsettled positive U_115 source')
            seen[x] = len(path)
            path.append(x)
            x = (3 * x - 115) // 2 if x % 2 else x // 2
        longest = max(longest, len(path))
        walk_states += len(path)
        if x <= 0:
            left_positive += 1
        else:
            cy = path[seen[x]:]
            i = cy.index(min(cy))
            cycles.add(tuple(cy[i:] + cy[:i]))
    selected = [cy for cy in cycles if 7 * sum((x % 2 for x in cy)) == 5 * len(cy)]
    values = {x for cy in selected for x in cy}
    require('values == set(carry_dictionary(1))', values == set(carry_dictionary(1)))
    pairs = sorted(((z1 - z0, (106 * (z1 - z0) - z0) // 115) for z0 in values for z1 in values if z1 > z0 and (106 * (z1 - z0) - z0) % 115 == 0))
    first = all_scalar_embeddings(1)['embeddings']
    require("pairs == sorted(((m['a'], m['b']) for m in first))", pairs == sorted(((m['a'], m['b']) for m in first)))
    phase_bounds = []
    for row in first:
        a = row['a']
        core = a
        for prime in (2, 3):
            while core % prime == 0:
                core //= prime
        lower = Fraction(1)
        for w in row['words']:
            O = 0
            for j, b in enumerate(w, 1):
                O += int(b)
                lower = min(lower, Fraction(3 ** O, 2 ** j))
        R = Fraction(a * 243, 36 * 128) * lower
        if core == 1:
            require('R >= Fraction(27, 16)', R >= Fraction(27, 16))
        phase_bounds.append({'a': a, 'smooth23': core == 1, 'phase_lower_bound': str(R)})
    return {'minimum_bound': 318, 'sources_checked': 318, 'walk_states': walk_states, 'max_walk': longest, 'left_positive': left_positive, 'cycles': [list(cy) for cy in sorted(cycles)], 'density_5_7_cycles': [list(cy) for cy in sorted(selected)], 'all_chunk_length_pairs': pairs, 'phase_bounds': phase_bounds}
