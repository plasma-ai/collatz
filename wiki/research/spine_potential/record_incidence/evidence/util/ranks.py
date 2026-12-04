from support import require
'Exact finite incidence, consumer, and digit-rank certificate checks.'
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import itertools
from cycle_digits import affine, periodic_digits

def f(k):
    if k % 2 == 0:
        return 3 * k // 2
    if k % 8 == 7:
        return (9 * k + 1) // 8
    return None

def numeral(n, p):
    ds = []
    while n:
        n, digit = divmod(n, p)
        ds.append(digit)
    return tuple(reversed(ds)) if ds else (0,)

def features(k, spec, mode='block'):
    words = {(e, p): numeral(k + e, p) for e, p, _ in spec}
    result = []
    for e, p, block in spec:
        pattern = tuple(map(int, block))
        word = words[e, p]
        if mode == 'block':
            result.append(sum((word[i:i + len(pattern)] == pattern for i in range(len(word) - len(pattern) + 1))))
        else:
            result.append(sum((tuple((word[i] for i in indices)) == pattern for indices in itertools.combinations(range(len(word)), len(pattern)))))
    return result

def orbit(k, limit=10000):
    points, word = ([k], [])
    for _ in range(limit):
        z = f(k)
        if z is None:
            return (points, ''.join(word))
        word.append('A' if k % 2 == 0 else 'B')
        k = z
        points.append(k)
    raise AssertionError('censored forward path')

def inverse(k):
    if k % 3 == 0:
        return 2 * k // 3
    if k % 9 == 8:
        return (8 * k - 1) // 9
    return None

def inverse_depth(k):
    d = 0
    while (z := inverse(k)) is not None:
        require(0 < z < k, '0 < z < k')
        k = z
        d += 1
    return d

def survives(k, t, back=False):
    step = inverse if back else f
    for _ in range(t):
        k = step(k)
        if k is None:
            return False
    return True

def retained_checks():
    root = Path(__file__).resolve().parent.parent / 'assets'
    retained = json.loads((root / 'retained.json').read_text())
    windows = []
    for key in ('K28_t9', 'K300_t7'):
        data = retained[key]
        t, X = (data['t'], data['X'])
        points = [k for k in range(1, X + 1) if survives(k, t) and survives(k, t, True)]
        require(points == [row['k'] for row in data['points']], "points == [row['k'] for row in data['points']]")
        windows.append({'K': data['K'], 't': t, 'X': X, 'points': points})
    for row in retained['swap_family']:
        require(survives(row['k'], row['T']) and survives(row['k'], row['T'], True), "survives(row['k'], row['T']) and survives(row['k'], row['T'], True)")
    require(survives(8, 2) and 8 <= Fraction(8, 9) * 9 and (f(8) > 9), 'survives(8, 2) and 8 <= Fraction(8, 9) * 9 and (f(8) > 9)')
    minus_inverse_fixed = (8 * 1 + 1) // 9
    require(minus_inverse_fixed == 1 and minus_inverse_fixed > Fraction(8, 9), 'minus_inverse_fixed == 1 and minus_inverse_fixed > Fraction(8, 9)')
    return {'windows': windows, 'swap_points_checked': len(retained['swap_family']), 'intermediate_cutoff_counterexample': [1, 9, 8], 'minus_inverse_bound_counterexample': 1}

def consumer_checks():
    root = Path(__file__).resolve().parent.parent / 'assets'
    retained = json.loads((root / 'retained.json').read_text())
    seeds = {1, 2, 7, 1148, 2416, 1820, 3112, 6842, 39872, 760282, 30020224, 1020319036}
    for row in retained['swap_family']:
        seeds.add(row['source'])
        seeds.add(row['k'])
    growth_tests = bound_tests = count_tests = 0
    count_witnesses = []
    for source in sorted(seeds):
        points, word = orbit(source)
        for n, k in enumerate(points):
            b = word[:n].count('B')
            require((k + 1) * 2 ** (n + 2 * b) <= (source + 1) * 3 ** (n + b), '(k + 1) * 2 ** (n + 2 * b) <= (source + 1) * 3 ** (n + b)')
            growth_tests += 1
            H = source.bit_length()
            upper = Fraction(H + 1) * ((Fraction(8, 5) ** (b + 1) - 1) / Fraction(3, 5))
            require(n + 1 <= upper, 'n + 1 <= upper')
            bound_tests += 1
        D = len(word)
        for K in (1, 7, 28, 300):
            for t in range(1, D // 2 + 1):
                X = K * 9 ** t // 4 ** t
                b = word[:2 * t].count('B')
                hmax = D - 3 * t
                good = []
                for h in range(max(0, hmax + 1)):
                    if (source + 1) * 3 ** (h + b) <= K * 2 ** h * 4 ** b:
                        good.append(h)
                if not good:
                    continue
                h = max(good)
                chosen = points[t:2 * t + h + 1]
                require(len(set(chosen)) == t + h + 1, 'len(set(chosen)) == t + h + 1')
                require(all((k <= X and inverse_depth(k) >= t for k in chosen)), 'all((k <= X and inverse_depth(k) >= t for k in chosen))')
                require(D - (2 * t + h) >= t, 'D - (2 * t + h) >= t')
                count_tests += 1
                if h > 0 and len(count_witnesses) < 10:
                    count_witnesses.append({'source': source, 'D': D, 'K': K, 't': t, 'B_2t': b, 'h': h, 'window': X, 'forced_points': chosen})
    return {'branch_growth_checks': growth_tests, 'B_count_checks': bound_tests, 'finite_consumer_checks': count_tests, 'examples': count_witnesses}

def rotation_means():
    word = 'ABBBBB'
    rows = []
    periods = {2: [], 3: []}
    for shift in range(6):
        w = word[shift:] + word[:shift]
        a, b, d = affine(w)
        x = Fraction(-b, a - d)
        shadows = []
        for N in (1, 2, 4, 8, 16):
            mod = d ** N
            k = x.numerator * pow(x.denominator, -1, mod) % mod
            points, code = ([k], [])
            for ch in w * N:
                current = points[-1]
                require(('A' if current % 2 == 0 else 'B') == ch, "('A' if current % 2 == 0 else 'B') == ch")
                nxt = f(current)
                require(nxt is not None, 'nxt is not None')
                points.append(nxt)
                code.append(ch)
            require((a - d) * k + b > 0, '(a - d) * k + b > 0')
            z0 = ((a - d) * k + b) // mod
            require((a - d) * points[len(w) * N] + b == a ** N * z0, '(a - d) * points[len(w) * N] + b == a ** N * z0')
            shadows.append({'N': N, 'source': k, 'endpoint': points[len(w) * N]})
        lengths = {}
        for p in (2, 3):
            ds = periodic_digits(x, p)
            ds1 = periodic_digits(x + 1, p)
            require(len(ds) == len(ds1), 'len(ds) == len(ds1)')
            require(ds1 in ds + ds, 'ds1 in ds + ds')
            periods[p].append(ds)
            lengths[p] = len(ds)
        rows.append({'word': w, 'center': str(x), 'period_lengths': lengths, 'shadows': shadows})
    eps_rows = []
    for width in range(1, 11):
        eps = {}
        details = {}
        for p in (2, 3):
            lengths = {len(ds) for ds in periods[p]}
            require(len(lengths) == 1, 'len(lengths) == 1')
            T = lengths.pop()
            counts = Counter()
            for ds in periods[p]:
                padded = (ds * ((width + len(ds) - 1) // len(ds) + 1))[:len(ds) + width - 1]
                counts.update((padded[i:i + width][::-1] for i in range(len(ds))))
            minimum = min(counts.values()) if len(counts) == p ** width else 0
            eps[p] = 1 - Fraction(p ** width * minimum, 6 * T)
            details[p] = {'period': T, 'minimum_total_count': minimum, 'patterns_seen': len(counts), 'epsilon': str(eps[p])}
        a_bound = 11 * math.log2(3) - 16 + 16 * float(eps[2])
        b_bound = 11 * math.log2(3) * float(eps[3])
        eps_rows.append({'width': width, 'details': details, 'C_lower_numeric': 6 / max(a_bound, b_bound)})
    e9 = eps_rows[8]
    e2 = Fraction(e9['details'][2]['epsilon'])
    e3 = Fraction(e9['details'][3]['epsilon'])
    require(e2 < Fraction(1, 200) and e3 < Fraction(3, 25), 'e2 < Fraction(1, 200) and e3 < Fraction(3, 25)')
    require(16 * e2 + Fraction(8, 5) < Fraction(42, 25), '16 * e2 + Fraction(8, 5) < Fraction(42, 25)')
    require(11 * Fraction(8, 5) * e3 < Fraction(264, 125), '11 * Fraction(8, 5) * e3 < Fraction(264, 125)')
    require(Fraction(125, 44) > Fraction(12, 7), 'Fraction(125, 44) > Fraction(12, 7)')
    require(3 ** 12 > 2 ** 19, '3 ** 12 > 2 ** 19')
    return {'rotations': rows, 'block_means': eps_rows, 'exact_rank_lower_bound_for_width_at_most_9': 'C > 125/44', 'exact_exclusion_threshold_upper_bound': '1/log2(3/2) < 12/7'}

def replay_certificates():
    root = Path(__file__).resolve().parent.parent / 'assets'
    results = []
    import itertools
    for name in ('digit_charge_b2_h1.json', 'digit_charge_b3_h4.json', 'digit_charge_s2_h4.json'):
        data = json.loads((root / name).read_text())
        b, h = (data['block_length'], data['path_length'])
        mode = data.get('mode', 'block')
        spec = [(e, p, ''.join(w)) for e in (0, 1) for p in (2, 3) for ell in range(1, b + 1) for w in itertools.product(map(str, range(p)), repeat=ell)]
        totals = [Fraction(0)] * len(spec)
        for row in data['certificate']:
            k = row['k']
            z = k
            for _ in range(h):
                z = f(z)
                require(z is not None, 'z is not None')
            require(z == row['endpoint'], "z == row['endpoint']")
            coefficient = Fraction(row['weight'])
            require(coefficient > 0, 'coefficient > 0')
            before = features(k, spec, mode)
            after = features(z, spec, mode)
            for i, (u, v) in enumerate(zip(before, after)):
                totals[i] += coefficient * (u - v)
        require(all((t <= 0 for t in totals)), 'all((t <= 0 for t in totals))')
        results.append({'file': name, 'paths': len(data['certificate']), 'verified': True})
    name = 'coupled_digit_charge_b2_h4.json'
    data = json.loads((root / name).read_text())
    b, h = (data['b'], data['h'])
    spec = [(e, p, ''.join(w)) for p in (2, 3) for e in (0, 1) for ell in range(1, b + 1) for w in itertools.product(map(str, range(p)), repeat=ell)]
    cross = [(i, j) for i, s in enumerate(spec) if s[1] == 2 for j, t in enumerate(spec) if t[1] == 3]

    def coupled(k):
        v = features(k, spec)
        return v + [v[i] * v[j] for i, j in cross]
    totals = [Fraction(0)] * (len(spec) + len(cross))
    total_weight = Fraction(0)
    for row in data['certificate']:
        k = row['k']
        z = k
        for _ in range(h):
            z = f(z)
            require(z is not None, 'z is not None')
        require(z == row['endpoint'], "z == row['endpoint']")
        coefficient = Fraction(row['weight'])
        require(coefficient > 0, 'coefficient > 0')
        total_weight += coefficient
        for i, (u, v) in enumerate(zip(coupled(k), coupled(z))):
            totals[i] += coefficient * (u - v)
    require(total_weight == 1 and all((t <= 0 for t in totals)), 'total_weight == 1 and all((t <= 0 for t in totals))')
    results.append({'file': name, 'paths': len(data['certificate']), 'features': len(totals), 'verified': True})
    return results
