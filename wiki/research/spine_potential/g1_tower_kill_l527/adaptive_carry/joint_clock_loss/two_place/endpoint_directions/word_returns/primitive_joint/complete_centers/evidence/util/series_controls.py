"""Paid fixed-source first tests. Finite searches are not orbit exclusions."""
from __future__ import annotations
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from common import records, v, out
from common import require
from paths import OUT, WORD_ASSET
HERE = OUT
ASSET = WORD_ASSET

def lg(n):
    s = max(n.bit_length() - 53, 0)
    return s + math.log2(n >> s)

def floor_bound(k):
    """Exact floor of 2**(951*k/1000), using integer Newton iteration."""
    power = 951 * k
    q, r = divmod(power, 1000)
    if q < 52:
        x = int(2.0 ** (power / 1000)) + 2
    else:
        x = int(2.0 ** (r / 1000) * (1 << 52)) + 2 << q - 52
    target = 1 << power
    while True:
        y = (999 * x + target // pow(x, 999)) // 1000
        if y >= x:
            break
        x = y
    while pow(x, 1000) > target:
        x -= 1
    while pow(x + 1, 1000) <= target:
        x += 1
    require(pow(x, 1000) <= target < pow(x + 1, 1000), 'pow(x, 1000) <= target < pow(x + 1, 1000)')
    return x

def series_and_discrepancy():
    ans = []
    for name, original, es in records():
        n = s = 0
        m0 = es[0]['m']
        g_previous = Fraction(-m0, 2)
        coefficient_checks = 0
        discrepancy = []
        for index, e in enumerate(es):
            k, d, c, m, m2 = (e[t] for t in ('K', 'D', 'C', 'm', 'm2'))
            if n == 0:
                require(g_previous == -Fraction(m0, 2), 'g_previous == -Fraction(m0, 2)')
            else:
                require(g_previous == -Fraction(m, 3 ** s), 'g_previous == -Fraction(m, 3 ** s)')
            coeff = Fraction(c, 3 ** (s + d))
            for degree in range(n, n + k):
                fcoeff = coeff if degree == n else Fraction(0)
                if degree == 0:
                    fcoeff += m0
                    previous = Fraction(0)
                else:
                    previous = g_previous
                g_current = (previous - fcoeff) / 2
                predicted = -Fraction((1 << n + k - degree - 1) * m2, 3 ** (s + d))
                require(g_current == predicted, 'g_current == predicted')
                require(v(g_current.numerator, 2) == n + k - degree - 1, 'v(g_current.numerator, 2) == n + k - degree - 1')
                require(v(g_current.denominator, 3) == s + d, 'v(g_current.denominator, 3) == s + d')
                g_previous = g_current
                coefficient_checks += 1
            modulus = 1 << k
            samples = sorted((pow(3, t, modulus) * m % modulus for t in range(1, k + 1)))
            num = max((max((i + 1) * modulus - k * y, k * y - i * modulus) for i, y in enumerate(samples)))
            cutoff = floor_bound(k)
            hits = []
            for t in range(1, k + 1):
                y = pow(3, t) * m
                toll = -y % modulus
                if 0 < toll <= cutoff and toll % 3 and (y + toll) // modulus % 2:
                    require(pow(toll, 1000) <= 1 << 951 * k, 'pow(toll, 1000) <= 1 << 951 * k')
                    hits.append(t)
            discrepancy.append(dict(i=index, K=k, D=d, star_num=str(num), star_den=str(k * modulus), star=round(num / (k * modulus), 6), floor_hits=hits, actual_D_in_window=d <= k))
            n += k
            s += d
            require((1 << n) * m2 >= 3 ** s * m0, '(1 << n) * m2 >= 3 ** s * m0')
        ans.append(dict(name=name, original_integer=str(original), coefficient_checks=coefficient_checks, discrepancy=discrepancy))
        print(name, 'series coefficients', coefficient_checks, 'discrepancy range', min((x['star'] for x in discrepancy)), max((x['star'] for x in discrepancy)), flush=True)
    (HERE / 'series_discrepancy.json').write_text(json.dumps(ans, indent=2) + '\n')

def successors(state, kmin, bounds, m0, max_candidates=32):
    m, n, s, path = state
    kmax = kmin + 12
    dmax = min(8192, n + kmax - s)
    modulus = 1 << kmax + 1
    residue = 9 * m % modulus
    candidates = []
    for d in range(2, dmax + 1):
        for k in range(kmin, kmax + 1):
            toll = -residue % (1 << k)
            if toll <= 0 or toll > bounds[k] or toll % 3 == 0:
                continue
            if residue + toll >> k & 1 == 0:
                continue
            m2 = 3 ** d * m + toll >> k
            if m2 << n + k > m0 * 3 ** (n + k):
                continue
            require(math.gcd(m2, 6) == 1, 'math.gcd(m2, 6) == 1')
            require(m2 << k == 3 ** d * m + toll, 'm2 << k == 3 ** d * m + toll')
            candidates.append((m2, n + k, s + d, path + [(d, k, toll)]))
        residue = 3 * residue % modulus
    candidates.sort(key=lambda z: (z[2] - z[1], z[0]))
    return (candidates[:max_candidates], len(candidates))

def chain_search():
    schedule = list(range(50, 401, 25))
    bounds = {k: floor_bound(k) for k0 in schedule for k in range(k0, k0 + 13)}
    ans = []
    for m0, warm, width in [(1, 0, 1), (1, 0, 16), (7, 0, 16), ((1 << 79) + 3, 0, 16), (1, 100, 16)]:
        require(math.gcd(m0, 6) == 1, 'math.gcd(m0, 6) == 1')
        if warm:
            require(m0 == 1 and 1 << 4 == 3 ** 2 + 7 and (7 ** 1000 <= 1 << 3804), 'm0 == 1 and 1 << 4 == 3 ** 2 + 7 and (7 ** 1000 <= 1 << 3804)')
        initial_path = [(2, 4, 7)] * warm
        beam = [(m0, 4 * warm, 2 * warm, initial_path)]
        stages = []
        last = beam[0]
        for k0 in schedule:
            pool = []
            all_candidates = 0
            for state in beam:
                new, total = successors(state, k0, bounds, m0)
                pool.extend(new)
                all_candidates += total
            unique = {}
            for z in pool:
                key = (z[0], z[1], z[2])
                unique.setdefault(key, z)
            pool = sorted(unique.values(), key=lambda z: (z[2] - z[1], z[0]))
            beam = pool[:width]
            stages.append(dict(Kmin=k0, candidates=all_candidates, retained=len(beam)))
            if not beam:
                break
            last = beam[0]
        m, n, s, path = last
        cursor = m0
        nn = ss = 0
        for d, k, c in path:
            require(c > 0 and math.gcd(c, 6) == 1 and (c ** 1000 <= 1 << 951 * k), 'c > 0 and math.gcd(c, 6) == 1 and (c ** 1000 <= 1 << 951 * k)')
            require((3 ** d * cursor + c) % (1 << k) == 0, '(3 ** d * cursor + c) % (1 << k) == 0')
            cursor = 3 ** d * cursor + c >> k
            require(math.gcd(cursor, 6) == 1, 'math.gcd(cursor, 6) == 1')
            nn += k
            ss += d
            require(cursor << nn <= m0 * 3 ** nn, 'cursor << nn <= m0 * 3 ** nn')
        require((cursor, nn, ss) == (m, n, s), '(cursor, nn, ss) == (m, n, s)')
        r = dict(source=str(m0), warmup=warm, beam_width=width, stages=stages, last_N=n, last_S=s, last_bank=str(m), last_bank_bits=round(lg(m), 4), full_excess=round(n - lg(m0) - sum((lg(c) for _, _, c in path)), 4), path=[dict(D=d, K=k, C=str(c)) for d, k, c in path])
        ans.append(r)
        print('CHAIN', {key: r[key] for key in ('source', 'warmup', 'beam_width', 'stages', 'last_N', 'last_S', 'last_bank_bits', 'full_excess')}, flush=True)
    (HERE / 'chain_search.json').write_text(json.dumps(ans, indent=2) + '\n')
