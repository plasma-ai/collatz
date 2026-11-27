"""Finite flow, count and quotient checks; cosine tests are numerical calibration only."""
from common import require
from collections import Counter
from fractions import Fraction
from itertools import product
from math import cos, gcd, pi, sin
from pathlib import Path
import json
BASE = Path(__file__).resolve().parents[1]
NATIVE = ((9, 8), (243, 128), (2187, 2048))

def prefix(p, q, y, depth):
    states, word = ([y], [])
    for _ in range(depth):
        e = -y % q
        if e > 1:
            break
        require((p * y + (p - q) * e) % q == 0, '(p * y + (p - q) * e) % q == 0')
        y = (p * y + (p - q) * e) // q
        states.append(y)
        word.append(e)
    return (states, word)

def residue(p, q, word):
    modulus = q ** len(word)
    carry = (p - q) * sum((e * p ** (len(word) - 1 - i) * q ** i for i, e in enumerate(word)))
    return -carry * pow(p, -len(word), modulus) % modulus

def source_count_checks():
    checks = 0
    witness = None
    for p, q in ((3, 2), (4, 3), (9, 8), (243, 128)):
        for X in (1, q - 1, q, q + 1, q * q, q * q + 7):
            previous = X
            for n in range(5):
                M = q ** n
                residues = [residue(p, q, w) for w in product((0, 1), repeat=n)]
                require(len(set(residues)) == 2 ** n, 'len(set(residues)) == 2 ** n')
                exact = sum((X // M if r == 0 else max(0, (X - r) // M + 1) for r in residues))
                brute = sum((len(prefix(p, q, y, n)[1]) == n for y in range(1, X + 1)))
                require(exact == brute <= previous, 'exact == brute <= previous')
                if M > X:
                    require(exact == sum((1 <= r <= X for r in residues)), 'exact == sum((1 <= r <= X for r in residues))')
                previous = exact
                checks += 1
            if (p, q, X) == (9, 8, 64):
                witness = [sum((len(prefix(p, q, y, n)[1]) == n for y in range(1, X + 1))) for n in range(4)]
    require(witness == [64, 16, 4, 2], 'witness == [64, 16, 4, 2]')
    return {'checks': checks, 'X64_actual_N_depth0_to3': witness, 'X64_cylinders_depth0_to2': [1, 2, 4]}

def add_at(poly, degree, value):
    poly[degree] += value
    if not poly[degree]:
        del poly[degree]

def dilation_class(n, p, q):
    require(n > 0, 'n > 0')
    depth = 0
    for base in (p, q):
        while n % base == 0:
            n //= base
            depth += 1
    return (n, depth)

def functional_checks():
    records = []
    words = ('000010001001010110', '101', '01001010', '00010110')
    for p, q in NATIVE:
        for wstr in words:
            w = tuple(map(int, wstr))
            source = residue(p, q, w)
            if source == 0:
                source += q ** len(w)
            c = p - q
            cls, lower = (0, 3) if c == 1 else (106, 106) if c == 115 else (0, 139)
            modulus = q ** len(w)
            source += (cls - source) * pow(modulus, -1, c) % c * modulus if c > 1 else 0
            while source < lower:
                source += c * modulus
            ys, got = prefix(p, q, source, len(w))
            require(got == list(w), 'got == list(w)')
            lhs = Counter()
            grouped_forcing = Counter({source + 1: 1})
            a, b = ([], [])
            for y, ynext, e in zip(ys, ys[1:], w):
                require(ynext == (p * y + q - 1) // q, 'ynext == (p * y + q - 1) // q')
                require(q * ynext - p * y == c * e, 'q * ynext - p * y == c * e')
                k = (y + e) // q
                require(y == q * k - e and ynext == p * k - e, 'y == q * k - e and ynext == p * k - e')
                (b if e else a).append(k)
                add_at(lhs, q * k + 1 - e, 1)
                add_at(lhs, p * k + 1 - e, -1)
                if e == 0:
                    add_at(grouped_forcing, q * k + 1, -1)
                    add_at(grouped_forcing, p * k + 1, 1)
            require(lhs == Counter({source + 1: 1, ys[-1] + 1: -1}), 'lhs == Counter({source + 1: 1, ys[-1] + 1: -1})')
            r = pow(p, -1, q)
            ell = (p * r - 1) // q
            projected_a, projected_b = (Counter(a), Counter(b))
            for k in a:
                if k % q == 0:
                    add_at(projected_a, p * (k // q), -1)
                if k % q == q - r:
                    add_at(projected_b, p - ell + p * ((k - q + r) // q), -1)
            for k in b:
                if k % q == r:
                    add_at(projected_a, ell + p * ((k - r) // q), -1)
                if k % q == 0:
                    add_at(projected_b, p * (k // q), -1)
            expected_a, expected_b = (Counter(), Counter())
            for exponent, coefficient in ((source + 1, 1), (ys[-1] + 1, -1)):
                if exponent % q == 1:
                    add_at(expected_a, (exponent - 1) // q, coefficient)
                if exponent % q == 0:
                    add_at(expected_b, exponent // q, coefficient)
            require(projected_a == expected_a, 'projected_a == expected_a')
            require(projected_b == expected_b, 'projected_b == expected_b')
            bad_sections = [(e, k) for e, ks in ((0, a), (1, b)) for k in ks if (p * k + 1 - e) % q not in (0, 1)]
            terminal_bad = (ys[-1] + 1) % q not in (0, 1)
            require(len(bad_sections) == int(terminal_bad), 'len(bad_sections) == int(terminal_bad)')
            class_sums = Counter()
            for exponent, coefficient in grouped_forcing.items():
                add_at(class_sums, dilation_class(exponent, p, q), coefficient)
            require(class_sums == Counter({dilation_class(ys[-1] + 1, p, q): 1}), 'class_sums == Counter({dilation_class(ys[-1] + 1, p, q): 1})')
            chart_a, chart_b, chart_h = (1, 5, 2) if c == 1 else (115, 251, 36) if c == 115 else (139, 2363, 128)
            original, remainder = divmod(chart_h * source - chart_b, chart_a)
            require(remainder == 0 and original > 0, 'remainder == 0 and original > 0')
            records.append({'p': p, 'q': q, 'word': wstr, 'source': source, 'endpoint': ys[-1], 'physical_original': original, 'A_terms': len(a), 'B_terms': len(b), 'remaining_class': list(class_sums.items()), 'forbidden_section_count': len(bad_sections), 'terminal_residue': (ys[-1] + 1) % q, 'endpoint_retained': True})
    ys, w = prefix(9, 8, 891711488, 100)
    require(len(w) == 18, 'len(w) == 18')
    for length in (3, 8, 12, 18):
        lhs = Counter()
        for y, ynext in zip(ys[:length], ys[1:length + 1]):
            add_at(lhs, y + 1, 1)
            add_at(lhs, ynext + 1, -1)
        require(lhs == Counter({ys[0] + 1: 1, ys[length] + 1: -1}), 'lhs == Counter({ys[0] + 1: 1, ys[length] + 1: -1})')
    require(ys[-1] % 8 not in (0, 7), 'ys[-1] % 8 not in (0, 7)')
    control, control_word = prefix(3, 2, 1, 300)
    require(len(control_word) == 300, 'len(control_word) == 300')
    for p, q in NATIVE:
        require(p * 0 + (p - q) * 0 == q * 0, 'p * 0 + (p - q) * 0 == q * 0')
        require(p * -1 + (p - q) * 1 == q * -1, 'p * -1 + (p - q) * 1 == q * -1')
    return {'native_checks': records, 'fixed_source': 891711488, 'fixed_source_lengths': [3, 8, 12, 18], 'fixed_source_exit': ys[-1], 'q2_prefix_length': 300}

def fourier_checks():
    checks = []
    for p, q, n in ((9, 8, 1), (9, 8, 2), (9, 8, 3), (9, 8, 4), (243, 128, 2), (2187, 2048, 1)):
        M, c = (q ** n, p - q)
        coeff = [-c * pow(p, -(i + 1), M) * q ** i % M for i in range(n)]
        vals = []
        for h in range(M):
            f = 1.0
            for a in coeff:
                f *= abs(cos(pi * (h * a % M) / M))
            vals.append(f)
        mean = sum(vals) / M
        lower = cos(pi / (2 * q)) / (q * sin(pi / (2 * q)))
        upper = 1 / (q * sin(pi / (2 * q)))
        require(lower ** n - 1e-12 <= mean <= upper ** n + 1e-12, 'lower ** n - 1e-12 <= mean <= upper ** n + 1e-12')
        require(abs(sum((f * f for f in vals)) / M - 0.5 ** n) < 1e-11, 'abs(sum((f * f for f in vals)) / M - 0.5 ** n) < 1e-11')
        require(abs(sum((f ** 4 for f in vals)) / M - (3 / 8) ** n) < 1e-11, 'abs(sum((f ** 4 for f in vals)) / M - (3 / 8) ** n) < 1e-11')
        checks.append({'p': p, 'q': q, 'n': n, 'mean': mean, 'lower': lower ** n, 'upper': upper ** n})
    spike = []
    for m in (2, 6, 22, 38, 60, 100):
        p, q, c = (9, 8, 1)
        M, h = (q ** m, p ** (m - 1))
        f = 1.0
        for i in range(m):
            a = -c * pow(p, -(i + 1), M) * q ** i % M
            f *= abs(cos(pi * (h * a % M) / M))
        g = abs(cos(pi / q))
        for k in range(m - 1):
            denominator = q ** (k + 2)
            g *= abs(cos(pi * (pow(p, k, denominator) / denominator)))
        require(abs(f - g) < 1e-12, 'abs(f - g) < 1e-12')
        spike.append({'m': m, 'value': f})
    return {'complete_period_checks': checks, 'wrapped_spike_checks': spike, 'asymptotics_certified': False}

def source_reading_counterexample():
    f = json.loads((BASE.parent.parent / 'geometric_rows/evidence/assets/nonunit_reading.json').read_text())
    p, q, R, k = (f['p'], f['q'], f['R'], f['k'])
    word = list(map(int, f['word']))
    f['unchanged_states_through_R'] = prefix(p, q, 1, R)[0]
    f['budget'] = str(Fraction(q ** (R + k), 2 * p ** R))
    slopes = []
    for row in f['basis']:
        require(all((sum((row[j] * word[j + i] for j in range(R + 1))) == 0 for i in range(k))), 'all((sum((row[j] * word[j + i] for j in range(R + 1))) == 0 for i in range(k)))')
        require(sum((row[j] * f['unchanged_states_through_R'][j] for j in range(R + 1))) == 0, "sum((row[j] * f['unchanged_states_through_R'][j] for j in range(R + 1))) == 0")
        require(sum(map(abs, row)) <= Fraction(f['budget']), "sum(map(abs, row)) <= Fraction(f['budget'])")
        slopes.append(sum((row[j] * p ** j * q ** (R - j) for j in range(R + 1))))
    require(gcd(*slopes) == 2, 'gcd(*slopes) == 2')
    require(residue(p, q, word) == 2 ** 32 + 1, 'residue(p, q, word) == 2 ** 32 + 1')
    return {'prefix_source': 2 ** 32 + 1, 'effective_source': 1, 'effective_modulus': 2 ** 32, 'scope': 'q=2 general inference control'}

def cartier_control():
    import flint
    width, depth = (48, 12)
    ceiling = 2 ** depth * width
    ys = []
    y = 1
    while y < ceiling:
        ys.append(y)
        y = (3 * y + 1) // 2
    states = set(ys)
    bank = set()
    ranks = []
    for d in range(depth + 1):
        M = 2 ** d
        residues = {v % M for v in ys if v < M * width}
        bank.add((0,) * width)
        for r in residues:
            bank.add(tuple((int(M * j + r in states) for j in range(width))))
        rank = int(flint.fmpz_mat(list(bank)).rank())
        ranks.append({'depth': d, 'distinct_sampled_sections': len(bank), 'sample_rank': rank})
    require(ranks[-1]['sample_rank'] > ranks[3]['sample_rank'], "ranks[-1]['sample_rank'] > ranks[3]['sample_rank']")
    return {'source': 1, 'ratio': '3/2', 'width': width, 'ranks': ranks, 'scope': 'finite exact lower bounds; infinitude is proved separately'}
