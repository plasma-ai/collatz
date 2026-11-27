"""Cyclic adjacent-swap isolation and repeated-prefix overflow.

Exact, finite author checks of the two symbolic arguments. No cached input
or private file is used. All mathematical guards use the shared Checker.
"""
from fractions import Fraction
import json
from pathlib import Path
from .exact import check

def path(a, n, m=3, f=1):
    states, word = ([a], [])
    for _ in range(n):
        bit = a % 2
        word.append(bit)
        a = (m * a + f) // 2 if bit else a // 2
        states.append(a)
    return (states, tuple(word))

def rho(w, m=3, f=1):
    return f * sum((m ** sum(w[i + 1:]) * 2 ** i for i, bit in enumerate(w) if bit))

def canonical(w, m=3, f=1):
    return -rho(w, m, f) * pow(m ** sum(w), -1, 2 ** len(w)) % 2 ** len(w)

def bound(n, k, m=3, f=1):
    d = 2 ** n - m ** k
    top = 2 ** (n - k) * (m ** k - 2 ** k) // (m - 2)
    return top // abs(d) + 1

def neighbor_words(w):
    neighbors = {}
    n, k = (len(w), sum(w))
    for j in range(n):
        jj = (j + 1) % n
        if w[j] == w[jj]:
            continue
        v = list(w)
        v[j], v[jj] = (v[jj], v[j])
        neighbors.setdefault(tuple(v), []).append(j)
    return neighbors

def swap_test(a, n, k, m=3, f=1):
    states, w = path(a, n, m, f)
    b = bound(n, k, m, f)
    lo, hi = (1, b - 1) if a > 0 else (1 - b, -1)
    check(sum(w) == k and all((lo <= x <= hi for x in states)), 'source is a bounded actual path')
    rotations = {w[i:] + w[:i] for i in range(n)}
    records = []
    for v, positions in neighbor_words(w).items():
        for j in positions:
            u, z = (w[j:] + w[:j], v[j:] + v[:j])
            check(rho(u, m, f) - rho(z, m, f) == f * (u[1] - u[0]) * m ** (k - 1), 'signed swap numerator difference in the rotated edge frame')
        r = canonical(v, m, f)
        starts, bounded = ([], [])
        first = lo + (r - lo) % 2 ** n
        for start in range(first, hi + 1, 2 ** n):
            values, word = path(start, n, m, f)
            check(word == v, 'canonical start realizes the swapped word')
            starts.append(start)
            if all((lo <= x <= hi for x in values)):
                bounded.append({'start': start, 'delta': values[-1] - start})
        records.append({'edges': positions, 'word': ''.join(map(str, v)), 'residue': r, 'interval_starts': starts, 'bounded_starts': bounded, 'is_rotation': v in rotations})
    width = b - 2
    exponent = width.bit_length() - 1
    upper = m ** (exponent + 1) * width + 2 ** exponent
    record = {'a': a, 'N': n, 'K': k, 'multiplier': m, 'forcing': f, 'B': b, 'word': ''.join(map(str, w)), 'neighbors': records, 'neighbor_words': len(records), 'admissible_words': sum((bool(x['bounded_starts']) for x in records)), 'admissible_nonrotations': sum((bool(x['bounded_starts']) and (not x['is_rotation']) for x in records)), 'linear_isolation_upper': upper, 'linear_isolation': upper < 2 ** n, 'boundary_isolation': width < 2 ** (n - 2)}
    if record['linear_isolation'] and record['boundary_isolation']:
        check(record['admissible_words'] == 0, 'parameter isolation bound excludes all cyclic swaps')
    return record

def complete_isolation():
    n, k = (35, 20)
    b = bound(n, k)
    words = {}
    for a in range(1, b):
        states, w = path(a, n)
        if sum(w) == k and all((0 < x < b for x in states)):
            check(w not in words, 'one actual starting value for each window word')
            words[w] = a
    check(len(words) == 192, 'complete (35,20) bounded family')
    edges = [(words[w], words[v]) for w in words for v in neighbor_words(w) if v in words]
    check(edges == [], 'entire bounded family has no cyclic adjacent-swap edge')
    width = b - 2
    ell = width.bit_length() - 1
    upper = 3 ** (ell + 1) * width + 2 ** ell
    check(upper < 2 ** n and width < 2 ** (n - 2), 'two symbolic isolation inequalities')
    return {'starts': len(words), 'edges': len(edges), 'L': ell, 'upper': upper, 'modulus': 2 ** n}

def prefix_obstruction(w, b):
    n = len(w)
    best = (-1, 0, 0)
    for i in range(n):
        for j in range(i + 1, n):
            ell = 0
            while ell < n and w[(i + ell) % n] == w[(j + ell) % n]:
                ell += 1
            if ell < n and ell > best[0]:
                best = (ell, i, j)
    ell, i, j = best
    return {'length': ell, 'positions': [i, j], 'power': 2 ** ell, 'B': b, 'usable': 2 ** ell >= b}

def factor_test(r):
    h = (3 ** r).bit_length() - r
    block = (1,) * r + (0,) * h
    length = len(block)
    word = block * 3 + (0,)
    n, k = (len(word), sum(word))
    b = bound(n, k)
    shared = block * 2
    ell = len(shared)
    u, v = (shared + (1,), shared + (0,))
    check(word[:ell + 1] == u and (word + word)[length:length + ell + 1] == v, 'two specified proper factors have a common prefix and opposite last bits')
    residue = canonical(shared)
    epsilon = path(residue, ell)[0][-1] % 2
    factor = shared + (1 - epsilon,)
    a = canonical(factor)
    check(a == residue + 2 ** ell, 'opposite extension selects the large canonical lift')
    check({canonical(u), canonical(v)} == {residue, residue + 2 ** ell}, 'the pair of canonical factor residues differs by exactly 2^ell')
    amplification = Fraction(3 ** r, 2 ** r)
    check(b < 2 * amplification ** 3 < 3 ** (2 * r) < 2 ** ell, 'symbolic height comparison for the structured family')
    check(ell + 1 < n and a >= b, 'explicit overflowing proper factor')
    record = {'r': r, 'h': h, 'N': n, 'K': k, 'B': b, 'shared_length': ell, 'factor_length': ell + 1, 'start': 0 if epsilon == 0 else length, 'next_parity': epsilon, 'prefix_residue': residue, 'overflow_residue': a, 'factor': ''.join(map(str, factor))}
    return record

CONTROLS = [(5,3,2,3,-1), (17,11,7,3,-1), (13,7,3,5,1),
            (17,7,3,5,1), (-17,11,7,3,1), (1,2,1,3,1)]


def swaps():
    cases = [(2290,35,20,3,1), *CONTROLS]
    rows = [swap_test(*args) for args in cases]
    check([row['neighbor_words'] for row in rows] == [20,2,4,2,4,4,1],
          'complete distinct swapped-word counts')
    check([row['admissible_words'] for row in rows] == [0,2,0,1,1,0,1],
          'exact bounded-neighbor counts including controls')
    check([row['admissible_nonrotations'] for row in rows] == [0,0,0,1,1,0,0],
          'rotations are distinguished from other neighbors')
    return {'isolation': complete_isolation(),
            'cases': [{key: row[key] for key in ['a','N','K','multiplier','forcing',
                       'B','neighbor_words','admissible_words','admissible_nonrotations']}
                      for row in rows]}


def overlaps():
    factors = [factor_test(r) for r in (3,4,8,16,32)]
    check([row['factor_length'] for row in factors] == [11,15,27,53,103],
          'specified symbolic proper-factor lengths')
    tests = []
    for a in [75870,76664,76746,77112,77193,77621,80595]:
        _, w = path(a,46)
        tests.append({'a': a, **prefix_obstruction(w,bound(46,29))})
    check([row['length'] for row in tests] == [9,10,9,8,9,10,10],
          'full-denominator maximal repeated-prefix lengths')
    check(not any(row['usable'] for row in tests), 'the global overlap criterion does not cover the seven words')
    for a,n,k,m,f in CONTROLS:
        _, w = path(a,n,m,f)
        check(not prefix_obstruction(w,bound(n,k,m,f))['usable'],
              'literal cycle control does not pass the overlap exclusion')
    return {'factors': factors, 'full_denominator_tests': tests,
            'controls': len(CONTROLS)}


def pair_separation(w, m=3, f=1):
    n, k = len(w), sum(w)
    d = 2**n-m**k
    numerators = [rho(w[i:]+w[:i], m, f) for i in range(n)]
    best, count = None, 0
    for i in range(n):
        for j in range(i+1, n):
            ell = 0
            while ell < n and w[(i+ell) % n] == w[(j+ell) % n]:
                ell += 1
            difference = abs(numerators[i]-numerators[j])
            check(ell < n and difference > 0,
                  'distinct rotations and coordinates of a primitive word')
            power = 2**ell
            check(difference % (2*power) == power,
                  'exact agreement length equals the numerator difference valuation')
            ratio = Fraction(difference, abs(d)*power)
            candidate = (ratio, i, j, ell, difference//power)
            if best is None or candidate < best:
                best = candidate
            count += ratio < 1
    return {'D': d, 'count': count, 'ratio': str(best[0]),
            'i': best[1], 'j': best[2], 'ell': best[3],
            'scaled_difference': best[4]}


def pairs():
    cases = []
    for a in [75870,76664,76746,77112,77193,77621,80595]:
        states, w = path(a,46)
        check(sum(w) == 29 and states[-1]-a == -1864,
              'the specified common-displacement words')
        cases.append({'a': a, **pair_separation(w)})
    check([row['count'] for row in cases] == [8,10,6,14,10,7,8],
          'exact number of separating phase pairs in the seven words')
    check([(row['i'],row['j'],row['ell'],row['scaled_difference'])
           for row in cases] == [
               (14,36,9,263978088565), (14,17,8,142651329569),
               (7,23,6,667080506533), (16,35,6,293843083553),
               (27,41,7,539705972215), (10,11,10,49639359085),
               (37,38,10,113525281915)], 'exact best pair certificates')
    controls = []
    for a,n,k,m,f in CONTROLS:
        states, w = path(a,n,m,f)
        check(states[-1] == a and sum(w) == k,
              'the signed control is an actual integer cycle')
        row = pair_separation(w,m,f)
        check(row['count'] == 0, 'no literal control has a separating pair')
        controls.append({'a': a, 'm': m, 'f': f, **row})
    wiki = Path(__file__).resolve().parents[5]
    asset = wiki/'theory/g0_cycles/L1113_auxiliary_height_criterion/evidence/assets/auxiliary_separators.json'
    records = json.loads(asset.read_text())
    check(len(records) == 106, 'retained small-cell word set')
    exceptions, passing = [], {8: 0, 13: 0}
    for record in records:
        w = tuple(map(int, record['word']))
        n,k = len(w),sum(w)
        row = pair_separation(w)
        check((n,k) in [(8,5),(13,8)], 'declared small-cell domain')
        if row['count']:
            passing[n] += 1
        else:
            cs = record['coefficients']
            numerators = [rho(w[i:]+w[:i]) for i in range(n)]
            modulus = 2**(n+(3**k//2**k-1).bit_length())
            dot = sum(c*x for c,x in zip(cs,numerators))
            check(len(cs) == n and dot != 0 and dot % modulus == 0,
                  'the exceptional word has a retained nonzero fixed-modulus auxiliary')
            check(sum(map(abs,cs))*(bound(n,k)-1) < modulus,
                  'the exceptional auxiliary meets the strict height budget')
            exceptions.append({'word': record['word'], **row})
    check(passing == {8: 5, 13: 99}, 'passing counts on the retained small cells')
    check(sorted((row['word'],row['ratio']) for row in exceptions)
          == [('10111100','17/13'), ('11110100','15/13')],
          'two exact counterexamples to an unrestricted pair-separation supplier')
    return {'full_denominator_cases': cases, 'controls': controls,
            'small_cell_passing': passing, 'exceptions': exceptions}
