"""Exact evidence for L8230--L8236 and the relational-induction failure tests.

The fixed-exit minimum is a complete finite all-head calculation. The
parameterized theorems have prose proofs; their finite calibrations are not
universal coverage claims. The crossing screens use only their declared
bounded extra-odd budgets. No test assumes Collatz convergence.
"""

from fractions import Fraction
import json

from tools import Checker, evidence_parser


CHECK = Checker(quiet=True)
V = 'OOOOEOOOEEE'


def require(ok, name):
    """Keep every arithmetic and resource check active under python -O."""
    if not CHECK.check(name, bool(ok)):
        raise ValueError(name)


def step(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2


def word(n, letters):
    for letter in letters:
        require(n > 0, 'native word stays positive')
        require((n % 2 == 1) == (letter == 'O'), 'native word parity')
        n = step(n)
    return n


def iterate(n, count, a=3, b=1):
    for _ in range(count):
        n = step(n, a, b)
    return n


def valuation(n, prime):
    require(n > 0, 'valuation has positive input')
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def cycle_from(n, a, b):
    states = []
    while n not in states:
        require(len(states) < 10000, 'control reaches actual cycle')
        states.append(n)
        n = step(n, a, b)
    return set(states[states.index(n):])


def calibrations():
    for u in range(200):
        m, n, h, t = 32 * u + 8, 64 * u + 15, 54 * u + 13, 27 * u + 7
        y = word(3 * m - 1, 'OOOEE')
        require(y == word(n, 'OOOOEE') == word(h, 'O') == 81 * u + 20,
                '32u+8 unequal clocks')
        require(h == 2 * t - 1 and 0 < t < m and h < n,
                '32u+8 legitimate smaller parameter')
    for residue, low, high, carry in (
        (2469887, 'OOOOOOOOOOOOEOEEEEEEEO', 'EEOOOOOOOOOOEEEOOOEOEE', 6867833),
        (4007935, 'OOOOOOOOOOOEOOEEEEEEEO', 'EEOOOOOOOOOEEOOEOOEOEE', 6886265),
    ):
        require(len(low) == len(high) == 22, 'paired block lengths')
        for u in range(20):
            m = 2**22 * u + residue
            y = word(m, low)
            require(y == (3**14 * m + carry) // 2**22 and y > m,
                    'paired return expands')
            require(word(3 * m - 1, high) == 3 * y - 1,
                    'paired return orientation')
            require(word(2 * m - 1, 'OE') < 2 * m - 1,
                    'odd A-parameter already has physical descent')
    require(iterate(32895, 44) == iterate(8223, 61) == 182,
            '32896 original-rank fixture has unequal-clock merger')
    x = 32895
    first = None
    for j in range(1, 16):
        x = step(x)
        if x < 32895 and first is None:
            first = j
    require(first == 15, '32895 first physical descent')
    parent_cases = 0
    for k in range(61):
        for u in range(1, 102, 2):
            m, x = 2**(k + 2) * u - 1, 2**k * u - 1
            if x <= 0 or 3**k * u % 4 != 3:
                continue
            require(word(3 * m - 1, 'EE' + 'O' * k + 'EE') ==
                    word(x, 'O' * k + 'EO') == (3**(k + 1) * u - 1) // 4,
                    'parameterized upper-path clause')
            require(0 < x < m < 2 * m - 1, 'upper-path clause price')
            parent_cases += 1
    require(parent_cases == 1555, 'upper-path calibration range')
    for a, b, upper in ((3, -1, 7), (5, 1, 13)):
        require(cycle_from(3, a, b).isdisjoint(cycle_from(upper, a, b)),
                'm=3 control has disjoint actual cycles')
        require(iterate(1275, 4, a, b) != iterate(1007, 10, a, b),
                'guarded run clocks do not certify control')
        require(iterate(273, 1, a, b) != iterate(191, 10, a, b),
                'mixed-word clocks do not certify control')
    return {'upper_path_samples': parent_cases, 'controls': 2}


def bounded_words_and_runs():
    checked = 0
    for j in range(11):
        for e in range(5):
            m2, m3 = 2**j, 3**e
            residue = (-pow(m3, -1, m2)) % m2 if j else 0
            n = m3 * residue
            if n <= 1:
                n += m2 * m3
            y = word(n, 'O' * j)
            frontier = {(y, 0)}
            seen = set(frontier)
            for _ in range(j + e + 9):
                following = set()
                for z, k in frontier:
                    require(z >= n, 'bounded-odd native incoming calibration')
                    checked += 1
                    following.add((2 * z, k))
                    if k < j + e and (2 * z - 1) % 3 == 0:
                        following.add(((2 * z - 1) // 3, k + 1))
                frontier = following - seen
                seen |= frontier
    run_cases = 0
    for d in range(2, 41):
        for q in range(1, 401, 2):
            if 3**d * q % 4 != 3:
                continue
            n = 2**d * q - 1
            y = word(n, 'O' * d + 'EO')
            require(word(2 * n + 1, 'O' * (d + 1) + 'EE') == y,
                    'unbounded run companion identity')
            for s, k in ((1, 4), (2, 6), (3, 7), (4, 9)):
                z = 2**s * (2 * n + 1) + 1
                if z % 3**k:
                    continue
                h = 2**k * (z // 3**k) - 1
                require(word(h, 'O' * k + 'E' * s + 'O' * (d + 1) + 'EE') == y,
                        'run donor actual merger')
                require(2**(k + s + 1) < 3**k and 0 < h < n,
                        'run donor original price')
                run_cases += 1
    for u in range(100):
        n, h = 1296 * u + 1275, 1024 * u + 1007
        require(word(n, 'OOEO') == word(h, 'OOOOEOOOEE') == 2187 * u + 2153,
                'explicit run donor clocks 4 and 10')
        x = n
        for _ in range(4):
            x = step(x)
            require(x >= n, 'explicit run donor before physical descent')
    require(word(7, 'OOOEO') == word(15, 'OOOOEE') == 20,
            'uncovered pure-odd companion example')
    for s in range(200):
        require((2**s * 15 + 1) % 3 == 1, 'pure-odd inverse guard remains false')
    return {'bounded_inverse_states': checked, 'run_donor_samples': run_cases}


def potential(p):
    require(p >= 2, 'phase potential domain')
    power, h = (p - 1)**4, 0
    while 3**(h + 1) <= power * 2**(h + 1):
        h += 1
    return h


def signed_path(p):
    """Resolve first passage to 17 or an actual other repeated state."""
    seen, letters = set(), []
    x = p
    while x != 17 and x not in seen:
        require(len(letters) < 10000, 'signed anchor resolves without timeout')
        seen.add(x)
        letters.append('O' if x % 2 else 'E')
        x = step(x, 3, -1)
    return x == 17, ''.join(letters)


def phase_bounds():
    require(cycle_from(17, 3, -1) == {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34},
            'signed 17-cycle')
    for p in list(range(1, 17)) + [18]:
        require(not signed_path(p)[0], 'small signed anchor excluded by actual cycle')
    require(65**4 * 2**7 <= 3**7 * 32**4, 'universal tail even-edge inequality')
    table = [potential(p) for p in range(17, 33)]
    require(table == [27, 27, 28, 29, 29, 30, 30, 30, 31, 31, 32, 32, 32, 33, 33, 33],
            'finite potential table')
    for p in range(17, 10000):
        if p == 18:
            require(potential(36) - potential(18) == 8, 'exception is explicit')
            continue
        require(potential(2 * p) - potential(p) <= 7, 'even potential edge')
        if p % 3 == 1:
            require(potential((2 * p + 1) // 3) == potential(p) - 4,
                    'odd potential edge')
    factors = [Fraction(2**(s + (4 * s + 6) // 7), 3**s) for s in range(7)]
    require(factors == list(map(Fraction, ('1', '4/3', '16/9', '32/27',
                                         '128/81', '256/243', '1024/729'))),
            'seven coefficient phases')
    for r in range(1, 51):
        K, A = 7 * r + 1, Fraction(2**(11 * r + 3), 3)
        delta = Fraction(16, 3**K) + Fraction(1, 2**K)
        require(delta < Fraction(1, 9), 'carry bound has strict margin')
        for k in range(K + 1):
            E = (4 * k + 6) // 7
            C = 2**(k + E) * 3**(K - k)
            require(C >= Fraction(9, 8) * A, 'whole-coefficient lower bound')
            require(C * (1 - delta) > A, 'whole-value lower bound')
    return {'finite_potential_table': table, 'tail_inequality': True}


def crossing_stems(cmax):
    top = 27 + 7 * cmax - 4
    pmax = 17
    while potential(pmax) <= top:
        pmax += 1
    stems = []
    for p in range(17, pmax):
        hits, letters = signed_path(p)
        if not hits:
            continue
        k0, e0 = letters.count('O'), letters.count('E')
        if k0 % 7 != 1:
            continue
        c = e0 - 4 * ((k0 - 1) // 7)
        require(c >= 1, 'crossing has positive even defect')
        if c <= cmax:
            stems.append({'p': p, 'c': c, 'k0': k0, 'e0': e0, 'word': letters,
                          'r_min': max(1, (k0 - 1) // 7)})
    return pmax - 1, stems


def replay_certificate(cert):
    """Native forward replay on a positive CRT source, independent of search."""
    r = 15
    stem, a, b, s = cert['stem'], cert['a'], cert['b'], cert['s']
    residue, den = cert['residue'], cert['den']
    w = residue * pow(2**(11 * r), -1, den) % den
    if w % 2 == 0:
        w += den
    M = 2**(11 * r) * w
    require(w > 0 and M % 9 == 7, 'certificate has positive original CRT guard')
    require((2**a * M - b) % 3**s == 0, 'certificate final integrality')
    n, h = (8 * M - 47) // 3, (2**a * M - b) // 3**s
    require(M >= cert['threshold'] and 0 < h < n, 'certificate unchanged price')
    K = 7 * r + 1
    repeats, rem = divmod(K - stem['k0'], 7)
    require(repeats >= 0 and rem == 0, 'certificate signed-cycle compatibility')
    incoming = cert['inverse_suffix'][::-1] + stem['word'] + V * repeats
    require(word(n, 'OOE' + V * r) == word(h, incoming) == 3**K * w - 17,
            'independent native forward certificate replay')


def mixed_cover(smax):
    cmax = 1
    while 2**(cmax + smax - 2) < 3**(smax - 1):
        cmax += 1
    cmax -= 1
    pmax, stems = crossing_stems(cmax)
    require(all(stem['r_min'] <= 15 for stem in stems),
            'every inspected stem applies uniformly for r>=15')
    mod = 3**smax
    eligible = set(range(7, mod, 9))
    uncovered = set(eligible)
    certificates, visited = [], 0
    for stem in stems:
        stack = [(stem['c'] + 1, stem['p'], 0, '')]
        seen = set()
        while stack:
            a, b, s, letters = stack.pop()
            if (a, b, s) in seen:
                continue
            seen.add((a, b, s))
            visited += 1
            den = 3**s
            residue = b * pow(2**a, -1, den) % den
            if s >= 2 and residue % 9 != 7:
                continue
            if s == 1 and residue % 3 != 1:
                continue
            if s < 2:
                residue, den = 7, 9
            relevant = [m for m in range(residue, mod, den) if m in uncovered]
            if not relevant:
                continue
            delta = 8 * 3**s - 3 * 2**a
            if delta > 0 or (delta == 0 and 3 * b > 47 * 3**s):
                threshold = b // 2**a + 1
                if delta > 0:
                    threshold = max(threshold, (47 * 3**s - 3 * b) // delta + 1)
                require(threshold < 2**165, 'all clauses have uniform positive price')
                cert = {'stem': stem, 'a': a, 'b': b, 's': s, 'residue': residue,
                        'den': den, 'inverse_suffix': letters, 'threshold': threshold}
                replay_certificate(cert)
                certificates.append(cert)
                uncovered.difference_update(relevant)
                continue
            if s == smax:
                continue
            if 3 * 2**(a + 1 + smax - s) <= 8 * 3**smax:
                stack.append((a + 1, 2 * b, s, letters + 'E'))
            stack.append((a + 1, 2 * b + 3**s, s + 1, letters + 'O'))
    zero_residue = 47 * pow(8, -1, mod) % mod
    require(zero_residue in uncovered, 'finite zero-direction residue survives')
    expected = {8: (5, 396, 23, 729, 672), 12: (7, 1636, 90, 59049, 53481)}
    require((cmax, pmax, len(stems), len(eligible), len(uncovered)) == expected[smax],
            'exact crossing-screen counts')
    if smax == 12:
        require(visited == 7423 and len(certificates) == 430,
                'large crossing-screen work and clause counts')
    return {'S': smax, 'cmax': cmax, 'pmax': pmax, 'stems': len(stems),
            'classes': len(eligible), 'uncovered': len(uncovered),
            'visited': visited, 'replayed_clauses': len(certificates)}


def positive_substitutions():
    for u in range(200):
        n, h = 1458 * u + 273, 1024 * u + 191
        require(h == (512 * n - 537) // 729 and 0 < h < n,
                'simple mixed donor price')
        require(word(h, 'OOOOOOEOEE') == word(n, 'O'), 'simple mixed donor clocks')
    for r in range(1, 31):
        scale = 2**(11 * r)
        w0 = 1915 * pow(scale, -1, 6561) % 6561
        if w0 % 2 == 0:
            w0 += 6561
        for w in (w0, w0 + 13122, w0 + 26244):
            M = scale * w
            n, h = (8 * M - 47) // 3, (16384 * M - 99073) // 6561
            require((8 * M - 47) % 9 == 0 and (16384 * M - 99073) % 6561 == 0,
                    'recharge mixed donor divisibility')
            require(0 < h < n and 3336 * M > 11148, 'recharge mixed donor price')
            z1 = word(n, 'OOE' + V)
            require(z1 == word(h, 'OOOOOEOOOEEOOEEOOOEOOOEEE') ==
                    3**8 * (M // 2048) - 17, 'recharge mixed donor clocks 14 and 25')
            require(word(z1, V * (r - 1)) == 3**(7 * r + 1) * w - 17,
                    'extended parameterized merger')
    require(iterate(27, 55) == step(81) == 122, 'immediate minimum shortcut false')
    return {'simple_samples': 200, 'recharge_samples': 90}


def refills():
    require(9 * 2187**15 > 24 * 2048**15, 'refill universal coefficient threshold')
    count = 0
    for r in (15, 16, 20, 30):
        K = 7 * r + 1
        for s in (1, r, r + 1, 2 * r, 100):
            two_mod = 2**(11 * s + 3)
            two_res = (2**(11 * s + 2) - 19) * pow(3**(K + 1), -1, two_mod) % two_mod
            three_res = 47 * pow(2**(11 * r + 3), -1, 9) % 9
            w = two_res + two_mod * ((three_res - two_res) * pow(two_mod, -1, 9) % 9)
            require(w > 0 and w % 2 == 1, 'refill positive odd CRT witness')
            n = (2**(11 * r + 3) * w - 47) // 3
            u = (3**(K + 1) * w + 19) // 2**(11 * s + 2)
            require(n % 3 == 0 and u > 0 and u % 2 == 1, 'refill integer parameters')
            x = n
            for letter in 'OOE' + V * r + 'EO' + V * s:
                x = word(x, letter)
                require(x > n, 'refill retains unchanged original threshold')
            require(x == 3**(7 * s) * u - 17, 'refill final value')
            z = 3**K * w - 17
            require(z % 4 == 2 and word(z, 'EO') == 2**(11 * s) * u - 17,
                    'refill exact same-center reload')
            q = (z - 1) // 3
            require(q == 3**(K - 1) * w - 6 and q % 3 == 0 and q > n,
                    'refill first donor is unpaid')
            count += 1
    return {'refill_samples': count, 'largest_second_run': 100}


def fixed_exit_minimum():
    n, z = 27291, 32788
    require(word(n, 'OOE' + V) == z, 'fixed-exit source reaches endpoint')
    settled, peak, steps = {1, 2}, 2, 0
    for h in range(1, n):
        x, branch, local = h, [], set()
        while x not in settled:
            require(x != z, 'no smaller head reaches fixed endpoint')
            require(x not in local, 'no unresolved smaller-head cycle')
            require(len(branch) < 10000, 'all-head proof never times out')
            local.add(x)
            branch.append(x)
            peak = max(peak, x)
            x = step(x)
            steps += 1
        settled.update(branch)
    require(z not in settled, 'fixed endpoint absent from all settled tails')
    require((len(settled), steps, peak) == (43207, 43205, 53179010),
            'all-head computation exact totals')
    require(0 < 10929 < n and step(10929) == step(z) == 16394,
            'later physical meeting has a smaller donor')
    return {'source': n, 'endpoint': z, 'smaller_heads': n - 1,
            'settled_states': len(settled), 'transitions': steps, 'peak': peak}


def failed_measures():
    for r in (1, 2, 3, 5, 10, 20):
        scale = 2**(11 * r + 3)
        v = 141 * pow(scale, -1, 27) % 27
        if v % 2 == 0:
            v += 27
        n = (scale * v - 141) // 9
        mid = word(n, 'OOE')
        require(mid == 2**(11 * r) * v - 17, 'forward center switch')
        require((valuation(n + 5, 2), valuation(n + 17, 2)) == (5, 2),
                'forward switch initial valuation vector')
        require((valuation(mid + 5, 2), valuation(mid + 17, 2)) == (2, 11 * r),
                'forward switch final valuation vector')
        require(word(mid, V * r) == 3**(7 * r) * v - 17, 'forward switched run')
    for r in (1, 2, 5, 15):
        scale = 2**(3 * r + 11)
        v = 12603 * pow(scale, -1, 3**8) % 3**8
        if v % 2 == 0:
            v += 3**8
        n = (scale * v - 12603) // 3**7
        mid = word(n, V)
        require(mid == 8**r * v - 5, 'reverse center switch')
        require((valuation(n + 5, 2), valuation(n + 17, 2)) == (2, 13),
                'reverse switch initial valuation vector')
        require((valuation(mid + 5, 2), valuation(mid + 17, 2)) == (3 * r, 2),
                'reverse switch final valuation vector')
        require(word(mid, 'OOE' * r) == 9**r * v - 5, 'reverse switched run')
        if r == 1:
            require((n, mid, 9**r * v - 5) == (57327, 61219, 68872),
                    'reverse switch displayed example')
    for r in range(1, 21):
        for u in range(1, 81, 2):
            n, z = 8**r * u - 5, 9**r * u - 5
            require(word(n, 'OOE' * r) == z, 'negative-five shadow actual word')
            q = 3**(2 * r - 1) * u - 2
            require(word(q, 'O') == word(z, 'E'), 'negative-five first donor')
    require(3**19 - 2 == 1162261465 > 8**10 - 5 == 1073741819,
            'negative-five donor cannot reset the original price')
    for r in range(1, 15):
        require(2**(11 * r + 3) - 3**(7 * r + 1) > 29,
                'first exit donor pays through fourteen circuits')
    require(2**168 - 3**106 < 0, 'first exit donor fails from fifteen circuits')
    descents = []
    for r in (15, 20, 30):
        scale = 2**(11 * r + 3)
        w = 47 * pow(scale, -1, 9) % 9
        if w % 2 == 0:
            w += 9
        n, q = (scale * w - 47) // 3, 3**(7 * r) * w - 6
        d = valuation(q + 1, 2)
        require(3**d * ((q + 1) // 2**d) % 4 == 3, 'post-exit run guard')
        best = None
        for s in range(257):
            z = 2**s * (2 * q + 1) + 1
            k = valuation(z, 3)
            if k == 0:
                continue
            h = 2**k * (z // 3**k) - 1
            require(h >= n, 'tested pure-odd post-exit repair is unpaid')
            if best is None or h < best[2]:
                best = (s, k, h)
        require(best is not None and best[:2] == (1, 1) and best[2] > q,
                'post-exit finite best donor is still above q')
        if r in (15, 20):
            x, j = n, 0
            while x >= n:
                require(j < 20000, 'sample physical descent resolves')
                x, j = step(x), j + 1
            require(j == {15: 175, 20: 243}[r], 'sample first descent clock')
            descents.append((r, j))
        if r == 15:
            require(w == 11 and n == 1371862870241274205887192162976350994450368680340123,
                    'displayed recharge source')
            require(q == 1377604112916666287860460599863505661932733406308667,
                    'displayed unpaid donor')
    for r in range(1, 41):
        n, x, b, series = 8**r - 5, 8**r - 5, 0, Fraction(0)
        for j in range(3 * r):
            if x % 2:
                b += 1
                series += Fraction(2**j, 3**b)
            x = step(x)
        require(series == 5 * (1 - Fraction(8, 9)**r), 'finite real-series identity')
        require(x == Fraction(3**b, 2**(3 * r)) * (n + series) == 9**r - 5,
                'finite series native endpoint')
    for d, bits in ((4, 7), (10, 16), (40, 64)):
        y = word(2**d - 1, 'O' * d)
        require(y == 3**d - 1 and y.bit_length() == bits, 'top bit can grow')
    return {'first_descents': descents, 'series_samples': 40}


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sections = (
        ('calibrations and controls', calibrations),
        ('bounded-word and run tests', bounded_words_and_runs),
        ('signed phase and whole-value bounds', phase_bounds),
        ('crossing screen S=8', lambda: mixed_cover(8)),
        ('crossing screen S=12', lambda: mixed_cover(12)),
        ('positive mixed-word substitutions', positive_substitutions),
        ('post-exit same-center refills', refills),
        ('complete finite fixed-exit minimum', fixed_exit_minimum),
        ('failed measures and finite series', failed_measures),
    )
    for name, run in sections:
        try:
            result = run()
            print(json.dumps({'section': name, 'result': result}, sort_keys=True))
        except Exception as exc:
            CHECK.check(name, False, str(exc))
            print(json.dumps({'section': name, 'error': str(exc)}))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
